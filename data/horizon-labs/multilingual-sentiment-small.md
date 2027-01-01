# Horizon-Labs/multilingual-sentiment-small

## Resumen

multilingual-sentiment-small es un clasificador de sentimiento multilingüe de tres clases (negativo, neutro, positivo) desarrollado por Horizon-Labs. Está construido sobre mmBERT-small, el modelo encoder de la familia ModernBERT de la Universidad Johns Hopkins, y cuenta con 140,6 millones de parámetros. Su propósito es etiquetar reseñas, publicaciones en redes sociales, comentarios, mensajes y tickets de soporte en más de 40 idiomas.

El modelo se distribuye bajo licencia Apache-2.0 y se ha entrenado únicamente con texto de licencia abierta (fineweb y fineweb-2) cuyas etiquetas provienen de un LLM profesor también Apache-2.0, lo que permite su uso comercial sin restricciones derivadas de los datos. Incluye pesos en safetensors y ficheros ONNX para inferencia en CPU y en el navegador mediante transformers.js; la versión cuantizada int8 ocupa 268 MB y coincide con fp32 en el 99,3 % de 430 textos de evaluación.

Su relevancia actual radica en que cubre un hueco habitual en análisis de opinión multilingüe: clasificadores pequeños, con licencia permisiva y con la clase neutra explícita, que distinguen opiniones mixtas o afirmaciones factuales de sentimiento genuinamente positivo o negativo. Existe una variante base de 308M parámetros con mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) sobre mmBERT-small |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX cuantizado, 268 MB); fp32 en safetensors y ONNX |
| Idiomas soportados | 42: multilingual, en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ar, he, fa, tr, hi, ur, bn, zh, ja, ko, vi, th, id, ms, sw, fi, sv, no, da, el, bg, hr, sk, ro, hu, cy, eu, mt, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT diseñado para cobertura multilingüe amplia con un tamaño reducido. La cabeza de clasificación devuelve tres etiquetas: negative, neutral y positive. Las opiniones mixtas o equilibradas (por ejemplo, "buena calidad pero demasiado caro") se asignan a neutral, igual que los hechos sin carga valorativa, las preguntas y las peticiones. Las salidas son probabilidades, de modo que la diferencia positive − negative proporciona una puntuación de polaridad en el rango −1 a 1.

El entrenamiento utilizó exclusivamente texto con licencia abierta de los conjuntos HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2, con etiquetas generadas por un LLM profesor Apache-2.0 (denominado Qwen3.8-27B en la model card). Los benchmarks públicos empleados para evaluar se excluyeron del entrenamiento, incluyendo la eliminación de cualquier texto de entrenamiento que apareciese en ellos. No se documenta en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron fases de ajuste fino supervisado adicionales o preferencias.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) para reseñas, redes sociales, comentarios, mensajes y tickets de soporte.
- Cobertura multilingüe en 42 idiomas, incluidos idiomas de bajos recursos como galés, euskera, maltés y ugandés.
- Detección explícita de neutralidad: opiniones mixtas, hechos, preguntas y peticiones se clasifican como neutral.
- Puntuación de polaridad continua derivada de las probabilidades (positive − negative, entre −1 y 1).
- Ejecución en navegador mediante transformers.js con cuantización q8.
- Ejecución en CPU con ONNX cuantizado int8.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los metadatos del Hub.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio; es exclusivamente un clasificador.

## Casos de uso

- Moderación de comentarios y redes sociales: el modelo clasifica en lotes mensajes en 42 idiomas y permite activar alertas o revisión humana cuando la probabilidad de negative supera un umbral, con coste bajo en CPU gracias al ONNX int8 de 268 MB.
- Análisis de opiniones de producto en comercio electrónico: agregación de reseñas multilingües por polaridad y seguimiento temporal de la percepción de marca por país o idioma.
- Enrutamiento de tickets de soporte: los tickets neutros (preguntas y peticiones) se separan de los negativos (quejas) para priorizar colas y asignar agentes, usando la polaridad continua como indicador de urgencia.
- Encuestas de satisfacción (NPS) abiertas: clasificación de respuestas de texto libre en decenas de idiomas para calcular el porcentaje de detractores y promotores sin depender de traducción previa.
- Monitorización de menciones de marca en tiempo real: integración en un pipeline de streaming que puntúa publicaciones nuevas y alimenta paneles de alerta con la diferencia positive − negative.
- Análisis de opinión en investigación social: etiquetado de corpus multilingües en ciencias sociales o humanidades, con la ventaja de que la licencia Apache-2.0 y los datos de origen abiertos permiten publicar y redistribuir los resultados.
- Detección de neutralidad para filtrado previo: descartar textos factuales o preguntas antes de enviarlos a un LLM de mayor tamaño, reduciendo el coste de inferencia en pipelines de análisis.

## Benchmarks y rendimiento

La métrica es macro-F1 promediada sobre los idiomas de cada benchmark. En los conjuntos de dos clases de MTEB se evalúa la elección negativo frente a positivo ignorando neutral. Todos los modelos se ejecutaron con el mismo script y los mismos textos; las etiquetas se mapearon a negativo/neutro/positivo (1-2 estrellas = negativo, 3 = neutro, 4-5 = positivo).

| Modelo | Licencia | Tweets (8 idiomas, 3 clases) | Amazon reviews (6 idiomas, 3 clases) | MTEB MultilingualSentiment (29 idiomas, pos/neg) | Nota |
|---|---|---|---|---|---|
| Este modelo (141M) | Apache-2.0 | 0.635 | 0.695 | 0.822 | |
| multilingual-sentiment-base (308M) | Apache-2.0 | 0.660 | 0.703 | 0.857 | Variante mayor del mismo autor |
| cardiffnlp/twitter-xlm-roberta-base-sentiment (278M) | sin licencia indicada | 0.700 | 0.533 | 0.772 | Entrenado con el split de train del benchmark de tweets |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual (278M) | sin licencia indicada | 0.692 | 0.555 | 0.760 | Mismos datos de entrenamiento de tweets |
| lxyuan/distilbert-base-multilingual-cased-sentiments-student (135M) | Apache-2.0 | 0.414 | 0.484 | 0.650 | |
| nlptown/bert-base-multilingual-uncased-sentiment (167M) | MIT | 0.390 | 0.645 | 0.683 | Entrenado con reseñas de producto (1-5 estrellas) |
| tabularisai/multilingual-sentiment-analysis (135M) | CC-BY-NC-4.0 | 0.499 | 0.494 | 0.670 | |
| clapAI/modernBERT-base-multilingual-sentiment (150M) | Apache-2.0 | 0.784 | 0.775 | 0.653 | Entrenado con una agregación de conjuntos públicos que puede incluir los splits de train de estos benchmarks |
| Qwen3.8-27B (profesor, prompt zero-shot) | Apache-2.0 | 0.692 | 0.724 | 0.892 | LLM de 27B, solo como referencia |

Las cifras corresponden al checkpoint publicado (semilla 0). La media de dos semillas de entrenamiento es: small tweets 0.633, Amazon 0.690, MTEB 0.824; base tweets 0.658, Amazon 0.703, MTEB 0.855. Los conjuntos de evaluación son cardiffnlp/tweet_sentiment_multilingual test (870 por idioma), amazon_reviews_multi test (900 por idioma, equilibrado, 3 estrellas = neutro) y mteb/multilingual-sentiment-classification test (hasta 600 por idioma; varios idiomas están traducidos automáticamente, por ejemplo galés = IMDB traducido).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para pesos (141M parámetros) más el estado de activaciones; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- Versión ONNX int8: 268 MB, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100, H100 o L4 quedan sobredimensionadas para este tamaño y el cuello de botella será el preprocesado y el batching.
- Cabe en GPU consumer, incluidas GPUs de gama de entrada y portátiles, y en CPU de portátil mediante ONNX.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, transformers.js (dtype q8 en navegador), text-embeddings-inference y endpoints compatibles según los metadatos del Hub.
- Latencia y throughput: no disponible. La model card solo indica que el ONNX int8 coincide en etiqueta con fp32 en el 99,3 % de 430 textos de evaluación; no se publican cifras de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Tweets (3 clases) | Amazon (3 clases) | MTEB (pos/neg) | Disponibilidad |
|---|---|---|---|---|---|---|
| multilingual-sentiment-small | 141M | Apache-2.0 | 0.635 | 0.695 | 0.822 | Hugging Face, ONNX, transformers.js |
| multilingual-sentiment-base | 308M | Apache-2.0 | 0.660 | 0.703 | 0.857 | Hugging Face |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 278M | sin licencia indicada | 0.700 | 0.533 | 0.772 | Hugging Face |
| clapAI/modernBERT-base-multilingual-sentiment | 150M | Apache-2.0 | 0.784 | 0.775 | 0.653 | Hugging Face |

Frente a cardiffnlp, multilingual-sentiment-small es más pequeño y con licencia explícita Apache-2.0, pero rinde peor en tweets y mejor en reseñas y en MTEB; además, el modelo de cardiffnlp se entrenó con el split de train del benchmark de tweets, lo que infla su resultado en esa tarea. Frente a clapAI, el modelo de Horizon-Labs es más débil en tweets y Amazon pero claramente superior en MTEB, y la model card de clapAI advierte de que su entrenamiento agregado puede incluir splits de train de los benchmarks. La variante base del mismo autor supera a small en las tres métricas a cambio de duplicar el tamaño.

## Limitaciones y advertencias

- Riesgo de alucinación bajo en sentido estricto (es un clasificador, no genera texto), pero sí puede asignar etiquetas erróneas en textos ambiguos, sarcásticos o con negación compleja; la probabilidad de salida debe calibrarse por caso de uso.
- El tratamiento de opiniones mixtas como neutral puede no coincidir con las expectativas de un caso de uso que prefiera etiquetarlas como positivas o negativas según el componente dominante.
- Cobertura irregular: varios idiomas de MTEB están traducidos automáticamente y los idiomas de bajos recursos (cy, eu, mt, ug) probablemente tengan menor precisión; no se publican métricas por idioma individual.
- Los resultados en tweets y reseñas de Amazon son inferiores a los de modelos especializados entrenados con datos de esas mismas plataformas, en parte porque esos modelos pueden haber visto splits de train de los benchmarks.
- Algunas alternativas comparadas (cardiffnlp) no indican licencia, por lo que su uso comercial es incierto; este modelo no tiene ese problema, pero conviene verificar la licencia de los datos de fineweb y fineweb-2 para usos concretos.
- Longitud máxima de entrada no documentada en la información disponible; hay que consultar la configuración de mmBERT-small antes de clasificar documentos largos.
- El modelo se entrenó con etiquetas de un LLM profesor, por lo que hereda los sesgos de ese profesor en la definición de sentimiento y neutralidad.
- No soporta generación, tool calling ni razonamiento multi-paso; no debe usarse como sustituto de un LLM en tareas que requieran explicación o extracción estructurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-sentiment-small
- Variante base: https://huggingface.co/Horizon-Labs/multilingual-sentiment-base
- Variante de estrellas de reseña: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Demo en el navegador (Space): https://huggingface.co/spaces/Horizon-Labs/multilingual-sentiment
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Benchmark de tweets: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Benchmark MTEB: https://huggingface.co/datasets/mteb/multilingual-sentiment-classification
- Comparativa cardiffnlp: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Comparativa cardiffnlp multilingüe: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual
- Comparativa lxyuan: https://huggingface.co/lxyuan/distilbert-base-multilingual-cased-sentiments-student
- Comparativa nlptown: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Comparativa tabularisai: https://huggingface.co/tabularisai/multilingual-sentiment-analysis
- Comparativa clapAI: https://huggingface.co/clapAI/modernBERT-base-multilingual-sentiment
