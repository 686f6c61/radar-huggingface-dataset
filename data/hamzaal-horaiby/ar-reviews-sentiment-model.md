# HamzaAl-horaiby/ar-reviews-sentiment-model

## Resumen

`ar-reviews-sentiment-model` es un clasificador binario de sentimiento para resenas en arabe desarrollado por HamzaAl-horaiby y publicado en Hugging Face bajo licencia MIT. El modelo emplea una arquitectura de red neuronal recurrente de tipo Embedding + Bidirectional LSTM con capas Dropout y Dense, entrenada sobre el conjunto de datos `ar_res_reviews` para clasificar textos como positivos o negativos.

El proyecto se distribuye como un Space estatico que ejecuta la inferencia completamente en el navegador mediante TensorFlow.js, tras convertir el modelo original de Keras a formato web (`model.json` mas ficheros de pesos). Incluye un pipeline de limpieza de texto arabe (eliminacion de HTML, URLs, menciones, hashtags, diacriticos, tatweel, reduccion de caracteres repetidos, normalizacion de alef, ya y ta marbuta, y eliminacion de stopwords).

Su relevancia es limitada pero practica: ofrece una solucion ligera, sin servidor y de codigo abierto para analisis de sentimiento en arabe en entornos con recursos restringidos, aunque carece de documentacion sobre metricas, volumen de entrenamiento y evaluacion comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embedding + Bidirectional LSTM + Dropout + Dense |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe |
| Licencia | MIT |
| Formato de pesos | TensorFlow.js (`model.json` + ficheros de pesos); modelo original en Keras |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente con una capa de Embedding seguida de una Bidirectional LSTM, capas de Dropout y una capa Dense de salida para clasificacion binaria (positivo/negativo). El preprocesado se realizo en Python con CAMeL Tools, expresiones regulares y Pandas, aplicando normalizacion ortografica arabe y eliminacion de stopwords antes del entrenamiento.

No se especifica en la model card el numero de tokens de entrenamiento, el tamano del vocabulario, la dimension del embedding, el numero de unidades LSTM ni si se aplicaron tecnicas de regularizacion adicionales o ajuste fino. Tampoco se documenta el proceso de validacion ni el esquema de division train/test/validation. La unica innovacion tecnica destacable es la conversion del modelo Keras a TensorFlow.js para ejecucion en cliente sin backend.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) en resenas escritas en arabe.
- Limpieza y normalizacion de texto arabe: eliminacion de HTML, URLs, menciones, hashtags, diacriticos, tatweel, reduccion de caracteres repetidos y unificacion de variantes ortograficas (alef, ya, ta marbuta).
- Eliminacion de stopwords en arabe.
- Inferencia en navegador mediante TensorFlow.js, sin necesidad de servidor.
- Interfaz web con soporte RTL, ejemplos predefinidos y barra de confianza en la prediccion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo think.

## Casos de uso

- Analisis de resenas de productos en arabe: el modelo clasifica opiniones de clientes en positivas o negativas, util para agregar sentimiento en catalogos o marketplaces con volumen moderado de resenas.
- Monitorizacion de reputacion en redes sociales: al limpiar menciones y hashtags, puede procesar comentarios publicos en arabe y generar alertas cuando predomina el sentimiento negativo.
- Procesamiento en cliente sin servidor: su despliegue en TensorFlow.js permite integrarlo en aplicaciones web que no quieren enviar texto de usuarios a un backend, reduciendo costes y mejorando la privacidad.
- Filtrado previo en pipelines de analitica: puede actuar como primera etapa para descartar o priorizar resenas antes de un analisis mas profundo con modelos mayores.
- Clasificacion en entornos con recursos limitados: al ser una BiLSTM pequena y ejecutarse en navegador, es adecuada para dispositivos sin GPU o con conectividad intermitente.
- Prototipado educativo: sirve como ejemplo reproducible de entrenamiento, conversion a TensorFlow.js y despliegue en Hugging Face Spaces para proyectos de PLN en arabe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por la arquitectura (Embedding + BiLSTM) y su ejecucion en TensorFlow.js, el modelo es lo suficientemente pequeno para ejecutarse en CPU de navegador.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU en el navegador del cliente.
- Cabe en GPU consumer: si, en cualquier GPU consumer o incluso sin GPU.
- Opciones de despliegue: Hugging Face Spaces con `sdk: static` y TensorFlow.js; el modelo Keras original podria servirse con TensorFlow Serving o convertirse a otros formatos, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ar-reviews-sentiment-model` | Embedding + BiLSTM | no disponible | MIT | Hugging Face (Space estatico) |
| MARBERT (sentiment fine-tuned) | Transformer (BERT) | 512 tokens | MIT/Apache segun variante | Hugging Face |
| CAMeLBERT (sentiment fine-tuned) | Transformer (BERT) | 512 tokens | MIT | Hugging Face |
| AraBERT (sentiment fine-tuned) | Transformer (BERT) | 512 tokens | Apache 2.0 | Hugging Face |

Los transformers preentrenados en arabe como MARBERT, CAMeLBERT o AraBERT ofrecen mayor capacidad y contexto, pero requieren mas recursos y no se ejecutan de forma nativa en navegador. El modelo BiLSTM destaca por su ligereza y despliegue en cliente, a costa de un rendimiento presumiblemente inferior y sin metricas publicadas.

## Limitaciones y advertencias

- No se publican metricas de evaluacion (accuracy, F1, matriz de confusion), por lo que el rendimiento real es desconocido.
- No se documenta el tamano del dataset `ar_res_reviews`, la distribucion de clases ni el dominio de las resenas, lo que dificulta estimar su generalizacion.
- Clasificacion binaria: no distingue intensidad de sentimiento ni categorias neutras.
- Solo arabe; no soporta otros idiomas ni mezcla de idiomas.
- Riesgo de alucinacion no aplica como tal (es un clasificador), pero si de falsos positivos y negativos por sesgos del dataset de entrenamiento.
- La limpieza agresiva (eliminacion de stopwords y normalizacion) puede perder matices en textos cortos o con negaciones.
- Licencia MIT permite uso comercial, pero sin garantias de rendimiento en produccion.
- No hay informacion sobre sesgos demograficos, dialectales o regionales del arabe.

## Enlaces

- Hugging Face: https://huggingface.co/HamzaAl-horaiby/ar-reviews-sentiment-model
- Space estatico asociado: no disponible como URL independiente en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible
