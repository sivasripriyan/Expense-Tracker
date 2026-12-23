from datetime import date
from flask import Flask, render_template, request

app = Flask(__name__)

# Store expenses
expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    error = ""

    if request.method == "POST":

        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "")

        try:
            amount = float(amount)

            if not description or amount <= 0:
                error = "Enter valid expense details."
            else:
                expenses.append({
                    "description": description,
                    "amount": amount,
                    "date": date.today().strftime("%d-%m-%Y")
                })

        except ValueError:
            error = "Please enter a valid amount."

    total = sum(expense["amount"] for expense in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        error=error
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
