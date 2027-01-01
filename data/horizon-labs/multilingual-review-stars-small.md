# Horizon-Labs/multilingual-review-stars-small

## Resumen

Multilingual-review-stars-small es un modelo de clasificacion de texto desarrollado por Horizon-Labs que predice la puntuacion por estrellas (de 1 a 5) de resenas de productos, hoteles, restaurantes, aplicaciones, libros o peliculas en aproximadamente 35 idiomas. Se construye sobre el encoder jhu-clsp/mmBERT-small, con 140.643.461 parametros y una ventana de contexto de 8.000 tokens, e incluye pesos en formato ONNX ademas de safetensors.

El modelo resuelve un problema muy concreto en analitica de opinion: convertir texto libre multilingue en una puntuacion ordinal comparable entre idiomas. Sus etiquetas (`1 star` a `5 stars`) coinciden con las de nlptown/bert-base-multilingual-uncased-sentiment, por lo que puede sustituir a ese modelo sin cambios de codigo. Frente a el, mejora el error absoluto medio en conjuntos fuera de los idiomas de entrenamiento de nlptown (0,695 frente a 0,897), aunque queda por detras en los cuatro conjuntos de Amazon en ingles, aleman, espanol y frances (0,573 frente a 0,490).

Es relevante ahora porque ofrece una alternativa Apache-2.0 a un modelo ampliamente usado pero con licencia MIT y menor cobertura de idiomas, incorpora contexto largo (8k tokens) y publica una evaluacion detallada en nueve conjuntos con puntuaciones reales. Existe tambien una version mayor, multilingual-review-stars-base, de 307M parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | 140.643.461 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | FP32 (ONNX incluido); el autor indica que la version int8 degrada la etiqueta top en mas del 1 % de las resenas de su benchmark |
| Idiomas soportados | ~35: en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (solo fp32) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder ModernBERT (mmBERT-small de jhu-clsp), una arquitectura tipo transformer con atencion bidireccional optimizada para secuencias largas y de despliegue eficiente. La cabeza de clasificacion emite cinco clases correspondientes a las puntuaciones de 1 a 5 estrellas. El contexto de 8.000 tokens permite procesar resenas completas sin truncar, algo poco habitual en clasificadores de sentimiento de este tamano.

Los datos de entrenamiento provienen de lineas con estructura de resena extraidas de paginas web de FineWeb-2 y FineWeb. El autor menciona un profesor de destilacion, Qwen/Qwen3.8-27B, evaluado con prompting como referencia en la tabla comparativa. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion por idioma del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador de este tipo no serian el mecanismo habitual). Tampoco se especifica si el entrenamiento fue supervisado sobre puntuaciones reales, destilacion o una combinacion de ambas. El umbral de calidad de la release se fijo antes del entrenamiento: una MAE media al menos 0,05 por debajo de nlptown y una exactitud no inferior.

## Capacidades

- Clasificacion de resenas en cinco estrellas (etiquetas `1 star` a `5 stars`).
- Calculo de puntuacion esperada como media ponderada por probabilidad, util para agregados y paneles de control.
- Clasificacion multilingue en aproximadamente 35 idiomas, con escrituras latina, cirilica, arabe, hebrea, devanagari, etiope, china, japonesa, coreana, tailandesa y vietnamita.
- Procesamiento de textos de hasta 8.000 tokens, adecuado para resenas largas.
- Compatible con la API de `transformers`, con text-embeddings-inference y con endpoints compatibles del Hub.
- Exportacion a ONNX para inferencia fuera de Python.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo puramente discriminativo.

## Casos de uso

- Analitica de opinion multilingue en comercio electronico: agregar resenas de clientes en decenas de idiomas en una metrica unica de estrellas esperada, aprovechando la ventana de 8.000 tokens para no truncar resenas extensas.
- Monitorizacion de reputacion hotelera: procesar resenas de plataformas de viaje en espanol, frances, aleman, japones o arabe y generar alertas cuando la estrella esperada cae por debajo de un umbral por establecimiento.
- Moderacion y triaje de resenas en marketplaces: usar la etiqueta top para enrutar resenas negativas (1-2 estrellas) a equipos de atencion al cliente antes de que se publiquen.
- Sustitucion directa de nlptown/bert-base-multilingual-uncased-sentiment: al compartir etiquetas y firma de pipeline, basta cambiar el identificador del modelo en el codigo existente para ganar cobertura en japones, chino, polaco y arabe.
- Analisis de opinion de aplicaciones moviles: puntuar resenas de tiendas de aplicaciones en varios idiomas y correlacionar la estrella estimada con versiones publicadas para detectar regresiones tras un lanzamiento.
- Investigacion en procesamiento de lenguaje natural multilingue: emplear el modelo como baseline con licencia Apache-2.0 en estudios comparativos sobre sentimiento ordinal, dado que la evaluacion publicada cubre nueve conjuntos y cuatro familias de datasets.
- Enrutado de encuestas y formularios abiertos: convertir comentarios de texto libre en una puntuacion numerica para paneles de direccion, usando la media ponderada en lugar de la etiqueta top para reducir el efecto de la varianza.

## Benchmarks y rendimiento

Evaluacion en nueve conjuntos publicos de resenas con estrellas reales, ninguno usado en entrenamiento ni en seleccion de checkpoints. Exact accuracy = la etiqueta top coincide con la puntuacion real; within one star = error de como maximo una estrella; MAE = diferencia absoluta media entre la puntuacion esperada y la real.

| Modelo | Parametros | Licencia | Exact accuracy | Within one star | MAE global | MAE 5 conjuntos fuera de nlptown | MAE Amazon en/de/es/fr |
|---|---|---|---|---|---|---|---|
| Este modelo (small) | 140M | Apache-2.0 | 0,510 | 0,866 | 0,641 | 0,695 | 0,573 |
| multilingual-review-stars-base | 307M | Apache-2.0 | 0,537 | 0,884 | 0,592 | 0,634 | 0,541 |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | MIT | 0,503 | 0,865 | 0,716 | 0,897 | 0,490 |
| LiYuan/amazon-review-sentiment-analysis | 168M | Apache-2.0 | 0,482 | 0,802 | 0,747 | 0,910 | 0,544 |
| tabularisai/multilingual-sentiment-analysis | 135M | CC-BY-NC-4.0 | 0,357 | 0,816 | 0,877 | 0,940 | 0,799 |
| Qwen/Qwen3.8-27B (profesor, con prompting) | 27B | Apache-2.0 | 0,561 | 0,897 | 0,558 | 0,593 | 0,514 |

Detalle por conjunto (n = numero de resenas):

| Conjunto | n | Este: exact | Este: within one | Este: MAE | nlptown: exact | nlptown: within one | nlptown: MAE |
|---|---|---|---|---|---|---|---|
| Amazon (ingles) | 5000 | 0,559 | 0,892 | 0,556 | 0,635 | 0,945 | 0,475 |
| Amazon (aleman) | 5000 | 0,565 | 0,904 | 0,530 | 0,643 | 0,958 | 0,458 |
| Amazon (espanol) | 5000 | 0,507 | 0,879 | 0,598 | 0,596 | 0,950 | 0,513 |
| Amazon (frances) | 5000 | 0,510 | 0,871 | 0,606 | 0,592 | 0,950 | 0,514 |
| Amazon (japones) | 5000 | 0,515 | 0,876 | 0,595 | 0,383 | 0,769 | 0,948 |
| Amazon (chino) | 5000 | 0,470 | 0,815 | 0,730 | 0,386 | 0,753 | 0,942 |
| Yelp (ingles) | 5000 | 0,559 | 0,941 | 0,513 | 0,574 | 0,934 | 0,583 |
| Allegro (polaco) | 1006 | 0,531 | 0,899 | 0,657 | 0,386 | 0,820 | 0,946 |
| LABR resenas de libros (arabe) | 2935 | 0,370 | 0,715 | 0,981 | 0,328 | 0,709 | 1,067 |

Las cifras de este modelo corresponden a la semilla publicada; la media de dos semillas para la version small es exactitud 0,513, within one 0,867 y MAE 0,636. Los conjuntos provienen de mteb/AmazonReviewsClassification (test), Yelp/yelp_review_full (5000 estratificadas), allegro/klej-allegro-reviews (test) y mohamedadaly/labr (test). El codigo de evaluacion esta en `code/stars/eval_stars.py`.

## Requisitos de hardware

- Inferencia en FP32: 140M parametros ocupan aproximadamente 0,56 GB en pesos; con activaciones y overhead de runtime, el consumo se situa en torno a 1-2 GB de VRAM.
- GPU recomendadas para servidores: cualquier GPU con 4 GB o mas, como T4, L4, A10G, A100 o H100; el modelo es pequeno y lo habitual sera agrupar peticiones (batching) para saturar la GPU.
- GPU de consumo: cabe sin dificultad en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; tambien puede ejecutarse en CPU con un rendimiento razonable para volumenes moderados.
- Ping de memoria: no aplica, porque no hay variante int8 publicada; el autor solo distribuye ONNX en fp32.
- Despliegue: `transformers` (pipeline `text-classification`), text-embeddings-inference, endpoints compatibles del Hub y ONNX Runtime; la model card indica que en transformers.js se cargue con `{ dtype: "fp32" }`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Criterio | Multilingual-review-stars-small | nlptown/bert-base-multilingual-uncased-sentiment | multilingual-review-stars-base | tabularisai/multilingual-sentiment-analysis |
|---|---|---|---|---|
| Parametros | 140M | 168M | 307M | 135M |
| Contexto | 8.000 tokens | no disponible | no disponible en la informacion | no disponible |
| Idiomas | ~35 | principalmente en, nl, de, fr, es, it | ~35 | multilingue, sin detalle |
| MAE global | 0,641 | 0,716 | 0,592 | 0,877 |
| MAE en 5 conjuntos fuera del dominio de nlptown | 0,695 | 0,897 | 0,634 | 0,940 |
| MAE en Amazon en/de/es/fr | 0,573 | 0,490 | 0,541 | 0,799 |
| Licencia | Apache-2.0 | MIT | Apache-2.0 | CC-BY-NC-4.0 |
| Formato | safetensors + ONNX | transformers | transformers | transformers |

Frente al profesor de destilacion Qwen/Qwen3.8-27B con prompting (MAE 0,558 global), este modelo queda por debajo en precision pero con 140M parametros frente a 27B, lo que reduce dos ordenes de magnitud el coste de inferencia.

## Limitaciones y advertencias

- Exactitud limitada: solo un 51,0 % de acierto exacto y un 86,6 % dentro de una estrella; para decisiones individuales conviene revisar los casos con distribucion de probabilidad plana.
- El modelo es menos preciso que nlptown en resenas de Amazon en ingles, aleman, espanol y frances (MAE 0,573 frente a 0,490), precisamente los idiomas cubiertos por el entrenamiento de nlptown.
- Rendimiento notablemente inferior en arabe (MAE 0,981) y en chino (0,730) sobre los conjuntos evaluados.
- Solo clasifica estrellas; no genera explicaciones ni distingue motivaciones dentro de una misma puntuacion (por ejemplo, logistica frente a calidad del producto).
- No se publican datos sobre sesgos por dominio, cultura o idioma; la evaluacion se limita a resenas de Amazon, Yelp, Allegro y libros en arabe.
- La version cuantizada a int8 no se distribuye porque degrada la etiqueta top en mas del 1 % de las resenas del benchmark; si se requiere reducir huella de memoria, habra que reevaluar el impacto.
- El uso comercial esta permitido por la licencia Apache-2.0, pero los conjuntos de evaluacion (Amazon, Yelp, Allegro, LABR) tienen sus propias condiciones de uso y no deben reutilizarse fuera de su licencia.
- No se documenta el numero exacto de tokens de entrenamiento ni la procedencia de las etiquetas de supervision, lo que dificulta auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-review-stars-small
- Version base: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-review-stars
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Alternativa con compatibilidad de etiquetas: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Conjunto de evaluacion AmazonReviewsClassification: https://huggingface.co/datasets/mteb/AmazonReviewsClassification
- Conjunto de evaluacion Yelp Review Full: https://huggingface.co/datasets/Yelp/yelp_review_full
- Conjunto de evaluacion Allegro Reviews: https://huggingface.co/datasets/allegro/klej-allegro-reviews
- Conjunto de evaluacion LABR: https://huggingface.co/datasets/mohamedadaly/labr
