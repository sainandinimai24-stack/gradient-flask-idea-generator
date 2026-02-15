from flask import Flask, render_template, request
import random

app = Flask(__name__)

ideas = [
    "Build something weird.",
    "Break something and fix it better.",
    "Turn a simple idea into magic.",
    "Experiment without fear.",
    "Create something addictive."
]

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        name = request.form["name"]
        result = f"{name}, your challenge: {random.choice(ideas)}"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
