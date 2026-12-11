# Anirudh1950/Virtual-Try-On

## Resumen

Fitroom Virtual Try-On es una aplicación Android de probador virtual de ropa (virtual try-on) desarrollada por Anirudh1950 y publicada en Hugging Face como espejo de código de su repositorio en GitHub. No se trata de un modelo de IA generativa entrenado y distribuido como pesos, sino de una aplicación completa (Kotlin + Jetpack Compose) que integra componentes de visión por computador en el dispositivo: estimación de pose con MediaPipe (33 puntos clave más máscara de persona), segmentación de sujeto con ML Kit, renderizado con OpenGL ES 3 y un motor de geometría propio en Kotlin puro (thin-plate spline y skinning por franjas). El repositorio de Hugging Face no contiene pesos de modelo: su tamaño es de 0.0 GB.

El sistema resuelve el problema de la prueba de ropa en tiempo real desde la cámara del teléfono, combinando captura de vídeo con CameraX, seguimiento de pose, deformación 2D de la prenda y un sistema de puntuación de conjuntos (0-100) con explicaciones en lenguaje natural. La generación fotorrealista en alta definición es opcional y se delega a un backend FastAPI que invoca Vertex AI Virtual Try-On de Google Cloud, de modo que las credenciales de nube nunca se incluyen en la app.

Es relevante ahora por su enfoque híbrido: inferencia local para la experiencia interactiva (baja latencia, privacidad) y nube solo para la captura fotorrealista final. El proyecto está en estado beta: compila, sus 19 pruebas unitarias pasan y las pantallas se han verificado en emulador, pero la prueba en vivo sobre personas reales y la importación de fotos reales de prendas aún requieren validación en dispositivos físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación Android nativa (Kotlin + Jetpack Compose) con pipeline de visión: MediaPipe Pose (33 landmarks + máscara), ML Kit subject segmentation, geometría TPS y skinning en Kotlin puro, renderizado OpenGL ES 3; backend opcional FastAPI + Vertex AI Virtual Try-On |
| Parametros totales | no disponible (no es un modelo con pesos publicados; el repo ocupa 0.0 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica; los modelos de MediaPipe/ML Kit se ejecutan con sus delegados GPU/CPU propios) |
| Idiomas soportados | no disponible (la interfaz y las razones de puntuación están en inglés según la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; el repo contiene código fuente Android, backend y herramientas) |

## Arquitectura y entrenamiento

La pieza central es un pipeline de aumentación de realidad 2D, no un modelo generativo desplegado localmente. Cada fotograma de CameraX pasa por MediaPipe Pose, que devuelve 33 puntos clave y una máscara de persona; las coordenadas se suavizan con un filtro One Euro para eliminar el jitter. A partir de ahí se construye un marco corporal (hombros, caderas, articulaciones) y la foto de la prenda se divide en partes (torso, mangas, piernas, falda). El solver de ajuste aplica un warp de thin-plate spline al torso y la falda, y un doblez por franjas a lo largo de los huesos de brazos y piernas. El renderizador OpenGL ES 3 compone la prenda con sombreado derivado de la iluminación de la cámara y mantiene las manos por delante de la tela. La model card reconoce explícitamente que es AR 2D: la prenda se deforma sobre el cuerpo en lugar de simularse en 3D, lo que lo hace lo bastante rápido para un teléfono y funciona mejor de frente a la cámara.

No hay información sobre entrenamiento de un modelo propio: el proyecto reutiliza modelos preentrenados de MediaPipe y ML Kit. La generación fotorrealista se delega a Vertex AI Virtual Try-On a través de un servicio FastAPI desplegable en Cloud Run, que recibe un único fotograma y devuelve una imagen HD. La app incluye además un motor de recomendación determinista: un cuestionario de 7 preguntas construye un perfil mezclado sobre 10 arquetipos de estilo (Classic, Minimalist, Casual, Streetwear, Sporty, Preppy, Bohemian, Edgy, Romantic, Glam), una escala de formalidad (casual, smart casual, business casual, cocktail, formal) mapeada a ocasiones, y un evaluador que puntúa los conjuntos según ocasión, armonía de color, afinidad con el perfil, combinación de piezas y proporciones medidas en vivo.

## Capacidades

- Probador virtual en vivo de partes superiores, pantalones, shorts y faldas, con mangas y pernas que se doblan siguiendo los brazos y las piernas del usuario.
- Estimación de pose en tiempo real con MediaPipe (33 landmarks) y máscara de persona para oclusión.
- Segmentación de sujeto con ML Kit para recortar la prenda al fotografiarla, con fallback a fondo plano.
- Detección automática de puntos de ajuste (hombros, puños, bajos, cintura) con posibilidad de arrastrarlos manualmente.
- Puntuación de conjuntos de 0 a 100 con razones en inglés sencillo: ajuste a la ocasión, armonía de color, afinidad con el estilo, cohesión de las piezas y proporciones medidas en vivo (por ejemplo, "esta parte superior te queda larga").
- Sugerencia de cambios desde el armario propio que obtienen mejor puntuación.
- Generación de ideas de conjuntos emparejando partes superiores e inferiores y clasificándolas por ocasión.
- Perfil de estilo mediante cuestionario de 7 preguntas sobre 10 arquetipos, ocasiones, ajuste preferido y paleta de color.
- Guardado de looks con instantánea y puntuación, con favoritos.
- Foto HD fotorrealista opcional mediante Vertex AI Virtual Try-On a través de un backend propio.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la interfaz y las explicaciones están en inglés.
- Capacidades especiales: modo de inferencia totalmente en el dispositivo para la experiencia interactiva, con la nube como opt-in.

## Casos de uso

- Probador virtual en comercio electrónico móvil: la app puede integrarse en el flujo de compra de una tienda de moda para que el cliente se vea la prenda en vivo con la cámara antes de comprar, reduciendo devoluciones por talla o expectativa.
- Asesoramiento de estilo personal en el dispositivo: el cuestionario y el evaluador generan un perfil y puntúan conjuntos con razones concretas, útil para apps de armario digital que quieran dar recomendaciones sin enviar datos del usuario a la nube.
- Digitalización del armario: el pipeline de importación recorta la prenda, detecta puntos de ajuste y la almacena en Room, de modo que el usuario construye un catálogo reutilizable de su propia ropa.
- Planificación de conjuntos para ocasiones: la escala de formalidad y el generador de ideas permiten recomendar combinaciones para trabajo, cita, fiesta o evento formal a partir de las prendas ya digitalizadas.
- Generación de imágenes de producto fotorrealistas: mediante el backend FastAPI con Vertex AI, un estudio o marca puede obtener una imagen HD de una prenda sobre un modelo a partir de un único fotograma, útil para catálogos y fichas de producto.
- Investigación en visión por computador aplicada a moda: el código de geometría (TPS, skinning, modelo corporal, mallas, suavizado) es un punto de partida reproducible para experimentar con ajuste 2D de prendas en Android.
- Prototipado de experiencias de realidad aumentada: el renderizador OpenGL ES 3 con sombreado desde la cámara y oclusión de manos sirve como base para otras aplicaciones de AR corporal (accesorios, calzado, maquillaje).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las 19 pruebas unitarias pasan (geometría, puntuación, cuestionario y detección de puntos de ajuste) y que las pantallas se han verificado en emulador Android; no hay métricas de latencia, throughput ni calidad de ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; la inferencia corre en el SoC del teléfono (GPU/CPU) mediante los delegados de MediaPipe y ML Kit.
- GPU recomendadas: no disponible; el proyecto está pensado para GPUs móviles compatibles con OpenGL ES 3 y con el delegado GPU de MediaPipe. Si el delegado GPU falla, el seguimiento de pose cae automáticamente a CPU.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en teléfonos Android; no se especifican modelos de GPU de escritorio ni requisitos de VRAM.
- Opciones de despliegue: APK Android (solo librerías ARM, porque MediaPipe no tiene build x86_64; los emuladores x86_64 lo ejecutan por traducción ARM); backend FastAPI desplegable en Cloud Run para la foto HD.
- Requisitos de compilación: Android Studio Koala o superior, JDK 17, Android SDK 36.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | Fitroom Virtual Try-On | Modelos de virtual try-on generativos (p. ej. basados en difusión) | Apps de probador virtual comerciales |
|---|---|---|---|
| Tipo | Aplicación Android con AR 2D + backend opcional | Modelo generativo de imagen | Producto cerrado |
| Pesos publicados | No (repo de código, 0.0 GB) | Sí, habitualmente | No |
| Ejecución local | Sí, en el dispositivo | Rara vez en móvil; suele requerir GPU | Varía |
| Fotorrealismo | Solo en la foto HD vía Vertex AI | Alto por diseño | Alto |
| Licencia | no disponible | Varía según modelo | Propietaria |
| Idiomas | no disponible (interfaz en inglés) | Depende del modelo | Varía |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la información proporcionada; la comparación anterior es cualitativa y se basa en la categoría de producto, no en mediciones.

## Limitaciones y advertencias

- Estado beta: la prueba en vivo sobre personas reales y la importación de fotos reales de prendas aún no se han validado en dispositivos físicos; no está listo para publicación en tiendas según la propia model card.
- Es AR 2D, no simulación 3D: la prenda se deforma sobre el cuerpo y el resultado es mejor cuando el usuario está de frente a la cámara; no modela caída, tela ni iluminación físicamente.
- Dependencia de servicios de Google: MediaPipe, ML Kit y, para la foto HD, Vertex AI; esto condiciona el despliegue, los costes y la disponibilidad.
- La foto HD requiere un backend propio con credenciales de Google Cloud; la app se autentica con un token de aplicación, pero la seguridad y el coste operativo recaen en el integrador.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo importante antes de producción.
- Idiomas no disponibles: la interfaz y las explicaciones de puntuación están en inglés, lo que limita su uso directo en mercados hispanohablantes sin traducción.
- Riesgo de alucinación: no aplica a un modelo de lenguaje, pero la puntuación de conjuntos es heurística y determinista, no una evaluación objetiva de estilo; puede producir recomendaciones poco útiles o sesgadas hacia los arquetipos predefinidos.
- Sesgos potenciales: los 10 arquetipos de estilo y la escala de formalidad son categorías culturalmente situadas; pueden no representar bien estilos, cuerpos u ocasiones fuera de ese marco.
- Solo ARM en el APK: los emuladores x86_64 dependen de traducción ARM, lo que puede afectar al rendimiento de las pruebas.
- Sin métricas publicadas de latencia, precisión de ajuste ni calidad percibida; la evaluación en producción requiere medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/Anirudh1950/Virtual-Try-On
- Repositorio GitHub (espejo del código): https://github.com/rudzz1950/Virtual-Try-On
- MediaPipe Pose: https://developers.google.com/mediapipe/solutions/vision/pose_landmarker
- ML Kit subject segmentation: https://developers.google.com/ml-kit/vision/subject-segmentation
- Vertex AI Virtual Try-On: https://cloud.google.com/vertex-ai/docs/generative-ai/image/virtual-try-on
- Cloud Run: https://cloud.google.com/run
