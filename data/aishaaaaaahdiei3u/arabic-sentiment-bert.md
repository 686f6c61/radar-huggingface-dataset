# Aishaaaaaahdiei3u/arabic-sentiment-bert

## Resumen
`arabic-sentiment-bert` es un modelo de clasificación de sentimiento en árabe en tres clases (positivo, neutro, negativo) publicado por Aishaaaaaahdiei3u (Universidad de Ciencia y Tecnología, Taiz, Yemen). Se obtiene mediante ajuste fino sobre el checkpoint base `aubmindlab/bert-base-arabertv02`, un encoder BERT de 135.195.651 parámetros entrenado previamente con corpus árabe masivo. El modelo resuelve una tarea concreta: asignar una polaridad a reseñas y opiniones en árabe estándar y dialectal.

La relevancia práctica es acotada pero clara: el modelo está pensado para inferencia ligera (contexto de 64 tokens en la configuración de entrenamiento, pesos en FP16, ONNX INT8 para navegador) y se publica junto a una demo Gradio cuantizada. La segunda iteración del proyecto congela las capas de representación y las 11 primeras capas del encoder, entrenando en dos épocas solo la última capa, la capa de pooling y la cabeza de clasificación sobre 7.164 ejemplos de entrenamiento. El resultado reportado sobre 898 ejemplos de test es de 62,81 % de accuracy y Macro-F1 de 0,6256 con los pesos INT8 de navegador.

Conviene señalar que las métricas son modestas para una tarea de tres clases (el azar se sitúa en el 33,3 %), que la clase neutra es la más problemática (F1 del 50,52 % antes de aplicar el ajuste de sesgo) y que todo el pipeline está formulado para frases cortas de como máximo 64 tokens, no para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (AraBERT v02 base), clasificación de secuencia por token [CLS] |
| Parametros totales | 135.195.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens en la configuración de entrenamiento (la arquitectura admite más; no se han publicado pruebas por encima) |
| Tipos de cuantizacion | FP16 (representaciones almacenadas), ONNX INT8 para navegador |
| Idiomas soportados | árabe (`ar`) |
| Licencia | Apache-2.0 (los derechos sobre los datos de entrenamiento pertenecen a sus titulares) |
| Formato de pesos | safetensors, ONNX (INT8 y versiones antiguas del repositorio) |

## Arquitectura y entrenamiento
El modelo es un encoder Transformer tipo BERT de 12 capas, inicializado desde `aubmindlab/bert-base-arabertv02` (135M parámetros con embedding y vocabulario árabe específicos). Sobre el checkpoint base se añade una cabeza de clasificación de tres clases. En la segunda iteración del proyecto se congelaron las capas de embedding y las 11 primeras capas del encoder, y solo se entrenó la última capa, la capa de pooling y la cabeza de clasificación. El ajuste se realizó con AdamW, learning rate 3e-5, batch size 32, longitud máxima de 64 tokens y dos épocas, sobre 7.164 ejemplos derivados del split de entrenamiento. No se documenta ninguna innovación arquitectónica propia: es un fine-tuning estándar de clasificación por secuencia.

Los datos provienen de una mezcla de dos fuentes árabes reetiquetadas a tres clases: LABR (reseñas de libros con estrellas 1-5, convertidas en negativo/quinto-positivo mediante umbrales en 1-2, 3 y 4-5) y `arabic_100k_reviews` (reseñas generales Positive/Mixed/Negative). La clase "neutro" agrupa tanto valoraciones de tres estrellas como reseñas "Mixed", lo que explica en parte la confusión que el propio autor documenta entre neutro y las otras dos clases. El split de validación tiene 894 ejemplos y el de test 898. No se documenta entrenamiento con RLHF, DPO ni ningún esquema de aprendizaje por refuerzo; tampoco se detalla el número de tokens totales de preentrenamiento (corresponde a AraBERTv02, no reportado en la ficha).

## Capacidades
- Clasificación de sentimiento en árabe en tres clases: negativo, neutro y positivo.
- Inferencia sobre textos cortos (la configuración de entrenamiento limita a 64 tokens; los textos más largos se truncan con `truncation=True`).
- Integración directa con la librería `transformers` (`pipeline("text-classification")`) sin necesidad de fusiones manuales de pesos.
- Ejecución en navegador mediante ONNX Runtime con pesos INT8 y en CPU como backend de servicio.
- Demostración Gradio publicada con un modo opcional de "mejora de detección de neutralidad", que aplica un sesgo de +0,35 a la puntuación de la clase neutra antes de la softmax (ajuste de regla de decisión, sin reentrenamiento).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador de texto.
- Cobertura multilingüe limitada al árabe; no se documenta rendimiento en dialectos de forma desagregada, más allá de una prueba anecdótica de 36 ejemplos yemeníes.

## Casos de uso
- Moderación y triaje de opiniones en plataformas árabes: clasificar reseñas de libros o productos en tres polaridades para enrutar las negativas a atención al cliente; el modelo procesa textos de hasta 64 tokens, suficiente para la mayoría de frases de reseña.
- Monitorización de sentimiento sobre comentarios de redes o foros árabes: inferencia en CPU a baja latencia (mediana de 52,4 ms por petición en un Xeon con ONNX Runtime y dos hilos), adecuada para lotes moderados sin GPU.
- Ejecución en cliente o navegador: los pesos INT8 ONNX permiten clasificación local sin enviar reseñas a un servidor, útil en aplicaciones en árabe donde la privacidad del texto es sensible.
- Investigación académica y reproducción de baselines: el repositorio incluye notebook, `metrics.json`, matricial de confusión, `full-test.json` y `web-test.json`, lo que permite reproducir el ajuste y comparar métricas de Macro-F1 frente a AraBERT o CAMeLBERT en la misma tarea.
- Filtrado previo en pipelines de análisis más complejos: usar el modelo como primera etapa para descartar reseñas neutras o agruparse por polaridad antes de aplicar un LLM más costoso sobre las opiniones extremas.
- Análisis comparado de datas metafóricas (reseñas de libros vs reseñas generales): los umbrales de conversión de estrellas a tres clases permiten estudiar la fiabilidad de la clase neutra; útil para detectar sesgos de etiquetado en proyectos de anotación raíz.
- Evaluación rápida mediante Gradio: el demo en Hugging Face Space permite a desarrolladores probar el comportamiento antes de integrarlo, incluido el efecto del ajuste de neutralidad sobre el F1 de la clase neutra.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (test de 898 reseñas; validación de 894 reseñas):

| Version / evaluacion | Accuracy | Macro F1 |
|---|---|---|
| V1 (registro de entrenamiento) | 61,80 % | 0,6075 |
| V2, representaciones FP16 | 62,69 % | 0,6230 |
| V2, ejecución PyTorch completa | 62,69 % | 0,6230 |
| V2, ONNX INT8 de navegador | 62,81 % | 0,6256 |

| Dato | Valor |
|---|---|
| Validación V1, época 2 (loss 0,7289) | 64,77 % accuracy / 0,6429 Macro-F1 |
| F1 de la clase neutra (test) | 50,52 % (54,52 % con ajuste de neutralidad) |
| Neutros detectados de 299 totales | 145 (178 con ajuste) |
| Precisión de la clase neutra | 52,73 % (50,28 % con ajuste) |
| Accuracy total con ajuste de neutralidad | 565/898 (frente a 564/898 sin ajuste) |
| Prueba independiente en yemeni sintético (36 ejemplos) | 29/36 correctos |
| Latencia (ONNX CPU, Xeon Platinum 8573C, 2 hilos) | mediana 52,4 ms; p95 99,1 ms |
| Carga de sesión + tokenizador | 3,687 s |
| Memoria pico del proceso | 1513,9 MiB |

Mientras no se indique lo contrario, los resultados corresponden al autor del modelo. No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a un clasificador de sentimiento.

## Requisitos de hardware
- Modelo completo FP16: alrededor de 270 MB de pesos (135M × 2 bytes); en FP32, unos 540 MB. Con activaciones y overhead, una tarjeta de 1 GB de VRAM es suficiente.
- Cabe en cualquier GPU consumer: RTX 3060/4060/4090, Tesla T4, A10 y también en CPU (se documenta ejecución en CPU con ONNX Runtime en un Xeon Platinum 8573C con pico de 1513,9 MiB).
- Despliegue: `transformers` + `text-embeddings-inference`, ONNX Runtime (recomendado para CPU y navegador), vLLM y TGI son compatibles en teoría por ser un modelo `transformers` estándar, pero la documentación del autor solo valida transformers y ONNX.
- Quantización: FP16 en el repo principal y ONNX INT8 publicado en el Space de la demo; no se proporciona GGUF.
- Latencia medida: mediana de 52,4 ms por petición y p95 de 99,1 ms en CPU de dos hilos con ONNX Runtime, tras una petición de calentamiento.
- Se recomienda un batch size de 32 para entrenamiento ligero (configuración usada por el autor) y un máximo de 64 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Aishaaaaaahdiei3u/arabic-sentiment-bert` | 135M | 64 tokens (config. de entrenamiento) | Árabe | Apache-2.0 | Hugging Face + demo Gradio |
| `aubmindlab/bert-base-arabertv02` (base) | 135M | 128-512 según configuración | Árabe | Apache-2.0 | Hugging Face |
| `CAMeLBERT` | 100-336M | 512 tokens | Árabe | Apache-2.0 | Hugging Face |
| `MARBERT` | 163M | 512 tokens | Árabe (dialectal) | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos de benchmarks externos para los modelos alternativos en esta ficha. El modelo base `aubmindlab/bert-base-arabertv02` es el que aporta la mayor parte del rendimiento; el ajuste aporta la cabeza de clasificación de tres clases con métricas documentadas en test.

## Limitaciones y advertencias
- Clase neutra especialmente débil: F1 de 50,52 % en test antes del ajuste; el propio autor reconoce confusión entre neutro y positivo/negativo, y el ajuste de +0,35 sobre la puntuación de neutro casi no mejora la accuracy (un ejemplo de 898).
- Limitación de contexto: el modelo se entrenó con longitud máxima de 64 tokens; textos más largos se truncan, lo que puede perder información relevante en reseñas extensas.
- Sesgo de clases: las precisiones por clase difieren (la matriz de confusión muestra 216 verdaderos positivos frente a 145 neutros y 203 negativos), lo que refleja un desequilibrio en el dataset de etiquetado.
- Uso industrial limitado: un accuracy del 62,81 % en tres clases es insuficiente para automatizaciones críticas sin revisión humana; la evaluación se hizo sobre reseñas de libros y generales (LABR y Arabic 100K), no sobre dominios como restaurantes o comercio electrónico de la región del autor.
- Derechos de datos: la licencia Apache-2.0 cubre los pesos del modelo, no los textos de entrenamiento; el autor advierte de que no concede permiso independiente para redistribuir los textos de LABR ni de `arabic_100k_reviews`.
- Riesgo de alucinación: no aplica en el sentido de generación, ya que es un clasificador; el riesgo equivalente es de falsos positivos/negativos sistemáticos en las tres clases.
- Generalización dialectal no validada: solo existe una prueba anecdótica de 36 ejemplos yemeníes sintéticos (29/36 correctos), muestra demasiado pequeña para conclusiones.
- La clase "neutro" agrupa etiquetas "Mixed" y "3 estrellas", lo que puede introducir ruido de etiquetado y explicar la ambigüedad de las decisiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Dataset: https://huggingface.co/datasets/Aishaaaaaahdiei3u/arabic-sentiment-reviews
- Demo Gradio: https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio
- Notebook (segunda iteración): https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert/blob/main/AraBERT-v2.ipynb
- Modelo ONNX INT8 del space: https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-sentiment-gradio/blob/main/arabert-int8.onnx
- Versión primera: https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert/tree/140fed49d72bbf6ec535121d9da2a225759b7495
- Otros enlaces: no disponibles.
