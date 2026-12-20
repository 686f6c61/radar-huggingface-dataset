# finetunes/multiberts-seed_1-imdb

## Resumen

`multiberts-seed_1-imdb` es un modelo de clasificación de texto en inglés obtenido al ajustar el checkpoint `google/multiberts-seed_1` sobre el conjunto de datos `stanfordnlp/imdb` (análisis de sentimiento binario: reseñas positivas y negativas de películas). Lo publica la organización `finetunes` y forma parte de una serie de cinco ejecuciones (seeds 1 a 5) diseñadas para estudiar la variación entre semillas, tanto en el preentrenamiento de MultiBERTs como en el ajuste fino.

Arquitectura BERT base con 109,5 millones de parámetros y ventana de contexto de 512 tokens (truncando las entradas más largas). Su interés no es tanto el rendimiento absoluto como la reproducibilidad: el autor documenta seeds, commits, versiones de librerías y hardware, y publica el código de entrenamiento completo en el repositorio.

Es relevante ahora como pieza de referencia para experimentos de reproducibilidad y análisis de varianza entre seeds en clasificación de texto, y como ejemplo de ficha técnica completa de un fine-tune pequeño (el entrenamiento completo tardó 3,6 minutos en una RTX 5070 Ti).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base de `google/multiberts-seed_1` |
| Parametros totales | 109.483.778 (109,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entradas truncadas a max_length 512) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Modelo BERT base (transformer encoder bidireccional) inicializado desde el checkpoint `google/multiberts-seed_1` (commit `fc707bb7657051cf7d3ac47eecfbcad470de3206`), con una cabeza de clasificación de 2 clases añadida para la tarea de análisis de sentimiento. El ajuste fino se realizó sobre el split `train` de `stanfordnlp/imdb` (commit `e6281661ce1c48d982bc483cf8a173c1bbeb5d31`) y se evaluó sobre el split `test`.

Hiperparámetros documentados: max_length 512 con truncado, 2 épocas, batch 8 con acumulación de gradientes ×2, optimizador AdamW con learning rate 2e-05, weight decay 0,01, scheduler lineal con 6% de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo tardó 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1).

La innovación metodológica es la reproducibilidad: se fijó la seed de preentrenamiento de MultiBERTs (1) y la seed de ajuste fino (1, que controla la inicialización de la cabeza, el dropout y el orden de los datos). Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. El código, la configuración y el `uv.lock` están en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento: positivo/negativo) en inglés.
- Inferencia mediante `pipeline("text-classification")` de `transformers`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Ventana de contexto de 512 tokens, suficiente para reseñas de longitud media; las más largas se truncan.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades multimodales (visión, audio) ni generación de texto libre: solo devuelve etiquetas y puntuaciones de clasificación.
- Multilingüismo: solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de productos o películas en inglés: el modelo devuelve directamente la etiqueta (positivo/negativo) y su probabilidad, con una precisión de 0,9426 en el split de test de IMDb. Es adecuado porque la tarea coincide exactamente con la de ajuste fino.
- Monitorización de opiniones en canales de soporte o redes sociales en inglés: se pueden procesar lotes de mensajes cortos (menos de 512 tokens) y agregar las puntuaciones para obtener indicadores de satisfacción por periodo o por producto.
- Filtrado previo en pipelines de datos: clasificar automáticamente reseñas o comentarios antes de enviarlos a un modelo generativo más grande, reduciendo coste computacional en la etapa de moderación o curación de datos.
- Estudio de reproducibilidad y varianza entre seeds: al existir cinco ejecuciones (seeds 1 a 5) sobre la misma tarea, el modelo sirve como referencia para medir cuánto cambia la precisión por la elección de semilla en preentrenamiento y ajuste fino.
- Línea base en investigación de clasificación de texto: por su tamaño (109,5 M parámetros), licencia Apache 2.0 y entrenamiento documentado, es una referencia reproducible frente a la que comparar nuevos métodos de ajuste fino o regularización.
- Despliegue en entornos con recursos limitados: al caber en una GPU de consumo y entrenarse en 3,6 minutos, es viable para prototipos, demos o servicios internos de clasificación con baja latencia.
- Evaluación de pipelines de inferencia: sirve para validar integraciones con `transformers`, Text Embeddings Inference o endpoints de Hugging Face antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | stanfordnlp/imdb, test | 0,9426 |
| Macro F1 | stanfordnlp/imdb, test | 0,9426 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 109,5 M parámetros (aproximadamente 0,44 GB en fp32 y 0,22 GB en fp16/bf16); con overhead de activaciones y runtime, el consumo real es de alrededor de 1 GB o menos en GPU, y el repositorio ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero para inferencia basta una GPU de consumo modesta (por ejemplo, GTX 1650, RTX 3050 o superiores). También es viable en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag oficial), endpoints de Hugging Face, y exportación a ONNX o cuantización con herramientas estándar (no documentadas por el autor).
- Latencia y throughput estimados: no disponible en la información proporcionada. Como referencia del coste de entrenamiento, 2 épocas sobre IMDb con batch 8 ×2 tardaron 3,6 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos. Como referencia estructural, el modelo base `google/multiberts-seed_1` es un BERT base de 109,5 M parámetros con contexto de 512 tokens y licencia Apache 2.0; los otros cuatro fine-tunes de la serie (seeds 2 a 5, no incluidos en esta ficha) son las alternativas más directas para estudiar la varianza entre semillas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multiberts-seed_1-imdb | 109,5 M | 512 tokens | Apache 2.0 | Hugging Face |
| Otros seeds de la serie (seeds 2-5) | 109,5 M (mismo base) | 512 tokens | Apache 2.0 | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar ajustado sobre reseñas de IMDb, puede heredar sesgos de dominio (vocabulario cinematográfico) y de la distribución del dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos fuera de dominio, irónicos o con sentimiento mixto; la precisión reportada (0,9426) es solo sobre el test de IMDb.
- Limitaciones de contexto e idioma: solo inglés y máximo 512 tokens; las entradas más largas se truncan, lo que puede perder información relevante al final de reseñas extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no hay restricciones adicionales documentadas.
- Caveats para producción: los resultados del benchmark están marcados como no verificados (`verified: false`); el modelo se publica sin selección de checkpoint (última época), por lo que no hay garantía de que sea el mejor punto de la curva de entrenamiento; la reproducibilidad bit a bit solo se garantiza en el mismo hardware y stack de software.
- El modelo está pensado para estudiar la variación entre semillas, no como clasificador de producción optimizado; conviene validarlo en el dominio concreto antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_1-imdb
- Modelo base: https://huggingface.co/google/multiberts-seed_1
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Código de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/multiberts-seed_1-imdb/tree/main/training)
