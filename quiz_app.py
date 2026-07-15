# =====================================================
#   Quiz App with GUI - tkinter
#   Features: MCQ, Timer, Score, Results, Review
#   Topics: Mix of Everything
# =====================================================

import tkinter as tk
from tkinter import font as tkfont
import time
import threading

# =====================================================
# QUESTION BANK — Mix of Everything
# Each question is a dictionary with:
#   "question" → the question text
#   "options"  → list of 4 choices
#   "answer"   → correct option (A/B/C/D)
#   "topic"    → subject category
# =====================================================
QUESTIONS = [
    # 🐍 Python
    {
        "question": "What is the output of: print(type([]))?",
        "options": ["<class 'tuple'>", "<class 'list'>", "<class 'dict'>", "<class 'set'>"],
        "answer": "B", "topic": "Python"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": "C", "topic": "Python"
    },
    {
        "question": "What does len('hello') return?",
        "options": ["4", "5", "6", "Error"],
        "answer": "B", "topic": "Python"
    },
    {
        "question": "Which of these is used to handle errors in Python?",
        "options": ["try/except", "if/else", "for/while", "import/export"],
        "answer": "A", "topic": "Python"
    },
    {
        "question": "What is a correct way to create a dictionary in Python?",
        "options": ["d = []", "d = ()", "d = {}", "d = <>"],
        "answer": "C", "topic": "Python"
    },

    # 💻 General Knowledge - Technology
    {
        "question": "What does CPU stand for?",
        "options": ["Central Processing Unit", "Computer Personal Unit", "Central Power Unit", "Core Processing Unit"],
        "answer": "A", "topic": "Technology"
    },
    {
        "question": "Which company developed the Python programming language?",
        "options": ["Microsoft", "Google", "Python Software Foundation", "Apple"],
        "answer": "C", "topic": "Technology"
    },
    {
        "question": "What does HTML stand for?",
        "options": ["Hyper Text Markup Language", "High Tech Modern Language", "Hyper Transfer Mode Language", "Home Tool Markup Language"],
        "answer": "A", "topic": "Technology"
    },
    {
        "question": "Which of these is NOT an operating system?",
        "options": ["Windows", "Linux", "Oracle", "macOS"],
        "answer": "C", "topic": "Technology"
    },
    {
        "question": "What does RAM stand for?",
        "options": ["Read Access Memory", "Random Access Memory", "Rapid Application Memory", "Remote Access Module"],
        "answer": "B", "topic": "Technology"
    },

    # 🌍 General Knowledge
    {
        "question": "What is the capital of Japan?",
        "options": ["Beijing", "Seoul", "Tokyo", "Bangkok"],
        "answer": "C", "topic": "General Knowledge"
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["5", "6", "7", "8"],
        "answer": "C", "topic": "General Knowledge"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Mars", "Jupiter", "Saturn"],
        "answer": "B", "topic": "General Knowledge"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": "D", "topic": "General Knowledge"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["Thomas Edison", "Nikola Tesla", "Alexander Graham Bell", "Albert Einstein"],
        "answer": "C", "topic": "General Knowledge"
    },

    # 📐 Mathematics
    {
        "question": "What is the value of π (pi) approximately?",
        "options": ["3.14", "2.71", "1.61", "1.41"],
        "answer": "A", "topic": "Mathematics"
    },
    {
        "question": "What is 12 × 12?",
        "options": ["124", "144", "134", "154"],
        "answer": "B", "topic": "Mathematics"
    },
    {
        "question": "What is the square root of 144?",
        "options": ["11", "12", "13", "14"],
        "answer": "B", "topic": "Mathematics"
    },
    {
        "question": "What is 25% of 200?",
        "options": ["25", "40", "50", "75"],
        "answer": "C", "topic": "Mathematics"
    },
    {
        "question": "How many degrees are in a right angle?",
        "options": ["45°", "60°", "90°", "180°"],
        "answer": "C", "topic": "Mathematics"
    },
]

# =====================================================
# COLOR THEME
# =====================================================
BG        = "#1a1a2e"
CARD      = "#16213e"
ACCENT    = "#a78bfa"
GREEN     = "#4ade80"
RED       = "#f87171"
YELLOW    = "#fbbf24"
WHITE     = "#e0e0e0"
GRAY      = "#6b7280"
BTN_BLUE  = "#0f3460"

OPTION_COLORS = {
    "A": "#0f3460",
    "B": "#533483",
    "C": "#0e6655",
    "D": "#7c3b1e"
}

TIME_PER_QUESTION = 20   # seconds per question

# =====================================================
# MAIN APP CLASS
# =====================================================
class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🧠 Quiz App")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        # ── Fonts ──
        self.title_font   = tkfont.Font(family="Consolas", size=20, weight="bold")
        self.question_font= tkfont.Font(family="Consolas", size=13, weight="bold")
        self.option_font  = tkfont.Font(family="Consolas", size=11)
        self.small_font   = tkfont.Font(family="Consolas", size=10)
        self.big_font     = tkfont.Font(family="Consolas", size=28, weight="bold")

        # ── Quiz State ──
        self.questions      = QUESTIONS[:]
        self.current_index  = 0
        self.score          = 0
        self.selected       = tk.StringVar(value="")
        self.time_left      = TIME_PER_QUESTION
        self.timer_running  = False
        self.answered       = False
        self.review_data    = []   # Store results for review

        self.show_welcome()

    # ──────────────────────────────────────────
    # SCREEN: Welcome
    # ──────────────────────────────────────────
    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_welcome(self):
        self.clear()
        self.root.geometry("600x420")

        tk.Label(self.root, text="🧠", font=tkfont.Font(size=48),
                 bg=BG, fg=ACCENT).pack(pady=(40, 5))

        tk.Label(self.root, text="QUIZ APP", font=self.title_font,
                 bg=BG, fg=WHITE).pack()

        tk.Label(self.root, text="Mix of Python • Technology • GK • Math",
                 font=self.small_font, bg=BG, fg=GRAY).pack(pady=5)

        tk.Label(self.root,
                 text=f"📋  {len(self.questions)} Questions   ⏱️  {TIME_PER_QUESTION}s each   🏆  Score tracked",
                 font=self.small_font, bg=BG, fg=YELLOW).pack(pady=10)

        tk.Button(self.root, text="  START QUIZ  ", font=self.question_font,
                  bg=ACCENT, fg=BG, activebackground="#c4b5fd",
                  relief="flat", padx=20, pady=10, cursor="hand2",
                  command=self.start_quiz).pack(pady=20)

    # ──────────────────────────────────────────
    # SCREEN: Question
    # ──────────────────────────────────────────
    def start_quiz(self):
        self.current_index = 0
        self.score         = 0
        self.review_data   = []
        self.show_question()

    def show_question(self):
        self.clear()
        self.answered = False
        self.selected.set("")
        self.root.geometry("650x560")

        q     = self.questions[self.current_index]
        total = len(self.questions)

        # ── Top bar ──
        top = tk.Frame(self.root, bg=BG)
        top.pack(fill="x", padx=20, pady=(15, 5))

        tk.Label(top, text=f"Question {self.current_index+1} of {total}",
                 font=self.small_font, bg=BG, fg=GRAY).pack(side="left")

        tk.Label(top, text=f"🏅 Score: {self.score}",
                 font=self.small_font, bg=BG, fg=ACCENT).pack(side="left", padx=20)

        topic_colors = {"Python": "#a78bfa", "Technology": "#60a5fa",
                        "General Knowledge": "#4ade80", "Mathematics": "#fbbf24"}
        tc = topic_colors.get(q["topic"], WHITE)
        tk.Label(top, text=f"📚 {q['topic']}",
                 font=self.small_font, bg=BG, fg=tc).pack(side="right")

        # ── Progress bar ──
        prog_frame = tk.Frame(self.root, bg=GRAY, height=4)
        prog_frame.pack(fill="x", padx=20)
        progress = (self.current_index / total)
        tk.Frame(prog_frame, bg=ACCENT,
                 height=4, width=int(610 * progress)).place(x=0, y=0)

        # ── Timer ──
        self.timer_var = tk.StringVar(value=f"⏱️ {TIME_PER_QUESTION}s")
        self.timer_label = tk.Label(self.root, textvariable=self.timer_var,
                                    font=self.question_font, bg=BG, fg=GREEN)
        self.timer_label.pack(pady=(10, 5))

        # ── Question card ──
        q_frame = tk.Frame(self.root, bg=CARD, padx=20, pady=15)
        q_frame.pack(fill="x", padx=20, pady=5)
        tk.Label(q_frame, text=q["question"], font=self.option_font,
                 bg=CARD, fg=WHITE, wraplength=560, justify="left").pack()

        # ── Options ──
        self.option_buttons = {}
        opts_frame = tk.Frame(self.root, bg=BG)
        opts_frame.pack(fill="x", padx=20, pady=10)

        for i, (key, label) in enumerate(zip(["A","B","C","D"], q["options"])):
            btn = tk.Button(
                opts_frame,
                text=f"  {key}.  {label}",
                font=self.option_font,
                bg=OPTION_COLORS[key], fg=WHITE,
                activebackground=ACCENT,
                relief="flat", anchor="w",
                padx=10, pady=8,
                cursor="hand2",
                command=lambda k=key: self.select_answer(k)
            )
            btn.pack(fill="x", pady=3)
            self.option_buttons[key] = btn

        # ── Next button ──
        self.next_btn = tk.Button(
            self.root, text="NEXT ➡️",
            font=self.option_font,
            bg=BTN_BLUE, fg=WHITE,
            activebackground=ACCENT,
            relief="flat", padx=20, pady=8,
            cursor="hand2", state="disabled",
            command=self.next_question
        )
        self.next_btn.pack(pady=10)

        # ── Start timer ──
        self.time_left    = TIME_PER_QUESTION
        self.timer_running = True
        threading.Thread(target=self.run_timer, daemon=True).start()

    # ──────────────────────────────────────────
    # TIMER
    # ──────────────────────────────────────────
    def run_timer(self):
        while self.time_left > 0 and self.timer_running:
            time.sleep(1)
            self.time_left -= 1
            color = GREEN if self.time_left > 10 else YELLOW if self.time_left > 5 else RED
            self.root.after(0, lambda t=self.time_left, c=color: self.update_timer(t, c))

        if self.timer_running and not self.answered:
            self.root.after(0, self.time_up)

    def update_timer(self, t, color):
        try:
            self.timer_var.set(f"⏱️ {t}s")
            self.timer_label.config(fg=color)
        except:
            pass

    def time_up(self):
        if not self.answered:
            self.answered      = True
            self.timer_running = False
            q = self.questions[self.current_index]
            self.review_data.append({
                "question": q["question"],
                "your_answer": "⏰ Time Up",
                "correct": q["answer"],
                "correct_text": q["options"][ord(q["answer"]) - ord("A")],
                "is_correct": False
            })
            # Highlight correct answer
            correct = q["answer"]
            self.option_buttons[correct].config(bg=GREEN)
            self.timer_var.set("⏰ Time Up!")
            self.next_btn.config(state="normal")

    # ──────────────────────────────────────────
    # ANSWER SELECTION
    # ──────────────────────────────────────────
    def select_answer(self, key):
        if self.answered:
            return

        self.answered      = True
        self.timer_running = False

        q       = self.questions[self.current_index]
        correct = q["answer"]
        is_correct = (key == correct)

        if is_correct:
            self.score += 1
            self.option_buttons[key].config(bg=GREEN)
        else:
            self.option_buttons[key].config(bg=RED)
            self.option_buttons[correct].config(bg=GREEN)

        # Disable all buttons
        for btn in self.option_buttons.values():
            btn.config(state="disabled")

        self.review_data.append({
            "question"    : q["question"],
            "your_answer" : key,
            "your_text"   : q["options"][ord(key) - ord("A")],
            "correct"     : correct,
            "correct_text": q["options"][ord(correct) - ord("A")],
            "is_correct"  : is_correct
        })

        self.next_btn.config(state="normal")

    # ──────────────────────────────────────────
    # NEXT QUESTION
    # ──────────────────────────────────────────
    def next_question(self):
        self.timer_running  = False
        self.current_index += 1

        if self.current_index < len(self.questions):
            self.show_question()
        else:
            self.show_results()

    # ──────────────────────────────────────────
    # SCREEN: Results
    # ──────────────────────────────────────────
    def show_results(self):
        self.clear()
        self.root.geometry("600x500")

        total   = len(self.questions)
        percent = (self.score / total) * 100

        if percent >= 80:   emoji, msg, color = "🏆", "Excellent!", GREEN
        elif percent >= 60: emoji, msg, color = "😊", "Good Job!",  YELLOW
        elif percent >= 40: emoji, msg, color = "😐", "Keep Practicing!", ACCENT
        else:               emoji, msg, color = "😢", "Need More Study!", RED

        tk.Label(self.root, text=emoji, font=tkfont.Font(size=50),
                 bg=BG).pack(pady=(30, 5))

        tk.Label(self.root, text=msg, font=self.title_font,
                 bg=BG, fg=color).pack()

        tk.Label(self.root, text=f"{self.score} / {total}",
                 font=self.big_font, bg=BG, fg=WHITE).pack(pady=5)

        tk.Label(self.root, text=f"{percent:.1f}% Score",
                 font=self.question_font, bg=BG, fg=color).pack()

        # ── Stats ──
        stats = tk.Frame(self.root, bg=CARD, padx=20, pady=10)
        stats.pack(fill="x", padx=30, pady=15)

        correct  = self.score
        wrong    = sum(1 for r in self.review_data if not r["is_correct"] and r["your_answer"] != "⏰ Time Up")
        timeup   = sum(1 for r in self.review_data if r.get("your_answer") == "⏰ Time Up")

        tk.Label(stats, text=f"✅ Correct: {correct}   ❌ Wrong: {wrong}   ⏰ Time Up: {timeup}",
                 font=self.small_font, bg=CARD, fg=WHITE).pack()

        # ── Buttons ──
        btn_frame = tk.Frame(self.root, bg=BG)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="📋 Review Answers", font=self.option_font,
                  bg=BTN_BLUE, fg=WHITE, relief="flat", padx=15, pady=8,
                  cursor="hand2", command=self.show_review).pack(side="left", padx=10)

        tk.Button(btn_frame, text="🔄 Play Again", font=self.option_font,
                  bg=ACCENT, fg=BG, relief="flat", padx=15, pady=8,
                  cursor="hand2", command=self.start_quiz).pack(side="left", padx=10)

    # ──────────────────────────────────────────
    # SCREEN: Review
    # ──────────────────────────────────────────
    def show_review(self):
        self.clear()
        self.root.geometry("680x600")

        tk.Label(self.root, text="📋  Answer Review",
                 font=self.title_font, bg=BG, fg=ACCENT).pack(pady=(15, 5))

        # Scrollable frame
        canvas     = tk.Canvas(self.root, bg=BG, highlightthickness=0)
        scrollbar  = tk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg=BG)

        scroll_frame.bind("<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=(10, 0))
        scrollbar.pack(side="right", fill="y")

        for i, r in enumerate(self.review_data, 1):
            color = GREEN if r["is_correct"] else RED
            mark  = "✅" if r["is_correct"] else "❌"

            frame = tk.Frame(scroll_frame, bg=CARD, padx=15, pady=10)
            frame.pack(fill="x", padx=10, pady=5)

            tk.Label(frame, text=f"{mark} Q{i}: {r['question']}",
                     font=self.small_font, bg=CARD, fg=WHITE,
                     wraplength=580, justify="left").pack(anchor="w")

            your = r.get("your_answer", "?")
            your_text = r.get("your_text", r.get("your_answer", ""))
            tk.Label(frame, text=f"   Your Answer : {your}. {your_text}",
                     font=self.small_font, bg=CARD, fg=color).pack(anchor="w")

            if not r["is_correct"]:
                tk.Label(frame,
                         text=f"   ✅ Correct   : {r['correct']}. {r['correct_text']}",
                         font=self.small_font, bg=CARD, fg=GREEN).pack(anchor="w")

        tk.Button(self.root, text="🏠 Back to Home", font=self.option_font,
                  bg=ACCENT, fg=BG, relief="flat", padx=15, pady=8,
                  cursor="hand2", command=self.show_welcome).pack(pady=10)


# =====================================================
# RUN THE APP
# =====================================================
if __name__ == "__main__":
    root = tk.Tk()
    app  = QuizApp(root)
    root.mainloop()
