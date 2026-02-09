from flask import Flask, render_template, jsonify, request, redirect, url_for, session, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'  # Change this to a secure random key

# Load hotel data from JSON
def load_hotel_data():
    with open('data/hotel_data.json', 'r', encoding='utf-8') as f:
        return json.load(f)

# Load admin credentials
def load_admin_data():
    data = load_hotel_data()
    return data.get('admin', {})

@app.route('/')
def home():
    hotel_data = load_hotel_data()
    return render_template('index.html', hotel=hotel_data)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        admin_data = load_admin_data()
        
        if username == admin_data.get('username') and password == admin_data.get('password'):
            session['admin_logged_in'] = True
            session['admin_username'] = username
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid credentials. Please try again.', 'error')
            return redirect(url_for('admin_login'))
    
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    hotel_data = load_hotel_data()
    admin_username = session.get('admin_username', 'Admin')
    
    return render_template('admin_dashboard.html', hotel=hotel_data, admin_username=admin_username)

@app.route('/admin/rooms')
def admin_rooms():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    hotel_data = load_hotel_data()
    admin_username = session.get('admin_username', 'Admin')
    
    return render_template('admin_rooms.html', hotel=hotel_data, admin_username=admin_username)

@app.route('/admin/logout')
def admin_logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/api/hotel-info')
def hotel_info():
    hotel_data = load_hotel_data()
    return jsonify(hotel_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
