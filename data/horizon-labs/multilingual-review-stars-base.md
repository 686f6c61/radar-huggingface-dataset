# Horizon-Labs/multilingual-review-stars-base

## Resumen

Horizon-Labs/multilingual-review-stars-base es un modelo de clasificacion de texto (encoder) que predice la puntuacion en estrellas (1 a 5) de resenas de productos, hoteles, restaurantes, aplicaciones, libros o peliculas en aproximadamente 35 idiomas. Lo desarrolla Horizon-Labs sobre el encoder multilingue jhu-clsp/mmBERT-base, con 307,5 millones de parametros y una ventana de contexto de 8.000 tokens.

Su utilidad practica radica en que sirve como sustituto directo de nlptown/bert-base-multilingual-uncased-sentiment sin cambios de codigo, ya que emplea las mismas etiquetas (`1 star` a `5 stars`), pero con licencia Apache-2.0, mayor contexto y mejor cobertura de idiomas no europeos como japones, chino, arabe o polaco. Incluye pesos en safetensors y una variante ONNX cuantizada int8 de 641 MB.

Es relevante ahora porque permite reemplazar un clasificador con licencia MIT y sesgo hacia resenas de productos en seis idiomas por uno con licencia permisiva y evaluacion publica en nueve conjuntos de datos, con mejor MAE global (0,592 frente a 0,716) a costa de menor precision en los conjuntos de Amazon en idiomas que probablemente formaban parte del entrenamiento de nlptown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT) |
| Parametros totales | 307.534.085 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | ONNX int8 (model_quantized.onnx, 641 MB) y fp32 |
| Idiomas soportados | ~35 idiomas: en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id y multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia mmBERT (base de jhu-clsp/mmBERT-base), es decir, un transformer bidireccional de solo encoder con soporte de contexto extendido hasta 8.000 tokens y 307 millones de parametros. Se utiliza para clasificacion de secuencias con cinco etiquetas de salida correspondientes a las puntuaciones de 1 a 5 estrellas, incluyendo una cabeza de clasificacion que devuelve probabilidades por clase.

El texto de entrenamiento procede de lineas con apariencia de resena extraidas de paginas web de los corpus FineWeb-2 y FineWeb. La model card menciona un modelo profesor Qwen/Qwen3.8-27B usado con prompting en la evaluacion comparativa, lo que apunta a una supervision generada por modelo (destilacion o etiquetado con LLM), aunque los detalles completos del pipeline de entrenamiento no se especifican en la informacion disponible. Se realizo una seleccion de checkpoint previa al lanzamiento con un criterio fijado de antemano: MAE medio al menos 0,05 por debajo del de nlptown y precision exacta no inferior.

## Capacidades

- Prediccion de la puntuacion de 1 a 5 estrellas de resenas en texto libre, con distribucion de probabilidad por estrella.
- Calculo de una puntuacion esperada (media ponderada por probabilidad) adecuada para agregados y paneles de control.
- Clasificacion de sentimiento derivada de la estrella predicha.
- Cobertura multilingue de aproximadamente 35 idiomas, incluidos idiomas con alfabetos no latinos (arabe, hebreo, hindi, bengali, chino, japones, coreano, tailandes) y turco, ruso, ucraniano y tataro.
- Contexto largo de 8.000 tokens para resenas extensas o hilos de comentarios.
- Compatibilidad con la API de `pipeline` de transformers y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de tool calling, generacion de texto, capacidades de vision ni modo de razonamiento: es un clasificador puro.

## Casos de uso

- Monitorizacion de reputacion en comercio electronico: procesar resenas de clientes en decenas de idiomas y calcular la estrella esperada por producto y periodo, usando el modelo como servidor de inferencia con ONNX int8 para alto rendimiento.
- Analitica de la experiencia del cliente en cadenas hoteleras: clasificar resenas de plataformas de viaje en japones, chino, arabe o polaco, donde modelos alternativos pierden mas de 0,9 puntos de MAE.
- Enrutado de tickets de soporte: priorizar automaticamente las quejas con predicion de 1 o 2 estrellas para escalado a agentes senior, empleando la etiqueta top como decision por resena.
- Deteccion de fraude o manipulado de resenas: identificar comentarios cuyo texto sugiere una valoracion muy distinta de la estrella declarada, comparando la prediccion esperada con la nota dada por el usuario.
- Clasificacion de resenas de aplicaciones moviles en la tienda: integrar el modelo en un pipeline de ingesta que etiquete cada resena nueva en funcion de su idioma, sin necesidad de detectar el idioma antes.
- Analisis de libros y peliculas: resenas largas de sitios como LABR o Goodreads gracias a la ventana de 8.000 tokens, para informes editoriales de sentimiento por titulo.
- Etiquetado de datos para entrenar modelos propios: generar pseudoetiquetas de estrella sobre corpus web multilingues con la variante fp32 y filtrar por confianza.
- Monitorizacion de mercado en plataformas polacas (Allegro) o japonesas (Amazon JP), donde el modelo supera a nlptown con MAE de 0,545 frente a 0,946 en polaco y 0,555 frente a 0,948 en japones.

## Benchmarks y rendimiento

Evaluacion en nueve conjuntos publicos con estrellas reales, ninguno usado en entrenamiento ni en la seleccion de checkpoints. Precision exacta = la etiqueta top coincide con la nota; dentro de una estrella = desviacion maxima de uno; MAE = error absoluto medio de la estrella esperada.

| Modelo | Parametros | Licencia | Exacta | Dentro de una | MAE | MAE en 5 conjuntos fuera de nlptown | MAE en Amazon en/de/es/fr |
|---|---|---|---|---|---|---|---|
| Este modelo (base) | 307M | Apache-2.0 | 0,537 | 0,884 | 0,592 | 0,634 | 0,541 |
| multilingual-review-stars-small | 140M | Apache-2.0 | 0,510 | 0,866 | 0,641 | 0,695 | 0,573 |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | MIT | 0,503 | 0,865 | 0,716 | 0,897 | 0,490 |
| LiYuan/amazon-review-sentiment-analysis | 168M | Apache-2.0 | 0,482 | 0,802 | 0,747 | 0,910 | 0,544 |
| tabularisai/multilingual-sentiment-analysis | 135M | CC-BY-NC-4.0 | 0,357 | 0,816 | 0,877 | 0,940 | 0,799 |
| Qwen/Qwen3.8-27B (profesor, con prompting) | 27B | Apache-2.0 | 0,561 | 0,897 | 0,558 | 0,593 | 0,514 |

Desglose por conjunto:

| Conjunto | n | Este modelo: exacta | Dentro de una | MAE | nlptown: exacta | Dentro de una | MAE |
|---|---|---|---|---|---|---|---|
| Amazon (ingles) | 5000 | 0,593 | 0,908 | 0,516 | 0,635 | 0,945 | 0,475 |
| Amazon (aleman) | 5000 | 0,583 | 0,915 | 0,508 | 0,643 | 0,958 | 0,458 |
| Amazon (espanol) | 5000 | 0,536 | 0,896 | 0,559 | 0,596 | 0,950 | 0,513 |
| Amazon (frances) | 5000 | 0,518 | 0,883 | 0,582 | 0,592 | 0,950 | 0,514 |
| Amazon (japones) | 5000 | 0,546 | 0,898 | 0,555 | 0,383 | 0,769 | 0,948 |
| Amazon (chino) | 5000 | 0,483 | 0,824 | 0,709 | 0,386 | 0,753 | 0,942 |
| Yelp (ingles) | 5000 | 0,587 | 0,954 | 0,476 | 0,574 | 0,934 | 0,583 |
| Allegro (polaco) | 1006 | 0,585 | 0,922 | 0,545 | 0,386 | 0,820 | 0,946 |
| LABR resenas de libros (arabe) | 2935 | 0,404 | 0,751 | 0,882 | 0,328 | 0,709 | 1,067 |

Las cifras publicadas corresponden a la semilla liberada; la media de dos semillas para el modelo base es exacta 0,536, dentro de una 0,882 y MAE 0,594. La variante ONNX int8 mantiene la etiqueta top del modelo fp32 en el 99,6 % de 450 resenas de benchmark.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,65 GB con ONNX int8 (embeddings int8), alrededor de 1,3 GB en fp16 y unos 2,5 GB en fp32 para pesos y activaciones con batches moderados.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es mas que suficiente; en entornos de servidor, A100, H100 o L4 ejecutan el modelo con gran margen y permiten batches grandes.
- Cabe en GPU consumer sin problemas, incluso en GPUs de 4-8 GB, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: transformers (`pipeline("text-classification")`), ONNX Runtime, Text Embeddings Inference (compatible segun los tags del repositorio), servidores de inferencia compatibles con endpoints. No hay pesos GGUF publicados en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; el repo pesa 3,1 GB y la variante int8 de 641 MB esta pensada para reducir coste de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE (9 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-review-stars-base | 307M | 8.000 tokens | 0,592 | Apache-2.0 | Hugging Face, ONNX incluido |
| Horizon-Labs/multilingual-review-stars-small | 140M | no disponible | 0,641 | Apache-2.0 | Hugging Face |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | no disponible | 0,716 | MIT | Hugging Face |
| LiYuan/amazon-review-sentiment-analysis | 168M | no disponible | 0,747 | Apache-2.0 | Hugging Face |
| tabularisai/multilingual-sentiment-analysis | 135M | no disponible | 0,877 | CC-BY-NC-4.0 | Hugging Face |

Frente a nlptown, el modelo de Horizon-Labs gana en MAE global y en idiomas no cubiertos por el entrenamiento de nlptown (japones, chino, polaco, arabe), pero pierde en los conjuntos de Amazon en ingles, aleman, espanol y frances, donde nlptown obtiene un MAE de 0,490 frente a 0,541. Frente a Qwen3.8-27B con prompting, el encoder de 307M queda a 0,034 puntos de MAE con un coste de inferencia muy inferior.

## Limitaciones y advertencias

- Riesgo de alucinacion bajo en el sentido generativo (no genera texto), pero la prediccion de estrella puede ser incorrecta en resenas ambiguas, sarcasticas o mixtas; la precision exacta global es del 53,7 %.
- Menor rendimiento que nlptown en resenas de Amazon en ingles, aleman, espanol y frances, donde probablemente nlptown fue entrenado; si el dominio principal son esos conjuntos, conviene evaluar ambos modelos con datos propios.
- El MAE en resenas de libros en arabe (LABR) es de 0,882, el peor resultado del desglose, lo que indica margen de mejora en dominios literarios y en arabe.
- El entrenamiento usa texto de FineWeb-2 y FineWeb, por lo que puede heredar sesgos de genero, culturales o de dominio presentes en la web; no se documentan analisis de sesgo especificos.
- La salida es una distribucion de 5 clases; el uso de la etiqueta top para decisiones individuales y de la media ponderada para agregados es una recomendacion del autor: usarla al reves empeora la utilidad practica.
- Licencia Apache-2.0 permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- La cuantizacion ONNX int8 se evaluo en 450 resenas y conserva la etiqueta top en el 99,6 % de los casos; validar en el dominio propio antes de sustituir fp32.
- El modelo no acepta instrucciones ni prompts: es un clasificador cerrado de 5 clases, no un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Version small: https://huggingface.co/Horizon-Labs/multilingual-review-stars-small
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/multilingual-review-stars
- Alternativa sustituida: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Modelo profesor: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Conjunto AmazonReviewsClassification: https://huggingface.co/datasets/mteb/AmazonReviewsClassification
- Conjunto Yelp Review Full: https://huggingface.co/datasets/Yelp/yelp_review_full
- Conjunto Allegro Reviews: https://huggingface.co/datasets/allegro/klej-allegro-reviews
- Conjunto LABR: https://huggingface.co/datasets/mohamedadaly/labr
