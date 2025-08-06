from flask import Flask, render_template, request, redirect, url_for
from pymongo.mongo_client import MongoClient
from pymongo.errors import PyMongoError
app = Flask(__name__)
MONGO_URI = "mongodb+srv://sreenathreddy9553:Sreenu%405358@sreenath.cnmx1ij.mongodb.net/?retryWrites=true&w=majority&appName=sreenath"
client = MongoClient(MONGO_URI)
try:
    client.admin.command('ping')
    print("✅ Successfully connected to MongoDB!")
except Exception as e:
    print("❌ MongoDB connection error:", e)
db = client['user_data']
collection = db['submissions']
@app.route('/', methods=['GET', 'POST'])
def index():
    error = None
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')

        if not name or not email:
            error = "Both name and email are required."
        else:
            try:
                collection.insert_one({'name': name, 'email': email})
                return redirect(url_for('success'))
            except PyMongoError as e:
                error = f"Database error: {e}"

    return render_template('index.html', error=error)
@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)

