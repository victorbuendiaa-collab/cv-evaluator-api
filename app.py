from flask import Flask, request, jsonify
import pdfplumber
import os

app = Flask(__name__)

@app.route("/evaluar", methods=["POST"])
def evaluar():
    file = request.files["file"]

    texto = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            texto += page.extract_text() or ""

    score = 0

    skills = {
        "python": 15,
        "plc": 20,
        "matlab": 10,
        "automatizacion": 15,
        "alemán": 10,
        "ingles": 5
    }

    for skill, value in skills.items():
        if skill in texto.lower():
            score += value

    return jsonify({"puntaje": score})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
