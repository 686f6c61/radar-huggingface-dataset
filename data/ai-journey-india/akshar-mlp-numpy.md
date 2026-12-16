# ai-journey-india/akshar-mlp-numpy

## Resumen

Akshar MLP es un clasificador de imágenes muy pequeno (548.398 parámetros, 2,19 MB) que reconoce un único carácter manuscrito en devanagari: 36 consonantes (क a ज्ञ) y 10 dígitos (० a ९). Lo desarrollan Raj y Bhavesh Patil dentro del proyecto educativo ai-journey-india y está implementado íntegramente en NumPy, sin frameworks de deep learning: el forward pass, la retropropagación y el descenso de gradiente están escritos a mano.

El modelo es un perceptrón multicapa de dos capas (1024 entradas, 512 neuronas ocultas con ReLU y 46 salidas con softmax) que consume imágenes en escala de grises de 32x32 píxeles normalizadas a valores entre 0 y 1. Su propósito declarado es didáctico: servir como línea base reproducible para explicar cómo funciona la retropropagación y como referencia que un modelo mejor (akshar-cnn) debe superar.

Es relevante ahora por su transparencia y su licencia MIT: al no depender de librerías de deep learning, se puede auditar, entrenar y ejecutar en cualquier portátil con CPU en menos de dos minutos, lo que lo convierte en un recurso útil para docencia, prototipado rápido de OCR de devanagari y validación de pipelines de preprocesado de imágenes.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) de dos capas: 1024 entradas, 512 ocultas con ReLU, 46 salidas con softmax |
| Parámetros totales | 548.398 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; entrada fija de 1024 píxeles) |
| Tipos de cuantización | No disponible (los pesos se publican en precisión de entrenamiento, sin versiones cuantizadas) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | MIT |
| Formato de pesos | safetensors (tensores W1, b1, W2, b2; metadatos con la lista de etiquetas) |

## Arquitectura y entrenamiento

El modelo es un MLP clásico sin componentes convolucionales ni mecanismos de atención. La entrada es una imagen de 32x32 píxeles en escala de grises (0 = papel, 1 = tinta) aplanada a un vector de 1024 dimensiones; la letra debe estar centrada con su lado más largo escalado a 28 píxeles. La capa oculta aplica ReLU sobre una proyección lineal de 1024 a 512, y la capa de salida produce 46 logits con softmax, correspondientes a 36 consonantes y 10 dígitos devanagari.

El entrenamiento se realizó en CPU de portátil con NumPy puro: 12 épocas en 78 segundos, batch size 128, SGD con momento 0,9, learning rate inicial 0,1 con decaimiento coseno, weight decay 1e-4 y sin aumentación de datos. Antes de entrenar se verificaron los gradientes analíticos frente a gradientes numéricos en 510 pesos, con una discrepancia relativa máxima de 5,9e-06. Los datos provienen del UCI Devanagari Handwritten Character Dataset (Acharya y Gyawali, 2015, licencia CC BY 4.0), reescalado y centrado con código propio: 68.987 imágenes de entrenamiento, 9.200 de validación y 13.800 de test (300 por clase), excluyendo 13 imágenes de entrenamiento duplicadas exactas de validación o test.

## Capacidades

- Clasificación de imágenes de un único carácter manuscrito en devanagari, con 46 clases (36 consonantes y 10 dígitos).
- Inferencia en CPU con NumPy puro, sin dependencias de deep learning (solo numpy, safetensors y huggingface_hub para la descarga).
- Ejecución muy ligera: 24,0 ms de latencia p95 por imagen de 1000x1000 en una CPU de portátil de 8 núcleos y 16 hilos, incluyendo decodificación y preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de 46 clases.
- No procesa palabras, frases, matras ni vocales: la salida es siempre una de las 46 etiquetas conocidas.
- Entrada estrictamente fija: 32x32 en escala de grises, letra centrada y escalada a 28 píxeles de lado mayor.

## Casos de uso

- Docencia de retropropagación: el modelo permite mostrar en clase el cálculo de gradientes, la verificación numérica y el ciclo de entrenamiento completo sin dependencias opacas, con un coste de 78 segundos en CPU.
- Línea base para investigación en OCR de devanagari: cualquier modelo nuevo (CNN, transformer, etc.) puede compararse contra los 95,20% de accuracy y 0,9520 de macro-F1 publicados sobre el mismo conjunto de test de 13.800 imágenes.
- Prototipado de pipelines de preprocesado: al ser muy sensible al centrado y escalado, sirve para validar que la etapa de normalización de imágenes (binarización, recorte, centrado a 28 píxeles) funciona antes de invertir en modelos mayores.
- Aplicaciones educativas offline en zonas con conectividad limitada: al ocupar 2,19 MB y ejecutarse en CPU con NumPy, se puede desplegar en portátiles modestos o Raspberry Pi para ejercicios de reconocimiento de caracteres.
- Validación de integraciones con safetensors: el formato de pesos y los metadatos con la lista de etiquetas permiten probar cargadores y pipelines de inferencia en entornos sin GPU.
- Referencia en benchmarks internos de clasificación de imágenes: con 46 clases y un dataset público CC BY 4.0, sirve como prueba de humo para comparar frameworks de inferencia (NumPy, ONNX, etc.) en tareas de clasificación de imágenes de bajo coste.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test del UCI Devanagari Handwritten Character Dataset (13.800 imágenes, 300 por clase). Latencia medida para una imagen de 1000x1000 en CPU de portátil (8 núcleos, 16 hilos), incluyendo decodificación y preprocesado.

| Modelo | Accuracy | Macro-F1 | Peor clase | Latencia CPU p95 |
|---|---|---|---|---|
| Akshar MLP (este modelo) | 95,20% | 0,9520 | 89,3% (ध) | 24,0 ms |
| Akshar CNN | 99,48% | 0,9948 | 97,3% (ब) | 29,6 ms |

Errores más frecuentes del MLP: confunde ध con थ, ङ con ड y भ con म.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 2,19 MB en disco y se ejecuta íntegramente en CPU con NumPy.
- GPU recomendadas: ninguna; cualquier CPU sirve. No hay versiones optimizadas para GPU publicadas.
- Cabe en cualquier equipo consumer: portátiles, Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: carga directa con `safetensors` y `numpy` (el código de ejemplo de la model card usa `huggingface_hub.hf_hub_download`, `safetensors.safe_open` y NumPy). No hay integración oficial con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: 24,0 ms p95 por imagen de 1000x1000 en CPU de portátil de 8 núcleos y 16 hilos (incluye decodificación y preprocesado); el entrenamiento completo de 12 épocas tarda 78 segundos en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Accuracy (test UCI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akshar MLP | MLP 1024-512-46 | 548.398 | 95,20% | MIT | Hugging Face (este repo) |
| Akshar CNN | CNN (detalles no disponibles en la información) | No disponible | 99,48% | No disponible | Hugging Face (ai-journey-india/akshar-cnn) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin vocales ni matras: el dataset de entrenamiento no las incluye; ante un carácter con matra (por ejemplo कि) el modelo sigue devolviendo una de sus 46 etiquetas.
- Sobreajuste: la pérdida de entrenamiento termina cerca de 0,02 y la de validación cerca de 0,17.
- Sensibilidad a la posición: procesa 1024 números independientes, no una imagen; una letra no centrada confunde al modelo.
- Sesgo de autoría desconocido: no se describe quién escribió las letras de entrenamiento (edades, regiones, si había menores), y la misma persona puede aparecer en entrenamiento y test, por lo que se espera un rendimiento menor con escritura nueva.
- Fotos de móvil no evaluadas: no hay mediciones de rendimiento con imágenes tomadas con teléfono.
- Riesgo de error aproximado de 1 entre 20 caracteres (95,20% de accuracy), con peor clase en 89,3% (ध); no debe usarse para evaluar o calificar a niños ni para tomar decisiones sobre personas.
- Uso ético: la model card recomienda no conservar imágenes de escritura infantil por ser datos personales.
- Licencia MIT para el modelo; el dataset de origen es CC BY 4.0, por lo que conviene mantener la atribución a Acharya y Gyawali si se redistribuyen datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/ai-journey-india/akshar-mlp-numpy
- Modelo CNN alternativo: https://huggingface.co/ai-journey-india/akshar-cnn
- Repositorio de entrenamiento y preprocesado: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/01-akshar
- Dataset UCI Devanagari Handwritten Character Dataset: https://archive.ics.uci.edu/dataset/389/devanagari+handwritten+character+dataset
- DOI del dataset: https://doi.org/10.24432/C5XS53
