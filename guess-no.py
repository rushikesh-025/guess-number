import tkinter as tk
import random

class GuessNumberGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Treasure Hunt — Guess the Number")
        self.master.geometry("400x400")
        self.master.configure(bg="#f0f8ff")  # light blue background

        self.levels = [
            {"level": 1, "range_end": 20, "max_guesses": 0},
            {"level": 2, "range_end": 50, "max_guesses": 7},
            {"level": 3, "range_end": 100, "max_guesses": 10},
            {"level": 4, "range_end": 500, "max_guesses": 12},
            {"level": 5, "range_end": 1000, "max_guesses": 15, "hints": False},
        ]

        self.unlocked = 1
        self.init_home_screen()

    def init_home_screen(self):
        self.clear_screen()

        tk.Label(self.master, text="🎮 Treasure Hunt — Guess the Number",
                 font=("Comic Sans MS", 18, "bold"),
                 fg="#333",
                 bg="#f0f8ff").pack(pady=10)

        tk.Label(self.master, text=f"🔓 Levels unlocked: 1 to {self.unlocked}",
                 font=("Arial", 12),
                 bg="#f0f8ff").pack(pady=5)

        for i in range(self.unlocked):
            lvl = i + 1
            btn = tk.Button(self.master,
                            text=f"Play Level {lvl}",
                            font=("Arial", 12, "bold"),
                            fg="#fff",
                            bg="#007acc",
                            activebackground="#005f99",
                            relief="raised",
                            padx=10, pady=5,
                            command=lambda lvl=lvl: self.start_level(lvl))
            btn.pack(pady=5)

    def start_level(self, lvl):
        self.clear_screen()
        self.level_config = self.levels[lvl - 1]
        self.level = self.level_config["level"]
        self.range_end = self.level_config["range_end"]
        self.hints = self.level_config.get("hints", True)
        self.max_guesses = self.level_config["max_guesses"]
        if self.max_guesses == 0:
            self.max_guesses = float('inf')
        self.remaining_guesses = self.max_guesses

        self.secret_number = random.randint(1, self.range_end)

        tk.Label(self.master, text=f"🌟 Level {self.level}",
                 font=("Comic Sans MS", 16, "bold"),
                 bg="#f0f8ff").pack(pady=10)

        tk.Label(self.master, text=f"Guess a number between 1 and {self.range_end}",
                 bg="#f0f8ff").pack()

        self.entry = tk.Entry(self.master, font=("Arial", 12))
        self.entry.pack(pady=5)

        self.submit_btn = tk.Button(self.master, text="Guess!",
                                    font=("Arial", 12, "bold"),
                                    fg="#fff",
                                    bg="#28a745",
                                    activebackground="#1e7e34",
                                    relief="raised",
                                    padx=10, pady=5,
                                    command=self.check_guess)
        self.submit_btn.pack(pady=5)

        self.hint_label = tk.Label(self.master, text="", font=("Arial", 12),
                                   bg="#f0f8ff")
        self.hint_label.pack(pady=5)

        guesses = "∞" if self.remaining_guesses == float('inf') else self.remaining_guesses
        self.guess_label = tk.Label(self.master,
                                    text=f"Guesses left: {guesses}",
                                    font=("Arial", 12),
                                    bg="#f0f8ff")
        self.guess_label.pack()

    def get_hint(self, guess):
        diff = abs(self.secret_number - guess)
        if diff == 0:
            return "🎉 Correct!"
        elif diff <= 5:
            return "🔥 Hot! Very close!"
        elif diff <= 15:
            return "🌤️ Warm. Getting closer."
        elif diff <= 30:
            return "❄️ Cold. You're quite far."
        else:
            return "🧊 Freezing! Way off."

    def check_guess(self):
        try:
            guess = int(self.entry.get())
        except ValueError:
            self.hint_label.config(text="Enter a valid number!")
            return

        if guess < 1 or guess > self.range_end:
            self.hint_label.config(text=f"Out of range! Pick 1–{self.range_end}.")
            return

        self.remaining_guesses -= 1

        if guess == self.secret_number:
            self.end_game(True)
            return

        if self.hints:
            self.hint_label.config(text=self.get_hint(guess))
        else:
            self.hint_label.config(
                text="🔍 Try Higher!" if guess < self.secret_number else "🔍 Try Lower!"
            )

        if self.remaining_guesses == 0:
            self.end_game(False)
        else:
            guesses_left = "∞" if self.remaining_guesses == float('inf') else self.remaining_guesses
            self.guess_label.config(text=f"Guesses left: {guesses_left}")

    def end_game(self, won):
        if won:
            msg = "🎉 You found the treasure!"
            if self.level == self.unlocked and self.unlocked < len(self.levels):
                self.unlocked += 1
                msg += f"\n🔓 Level {self.unlocked} unlocked!"
        else:
            msg = f"❌ Out of guesses! The treasure was {self.secret_number}."

        self.clear_screen()
        tk.Label(self.master, text=msg,
                 font=("Comic Sans MS", 16, "bold"),
                 bg="#f0f8ff").pack(pady=10)

        tk.Button(self.master, text="🔁 Play Again",
                  font=("Arial", 12, "bold"),
                  fg="#fff",
                  bg="#007acc",
                  activebackground="#005f99",
                  padx=10, pady=5,
                  command=self.init_home_screen).pack(pady=5)

        tk.Button(self.master, text="🚪 Exit",
                  font=("Arial", 12, "bold"),
                  fg="#fff",
                  bg="#dc3545",
                  activebackground="#a71d2a",
                  padx=10, pady=5,
                  command=self.master.quit).pack(pady=5)

    def clear_screen(self):
        for widget in self.master.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = GuessNumberGame(root)
    root.mainloop()
