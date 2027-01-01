# Horizon-Labs/multilingual-sentiment-base

## Resumen
Horizon-Labs/multilingual-sentiment-base es un clasificador de sentimiento multilingüe de 308 millones de parámetros construido sobre jhu-clsp/mmBERT-base (arquitectura ModernBERT). Devuelve una de tres etiquetas (negative, neutral o positive) para reseñas, publicaciones sociales, comentarios, mensajes y tickets de soporte en 42 idiomas. Está publicado bajo licencia Apache-2.0 y se ha entrenado únicamente con texto de licencia abierta y etiquetas generadas por un LLM también Apache-2.0, lo que permite su uso comercial sin restricciones de atribución no comercial.

El modelo resuelve un problema habitual de los clasificadores de sentimiento con dos clases: las opiniones mixtas o equilibradas ("buena calidad pero demasiado caro") y los hechos o preguntas neutras no encajaban bien en un esquema pos/neg. Aquí se mapean a neutral. Las salidas son probabilidades, de modo que la diferencia positive - negative sirve como puntuación de polaridad en el rango -1 a 1.

Su relevancia ahora es doble: por un lado cubre más de 40 idiomas (incluidos checo, ucraniano, hebreo, persa, urdu, bengalí, suajili, galés, euskera, maltés y uigur) con un único checkpoint; por otro incluye exportaciones ONNX para CPU y navegador vía transformers.js, lo que permite desplegarlo en entornos sin GPU. Dispone de una variante reducida, multilingual-sentiment-small (141M), y de una demo en Hugging Face Spaces del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base mmBERT-base), clasificación de secuencia |
| Parametros totales | 307.532.547 (≈308M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX int8 (onnx/model_quantized.onnx, 641 MB); fp32 en safetensors; dtype q8 en transformers.js |
| Idiomas soportados | 42: multilingual, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ar, he, fa, tr, hi, ur, bn, zh, ja, ko, vi, th, id, ms, sw, fi, sv, no, da, el, bg, hr, sk, ro, hu, cy, eu, mt, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye versión cuantizada int8) |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT adaptado a multilingüismo. Sobre esa base se ha realizado un ajuste fino (fine-tuning) para clasificación de secuencias con tres etiquetas: negative, neutral y positive. El resultado son 307.532.547 parámetros y un repositorio de 3,1 GB que incluye los pesos propios, los archivos ONNX y la versión int8.

Los datos de entrenamiento proceden de HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, es decir, texto web abierto multilingüe, con etiquetas generadas por Qwen3.8-27B, el "teacher" citado en la model card (un LLM de 27B y 2,7 B de parámetros activos solo en el prompt zero-shot, Apache-2.0). El autor indica que no se entrenó con los benchmarks públicos empleados en la evaluación y que se eliminó de los textos de entrenamiento cualquier fragmento que apareciera en ellos. No se especifica en la información proporcionada el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de DPO o RLHF. El modelo está preparado para text-embeddings-inference y es compatible con endpoints.

La innovación práctica principal es de despliegue: la versión int8 de ONNX reproduce la etiqueta del modelo en fp32 en el 99,5 % de 430 textos de referencia, lo que permite ejecutar inferencia en CPU o en el navegador sin pérdida apreciable de exactitud. Las puntuaciones son calibradas como probabilidades, lo que ofrece una métrica de polaridad continua además de la etiqueta discreta.

## Capacidades
- Clasificación de sentimiento en tres clases (negative, neutral, positive) sobre reseñas, posts sociales, comentarios, mensajes y tickets de soporte.
- Tratamiento explícito de opiniones mixtas o equilibradas como neutral, así como de hechos, preguntas y peticiones.
- Puntuación de polaridad continua mediante la diferencia positive - negative, en el rango -1 a 1.
- Cobertura de 42 idiomas, incluidos familias no latinas: árabe, hebreo, persa, urdu, hindi, bengalí, chino, japonés, coreano, tailandés, griego, ruso, ucraniano.
- Soporte de idiomas de menor recursos: checo, croata, eslovaco, esloveno, rumano, húngaro, galés, euskera, maltés, suajili, uigur.
- Inferencia en CPU y navegador con ONNX y transformers.js.
- Integración directa con transformers (pipeline text-classification) y con text-embeddings-inference.
- Compatible con endpoints de Hugging Face.
- No soporta tool calling, agentes ni generación de texto; no es un modelo multimodal ni de razonamiento.

## Casos de uso
- Moderación y monitorización de comentarios en redes sociales: el modelo clasifica en tiempo real grandes volúmenes de comentarios en más de 40 idiomas y permite enrutar automáticamente los negativos a atención al cliente sin necesidad de GPU, gracias a la versión ONNX int8 de 641 MB.
- Análisis de voz del cliente en tickets de soporte: etiquetar cada ticket como negativo, neutral o positivo y agregar la polaridad (positive - negative) por producto o mercado para detectar problemas emergentes en varios idiomas con un solo modelo.
- Clasificación de reseñas de producto en e-commerce multinacional: filtrar reseñas negativas en 42 idiomas y comparar la proporción de quejas entre mercados; la versión int8 permite desplegarlo en la propia infraestructura de la tienda sin servidores GPU.
- Inferencia en el navegador para aplicaciones de privacidad: usar transformers.js con dtype q8 para clasificar el sentimiento de formularios de feedback en el cliente, sin enviar el texto a un servidor.
- Análisis de encuestas y preguntas abiertas en investigación social: el modelo separa automáticamente respuestas factuales o neutras de opiniones positivas o negativas y aporta una medida continua de polaridad para estudio longitudinal.
- Filtrado de datos para entrenamiento o curación de datasets: usar la puntuación de polaridad como señal para equilibrar corpus multilingües (por ejemplo, igualar la proporción pos/neg en un dataset de reseñas) antes de entrenar o evaluar otros modelos.
- Enrutado de conversaciones en chat de atención al cliente: como clasificador rápido y barato en una capa previa, derivar los mensajes claramente negativos a agentes humanos y los neutros o positivos a bots de resolución automática.

## Benchmarks y rendimiento

Métrica: macro-F1 promediado sobre los idiomas de cada benchmark. En los conjuntos de dos clases de MTEB se ignora neutral y se puntúa la elección negativo-vs-positivo. Etiquetas mapeadas según la model card (1-2 estrellas = negative, 3 = neutral, 4-5 = positive; "very negative" = negative).

| Modelo | Licencia | Tweets (8 idiomas, 3 clases) | Amazon reseñas (6 idiomas, 3 clases) | MTEB MultilingualSentiment (29 idiomas, pos/neg) | Nota |
|---|---|---|---|---|---|
| **este modelo (308M)** | Apache-2.0 | 0.660 | 0.703 | 0.857 | checkpoint publicado (semilla 0) |
| multilingual-sentiment-small (141M) | Apache-2.0 | 0.635 | 0.695 | 0.822 | versión reducida del mismo autor |
| cardiffnlp/twitter-xlm-roberta-base-sentiment (278M) | no especificada | 0.700 | 0.533 | 0.772 | entrenado con el split train del benchmark de tweets |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual (278M) | no especificada | 0.692 | 0.555 | 0.760 | mismos datos de entrenamiento de tweets |
| lxyuan/distilbert-base-multilingual-cased-sentiments-student (135M) | Apache-2.0 | 0.414 | 0.484 | 0.650 | — |
| nlptown/bert-base-multilingual-uncased-sentiment (167M) | MIT | 0.390 | 0.645 | 0.683 | entrenado con reseñas 1-5 estrellas |
| tabularisai/multilingual-sentiment-analysis (135M) | CC-BY-NC-4.0 | 0.499 | 0.494 | 0.670 | — |
| clapAI/modernBERT-base-multilingual-sentiment (150M) | Apache-2.0 | 0.784 | 0.775 | 0.653 | entrenado con una agregación de conjuntos públicos que puede incluir los splits train de estos benchmarks |
| Qwen3.8-27B (teacher, prompt zero-shot) | Apache-2.0 | 0.692 | 0.724 | 0.892 | LLM de 27B, referencia |

Detalle de evaluación según el autor: Tweets corresponde a cardiffnlp/tweet_sentiment_multilingual test (870 por idioma); Amazon a amazon_reviews_multi test (900 por idioma, equilibrado, 3 estrellas = neutral); MTEB a mteb/multilingual-sentiment-classification test (hasta 600 por idioma; varios idiomas están traducidos automáticamente, por ejemplo galés = IMDB traducido). Los números del checkpoint publicado corresponden a la semilla 0; la media de dos semillas es small: tweets 0.633 / Amazon 0.690 / MTEB 0.824; base: tweets 0.658 / Amazon 0.703 / MTEB 0.855.

## Requisitos de hardware
- VRAM estimada: en fp32, alrededor de 1,2 GB (308M parámetros × 4 bytes) más overhead de activaciones; en ONNX int8, 641 MB de pesos, ejecutable en CPU. Por su tamaño reducido cabe sin problema en GPUs de consumo.
- GPU recomendadas: RTX 3060, RTX 4090, A100 o H100 se emplearían en lotes de alto throughput; para inferencia individual, CPU o cualquier GPU consumer moderna es suficiente. El modelo no requiere GPUs de centro de datos.
- Cabe en consumer GPU: sí; incluso en CPU, con un rendimiento viable para procesamiento por lotes.
- Opciones de despliegue: transformers (pipeline text-classification), transformers.js en navegador (dtype q8), ONNX Runtime en CPU, text-embeddings-inference y endpoints de Hugging Face.
- Latencia y throughput: no se han publicado datos de latencia ni de throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tweets (macro-F1) | Amazon (macro-F1) | MTEB (macro-F1) | Licencia |
|---|---|---|---|---|---|---|
| **multilingual-sentiment-base (este)** | 308M | no disponible | 0.660 | 0.703 | 0.857 | Apache-2.0 |
| multilingual-sentiment-small | 141M | no disponible | 0.635 | 0.695 | 0.822 | Apache-2.0 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 278M | no disponible | 0.700 | 0.533 | 0.772 | no especificada |
| nlptown/bert-base-multilingual-uncased-sentiment | 167M | no disponible | 0.390 | 0.645 | 0.683 | MIT |
| clapAI/modernBERT-base-multilingual-sentiment | 150M | no disponible | 0.784 | 0.775 | 0.653 | Apache-2.0 |

El modelo destaca en MTEB MultilingualSentiment (29 idiomas, 0.857), donde supera a los alternativos por 0,085 sobre el siguiente con licencia Apache-2.0 (multilingual-sentiment-small, 0.822) y se acerca a su propio teacher Qwen3.8-27B (0.892), mientras que en tweets queda por detrás de cardiffnlp (entrenado sobre el split train de ese benchmark) y de clapAI. Su principal diferencial es la combinación de 42 idiomas, licencia Apache-2.0 y artefactos ONNX listos para CPU y navegador.

## Limitaciones y advertencias
- Riesgo de alucinación bajo (no genera texto, solo clasifica), pero la etiqueta puede ser errónea en casos ambiguos, sarcasmo o ironía, lenguajes muy coloquiales o dialectos.
- Las opiniones mixtas se mapean a neutral por diseño; si se necesita granularidad fina (por ejemplo, opiniones equilibradas positivas), habrá que recurrir a la puntuación de polaridad o a un modelo de estrellas como multilingual-review-stars-base.
- Sesgos: al entrenarse con texto web abierto de fineweb/fineweb-2, puede heredar los sesgos de dominio, estilo y distribución demográfica de esos corpus; no se documentan análisis de sesgo en la información disponible.
- Cobertura de idiomas desigual: varios idiomas del conjunto de evaluación (por ejemplo, galés) están traducidos automáticamente; el rendimiento en idiomas de muy pocos recursos como uigur o maltés no está desglosado.
- Licencia Apache-2.0, apta para uso comercial sin restricción no comercial, a diferencia de tabularisai/multilingual-sentiment-analysis (CC-BY-NC-4.0); no obstante, los benchmarks de terceros usados en la comparativa tienen licencias no especificadas para sus modelos.
- Algunos competidores se entrenaron con los propios datos de evaluación (cardiffnlp con el train de tweets; clapAI con una agregación pública que puede incluirlos), lo que infla sus cifras en la tabla y no debe leerse como superioridad real de esos modelos en entornos fuera de distribución.
- En entornos de producción conviene validar la calibración de probabilidades en el dominio propio: el umbral de polaridad (positive - negative) no está optimizado para ninguna tarea concreta.
- La versión int8 reproduce la etiqueta fp32 en el 99,5 % de 430 textos; ese 0,5 % de discrepancia debe tenerse en cuenta si se exige determinismo exacto.

## Enlaces
- Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-sentiment-base
- Versión pequeña: https://huggingface.co/Horizon-Labs/multilingual-sentiment-small
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Horizon-Labs/multilingual-sentiment
- Modelo de estrellas del mismo autor: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset tweet_sentiment_multilingual: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Dataset mteb/multilingual-sentiment-classification: https://huggingface.co/datasets/mteb/multilingual-sentiment-classification
