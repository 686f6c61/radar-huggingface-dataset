# kipling347/ml-serangkul-opencv

## Resumen

ML-Serangkul OpenCV es un microservicio de vision por computador publicado en Hugging Face por el usuario kipling347, orientado a la aplicacion SERANGKUL. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un pipeline clasico de vision por computador que combina OpenCV (GaussianBlur, Canny, morfologia y findContours) para localizar regiones de interes en una imagen, extrae un vector de caracteristicas de 148 dimensiones y clasifica la imagen con un SVM de kernel RBF entrenado con Scikit-Learn.

El clasificador distingue 12 clases de productos de una tienda de barrio indonesia (warung): ayam_segar, beras_premium, telur_ayam, minyak_goreng, bawang_merah, bawang_putih, cabai_merah, ikan_kembung, kecap_manis, mie_instan, tomat_segar y jeruk_segar. Su funcion dentro de SERANGKUL es actuar como etapa 1 de un pipeline de dos fases, en el que la etapa 2 delega el analisis de precios de mercado en tiempo real en Gemini.

El repositorio es de tipo Space con SDK Docker, puerto 7860, y no contiene pesos en formato de modelo neuronal: el artefacto serializado es un fichero joblib con el SVM entrenado. El tamano del repositorio es de 0,0 GB y no registra descargas ni likes. La relevancia practica es limitada fuera del ecosistema SERANGKUL, pero sirve como ejemplo de microservicio de vision ligero y desplegable en infraestructura gratuita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OpenCV (preprocesado y extraccion de caracteristicas) + SVM con kernel RBF (Scikit-Learn) |
| Parametros totales | no disponible (no es una red neuronal; el clasificador es un SVM) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | joblib (artefacto serializado de Scikit-Learn) |

## Arquitectura y entrenamiento

La etapa de localizacion aplica un desenfoque gaussiano, deteccion de bordes Canny, operaciones morfologicas y findContours para aislar regiones de interes. Sobre cada ROI se construye un vector de 148 dimensiones compuesto por un histograma HSV 3D de 128 dimensiones, seis momentos en espacio de color CIELAB, diez dimensiones de orientacion tipo HOG basadas en Sobel y cuatro caracteristicas adicionales (ORB, Laplaciano, bordes y relacion de aspecto). Ese vector alimenta un SVM de kernel RBF entrenado para las 12 clases de commodities.

El repositorio incluye los scripts fetch_dataset.py y train_model.py, lo que indica que el entrenamiento es reproducible a partir de un dataset descargable, aunque no se especifican el numero de imagenes, la composicion del dataset ni si hubo aumento de datos. No hay indicios de uso de aprendizaje profundo, RLHF ni tecnicas modernas de alineacion; el modelo no procesa lenguaje natural.

## Capacidades

- Deteccion y localizacion de regiones de interes en imagenes mediante contornos OpenCV.
- Extraccion de descriptores de color, textura y forma (HSV, CIELAB, Sobel, ORB, Laplaciano).
- Clasificacion de imagenes en 12 categorias de productos de warung indonesio.
- Exposicion como API HTTP mediante FastAPI y Uvicorn, con despliegue en contenedor Docker.
- Integracion con una etapa 2 externa (Gemini) para analisis de precios de mercado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales (vision, audio, thinking mode): solo vision clasica, sin modo de razonamiento.

## Casos de uso

- Digitalizacion de inventario en pequenos comercios: el microservicio recibe una foto del producto y devuelve la clase entre las 12 disponibles, lo que permite registrar stock sin introducir codigos manualmente.
- Etapa de preprocesado en un pipeline de vision mayor: la localizacion por contornos y el vector de 148 dimensiones pueden reutilizarse como entrada de un clasificador mas potente o de un modelo multimodal.
- Prototipado rapido de clasificadores de imagen de bajo coste: al no requerir GPU ni pesos neuronales, se puede desplegar en un Space gratuito o en Railway para validar un caso de uso antes de invertir en modelos profundos.
- Docencia y demostracion de vision clasica: el codigo de fetch_dataset.py y train_model.py sirve para ilustrar el flujo completo de extraccion de caracteristicas y entrenamiento de un SVM.
- Verificacion de calidad de imagen en captura movil: el pipeline de Canny y morfologia puede usarse para descartar fotos borrosas o sin objeto antes de enviarlas a un servicio mas caro.
- Integracion en aplicaciones de comparacion de precios: combinado con la etapa Gemini descrita en la model card, permite asociar una imagen de producto a un precio de mercado en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el SVM y OpenCV se ejecutan en CPU.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en GPU consumer: no aplica, aunque podria ejecutarse en cualquier maquina con CPU.
- Opciones de despliegue: contenedor Docker con FastAPI y Uvicorn en el puerto 7860, segun la model card; compatible con Hugging Face Spaces (SDK Docker) y Railway.
- Latencia y throughput estimados: no disponibles; dependen del tamano de imagen y de la CPU, pero al tratarse de operaciones OpenCV y un SVM, la latencia esperada es del orden de milisegundos por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ML-Serangkul OpenCV | OpenCV + SVM (joblib) | no disponible | no aplica | no disponible | Hugging Face (Space Docker) |
| CLIP (OpenAI) | Vision-language transformer | ~150M (ViT-B/32) | 77 tokens de texto | MIT | Hugging Face, uso amplio |
| MobileNetV3 | CNN de clasificacion | ~5,4M (Large) | no aplica | Apache 2.0 | TensorFlow Hub, Hugging Face |
| YOLOv8n | Detector de objetos | ~3,2M | no aplica | AGPL-3.0 | Ultralytics, Hugging Face |

La comparativa es orientativa: los tres modelos alternativos son redes neuronales con pesos publicos y licencias conocidas, mientras que ML-Serangkul es un pipeline clasico especifico de un dominio muy concreto y sin licencia declarada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El clasificador esta entrenado exclusivamente para 12 clases de productos indonesios; generaliza mal fuera de ese dominio.
- No se especifican el dataset, el numero de imagenes ni las metricas de validacion, por lo que no es posible evaluar su precision real.
- La licencia no esta declarada, lo que impide asumir uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Depende de una etapa 2 externa (Gemini) para el analisis de precios, de modo que su valor aislado es limitado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir clasificaciones erroneas con confianza alta en imagenes fuera de distribucion.
- Sesgos conocidos: no documentados; al entrenarse con productos de un contexto geografico concreto, puede fallar con variantes regionales de empaquetado o iluminacion.

## Enlaces

- Hugging Face: https://huggingface.co/kipling347/ml-serangkul-opencv
- Repositorio de codigo o paper: no disponible
- Demo o Space: no disponible (el propio repositorio es un Space Docker)
- Documentacion adicional: no disponible
