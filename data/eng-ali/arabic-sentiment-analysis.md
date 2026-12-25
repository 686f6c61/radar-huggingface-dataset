# Eng-Ali/arabic-sentiment-analysis

## Resumen

`Eng-Ali/arabic-sentiment-analysis` es un clasificador de sentimiento para resenas en arabe desarrollado por Eng-Ali (Ali Mutahar) como primer modelo de un proyecto personal de analisis de opiniones. Clasifica cada texto en tres categorias: `Positive`, `Negative` o `Mixed`. No es un modelo de lenguaje generativo, sino una red neuronal recurrente (RNN) de Keras que opera sobre representaciones estaticas de palabras obtenidas con FastText arabe de 300 dimensiones y preprocesadas con CAMeL Tools.

La arquitectura es deliberadamente ligera: dos capas `SimpleRNN` (64 y 32 unidades) con `Dropout(0.2)` y una capa densa final de 3 clases con softmax, sumando 26.563 pesos entrenables. Trabaja sobre los primeros 30 tokens tras el preprocesado y un vocabulario de 10.000 palabras. El modelo se entrena sobre el dataset `Eng-Ali/arabic-100k-reviews` con un split 80/20.

Su relevancia es practica y acotada: es un punto de partida reproducible y ligero (repo de 0,0 GB, licencia MIT, inferencia en CPU) para tareas de analisis de sentimiento en arabe, con una precision declarada de 62,4% en test frente al 33,3% de un clasificador aleatorio en tres clases balanceadas. El propio autor advierte que es un modelo de primera generacion y enlaza un modelo posterior para comentarios de tiendas de abayas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN (dos capas `SimpleRNN` de 64 y 32 unidades + `Dropout(0.2)` + `Dense(3, softmax)`) |
| Parametros totales | 26.563 pesos entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 tokens (maximo de palabras tras el preprocesado) |
| Tipos de cuantizacion | No disponible (pesos en formato Keras nativo; no se documentan cuantizaciones) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | MIT (modelo y codigo); los datos pertenecen a sus autores originales |
| Formato de pesos | Keras (`arabic_sentiment_model.keras`) |
| Vocabulario | 10.000 palabras (`tokenizer.json`) |
| Embeddings | FastText arabe, 300 dimensiones, congelados (sin entrenamiento) |
| Libreria | Keras |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El pipeline consta de cuatro fases. Primero, un preprocesado de texto que elimina enlaces, diacriticos (tashkeel), alargamientos y numeros, convierte emojis en palabras con carga emocional y reduce letras repetidas. Segundo, lematizacion mediante CAMeL Tools, conservando las palabras de negacion. Tercero, representacion de palabras con FastText arabe de 300 dimensiones, mantenido fijo (no se ajusta durante el entrenamiento). Cuarto, la red: `SimpleRNN(64)` seguida de `Dropout(0.2)`, `SimpleRNN(32)` y una capa `Dense(3, softmax)` que produce la distribucion sobre `Positive`, `Negative` y `Mixed`.

El entrenamiento usa un split 80% entrenamiento / 20% test sobre el dataset `Eng-Ali/arabic-100k-reviews` (aproximadamente 20.000 resenas en el conjunto de test), con tamano de lote de 100, vocabulario de 10.000 palabras y longitud maxima de 30 palabras. Se aplica `EarlyStopping` sobre `val_accuracy` con paciencia de 5 epocas. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste por preferencias; se trata de un clasificador supervisado clasico.

## Capacidades

- Clasificacion de texto en tres clases de sentimiento: `Positive`, `Negative` y `Mixed`.
- Procesamiento de resenas en arabe con normalizacion de texto (emojis, diacriticos, repeticiones, enlaces, numeros).
- Lematizacion con CAMeL Tools y preservacion de palabras de negacion.
- Representacion semantica mediante embeddings FastText arabe de 300 dimensiones.
- Inferencia ligera en CPU con Keras/TensorFlow.
- Interfaz de demostracion en Gradio incluida en el repositorio (`app.py`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No genera texto; es exclusivamente un clasificador.

## Casos de uso

- Analisis de resenas de productos en arabe: el modelo clasifica resenas de comercio electronico en positivas, negativas o mixtas, lo que permite agregar puntuaciones de satisfaccion por producto o vendedor sin intervencion manual.
- Monitorizacion de reputacion en redes sociales: procesar menciones en arabe de una marca y calcular la proporcion de sentimiento positivo frente a negativo en ventanas de tiempo, usando el modelo en un pipeline de ingesta por lotes.
- Filtrado previo de opiniones en plataformas de resenas: descartar o marcar automaticamente resenas negativas para revision humana, reduciendo el volumen que llega a los moderadores.
- Analisis de encuestas abiertas en arabe: clasificar respuestas de texto libre de cuestionarios para obtener distribuciones de sentimiento sin codificacion manual.
- Clasificacion de comentarios de aplicaciones moviles: procesar resenas de Google Play o App Store en arabe para detectar picos de insatisfaccion tras una version.
- Prototipado rapido y educacion: por su tamano (26.563 pesos) y su licencia MIT, sirve como ejemplo reproducible de un pipeline completo de NLP en arabe (limpieza, lematizacion, embeddings, RNN) para cursos o pruebas de concepto.
- Clasificacion en entornos con recursos limitados: al ejecutarse en CPU con un modelo de pocos kilobytes, es adecuado para servicios embebidos o despliegues en dispositivos sin GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| text-classification | Arabic 100k Reviews (20% held-out) | test | Accuracy | 0,624 |

Referencia del autor: un clasificador aleatorio entre tres clases balanceadas obtendria un 33,3% de precision. El autor no publica comparaciones con otros modelos en la model card.

Ejemplos cualitativos publicados por el autor:

| Resena | Clasificacion | Confianza |
|---|---|---|
| "Este hotel es muy bueno y la ubicacion excelente" | `Positive` | 88% |
| "El servicio es malo y la habitacion esta sucia" | `Negative` | 93% |
| "La entrega es rapida y la calidad excelente" | `Positive` | 54% |
| "El libro es normal, tiene cosas buenas y cosas aburridas" | `Negative` | 76% (incorrecto; el autor indica que deberia ser `Mixed`) |

## Requisitos de hardware

- VRAM para inferencia: practicamente nula. El modelo tiene 26.563 pesos y los embeddings FastText se cargan en memoria; cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) aceleraria la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en cualquiera, aunque el cuello de botella es el preprocesado con CAMeL Tools, no la red.
- Opciones de despliegue: Keras/TensorFlow nativo, con `app.py` (Gradio) incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador Keras).
- Latencia y throughput: no disponibles. Por el tamano del modelo y la longitud maxima de 30 tokens, se espera una latencia por peticion del orden de milisegundos en CPU, pero el autor no publica mediciones.
- Dependencias: `huggingface_hub` para descarga, `requirements.txt` del repo, CAMeL Tools (descarga sus datos en el primer arranque) y Gradio para la interfaz.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor. Como referencia de categoria, se indican alternativas conocidas de clasificacion de sentimiento en arabe, sin datos de rendimiento comparables en la informacion disponible:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eng-Ali/arabic-sentiment-analysis | RNN + FastText | 26.563 pesos | 30 tokens | MIT | Hugging Face |
| Modelos basados en BERT arabe (por ejemplo, AraBERT) | Transformer encoder | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Clasificadores clasicos (TF-IDF + regresion logistica) | No neuronal | No aplica | No aplica | Variable | Variable |

El autor enlaza un modelo posterior propio, `AlmarCode/abaya-comments-classifier`, para comentarios de tiendas de abayas en arabe e ingles, sin datos de rendimiento en la informacion disponible.

## Limitaciones y advertencias

- Precision moderada: 62,4% en test frente a 33,3% de azar en tres clases; el margen es limitado y el autor lo reconoce explicitamente.
- Confusion entre clases: el autor advierte que el modelo puede confundir `Mixed` con `Positive` o `Negative`; el ejemplo cualitativo publicado muestra un caso `Mixed` clasificado como `Negative` con 76% de confianza.
- Ventana muy corta: solo procesa los primeros 30 tokens tras el preprocesado, por lo que resenas largas pierden informacion.
- Solo arabe: no soporta otros idiomas ni mezcla de idiomas.
- No explica el motivo de la clasificacion (no hay justificacion ni atribucion).
- Preprocesado dependiente de CAMeL Tools: la lematizacion y la descarga de sus datos en el primer arranque anaden una dependencia externa y pueden introducir variabilidad entre entornos.
- Embeddings congelados: FastText no se ajusta al dominio, lo que limita la adaptacion a vocabulario especifico.
- Licencia MIT para modelo y codigo, pero los derechos sobre los datos pertenecen a sus autores originales; revisar antes de uso comercial con los datos.
- Modelo de primera generacion: el propio autor recomienda un modelo posterior para nuevos desarrollos.
- No verificado: el resultado de accuracy del model-index figura con `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/arabic-sentiment-analysis
- Dataset: https://huggingface.co/datasets/Eng-Ali/arabic-100k-reviews
- Cuaderno de entrenamiento: https://huggingface.co/Eng-Ali/arabic-sentiment-analysis/blob/main/training_notebook.ipynb
- Modelo posterior (abaya-comments-classifier): https://huggingface.co/AlmarCode/abaya-comments-classifier
- Space de demostracion: https://huggingface.co/spaces/Eng-Ali/arabic-sentiment-analysis
- Perfil del autor: https://huggingface.co/Eng-Ali
