# dileepmali06/tonelens-muril-hinglish-sentiment-v3

## Resumen

ToneLens MuRIL v3 es un modelo de clasificación de sentimiento en tres clases (negativa, neutra y positiva) especializado en texto Hinglish, es decir, mezclas de hindi y inglés habituales en redes sociales y comentarios de vídeo. Lo desarrolla el usuario dileepmali06 y se publica en Hugging Face bajo licencia Apache 2.0. Es un fine-tuning de dileepmali06/tonelens-muril-hinglish-sentiment-v2, que a su vez parte de una arquitectura BERT/MuRIL de tipo encoder.

La versión v3 amplía los datos de entrenamiento de la v2 con comentarios de YouTube en Hinglish (shae2977, CC-BY-4.0), los conjuntos DynaSent rondas 1 y 2 (CC BY 4.0) y un pequeño conjunto de frases plantilla sobre elogios y quejas con "nahi"/"not". El resultado es una mejora notable en los conjuntos de test nuevos (F1 de 51,7 a 69,3, +17,6 puntos), especialmente en DynaSent r1 (+20,0 F1) y en comentarios de YouTube en Hinglish (+14,7 F1), a costa de ligeras caídas en algunos conjuntos en hindi romanizado.

El modelo tiene 237.558.531 parámetros, un repositorio de 1,0 GB en formato safetensors y está etiquetado para los idiomas hindi e inglés. Su relevancia actual radica en cubrir el hueco de análisis de opinión en código mezclado hindi-inglés, un registro muy frecuente en plataformas de vídeo y comercio electrónico de India que los modelos monolingües suelen tratar mal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder, base MuRIL) |
| Parametros totales | 237.558.531 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi, en (incluye texto Hinglish y hindi romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, construido sobre MuRIL (Multilingual Representations for Indian Languages), con una cabeza de clasificación de secuencia para tres etiquetas: negative, neutral y positive. Con 237,5 millones de parámetros, corresponde a un tamaño base de MuRIL, no a un modelo generativo ni a una arquitectura MoE.

El entrenamiento parte del checkpoint v2 (dileepmali06/tonelens-muril-hinglish-sentiment-v2) y añade datos de tres fuentes: comentarios de YouTube en Hinglish del conjunto shae2977 (CC-BY-4.0), DynaSent rondas 1 y 2 (CC BY 4.0) y un conjunto reducido de frases plantilla sobre elogios y quejas con "nahi"/"not". No se documentan en la información disponible el número total de tokens, la composición exacta del dataset, ni si hubo entrenamiento con RLHF o DPO (poco habitual en un clasificador). Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal; se trata de un fine-tuning estándar de clasificación.

## Capacidades

- Clasificación de sentimiento en tres clases: negativa, neutra y positiva.
- Procesamiento de texto Hinglish (mezcla hindi-inglés) y de hindi romanizado.
- Manejo de negación en contextos de elogio y queja, reforzado con frases plantilla con "nahi"/"not" (mejora de +9,6 F1 en el conjunto negation_challenge).
- Clasificación de comentarios de YouTube, reseñas de productos y reseñas de películas en hindi, inglés y romanizado.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente discriminativo de clasificación.

## Casos de uso

- Moderación y análisis de comentarios en YouTube: el modelo clasifica automáticamente el sentimiento de comentarios en Hinglish, un registro muy frecuente en canales indios; en el conjunto youtube_hinglish alcanza 63,3 de accuracy y 62,1 de F1, frente a 47,3/47,4 de la v2.
- Análisis de reseñas de productos en comercio electrónico indio: con 80,9 de accuracy en iitp_product_hi y 76,8 en iitp_product_roman, es adecuado para agregar opiniones de clientes en hindi y hindi romanizado.
- Monitorización de reputación de marca en redes sociales: permite filtrar y priorizar menciones negativas en publicaciones mixtas hindi-inglés antes de escalarlas a atención al cliente.
- Análisis de opinión sobre películas y series: con 63,0 de accuracy en iitp_movie_hi y 62,0 en iitp_movie_roman, sirve para resúmenes de sentimiento de reseñas cinematográficas en hindi y romanizado.
- Investigación en procesamiento de lenguaje indio: como checkpoint de referencia para experimentos de sentimiento en código mezclado, con resultados comparables publicados frente a la v2 en 14 conjuntos de test.
- Clasificación de encuestas y feedback abierto: para procesar respuestas de usuarios en hindi o inglés y derivar métricas de satisfacción por categoría (producto, atención, contenido).
- Detección de negaciones en reclamaciones: el conjunto negation_challenge (80,8 de accuracy) indica utilidad para separar quejas reales de falsos positivos en frases con "nahi"/"not".

## Benchmarks y rendimiento

Resultados publicados en la model card (v2 frente a v3):

| Conjunto de test | Filas | v2 acc | v2 F1 | v3 acc | v3 F1 | Cambio F1 |
|---|---|---|---|---|---|---|
| OLD TEST SET (informe v2) | 9616 | 73,2 | 71,4 | 74,6 | 72,2 | +0,8 |
| NEW TEST SETS (agregado) | 4759 | 53,4 | 51,7 | 69,2 | 69,3 | +17,6 |
| amazon_en | 1500 | 68,8 | 69,4 | 69,6 | 69,6 | +0,2 |
| dynasent_r1 | 3600 | 53,4 | 50,7 | 70,8 | 70,7 | +20,0 |
| dynasent_r2 | 720 | 54,6 | 53,5 | 62,2 | 61,9 | +8,4 |
| iitp_movie_hi | 308 | 67,2 | 66,8 | 63,0 | 62,4 | -4,4 |
| iitp_movie_roman | 308 | 61,0 | 60,5 | 62,0 | 61,1 | +0,6 |
| iitp_product_hi | 523 | 80,1 | 78,0 | 80,9 | 79,1 | +1,1 |
| iitp_product_roman | 522 | 79,1 | 76,5 | 76,8 | 73,8 | -2,7 |
| indicsent_en | 1152 | 71,4 | 54,4 | 84,6 | 60,2 | +5,8 |
| indicsent_hi | 1152 | 86,0 | 60,7 | 84,1 | 59,7 | -1,0 |
| indicsent_roman | 1152 | 77,4 | 56,3 | 78,4 | 56,2 | -0,1 |
| negation_challenge | 120 | 61,7 | 48,1 | 80,8 | 57,7 | +9,6 |
| sentimix | 2999 | 69,1 | 69,6 | 69,2 | 69,5 | -0,1 |
| youtube_hinglish | 319 | 47,3 | 47,4 | 63,3 | 62,1 | +14,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo BERT base de 237,5 millones de parámetros en FP32 ocupa aproximadamente 0,95 GB de pesos; en FP16 o BF16, unos 0,48 GB. Con activaciones y batch razonable, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; funcionan desde RTX 3050 o RTX 4090 hasta A100 y H100. En CPU también es viable para lotes pequeños.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con transformers (pipeline de text-classification), exportación a ONNX, TensorFlow o TorchScript, y servidores de inferencia como TGI o FastAPI. No se documentan cuantizaciones específicas ni compatibilidad con llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ToneLens MuRIL v3 | 237,5 M | no disponible | F1 69,3 en nuevos tests; 72,2 en test antiguo | Apache 2.0 | Hugging Face |
| ToneLens MuRIL v2 (modelo base) | no disponible | no disponible | F1 51,7 en nuevos tests; 71,4 en test antiguo | Apache 2.0 | Hugging Face |
| MuRIL base (Google) | ~237 M | no disponible | no disponible en la información | Apache 2.0 | Hugging Face |

La comparación con MuRIL base se limita al tamaño y la licencia, ya que no hay datos de rendimiento de sentimiento en la información disponible. Frente a su predecesor v2, la v3 mejora de forma clara en los conjuntos nuevos (DynaSent, YouTube Hinglish, negación) pero empeora ligeramente en iitp_movie_hi (-4,4 F1) e iitp_product_roman (-2,7 F1).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con comentarios de YouTube y DynaSent, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: al ser un clasificador discriminativo, no genera texto, pero puede asignar etiquetas erróneas en frases ambiguas o sarcásticas; el conjunto sentimix se queda en 69,5 de F1.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de secuencia; el soporte se limita a hindi, inglés y sus mezclas, sin cobertura declarada de otras lenguas indias.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; los datos de entrenamiento tienen licencias CC-BY-4.0 y CC BY 4.0, que exigen atribución.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria; las métricas de F1 en indicsent (en torno a 56-60) son bajas pese a la accuracy alta, lo que sugiere desequilibrio de clases en esos conjuntos. Se recomienda evaluar en datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dileepmali06/tonelens-muril-hinglish-sentiment-v3
- Modelo base v2: https://huggingface.co/dileepmali06/tonelens-muril-hinglish-sentiment-v2
- Conjunto de comentarios de YouTube en Hinglish (shae2977): no disponible como enlace directo en la información proporcionada
- DynaSent (rondas 1 y 2, CC BY 4.0): no disponible como enlace directo en la información proporcionada
