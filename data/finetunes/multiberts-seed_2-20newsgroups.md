# finetunes/multiberts-seed_2-20newsgroups

## Resumen

`finetunes/multiberts-seed_2-20newsgroups` es un modelo BERT afinado para clasificación de texto en el conjunto de datos 20 Newsgroups (20 clases temáticas). Lo publica el usuario `finetunes` y parte del checkpoint base `google/multiberts-seed_2`, uno de los cinco modelos MultiBERTs de Google Research entrenados con distintas semillas para estudiar la variabilidad entre ejecuciones de preentrenamiento.

El modelo tiene 109.497.620 parámetros (arquitectura BERT-base) y una longitud máxima de entrada de 512 tokens. Su propósito no es tanto maximizar la precisión como servir de referencia reproducible: forma parte de una serie de cinco ejecuciones en las que la semilla `k` controla tanto el preentrenamiento como el ajuste fino, permitiendo analizar la varianza seed-to-seed en tareas de clasificación.

Es relevante para investigadores que trabajan en reproducibilidad y robustez de modelos de lenguaje pequeños, y para desarrolladores que necesitan un clasificador ligero de tópicos en inglés con licencia Apache 2.0 y despliegue sencillo vía `transformers` o Text Embeddings Inference.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional) |
| Parámetros totales | 109.497.620 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización dinámica posible vía herramientas estándar) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) con una cabeza de clasificación de 20 clases añadida sobre el token `[CLS]`. El checkpoint base es `google/multiberts-seed_2` en la revisión `6ca96336eb9c5571b274ec67ca5d3d88980a57eb`.

El ajuste fino se realizó sobre `SetFit/20_newsgroups` (revisión `f1b91292074e7cfb69be58b642d583ec262f30ed`), usando el split `train` para entrenamiento y `test` para evaluación. Hiperparámetros: `max_length` 512 con truncado, 4 épocas, batch efectivo de 16 (8 × 2 de acumulación), optimizador AdamW con learning rate 2e-5, weight decay 0,01, schedule lineal con 6 % de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época. El entrenamiento completo duró 2,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

La reproducibilidad es un objetivo explícito del proyecto: la semilla de preentrenamiento (MultiBERTs) y la semilla de ajuste fino (inicialización de la cabeza, dropout, orden de datos) son ambas `2`. Se habilitaron algoritmos deterministas y se documentan versiones exactas de dependencias (`transformers` 5.27.1, `torch` 2.16.0, `datasets` 5.2.0, entre otras). Un detalle técnico relevante: `transformers` 5 sustituye la activación GELU por el kernel del Hub `kernels-community/activation`; su forward coincide bit a bit con `torch.nn.functional.gelu`, pero el gradiente en float32 difiere hasta ~1e-6, por lo que la reproducción bit a bit requiere el mismo kernel (o `USE_HUB_KERNELS=0` con ligeras diferencias).

## Capacidades

- Clasificación de texto en inglés en 20 categorías temáticas (temas de grupos de noticias: informática, deportes, política, religión, ciencia, etc.).
- Generación de embeddings contextuales de frases y documentos (hasta 512 tokens) aprovechables para tareas auxiliares de similitud o recuperación.
- Inferencia por lotes mediante la pipeline `text-classification` de `transformers`.
- Compatible con Text Embeddings Inference y endpoints compatibles del Hub.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Clasificación de tickets de soporte o correos entrantes por departamento: el modelo asigna una de 20 categorías a partir de los primeros 512 tokens, suficiente para mensajes breves y con latencia muy baja en CPU o GPU pequeña.
- Enrutado de documentación interna: al ingerir artículos o notas de una base de conocimiento, el clasificador etiqueta cada documento por tema para alimentar un índice de búsqueda o un sistema de recomendación.
- Estudio de reproducibilidad en investigación: al ser una de cinco ejecuciones con semillas distintas sobre la misma tarea, permite medir la varianza de precisión y F1 atribuible a la semilla de preentrenamiento y de ajuste fino.
- Filtrado de corpus para entrenamiento: clasificar grandes volúmenes de texto web o foros en categorías temáticas antes de construir un dataset más depurado.
- Moderación o triaje de contenidos en foros: detectar la temática de un mensaje para aplicar reglas específicas por categoría (por ejemplo, políticas distintas en secciones de ciencia frente a política).
- Línea base en experimentos de clasificación: servir como referencia rápida y barata frente a modelos más grandes (RoBERTa, DeBERTa) al comparar coste, latencia y precisión en 20 Newsgroups.
- Demo o prototipo educativo: integrar la pipeline de `transformers` en un cuaderno o servicio mínimo para ilustrar el flujo de ajuste fino de BERT con semillas controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split `test` de `SetFit/20_newsgroups`, no verificados):

| Métrica | Valor |
|---|---|
| Accuracy | 0,6993 |
| Macro F1 | 0,6868 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,44 GB de pesos (109,5 M de parámetros); en fp16/bf16: ~0,22 GB. Con activaciones y batch pequeño, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente (RTX 3050, RTX 4060, T4, L4). El entrenamiento documentado se hizo en una RTX 5070 Ti.
- Cabe en GPU de consumo y también en CPU: la inferencia en CPU es viable para lotes pequeños gracias al tamaño reducido del modelo.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (TEI), endpoints compatibles del Hub; también es convertible a ONNX o cuantizable a int8 mediante herramientas estándar.
- Latencia y throughput: no se han publicado mediciones; el entrenamiento completo (4 épocas sobre 20 Newsgroups) tardó 2,5 minutos en una RTX 5070 Ti, lo que da una idea del coste reducido de la tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea / dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/multiberts-seed_2-20newsgroups` | 109,5 M | 512 | Clasificación 20 clases, 20 Newsgroups (acc. 0,6993) | Apache 2.0 | Hugging Face |
| `google/multiberts-seed_2` (base) | 109,5 M | 512 | Preentrenamiento MLM, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| `bert-base-uncased` | 110 M | 512 | Preentrenamiento MLM, base común para ajuste fino | Apache 2.0 | Hugging Face |
| `roberta-base` | 125 M | 512 | Preentrenamiento MLM, alternativa encoder de mayor capacidad | MIT | Hugging Face |

No se dispone de resultados comparativos publicados para los modelos alternativos en este mismo split de 20 Newsgroups dentro de la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado en castellano u otros idiomas.
- Ventana de 512 tokens con truncado: documentos más largos pierden información; la clasificación se basa únicamente en el prefijo.
- Precisión moderada (accuracy 0,6993, macro F1 0,6868): insuficiente para aplicaciones críticas sin revisión humana; el desbalance entre clases del dataset afecta al macro F1.
- Riesgo de alucinación bajo en sentido estricto (es un clasificador, no un generador), pero puede asignar categorías erróneas con alta confianza en textos ambiguos o fuera de dominio.
- Sesgos heredados del preentrenamiento MultiBERTs y de la composición de 20 Newsgroups (textos de foros de los años 90, sesgo temático y de registro).
- No hubo selección de modelo por validación: se publica el checkpoint de la última época, por lo que puede no ser el mejor punto de la curva de entrenamiento.
- Reproducción bit a bit sensible al kernel GELU del Hub y al stack de software/GPU; con `USE_HUB_KERNELS=0` los resultados varían ligeramente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del dataset `SetFit/20_newsgroups` si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/multiberts-seed_2-20newsgroups
- Modelo base: https://huggingface.co/google/multiberts-seed_2
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face
