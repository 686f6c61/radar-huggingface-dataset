# ai-journey-india/akshar-cnn

## Resumen

Akshar CNN es un clasificador de imágenes de 292.814 parámetros desarrollado por el proyecto ai-journey-india (Raj y Bhavesh Patil) que reconoce un único carácter manuscrito en devanagari: 36 consonantes (क a ज्ञ) y 10 dígitos (० a ९). El modelo está pensado como herramienta educativa para que un docente revise hojas de práctica de caligrafía letra a letra, y como ejemplo didáctico de cómo funciona una CNN pequeña.

Se trata de una red convolucional de tres bloques (dos convoluciones 3x3 por bloque, con 32, 64 y 128 filtros) con batch norm, average pooling global y una capa lineal final de 46 salidas. Recibe una imagen en escala de grises de 32x32 píxeles normalizada (0 = papel, 1 = tinta) con el carácter centrado y su lado mayor escalado a 28 píxeles. El modelo se entrenó sobre el UCI Devanagari Handwritten Character Dataset y alcanza un 99,48 % de accuracy y un macro-F1 de 0,9948 sobre las 13.800 imágenes de test del dataset original.

Su relevancia es limitada fuera del ámbito educativo y de investigación: es un modelo de nicho, con 0 descargas y 0 likes en el Hub, licencia MIT y pesos en safetensors. Sirve como referencia de bajo coste (entrenamiento de 9 minutos en una RTX 3050 Ti de 4 GB) y como baseline frente a un MLP en NumPy del mismo proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN: 3 bloques de 2 convoluciones 3x3 (32, 64, 128 filtros) con batch norm + average pooling + capa lineal |
| Parámetros totales | 292.814 (292.814 según la model card; 293.710 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen, entrada 32x32 píxeles) |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones; pesos en fp16 durante entrenamiento) |
| Idiomas soportados | Hindi (devanagari) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) |
| Entrada | Imagen 32x32 en escala de grises, 0 = papel, 1 = tinta, carácter centrado con lado mayor a 28 píxeles |
| Salida | 46 puntuaciones (36 consonantes + 10 dígitos) |
| Tamaño del modelo | 1,18 MB |
| Versión | v0.1.0 |

## Arquitectura y entrenamiento

La arquitectura es una CNN estándar de tres bloques, cada uno con dos convoluciones 3x3 y batch normalization (32, 64 y 128 filtros respectivamente), seguida de average pooling global y una única capa lineal que produce 46 logits. Los metadatos de `model.safetensors` almacenan la lista ordenada de caracteres.

El entrenamiento se realizó sobre el UCI Devanagari Handwritten Character Dataset (Acharya y Gyawali, 2015, licencia CC BY 4.0), con 68.987 imágenes de entrenamiento (1.487 a 1.500 por clase), 9.200 de validación (200 por clase) y 13.800 de test (300 por clase). Se eliminaron 13 imágenes de entrenamiento que eran copias exactas de imágenes de validación o test. Las imágenes se recortaron, escalaron y centraron con código propio.

Se entrenó en una GPU de portátil RTX 3050 Ti (4 GB) en fp16, batch size 256, optimizador AdamW con one-cycle learning rate (pico 2e-3), durante unos 9 minutos. Early stopping sobre accuracy de validación seleccionó la época 16 de 20. La aumentación incluyó rotación hasta 10 grados, desplazamiento hasta 2 píxeles y zoom hasta 10 %, sin flips (un carácter espejado es otra forma).

## Capacidades

- Clasificación de un único carácter manuscrito en devanagari entre 46 clases: 36 consonantes (क a ज्ञ) y 10 dígitos (० a ९).
- Reconocimiento sobre imágenes limpias, ya recortadas y centradas, en escala de grises de 32x32 píxeles.
- Inferencia rápida en CPU: latencia p95 de 29,6 ms para una imagen de 1000x1000 con decodificación y preprocesado incluidos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No procesa palabras, frases, matras ni vocales: solo caracteres aislados.
- No detecta ni localiza caracteres en una página; requiere que la imagen contenga un único carácter ya recortado.
- No es multilingüe: únicamente devanagari (hindi).

## Casos de uso

- Revisión asistida de hojas de caligrafía: un docente fotografía o escanea una hoja, recorta cada carácter y el modelo propone la etiqueta; el docente confirma o corrige. Es adecuado por su alta accuracy (99,48 %) en caracteres aislados y su baja latencia en CPU.
- Herramienta educativa para enseñar CNN: el modelo y su código de entrenamiento (9 minutos en una GPU de portátil) sirven para explicar convoluciones, batch norm y aumentación de datos en un curso introductorio.
- Baseline de comparación en proyectos de visión: el proyecto lo usa como "challenger" frente a un MLP en NumPy (95,20 % de accuracy), lo que permite ilustrar la ganancia de las convoluciones.
- Demo interactiva en Hugging Face Spaces: la aplicación Akshar permite subir una imagen de un carácter y obtener la predicción; el modelo es lo bastante pequeño (1,18 MB) para ejecutarse en CPU en un Space gratuito.
- Filtrado previo en pipelines de digitalización de formularios devanagari: puede actuar como clasificador rápido de caracteres individuales ya segmentados antes de un OCR completo, aunque con las reservas de dominio indicadas en limitaciones.
- Investigación sobre reconocimiento de escritura devanagari: sirve como punto de partida reproducible (dataset público, código abierto, licencia MIT) para experimentar con arquitecturas mayores o aumento de datos.

## Benchmarks y rendimiento

Evaluación sobre las 13.800 imágenes de test del UCI Devanagari Handwritten Character Dataset. La latencia corresponde a una imagen de 1000x1000 en CPU de portátil (8 núcleos, 16 hilos), incluyendo decodificación y preprocesado.

| Modelo | Accuracy | Macro-F1 | Peor clase | Latencia CPU p95 |
|---|---|---|---|---|
| Akshar CNN | 99,48 % | 0,9948 | 97,3 % (ब) | 29,6 ms |
| MLP baseline (akshar-mlp-numpy) | 95,20 % | 0,9520 | 89,3 % (ध) | 24,0 ms |

Los errores más frecuentes son entre caracteres visualmente parecidos: ब leído como व, ध como घ y द como ढ.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa 1,18 MB y se entrenó en fp16, por lo que cabe en cualquier GPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se hizo en una RTX 3050 Ti de 4 GB y la inferencia funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida la propia RTX 3050 Ti y modelos muy inferiores.
- Opciones de despliegue: PyTorch (librería declarada), con el código del repositorio `ai-journey` (carpeta `01-akshar`, clases `Predictor` y `Settings`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen de este tamaño.
- Latencia y throughput: 29,6 ms p95 por imagen de 1000x1000 en CPU de portátil (8 núcleos, 16 hilos), incluyendo decodificación y preprocesado. El throughput no se documenta explícitamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Akshar CNN | 292.814 | Clasificación de carácter devanagari (46 clases) | Imagen 32x32 | 99,48 % accuracy, macro-F1 0,9948 | MIT | Hugging Face (0 descargas) |
| akshar-mlp-numpy | No disponible | Misma tarea (46 clases) | Imagen 32x32 | 95,20 % accuracy, macro-F1 0,9520 | No disponible | Hugging Face (mismo autor) |
| OCR genéricos de devanagari (p. ej. Tesseract) | No disponible | Reconocimiento de texto completo | Página o línea | No disponible en la información proporcionada | No disponible | No disponible |

La única comparación documentada por el autor es frente a su propio MLP baseline, que pierde 4,28 puntos de accuracy y 0,0428 de macro-F1. No se han publicado comparaciones con otros modelos de reconocimiento de escritura devanagari en la información disponible.

## Limitaciones y advertencias

- Sin vocales ni matras: el dataset no las incluye. Ante un carácter como अ o कि, el modelo sigue devolviendo una de sus 46 clases y puede hacerlo con alta confianza.
- Un solo carácter por imagen: no localiza caracteres en una página; requiere recorte previo.
- Sesgo de escritores desconocido: no se describe quién escribió las letras de entrenamiento (edades, regiones, si había niños). La misma persona puede aparecer en entrenamiento y test, por lo que cabe esperar un rendimiento inferior con escritura nueva.
- Fotos de móvil no evaluadas: las imágenes de test son limpias y ya recortadas. Sombras, líneas de pauta y lápiz tenue provocarán más errores.
- Etiquetas dudosas: según el autor, algunas etiquetas de test parecen incorrectas, por lo que el último medio punto porcentual no debe tomarse literalmente.
- Riesgo de alucinación en clasificación: el modelo siempre asigna una de las 46 clases, incluso ante entradas fuera de dominio (vocales, matras, ruido).
- Restricciones de licencia: MIT permite uso comercial, pero el dataset de origen es CC BY 4.0 y exige atribución.
- Advertencia ética: una respuesta errónea puede indicar a un niño que una letra correcta está mal. El docente debe tener la última palabra. La demo avisa cuando la confianza es inferior al 95 %, pero 13 de los 72 errores de test se cometieron con confianza superior a ese umbral.
- Privacidad: la escritura infantil es un dato personal; se recomienda recortar solo la letra, excluir nombres y rostros y no conservar las imágenes. La demo las elimina en unos 10 minutos.
- No debe usarse para calificar, evaluar o clasificar niños, ni para leer palabras, formularios o documentos, ni para tomar decisiones sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/akshar-cnn
- Demo (Space): https://huggingface.co/spaces/ai-journey-india/akshar
- Baseline MLP: https://huggingface.co/ai-journey-india/akshar-mlp-numpy
- Repositorio de código: https://github.com/bhaveshvinodpatil20/ai-journey
- Dataset UCI Devanagari Handwritten Character Dataset: https://archive.ics.uci.edu/dataset/389/devanagari+handwritten+character+dataset
- DOI del dataset: https://doi.org/10.24432/C5XS53
