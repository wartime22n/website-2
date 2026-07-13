# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# İçerik sayfasını çalıştırma
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/feedback',  methods=['POST'])
def feedback():
    if request.method == 'POST':
        text = request.form.get('text')
        email = request.form.get('email')
        print(f"Feedback received from {email}: {text}")
        return "calisti"
    return "calismadi"

# Dinamik beceriler
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    return render_template('index.html', button_python=button_python)


if __name__ == "__main__":
    app.run(debug=True)
