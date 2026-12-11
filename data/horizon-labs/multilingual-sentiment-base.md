# Horizon-Labs/multilingual-sentiment-base

## Resumen

Multilingual Sentiment (base) es un clasificador de sentimiento multilingue desarrollado por Horizon-Labs, construido sobre el encoder mmBERT-base de JHU-CLSP. Devuelve tres etiquetas —negativo, neutro o positivo— para resenas, publicaciones en redes, comentarios, mensajes y tickets de soporte en mas de 40 idiomas. Su relevancia practica reside en que combina licencia Apache-2.0, entrenamiento exclusivamente sobre texto de licencia abierta y etiquetas generadas por un LLM tambien Apache-2.0, lo que permite uso comercial sin las restricciones habituales de los modelos de sentimiento derivados de Twitter.

La arquitectura es un transformer encoder de tipo ModernBERT con 307,5 millones de parametros, derivado de jhu-clsp/mmBERT-base. El modelo se publica con pesos en safetensors y variantes ONNX (incluida una cuantizada int8 de 641 MB) para inferencia en CPU y en navegador mediante transformers.js. La salida son probabilidades por clase, de modo que la diferencia `positive - negative` proporciona una puntuacion de polaridad continua en el rango -1 a 1.

Frente a alternativas como los modelos de CardiffNLP o nlptown, destaca por un equilibrio mas homogeneo entre dominios: obtiene 0,660 de macro-F1 en tweets multilingues, 0,703 en resenas de Amazon y 0,857 en el conjunto MTEB MultilingualSentiment de 29 idiomas, sin haber sido entrenado sobre los splits de esos benchmarks. Existe una variante menor de 141M parametros (multilingual-sentiment-small) para escenarios con menos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT-base) |
| Parametros totales | 307.532.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, 641 MB); pesos safetensors en fp32 |
| Idiomas soportados | 40+ idiomas, entre ellos en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ar, he, fa, tr, hi, ur, bn, zh, ja, ko, vi, th, id, ms, sw, fi, sv, no, da, el, bg, hr, sk, ro, hu, cy, eu, mt, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingue que incorpora atencion con rotacion posicional (RoPE), alternancia entre atencion global y local, y capas sin sesgo. Sobre esa base se anade una cabeza de clasificacion de tres clases (negativo, neutro, positivo) que produce probabilidades calibradas. El tokenizador y el vocabulario heredan el soporte multilingue del modelo base.

El entrenamiento utiliza exclusivamente texto de licencia abierta procedente de HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, con etiquetas generadas por un LLM profesor bajo licencia Apache-2.0 (Qwen3.8-27B, segun la model card). No se especifica el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset. La model card indica que se eliminaron del corpus de entrenamiento los textos que aparecen en los benchmarks de evaluacion, y que no se entreno sobre ellos. Se publican dos semillas de entrenamiento, con resultados medios de 0,658 en tweets, 0,703 en Amazon y 0,855 en MTEB para la version base.

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) con probabilidades por clase.
- Puntuacion de polaridad continua mediante `positive - negative`, en el rango -1 a 1.
- Tratamiento de opiniones mixtas o equilibradas ("buena calidad pero demasiado caro") como neutras.
- Clasificacion de hechos, preguntas y peticiones como neutras.
- Cobertura multilingue amplia (40+ idiomas) con un unico modelo.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador puro.

## Casos de uso

- Monitorizacion de marca en redes sociales: clasificar menciones en decenas de idiomas con un solo modelo y agregar la polaridad por region o idioma para detectar crisis reputacionales.
- Analisis de resenas de producto: etiquetar resenas de e-commerce como negativas, neutras o positivas para alimentar dashboards de satisfaccion y priorizar respuestas del equipo de atencion.
- Enrutamiento de tickets de soporte: detectar automaticamente tickets negativos y escalarlos a agentes humanos, usando la puntuacion de polaridad como senal de urgencia.
- Analisis de encuestas abiertas (NPS, CSAT): procesar respuestas de texto libre multilingues y convertir comentarios en metricas cuantitativas comparables entre mercados.
- Moderacion de comunidades: filtrar comentarios hostiles o negativos en foros y chats multilingues antes de la revision humana.
- Clasificacion en el navegador: desplegar el modelo ONNX int8 con transformers.js para analizar texto en el cliente sin enviar datos a un servidor, util en aplicaciones con requisitos de privacidad.
- Analisis de sentimiento en tiempo real sobre streams de mensajes: al ser un encoder de 308M, permite throughput alto en CPU o GPU modestas para procesar volumenes elevados de texto.

## Benchmarks y rendimiento

Metrica: macro-F1 promediado sobre los idiomas de cada benchmark. En los conjuntos MTEB de dos clases se evalua la eleccion negativo-vs-positivo ignorando el neutro. Todas las etiquetas se mapean a negativo/neutro/positivo (1-2 estrellas = negativo, 3 = neutro, 4-5 = positivo).

| Modelo | Licencia | Tweets (8 idiomas, 3 clases) | Amazon (6 idiomas, 3 clases) | MTEB MultilingualSentiment (29 idiomas, pos/neg) |
|---|---|---|---|---|
| Este modelo (308M) | Apache-2.0 | 0,660 | 0,703 | 0,857 |
| multilingual-sentiment-small (141M) | Apache-2.0 | 0,635 | 0,695 | 0,822 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment (278M) | sin especificar | 0,700 | 0,533 | 0,772 |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual (278M) | sin especificar | 0,692 | 0,555 | 0,760 |
| lxyuan/distilbert-base-multilingual-cased-sentiments-student (135M) | Apache-2.0 | 0,414 | 0,484 | 0,650 |
| nlptown/bert-base-multilingual-uncased-sentiment (167M) | MIT | 0,390 | 0,645 | 0,683 |
| tabularisai/multilingual-sentiment-analysis (135M) | CC-BY-NC-4.0 | 0,499 | 0,494 | 0,670 |
| clapAI/modernBERT-base-multilingual-sentiment (150M) | Apache-2.0 | 0,784 | 0,775 | 0,653 |
| Qwen3.8-27B (profesor, zero-shot) | Apache-2.0 | 0,692 | 0,724 | 0,892 |

Notas de la model card: los modelos de CardiffNLP se entrenaron sobre el split de entrenamiento del benchmark de tweets, y el modelo de clapAI sobre una agregacion de conjuntos publicos que podria incluir los splits de entrenamiento de estos benchmarks. Los numeros corresponden al checkpoint publicado (semilla 0); la media de dos semillas es 0,658 en tweets, 0,703 en Amazon y 0,855 en MTEB para la version base.

## Requisitos de hardware

- VRAM estimada: unos 1,3 GB en fp32 para los 308M parametros; aproximadamente 0,7 GB con la variante ONNX int8.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; A100, H100, L4 o RTX 4090 para lotes grandes y throughput alto.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime, transformers.js en navegador, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se publican cifras concretas. La model card indica que la variante ONNX int8 (641 MB) produce la misma etiqueta que fp32 en el 99,5% de 430 textos de benchmark, lo que la hace adecuada para inferencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 tweets | F1 Amazon | F1 MTEB | Licencia | Comentario |
|---|---|---|---|---|---|---|---|
| Horizon-Labs/multilingual-sentiment-base | 308M | no disponible | 0,660 | 0,703 | 0,857 | Apache-2.0 | Mejor equilibrio entre dominios y mejor MTEB de la comparativa |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 278M | no disponible | 0,700 | 0,533 | 0,772 | sin especificar | Fuerte en tweets, debil en resenas; entrenado sobre el split de tweets del benchmark |
| nlptown/bert-base-multilingual-uncased-sentiment | 167M | no disponible | 0,390 | 0,645 | 0,683 | MIT | Entrenado en resenas de producto (1-5 estrellas); flojo en tweets |
| clapAI/modernBERT-base-multilingual-sentiment | 150M | no disponible | 0,784 | 0,775 | 0,653 | Apache-2.0 | Mejores cifras en tweets y Amazon, pero posible contaminacion por splits de entrenamiento |

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de error en textos sarcasticos, ironicos o con negaciones complejas, habitual en clasificadores de sentimiento.
- Las opiniones mixtas se fuerzan a la clase neutra, lo que puede perder matices en textos con sentimiento polarizado pero equilibrado.
- La puntuacion de polaridad depende de la calibracion de las probabilidades; conviene validarla sobre el dominio concreto antes de usarla como umbral.
- El conjunto MTEB incluye varios idiomas traducidos automaticamente (por ejemplo, gales a partir de IMDB), por lo que las cifras de esos idiomas pueden no reflejar rendimiento real en texto nativo.
- No se especifica la longitud maxima de contexto; textos muy largos pueden truncarse.
- Aunque la licencia es Apache-2.0 y el entrenamiento usa datos abiertos, las etiquetas provienen de un LLM profesor, lo que puede introducir sesgos del profesor en la frontera entre neutro y polarizado.
- No se han publicado analisis de sesgos por idioma, genero o dialecto; en produccion conviene auditar el rendimiento por mercado.
- La model card no detalla el volumen ni la composicion exacta del corpus de entrenamiento, lo que dificulta evaluar la cobertura de dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-sentiment-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Version pequena: https://huggingface.co/Horizon-Labs/multilingual-sentiment-small
- Modelo de estrellas de resenas: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-sentiment
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Benchmark de tweets: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Benchmark MTEB: https://huggingface.co/datasets/mteb/multilingual-sentiment-classification
- Alternativa CardiffNLP: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- Alternativa nlptown: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Alternativa clapAI: https://huggingface.co/clapAI/modernBERT-base-multilingual-sentiment
