from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

from app.utils.database import init_db
from app.services.auth_service import init_bcrypt
from app.routes.auth_routes import auth_bp
from app.routes.user_routes import user_bp
from app.routes.nutrition_routes import nutrition_bp
from app.routes.history_routes import history_bp
from app.routes.chatbot_routes import chatbot_bp

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default_secret_key')
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.getenv('DATABASE_PATH', 'database.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Enable CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Initialize extensions
init_db(app)
init_bcrypt(app)

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(user_bp)
app.register_blueprint(nutrition_bp)
app.register_blueprint(history_bp)
app.register_blueprint(chatbot_bp)

# Root endpoint
@app.route('/')
def index():
    return {
        'success': True,
        'message': 'SmartFood API is running',
        'version': '1.0.0'
    }

# Health check endpoint
@app.route('/health')
def health():
    return {
        'success': True,
        'status': 'healthy'
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
    