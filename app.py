from flask import Flask, render_template, request, redirect
from db_config import get_db_connection

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        balance = request.form['balance']

        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO accounts (name, email, balance) VALUES (%s, %s, %s)",
                       (name, email, balance))
        conn.commit()
        cursor.close()
        conn.close()
        return redirect('/accounts')
    return render_template('register.html')

@app.route('/accounts')
def accounts():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM accounts")
    accounts = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('accounts.html', accounts=accounts)

if __name__ == '__main__':
    app.run(debug=True)
