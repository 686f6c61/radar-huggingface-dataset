# Horizon-Labs/multilingual-sentiment-small

## Resumen

Multilingual Sentiment (small) es un clasificador de sentimiento multilingue de tres clases (negativo, neutral, positivo) desarrollado por Horizon-Labs. Se construye sobre mmBERT-small, un encoder de la familia ModernBERT con 140.642.691 parametros, y esta disenado para etiquetar resenas, publicaciones en redes sociales, comentarios, mensajes y tickets de soporte en 40 idiomas. Su interes practico radica en que combina licencia Apache-2.0, un tamano contenido (141M de parametros, repo de 1,4 GB) y artefactos ONNX para CPU y navegador, lo que permite desplegarlo en entornos con recursos limitados y en aplicaciones web del lado del cliente.

El modelo resuelve el problema de la clasificacion de polaridad a escala multilingue sin depender de APIs propietarias: fue entrenado solo con texto de licencia abierta (fineweb y fineweb-2) y etiquetas generadas por un LLM docente tambien Apache-2.0, de modo que puede usarse comercialmente. Frente a alternativas como los modelos de cardiffnlp o nlptown, ofrece cobertura de 40 idiomas, una clase neutral explicita y un equilibrio razonable entre coste computacional y calidad en resenas y tuits.

La relevancia actual viene de su publicacion en un formato listo para produccion: safetensors para transformers, ONNX cuantizado en int8 (268 MB) para transformers.js y text-embeddings-inference, y compatibilidad con endpoints. La version base (308M) ofrece mayor precision a cambio de mas recursos, y el autor publica benchmarks propios con comparativas transparentes frente a modelos establecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) para clasificacion de secuencias |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de mmBERT-small; consultar la model card del modelo base) |
| Tipos de cuantizacion | ONNX int8 (model_quantized.onnx, 268 MB, embeddings int8); fp32 en safetensors; dtype q8 en transformers.js |
| Idiomas soportados | 40: en, de, fr, es, pt, it, nl, pl, ru, uk, cs, ar, he, fa, tr, hi, ur, bn, zh, ja, ko, vi, th, id, ms, sw, fi, sv, no, da, el, bg, hr, sk, ro, hu, cy, eu, mt, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y quantized int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un fine-tuning de jhu-clsp/mmBERT-small sobre la tarea de clasificacion de sentimiento con tres etiquetas. ModernBERT incorpora mejoras sobre BERT clasico como atencion con rotatory positional embeddings, alternancia de capas de atencion global y local, y un preentrenamiento mas eficiente; mmBERT-small es la variante multilingue destilada de esa familia. La cabeza de clasificacion proyecta la representacion del token de pooling a tres logits que se interpretan como probabilidades de negativo, neutral y positivo.

El entrenamiento utilizo exclusivamente texto de licencia abierta (HuggingFaceFW/fineweb y HuggingFaceFW/fineweb-2) y etiquetas generadas por un LLM docente Apache-2.0 (Qwen3.8-27B en modo zero-shot), lo que evita problemas de licencia de los datasets de sentimiento tradicionales. No se especifica el numero exacto de tokens de entrenamiento ni si hubo una fase de RLHF o DPO (no aplicable en un clasificador de este tipo). El autor indica que los conjuntos de evaluacion publicos se usaron solo para evaluacion y que se eliminaron del entrenamiento los textos coincidentes. La innovacion tecnica destacable es la publicacion de un checkpoint int8 que coincide con fp32 en el 99,3% de 430 textos de benchmark, lo que habilita inferencia en CPU y navegador con perdida de calidad minima.

## Capacidades

- Clasificacion de sentimiento en tres clases (negative, neutral, positive) con salida de probabilidades.
- Calculo de polaridad continua mediante la diferencia `positive - negative`, en rango -1 a 1.
- Tratamiento de opiniones mixtas o equilibradas ("buena calidad pero demasiado caro") como neutral.
- Clasificacion de hechos, preguntas y peticiones como neutral.
- Cobertura multilingue de 40 idiomas, incluidos idiomas de bajos recursos como cy, eu, mt y ug.
- Inferencia en CPU y en navegador mediante ONNX y transformers.js.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un clasificador puro, no un modelo generativo.

## Casos de uso

- Moderacion de comentarios en plataformas multilingues: clasificar en tiempo real comentarios de usuarios en 40 idiomas y enrutar los negativos a revision humana, usando el checkpoint int8 en CPU para mantener costes bajos.
- Analisis de sentimiento de resenas de producto: procesar resenas de Amazon o de tiendas propias en seis o mas idiomas y agregar la polaridad por producto; el modelo rinde 0,695 de macro-F1 en el benchmark de resenas de Amazon.
- Monitorizacion de marca en redes sociales: puntuar tuits y publicaciones en ocho idiomas (0,635 de macro-F1 en el benchmark de tuits) y generar alertas cuando la proporcion de negativos supera un umbral.
- Triaje de tickets de soporte: etiquetar tickets entrantes como negativos, neutrales o positivos para priorizar los casos de insatisfaccion, con inferencia por lotes en vLLM/TEI o en CPU.
- Analisis de encuestas NPS y feedback abierto: convertir respuestas de texto libre en una polaridad numerica (-1 a 1) y correlacionarla con la puntuacion NPS declarada.
- Clasificacion en el navegador sin enviar datos a servidores: usar transformers.js con dtype q8 para analizar formularios o chats directamente en el cliente, util en sectores con requisitos de privacidad.
- Enriquecimiento de pipelines de datos: etiquetar grandes volumenes de texto multilingue de fineweb-2 para filtrar o ponderar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

Metrica: macro-F1 promediado sobre los idiomas de cada benchmark. En los conjuntos de dos clases de MTEB se evalua la eleccion negativo-vs-positivo ignorando neutral.

| Modelo | Licencia | Tweets (8 idiomas, 3 clases) | Amazon reviews (6 idiomas, 3 clases) | MTEB MultilingualSentiment (29 idiomas, pos/neg) | Nota |
|---|---|---|---|---|---|
| Este modelo (141M) | Apache-2.0 | 0,635 | 0,695 | 0,822 | |
| multilingual-sentiment-base (308M) | Apache-2.0 | 0,660 | 0,703 | 0,857 | Version mayor del mismo autor |
| cardiffnlp/twitter-xlm-roberta-base-sentiment (278M) | sin especificar | 0,700 | 0,533 | 0,772 | Entrenado con el split de train del benchmark de tuits |
| cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual (278M) | sin especificar | 0,692 | 0,555 | 0,760 | Mismos datos de tuits |
| lxyuan/distilbert-base-multilingual-cased-sentiments-student (135M) | Apache-2.0 | 0,414 | 0,484 | 0,650 | |
| nlptown/bert-base-multilingual-uncased-sentiment (167M) | MIT | 0,390 | 0,645 | 0,683 | Entrenado con resenas 1-5 estrellas |
| tabularisai/multilingual-sentiment-analysis (135M) | CC-BY-NC-4.0 | 0,499 | 0,494 | 0,670 | |
| clapAI/modernBERT-base-multilingual-sentiment (150M) | Apache-2.0 | 0,784 | 0,775 | 0,653 | Entrenado con agregado de sets publicos que podrian incluir los splits de train de estos benchmarks |
| Qwen3.8-27B (docente, zero-shot) | Apache-2.0 | 0,692 | 0,724 | 0,892 | LLM de 27B, solo referencia |

Notas del autor: los numeros corresponden al checkpoint publicado (seed 0); la media de dos seeds de entrenamiento es 0,633 / 0,690 / 0,824 para small y 0,658 / 0,703 / 0,855 para base. El benchmark de tuits es cardiffnlp/tweet_sentiment_multilingual test (870 por idioma); Amazon es amazon_reviews_multi test (900 por idioma, balanceado, 3 estrellas = neutral); MTEB es mteb/multilingual-sentiment-classification test (hasta 600 por idioma, varios idiomas traducidos automaticamente, p. ej. gales = IMDB traducido).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para los 141M de parametros, mas overhead de activaciones; el checkpoint ONNX int8 ocupa 268 MB en disco y puede ejecutarse en RAM sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, T4, RTX 3060 en adelante); A100 y H100 solo tienen sentido para lotes muy grandes o despliegues de alto throughput.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3080, RTX 3060, e incluso en CPU moderna y en el navegador.
- Opciones de despliegue: transformers pipeline (PyTorch), ONNX Runtime, transformers.js (navegador), text-embeddings-inference, vLLM (soporte de encoders), y cualquier runtime compatible con ONNX.
- Latencia y throughput: no se publican cifras concretas en la informacion disponible; por el tamano del modelo se espera inferencia por debajo de decenas de milisegundos por texto en GPU y por lotes en CPU, pero estos valores no estan confirmados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tweets F1 | Amazon F1 | MTEB F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo | 141M | no disponible | 0,635 | 0,695 | 0,822 | Apache-2.0 | HF, ONNX, transformers.js |
| multilingual-sentiment-base | 308M | no disponible | 0,660 | 0,703 | 0,857 | Apache-2.0 | HF |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | 278M | no disponible | 0,700 | 0,533 | 0,772 | sin especificar | HF |
| nlptown/bert-base-multilingual-uncased-sentiment | 167M | no disponible | 0,390 | 0,645 | 0,683 | MIT | HF |
| clapAI/modernBERT-base-multilingual-sentiment | 150M | no disponible | 0,784 | 0,775 | 0,653 | Apache-2.0 | HF |

La comparativa muestra que este modelo es competitivo en el benchmark MTEB de 29 idiomas (0,822), solo por detras de su version base y del LLM docente, y equilibrado en resenas y tuits. Los modelos de cardiffnlp lideran en tuits pero caen en resenas y en MTEB; clapAI obtiene mejores cifras en tuits y Amazon, aunque el autor advierte de posible contaminacion con los splits de train de esos benchmarks. nlptown, pese a su licencia MIT, es claramente inferior en tuits y MTEB.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea en textos ironicos, sarcasticos o con negaciones complejas.
- Sesgos potenciales heredados de fineweb/fineweb-2 y de las etiquetas del LLM docente; no se documenta una auditoria de sesgos por idioma ni por dominio.
- Idiomas de bajos recursos (cy, eu, mt, ug) tienen menor cobertura de datos y, en MTEB, algunos estan evaluados con traducciones automaticas, lo que limita la fiabilidad de las cifras.
- La clase neutral absorbe opiniones mixtas y hechos, lo que puede no ser deseable si se necesita una polaridad estrictamente binaria.
- La longitud de contexto no se documenta en la informacion disponible; textos muy largos pueden truncarse.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets base (fineweb-2) si se redistribuye el modelo o se alega procedencia de datos.
- El checkpoint int8 mantiene la etiqueta en el 99,3% de 430 textos de benchmark, pero existe una tasa residual de discrepancia frente a fp32.
- No es un modelo generativo: no soporta tool calling, agentes, vision ni audio; usarlo para tareas fuera de clasificacion producira resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-sentiment-small
- Version base (308M): https://huggingface.co/Horizon-Labs/multilingual-sentiment-base
- Modelo de estrellas de resenas: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-sentiment
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de tuits: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
- Dataset MTEB: https://huggingface.co/datasets/mteb/multilingual-sentiment-classification
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- cardiffnlp/twitter-xlm-roberta-base-sentiment: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment
- cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual: https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual
- lxyuan/distilbert-base-multilingual-cased-sentiments-student: https://huggingface.co/lxyuan/distilbert-base-multilingual-cased-sentiments-student
- nlptown/bert-base-multilingual-uncased-sentiment: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- tabularisai/multilingual-sentiment-analysis: https://huggingface.co/tabularisai/multilingual-sentiment-analysis
- clapAI/modernBERT-base-multilingual-sentiment: https://huggingface.co/clapAI/modernBERT-base-multilingual-sentiment
