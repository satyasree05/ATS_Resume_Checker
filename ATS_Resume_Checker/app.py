from flask import Flask, render_template, request
import PyPDF2
import re

app = Flask(__name__)

ATS_KEYWORDS = [
    "python", "sql", "testing", "analysis", "git",
    "problem solving", "communication", "data",
    "sdlc", "stlc"
]

@app.route("/", methods=["GET", "POST"])
def index():
    score = 0
    feedback = []
    status = ""

    if request.method == "POST":
        file = request.files["resume"]
        reader = PyPDF2.PdfReader(file)
        text = ""

        # ✅ CORRECTLY INDENTED LOOP
        for page in reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted.lower()

        keyword_count = 0
        for word in ATS_KEYWORDS:
            if word in text:
                keyword_count += 1

        score = int((keyword_count / len(ATS_KEYWORDS)) * 100)

        if score >= 75:
            feedback.append("Resume is highly ATS-friendly")
            status = "ATS Friendly"
        elif score >= 50:
            feedback.append("Resume is moderately ATS-friendly")
            status = "Needs Improvement"
        else:
            feedback.append("Resume needs improvement for ATS")
            status = "Needs Improvement"

        if len(text.split()) > 700:
            feedback.append("Resume length is too long")

        if not re.search(r"\bdeveloped\b|\bimplemented\b|\banalyzed\b", text):
            feedback.append("Action verbs missing")

    return render_template(
        "index.html",
        score=score,
        feedback=feedback,
        status=status
    )

if __name__ == "__main__":
    app.run()
