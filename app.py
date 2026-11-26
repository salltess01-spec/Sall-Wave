from flask import Flask,render_template_string

app = Flask(__name__)

@app.route('/chat')
def chat():
    return render_template('chat')


@app.route("/")
def home():
    return """
    <!DECTYPE html>
    <html>
    <head>
         <title>Sall Wave</title>
         <style>
          body { 
              margin: 0;
              font-family: Arial;
              background: #eafaff;
              color: #123;
              text-align: center;
           }
           header {
               background: #007f9e;
               color:White;
               padding: 30px;
           }
           nav {
               background: 005b75;
               padding: 15px;
           }
           nav a {
                color: white;
                margin: 12px;
                text-decoration: none;
           }
           section {
               padding: 40px 15px;
           }
           .card {
               background: white;
               padding: 25px;
               margin: 15px auto;
               max-width: 500px;
               border-radius: 15px;
           }
        </style>
   </head>
   <body>
       <header>
           <h1>🐾 SALL WAVE 🌊</h1>
           <h2>Every pet. One Wave.</h2>
           <p>Where pet lovers connect around the world.</p>
       </header>
    
      <nav>
           <a href="/">Home</a>
           <a
  href="#community">Community</a>
           <a
  href="#marketplace">Marketplace</a>
           <a href="#lost">Lost & 
  Found</a>
         </nav>
         
         <section>
              <div class="card" id="join">
                   <h2>Welcome to sall wave!
  </h2>
                   <p>A worldwide community
  for people who love pets.</p>
                  <button>Join the wave</
  button>
               </div>
       <section style="background: teal; padding:80px 20px; color: white;">
<p>Where pet lovers connect around the world.</p>
<button oncelick="document.getElementById('join').scrollIntoView({behavior:'smooth'})" 
style="background:#e63946;color:#008080; padding:14px 30px; border:none;border-radius:30px; font-size:18px; font-weight:bold; cursor:pointer;">Join the wave 🐾</a>
</section>  
              
<div class="card" id="community">
                   <h2>🐶Community</h2>
                   <p>Share your favorite pet photos,post stories
exchange advice and connect with pet lovers worldwide.</p>
            </div>

           <div class="card" oncelick="Window.location.href='/chat'" style="cursor:pointer;">
                <h2>💬 Chat</h2>
                <p>Connect with other pet lovers.</p>
               

            </div>

            <div class-"card"
 id="marketplace">
                 <h2>🛒 Marketplace</h2>
                 <p>Buy, sell, adopt and 
 discover everything your pet needs from trusted pet lovers around the world.</p>
              </div>
              
              <div class="card" id="lost">
                   <h2>🐾Lost and Found</
h2>
                   <p>Help reunite lost
pets with their loving families.,/p>
                  </div>
               </section>
           </body>
          </htm>  
    """
              
if __name__ == "__main__":
    app.run(debug=True)


