from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    age = request.form['age']
    style = request.form['style']
    phone = request.form['phone']
    email = request.form['email']

    conn = sqlite3.connect('dance.db')
    cur = conn.cursor()
    cur.execute("INSERT INTO participants(name, age, style, phone, email) VALUES (?,?,?,?,?)",
                (name, age, style, phone, email))
    conn.commit()
    conn.close()

    return "Registration Successful!"

@app.route('/participants')
def participants():
    conn = sqlite3.connect('dance.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM participants")
    data = cur.fetchall()
    conn.close()

    return render_template('participants.html', participants=data)

app.run(debug=True)
