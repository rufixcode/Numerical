import tkinter as tk
from tkinter import ttk


def g(x):
    return 0.85 * x + 0.15

def g_derivative(x):
    return 0.85

def run_iteration():
    try:
        x0 = float(entry_x0.get())
        n = int(entry_iter.get())
    except ValueError:
        result_text.set("❌ Error: Please enter valid numbers.")
        return

    for item in table.get_children():
        table.delete(item)


    derivative_value = g_derivative(x0)
    if abs(derivative_value) < 1:
        conv_msg = f"✔ Convergent since |g'(x)| = {derivative_value} < 1"
    else:
        conv_msg = f"✘ Not guaranteed to converge since |g'(x)| = {derivative_value} ≥ 1"

    x = x0

    for i in range(1, n + 1):
        x = g(x)
        table.insert("", "end", values=(i, f"{x:.6f}"))

    
    result_text.set(f"{conv_msg}\nFinal Approximate Value: {x:.6f}")




window = tk.Tk()
window.title("Fixed-Point Iteration – Loan Interest Stability Model")
window.geometry("600x500")


frame_input = tk.Frame(window)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Initial Guess (x0):").grid(row=0, column=0, padx=5)
entry_x0 = tk.Entry(frame_input)
entry_x0.grid(row=0, column=1, padx=5)

tk.Label(frame_input, text="Number of Iterations:").grid(row=1, column=0, padx=5)
entry_iter = tk.Entry(frame_input)
entry_iter.grid(row=1, column=1, padx=5)

btn_run = tk.Button(frame_input, text="Run Iteration", command=run_iteration)
btn_run.grid(row=2, column=0, columnspan=2, pady=10)


table = ttk.Treeview(window, columns=("Iteration", "Value"), show="headings", height=10)
table.heading("Iteration", text="Iteration")
table.heading("Value", text="x Value")
table.column("Iteration", width=100)
table.column("Value", width=150)
table.pack(pady=10)


result_text = tk.StringVar()
lbl_result = tk.Label(window, textvariable=result_text, font=("Arial", 12), justify="left")
lbl_result.pack(pady=10)


window.mainloop()
