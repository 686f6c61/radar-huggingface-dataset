# Horizon-Labs/multilingual-review-stars-small

## Resumen

multilingual-review-stars-small es un modelo de clasificación de texto desarrollado por Horizon-Labs que predice la puntuación en estrellas (1 a 5) de reseñas de productos, hoteles, restaurantes, aplicaciones, libros o películas en aproximadamente 35 idiomas. Se construye sobre el encoder jhu-clsp/mmBERT-small, un transformer de tipo ModernBERT con 140,6 millones de parámetros, y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones.

El modelo resuelve un problema concreto: sustituir a nlptown/bert-base-multilingual-uncased-sentiment sin cambios en el código, ya que emplea las mismas etiquetas ("1 star" a "5 stars"). Su principal ventaja es la cobertura lingüística ampliada (incluye japonés, chino, árabe, polaco o turco, entre otros) y una ventana de contexto de 8.000 tokens, muy superior a los 512 tokens habituales en este tipo de clasificadores.

Es relevante porque ofrece una alternativa con licencia permisiva y mejor rendimiento medio en idiomas fuera del ámbito de entrenamiento del modelo de referencia, con artefactos ONNX incluidos para despliegue en producción y compatibilidad con text-embeddings-inference. El modelo base mmBERT-small está entrenado sobre FineWeb-2 y FineWeb.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), clasificación de secuencias |
| Parametros totales | 140.643.461 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (8k) |
| Tipos de cuantizacion | ONNX fp32 incluido; se menciona una versión int8 descartada por pérdida de precisión (no incluida) |
| Idiomas soportados | ~35 idiomas: en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (variante mmBERT-small de la Universidad Johns Hopkins) adaptado a clasificación de sentimiento con cinco clases ordinales. La cabeza de clasificación produce una distribución de probabilidad sobre las cinco etiquetas de estrellas, lo que permite calcular tanto la etiqueta más probable como una puntuación esperada ponderada por probabilidad (media ponderada), útil para agregados y paneles de control. El contexto de 8.000 tokens permite procesar reseñas largas sin truncamiento agresivo.

El entrenamiento se realizó sobre líneas de texto con apariencia de reseña extraídas de páginas web en FineWeb-2 (y FineWeb), lo que aporta diversidad lingüística y de dominio. La model card menciona que se usó un modelo profesor (Qwen/Qwen3.8-27B) con prompting para generar señales de supervisión, aunque no se detalla el volumen exacto de tokens ni la composición completa del dataset. Los conjuntos de evaluación (Amazon, Yelp, Allegro, LABR) se mantuvieron fuera del entrenamiento y de la selección de checkpoints. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador de este tamaño.

## Capacidades

- Clasificación de reseñas en cinco niveles de estrellas (1 a 5) con etiquetas compatibles con nlptown.
- Cálculo de puntuación esperada (media ponderada por probabilidad) para métricas agregadas.
- Cobertura multilingüe de aproximadamente 35 idiomas, incluidos no latinos (japonés, chino, coreano, árabe, hebreo, hindi, tailandés).
- Procesamiento de textos largos gracias a la ventana de 8.000 tokens.
- Compatibilidad con el pipeline text-classification de transformers y con transformers.js (cargando con dtype fp32).
- Exportación ONNX para inferencia optimizada.
- No soporta tool calling, agentes, visión ni audio: es un clasificador puro, no un modelo generativo.

## Casos de uso

- Moderación y análisis de opiniones en marketplaces: clasificar automáticamente reseñas de producto en estrellas para detectar discrepancias entre la nota declarada y el sentimiento real del texto, usando la puntuación esperada como señal de alerta.
- Paneles de reputación multilingües: agregar la puntuación esperada de reseñas de hoteles o restaurantes en decenas de idiomas para construir índices de satisfacción comparables entre mercados.
- Enrutamiento de atención al cliente: priorizar tickets o reseñas con una o dos estrellas predichas para que el equipo de soporte los atienda antes, aprovechando el contexto de 8k tokens para reseñas extensas.
- Análisis de opiniones de aplicaciones móviles: procesar comentarios de App Store y Google Play en varios idiomas y agrupar por valoración estimada para detectar regresiones tras un lanzamiento.
- Investigación de mercado y estudios de sentimiento: sustituir clasificadores binarios por una escala ordinal de cinco niveles que capture matices (reseñas mixtas de tres estrellas) en encuestas abiertas.
- Procesamiento por lotes en pipelines de datos: integrar el modelo ONNX en un job de etiquetado masivo de reseñas históricas para enriquecer un data warehouse, con inferencia en CPU o GPU según volumen.
- Filtrado de reseñas falsas o infladas: comparar la estrella declarada por el usuario con la predicha por el modelo; una divergencia grande puede indicar manipulación o texto copiado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre nueve conjuntos públicos con valoración real (exact accuracy, within one star y MAE en estrellas):

| Modelo | Parametros | Licencia | Exact accuracy | Within one star | MAE global | MAE 5 sets fuera de nlptown | MAE Amazon en/de/es/fr |
|---|---|---|---|---|---|---|---|
| Este modelo (small) | 140M | Apache-2.0 | 0,510 | 0,866 | 0,641 | 0,695 | 0,573 |
| multilingual-review-stars-base | 307M | Apache-2.0 | 0,537 | 0,884 | 0,592 | 0,634 | 0,541 |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | MIT | 0,503 | 0,865 | 0,716 | 0,897 | 0,490 |
| LiYuan/amazon-review-sentiment-analysis | 168M | Apache-2.0 | 0,482 | 0,802 | 0,747 | 0,910 | 0,544 |
| tabularisai/multilingual-sentiment-analysis | 135M | CC-BY-NC-4.0 | 0,357 | 0,816 | 0,877 | 0,940 | 0,799 |
| Qwen/Qwen3.8-27B (profesor, con prompting) | 27B | Apache-2.0 | 0,561 | 0,897 | 0,558 | 0,593 | 0,514 |

Desglose por conjunto (este modelo frente a nlptown):

| Conjunto | n | Exact | Within one | MAE | nlptown exact | nlptown MAE |
|---|---|---|---|---|---|---|
| Amazon inglés | 5000 | 0,559 | 0,892 | 0,556 | 0,635 | 0,475 |
| Amazon alemán | 5000 | 0,565 | 0,904 | 0,530 | 0,643 | 0,458 |
| Amazon español | 5000 | 0,507 | 0,879 | 0,598 | 0,596 | 0,513 |
| Amazon francés | 5000 | 0,510 | 0,871 | 0,606 | 0,592 | 0,514 |
| Amazon japonés | 5000 | 0,515 | 0,876 | 0,595 | 0,383 | 0,948 |
| Amazon chino | 5000 | 0,470 | 0,815 | 0,730 | 0,386 | 0,942 |
| Yelp inglés | 5000 | 0,559 | 0,941 | 0,513 | 0,574 | 0,583 |
| Allegro polaco | 1006 | 0,531 | 0,899 | 0,657 | 0,386 | 0,946 |
| LABR árabe | 2935 | 0,370 | 0,715 | 0,981 | 0,328 | 1,067 |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp32 (140M parámetros), alrededor de 300-400 MB en fp16; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; también funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe holgadamente en GPU consumer, incluso en tarjetas integradas o en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, text-embeddings-inference, transformers.js; también es compatible con endpoints de Hugging Face.
- Latencia y throughput: no se publican cifras concretas; con 140M parámetros y contexto corto se espera un throughput alto (miles de reseñas por segundo en GPU), aunque no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (MAE global) | Disponibilidad |
|---|---|---|---|---|---|
| multilingual-review-stars-small | 140M | 8k | Apache-2.0 | 0,641 | Hugging Face, ONNX |
| multilingual-review-stars-base | 307M | 8k | Apache-2.0 | 0,592 | Hugging Face |
| nlptown/bert-base-multilingual-uncased-sentiment | 168M | 512 | MIT | 0,716 | Hugging Face |
| LiYuan/amazon-review-sentiment-analysis | 168M | 512 | Apache-2.0 | 0,747 | Hugging Face |
| tabularisai/multilingual-sentiment-analysis | 135M | 512 | CC-BY-NC-4.0 | 0,877 | Hugging Face |

Frente a nlptown, este modelo mejora el MAE global y en idiomas fuera del entrenamiento original, pero es peor en los conjuntos Amazon en/de/es/fr (0,573 frente a 0,490), probablemente porque nlptown se entrenó con datos de ese dominio. La versión base ofrece mejor precisión a cambio del doble de parámetros.

## Limitaciones y advertencias

- La precisión exacta es moderada (0,510): aproximadamente la mitad de las reseñas reciben la estrella correcta; el uso de la puntuación esperada es más fiable para agregados.
- Rendimiento inferior a nlptown en reseñas de Amazon en inglés, alemán, español y francés, dominios probablemente presentes en el entrenamiento de nlptown.
- El conjunto LABR en árabe muestra un MAE alto (0,981), lo que indica dificultad con reseñas de libros en ese idioma.
- Solo se incluye el modelo ONNX fp32; la cuantización int8 se descartó porque cambiaba la etiqueta top en más de un 1% de las reseñas de referencia.
- Riesgo de sesgo derivado del entrenamiento sobre texto web (FineWeb-2), con posible sobrerrepresentación de ciertos dominios y estilos.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero los conjuntos de evaluación (Yelp, Amazon) tienen sus propias condiciones que afectan solo a la evaluación, no al modelo.
- No se documenta el volumen exacto de datos de entrenamiento ni la composición lingüística detallada, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-review-stars-small
- Versión base: https://huggingface.co/Horizon-Labs/multilingual-review-stars-base
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/multilingual-review-stars
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo de referencia nlptown: https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Amazon Reviews Classification (MTEB): https://huggingface.co/datasets/mteb/AmazonReviewsClassification
- Dataset Yelp Review Full: https://huggingface.co/datasets/Yelp/yelp_review_full
- Dataset Allegro Reviews (KLEJ): https://huggingface.co/datasets/allegro/klej-allegro-reviews
- Dataset LABR: https://huggingface.co/datasets/mohamedadaly/labr
