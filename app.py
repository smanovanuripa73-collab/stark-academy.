from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

# Папка для проектов пользователей
USER_PROJECTS = "user_projects"
if not os.path.exists(USER_PROJECTS):
    os.makedirs(USER_PROJECTS)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/create_file', methods=['POST'])
def create_file():
    data = request.json
    filename = data.get('name')
    path = os.path.join(USER_PROJECTS, filename)
    with open(path, 'w') as f:
        f.write("")
    return jsonify({"status": "success"})

if __name__ == '__main__':
    # Облачные сервисы используют переменную PORT
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

