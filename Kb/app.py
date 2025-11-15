from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'kb-visa-consultant-secret-key-2024')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/services/student-visa')
def student_visa():
    return render_template('student_visa.html')

@app.route('/services/tourist-visa')
def tourist_visa():
    return render_template('tourist_visa.html')

@app.route('/services/pr-visa')
def pr_visa():
    return render_template('pr_visa.html')

@app.route('/services/work-visa')
def work_visa():
    return render_template('work_visa.html')

@app.route('/services/family-visa')
def family_visa():
    return render_template('family_visa.html')

@app.route('/services/super-visa')
def super_visa():
    return render_template('super_visa.html')

@app.route('/services/visitor-visa')
def visitor_visa():
    return render_template('visitor_visa.html')

@app.route('/services/business-visa')
def business_visa():
    return render_template('business_visa.html')

@app.route('/services/passport-seva')
def passport_seva():
    return render_template('passport_seva.html')

@app.route('/services/e-visa')
def e_visa():
    return render_template('e_visa.html')

@app.route('/services/tour-package')
def tour_package():
    return render_template('tour_package.html')

@app.route('/services/air-ticket')
def air_ticket():
    return render_template('air_ticket.html')

@app.route('/services/hotel-booking')
def hotel_booking():
    return render_template('hotel_booking.html')

@app.route('/services/currency-exchange')
def currency_exchange():
    return render_template('currency_exchange.html')

@app.route('/services/language-courses')
def language_courses():
    return render_template('language_courses.html')

@app.route('/services/test-preparation')
def test_preparation():
    return render_template('test_preparation.html')

@app.route('/services/job-placement')
def job_placement():
    return render_template('job_placement.html')

@app.route('/pricing')
def pricing():
    return render_template('pricing.html')

@app.route('/testimonials')
def testimonials():
    return render_template('testimonials.html')

@app.route('/blog')
def blog():
    return render_template('blog.html')

@app.route('/faqs')
def faqs():
    return render_template('faqs.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # In production, you would save this to a database or send an email
        data = {
            'name': request.form.get('name'),
            'email': request.form.get('email'),
            'phone': request.form.get('phone'),
            'service': request.form.get('service'),
            'date': request.form.get('date'),
            'message': request.form.get('message'),
            'timestamp': datetime.now().isoformat()
        }
        # Here you would process the form submission
        return jsonify({'success': True, 'message': 'Thank you for your inquiry. We will contact you soon!'})
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)

