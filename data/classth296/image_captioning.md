# classth296/Image_captioning

## Resumen

Image_captioning es un modelo de generación de descripciones de imágenes (image-to-text) publicado en Hugging Face por el usuario classth296 (Manoj Kumar, M.Tech por el IIT Kharagpur). Se trata de una implementación clásica de captioning que combina un codificador convolucional VGG16 preentrenado en ImageNet (congelado) con un decodificador LSTM de 256 unidades que genera la descripción palabra a palabra. El modelo está entrenado sobre el conjunto de datos Flickr8k y se distribuye con una aplicación Streamlit para inferencia interactiva.

El modelo resuelve el problema de generar una frase en lenguaje natural que describa el contenido de una imagen. Es relevante como referencia educativa y como línea base ligera para tareas de image captioning, ya que su arquitectura es bien conocida y reproducible, y su tamaño de repositorio (0,2 GB) permite desplegarlo en entornos modestos. No obstante, sus prestaciones están lejos de los modelos multimodales modernos basados en transformers.

La licencia es MIT, lo que facilita su reutilización y modificación. La información disponible no especifica el número exacto de parámetros ni la longitud de contexto en tokens, aunque por la arquitectura descrita (VGG16 + LSTM de 256) se puede inferir un modelo de tamaño moderado orientado a frases cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (VGG16 congelado) + LSTM de 256 unidades con inyección de características e skip connection |
| Parametros totales | no disponible (VGG16 ~138M + capas densas y LSTM; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de secuencia definida por `max_length` del tokenizer, no publicada) |
| Tipos de cuantizacion | no disponible (formato Keras nativo; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (las descripciones generadas están en inglés, según el dataset Flickr8k) |
| Licencia | MIT |
| Formato de pesos | Keras (`image_caption_model.keras`), más `tokenizer.pkl` |
| Tamano del repositorio | 0,2 GB |
| Framework | Keras / TensorFlow |
| Dataset de entrenamiento | Flickr8k (8.091 imágenes × 5 descripciones) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema encoder-decoder clásico para captioning. El codificador es una VGG16 preentrenada en ImageNet con pesos congelados, que transforma cada imagen en un vector de 4096 dimensiones extraído de la capa `fc2`. Ese vector se proyecta mediante una capa densa de 256 unidades y se inyecta como primer paso temporal de la LSTM. Además, el vector de imagen se suma de nuevo a la salida de la LSTM mediante una conexión residual (skip connection), lo que ayuda a mantener la información visual durante la generación. El decodificador es una LSTM de 256 unidades seguida de dos capas densas (256 y tamaño del vocabulario con softmax) que predice la siguiente palabra.

El entrenamiento se realizó sobre Flickr8k, con un split por imagen del 85 % para entrenamiento y 15 % para validación (1.214 imágenes no vistas). Las descripciones se limpian, se envuelven con las etiquetas `startseq` y `endseq`, y solo se conservan las palabras que aparecen al menos 5 veces. Cada descripción se convierte en pares (imagen, palabras hasta el momento) → siguiente palabra. No se documenta el uso de RLHF, DPO ni técnicas de alineación; el entrenamiento es supervisado con entropía cruzada. Las características de imagen se calculan una sola vez (VGG16 congelado), lo que reduce el coste de entrenamiento. No se especifica el número de épocas ni el tamaño del vocabulario resultante.

## Capacidades

- Generación de descripciones de imágenes en inglés a partir de una imagen de entrada (image-to-text).
- Decodificación greedy palabra a palabra hasta la etiqueta `endseq`.
- Extracción de características visuales mediante VGG16 preentrenada en ImageNet.
- Entrenamiento y evaluación reproducibles con el notebook incluido (`image_captioning.ipynb`).
- Despliegue interactivo mediante una aplicación Streamlit (`app.py`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión avanzada, audio ni capacidades de agente.
- Capacidad multilingüe: no documentada; el vocabulario y las descripciones están en inglés.

## Casos de uso

- Descripción automática de imágenes para accesibilidad: el modelo puede generar una frase corta en inglés que describa el contenido de una imagen, útil como punto de partida para alt-text en entornos controlados con imágenes similares a Flickr8k.
- Prototipado educativo de pipelines image-to-text: sirve como línea base reproducible para cursos y talleres sobre CNN + RNN, ya que el notebook y el modelo entrenado están incluidos.
- Etiquetado asistido de imágenes en proyectos de investigación: permite generar descripciones preliminares que luego se revisan manualmente, reduciendo el esfuerzo en conjuntos de imágenes cotidianas.
- Demostración interactiva con Streamlit: el `app.py` permite subir una imagen y obtener una descripción, adecuado para demos internas o pruebas de concepto.
- Generación de metadatos para catálogos pequeños de imágenes: para colecciones de fotografías cotidianas (animales, personas, escenas), el modelo puede producir descripciones breves que se almacenen como metadatos.
- Comparación de arquitecturas en experimentos académicos: al ser una implementación clásica, sirve como referencia para comparar con enfoques basados en transformers o atención.
- Filtrado o búsqueda aproximada de imágenes: las descripciones generadas pueden indexarse para búsqueda textual básica en pequeños conjuntos de imágenes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validación completo (1.214 imágenes no vistas), con decodificación greedy:

| Metrica | Valor |
|---|---|
| BLEU-1 | 0,5575 |
| BLEU-2 | 0,3761 |
| BLEU-3 | 0,2432 |
| BLEU-4 | 0,1539 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño de VGG16 (~138M parámetros) y la LSTM de 256 unidades, se estima un uso moderado (del orden de 1-2 GB en FP32), aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; se puede ejecutar en CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; no confirmado oficialmente.
- Opciones de despliegue: Keras/TensorFlow nativo, aplicación Streamlit incluida; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| classth296/Image_captioning | VGG16 + LSTM | no disponible (~138M en VGG16) | no disponible | MIT | Hugging Face, Keras |
| Modelos captioning basados en transformers (p. ej. BLIP, ViT-GPT2) | Transformer multimodal | cientos de millones a miles de millones | cientos a miles de tokens | variable | Hugging Face |
| Implementaciones clásicas Show-and-Tell (Google) | InceptionV3 + LSTM | ~no disponible | no disponible | Apache 2.0 (referencia) | Repositorios públicos |

La comparación detallada con alternativas concretas no está disponible en la información proporcionada; los modelos citados se incluyen como referencia de categoría, no como comparación cuantitativa verificada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con Flickr8k, el modelo hereda los sesgos de ese conjunto (imágenes cotidianas, predominantemente en inglés y con ciertos patrones demográficos y de escena).
- Riesgo de alucinación: la decodificación greedy puede generar descripciones plausibles pero incorrectas, especialmente en imágenes fuera de la distribución de Flickr8k.
- Limitaciones de contexto e idioma: las descripciones son frases cortas en inglés; no se documenta soporte multilingüe ni contextos largos.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero debe conservarse el aviso de copyright; conviene revisar las licencias de VGG16 (pesos ImageNet) y de Flickr8k para usos derivados.
- Caveat para producción: es un modelo de línea base con BLEU-4 de 0,1539; no es adecuado para aplicaciones de producción que requieran descripciones precisas o ricas, y su mantenimiento depende de TensorFlow/Keras.
- No se documentan cuantizaciones ni optimizaciones para despliegue a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/classth296/Image_captioning
- GitHub del autor: https://github.com/classth296-pixel
- LinkedIn del autor: https://linkedin.com/in/manoj-kumar-2779aa22a
- Dataset Flickr8k (Kaggle): https://www.kaggle.com/datasets/adityajn105/flickr8k
