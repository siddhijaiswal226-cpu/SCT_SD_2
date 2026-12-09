import random
import tkinter as tk
from tkinter import messagebox, ttk


class NumberGuessingGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Number Guessing Game — Task 02 (SD)")
        self.root.geometry("450x360")
        self.root.resizable(False, False)
        self.root.configure(padx=20, pady=18)

        self.low = 1
        self.high = 100
        self.secret_number = 0
        self.attempts = 0
        self.game_over = False

        title_label = tk.Label(
            root,
            text="Number Guessing Challenge",
            font=("Segoe UI", 14, "bold"),
        )
        title_label.pack(pady=(0, 6))

        self.range_label = tk.Label(
            root,
            text="Guess a number between 1 and 100",
            font=("Segoe UI", 10),
        )
        self.range_label.pack(pady=(0, 12))

        config_frame = tk.Frame(root)
        config_frame.pack(pady=(0, 10))

        tk.Label(config_frame, text="Min:", font=("Segoe UI", 9)).pack(side="left", padx=(0, 4))
        self.min_entry = ttk.Entry(config_frame, width=6, font=("Segoe UI", 9))
        self.min_entry.insert(0, "1")
        self.min_entry.pack(side="left", padx=(0, 10))

        tk.Label(config_frame, text="Max:", font=("Segoe UI", 9)).pack(side="left", padx=(0, 4))
        self.max_entry = ttk.Entry(config_frame, width=6, font=("Segoe UI", 9))
        self.max_entry.insert(0, "100")
        self.max_entry.pack(side="left", padx=(0, 10))

        set_range_btn = ttk.Button(
            config_frame, text="Set Range & Restart", command=self.start_new_game
        )
        set_range_btn.pack(side="left")

        guess_frame = tk.Frame(root)
        guess_frame.pack(pady=8)

        tk.Label(guess_frame, text="Your Guess:", font=("Segoe UI", 10)).pack(
            side="left", padx=(0, 8)
        )
        self.guess_entry = ttk.Entry(guess_frame, width=12, font=("Segoe UI", 11))
        self.guess_entry.pack(side="left", padx=(0, 8))
        self.guess_entry.focus()

        self.guess_btn = ttk.Button(
            guess_frame, text="Submit Guess", command=self.check_guess
        )
        self.guess_btn.pack(side="left")

        self.feedback_var = tk.StringVar(value="Enter a number and click Submit Guess!")
        self.feedback_label = tk.Label(
            root,
            textvariable=self.feedback_var,
            font=("Segoe UI", 10, "bold"),
            wraplength=400,
            justify="center",
        )
        self.feedback_label.pack(pady=(12, 6))

        self.attempts_var = tk.StringVar(value="Attempts: 0")
        tk.Label(root, textvariable=self.attempts_var, font=("Segoe UI", 10)).pack(
            pady=(0, 12)
        )

        reset_btn = ttk.Button(root, text="Play Again", command=self.start_new_game)
        reset_btn.pack()

        self.root.bind("<Return>", lambda _event: self.check_guess())
        self.start_new_game()

    def start_new_game(self) -> None:
        try:
            low_val = int(self.min_entry.get().strip())
            high_val = int(self.max_entry.get().strip())
        except ValueError:
            messagebox.showerror("Invalid Range", "Please enter valid integers for Min and Max.")
            return

        if low_val >= high_val:
            messagebox.showerror("Invalid Range", "Min must be strictly less than Max.")
            return

        self.low = low_val
        self.high = high_val
        self.secret_number = random.randint(self.low, self.high)
        self.attempts = 0
        self.game_over = False

        self.range_label.config(text=f"Guess a number between {self.low} and {self.high}")
        self.feedback_var.set("New round started! Make your first guess.")
        self.attempts_var.set("Attempts: 0")
        self.guess_btn.state(["!disabled"])
        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()

    def check_guess(self) -> None:
        if self.game_over:
            self.start_new_game()
            return

        raw_guess = self.guess_entry.get().strip()
        if not raw_guess:
            messagebox.showwarning("Missing Input", "Please enter a number.")
            return

        try:
            guess = int(raw_guess)
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a whole number (integer).")
            return

        if guess < self.low or guess > self.high:
            messagebox.showwarning(
                "Out of Range",
                f"Please enter a number between {self.low} and {self.high}.",
            )
            return

        self.attempts += 1
        self.attempts_var.set(f"Attempts: {self.attempts}")

        if guess < self.secret_number:
            self.feedback_var.set(f"Too low! {guess} is smaller than the target number.")
        elif guess > self.secret_number:
            self.feedback_var.set(f"Too high! {guess} is larger than the target number.")
        else:
            self.game_over = True
            self.guess_btn.state(["disabled"])
            self.feedback_var.set(
                f"Correct! The number was {self.secret_number}. Solved in {self.attempts} attempt(s)!"
            )

        self.guess_entry.delete(0, tk.END)
        self.guess_entry.focus()


if __name__ == "__main__":
    app_root = tk.Tk()
    NumberGuessingGame(app_root)
    app_root.mainloop()
