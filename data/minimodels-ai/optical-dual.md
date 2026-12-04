# minimodels-ai/optical-dual

## Resumen

Minimodels Optical Dual es un modelo de decisión multimodal desarrollado por minimodels-ai que combina dos backbones de lenguaje y visión en un único artefacto de inferencia. Está construido mediante fine-tuning sobre dos checkpoints base: google/gemma-4-31B-it (con las torres de visión y lenguaje fusionadas a través de minimodels-ai/optical) y Qwen/Qwen3.8-27B (arquitectura Qwen3_5ForConditionalGeneration). El modelo está diseñado específicamente para tareas de decisión calibrada sobre entradas de texto y múltiples imágenes, no como un modelo generativo de propósito general.

La propuesta diferencial es un runtime HTTP offline autocontenido que expone los endpoints nativos `/v1/systemone`, `/systemone`, `/v1/models` y `/health`, aceptando operaciones `choice`, `noul` y `score` sobre entradas multimodales. La inferencia se ejecuta en una única GPU de 96 GB con ambos backbones co-residentes en cuantización E4M3 FastFP8, ocupando aproximadamente 61,5 GiB de VRAM residente. Los pesos se publican en BF16 Safetensors y la conversión a FP8 se realiza en el arranque del servidor.

El modelo suma 59.055B parámetros totales (56.348B activos excluyendo embeddings) y aplica una calibración fija out-of-distribution a partir de un panel de validación disjunto de 300 elementos. Es relevante para equipos que necesitan un componente de decisión multimodal calibrado y desplegable en infraestructura propia, con licencia Apache 2.0 y sin dependencia de descargas externas en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-backbone transformer multimodal (backbone_a derivado de gemma-4-31B-it; backbone_b Qwen3_5ForConditionalGeneration) |
| Parametros totales | 59.054.514.464 (59,055B) |
| Parametros activos | 56.347.582.752 (56,348B, excluyendo embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en pesos publicados; E4M3 FastFP8 en proyecciones lineales del LM en tiempo de inferencia; vision encoders, proyectores, embeddings, norms y cabeceras de readout en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de doble backbone co-residente. El backbone_a (31.273.086.512 parámetros totales, 29.840.207.408 activos sin embeddings) es un readout multimodal bidireccional con sink `<bos>`, asignación previa de 560/1.120 tokens visuales de letra pequeña y caché intra-request de features de visión. El backbone_b (27.781.427.952 parámetros totales, 26.507.375.344 activos sin embeddings) es un backbone de decisión visión-lenguaje con rotary 2D evaluado mediante readout simétrico de intercambio de opciones de orden 2. Ambos backbones se publican como Safetensors BF16 completos y se convierten in-place a E4M3 FastFP8Linear al arrancar el servidor.

El entrenamiento parte de los checkpoints base indicados, con las torres de visión y lenguaje de gemma fusionadas vía minimodels-ai/optical y omitiendo tensores de la torre de audio no utilizados. La calibración se ajusta estrictamente sobre un panel de validación held-out disjunto de 300 elementos, sin usar ejemplos de test de benchmarks para entrenamiento ni selección de parámetros. Incluye pooling de opiniones en cuatro grupos (`choice`, `noul`, `continuous_mos`, `discrete_ordinal`) y un readout de `score` con geometría de rúbrica (prior de tendencia central ITU-R BT.500 para escalas Likert subjetivas y mediana posterior para escalas ordinales o de conteo). El repositorio documenta una auditoría de descontaminación de 6 capas y el inventario completo de fuentes de fine-tuning.

## Capacidades

- Decisión multimodal calibrada sobre entradas de texto e imágenes múltiples, con operaciones `choice`, `noul` y `score`.
- Readout de preferencia por pares mediante intercambio simétrico de opciones de orden 2.
- Puntuación en escalas Likert subjetivas y escalas ordinales o de conteo discretas.
- Pooling de opiniones en cuatro grupos para agregar juicios calibrados.
- Procesamiento de múltiples imágenes por petición con referencias UUID a assets.
- Soporte de entrada JSON (data URLs base64 o medios en `state`) y `multipart/form-data` (parte JSON `request` más partes binarias `image_1..image_k`).
- Endpoints compatibles con el ecosistema `/v1` (`/v1/systemone`, `/v1/models`) y endpoint `/health`.
- Capacidades generativas de texto y visión heredadas de los backbones base (no documentadas como objetivo principal del modelo).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de calidad percibida de imágenes: el modelo puede puntuar imágenes en escalas Likert subjetivas usando el readout `score` con prior ITU-R BT.500, adecuado para pipelines de control de calidad visual.
- Selección entre variantes generadas: con la operación `choice` y el readout de intercambio simétrico de opciones, permite elegir la mejor salida entre varias imágenes o respuestas en sistemas de generación aumentada.
- Moderación multimodal calibrada: el pooling de opiniones en cuatro grupos permite agregar juicios sobre contenido imagen-texto con calibración out-of-distribution, útil en flujos de revisión.
- Investigación en calibración de modelos: el panel de validación disjunto de 300 elementos y la auditoría de descontaminación de 6 capas lo hacen adecuado como banco de pruebas reproducible de calibración multimodal.
- Anotación asistida de datasets perceptuales: la combinación de escalas continuas (`continuous_mos`) y ordinales (`discrete_ordinal`) permite generar etiquetas de calidad subjetiva a escala sobre lotes de imágenes.
- Despliegue on-premise de un decisor multimodal: el runtime offline autocontenido con `local_files_only=True` y sin descargas externas encaja en entornos con requisitos de aislamiento de red.
- Reproducción de benchmarks de visión: el repositorio incluye comandos para reproducir los 20 benchmarks no-Box `vision-v1` (6.000 juicios) con un checkout sin modificar de hotchpotch/S1MB.

## Benchmarks y rendimiento

La model card menciona la reproducción de 20 benchmarks no-Box `vision-v1` (6.000 juicios) mediante el checkout de hotchpotch/S1MB, pero no se publican en la información disponible los valores numéricos de dichos benchmarks ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 61,5 GiB residentes con ambos backbones co-residentes en E4M3 FastFP8.
- GPU recomendada: una única GPU de 96 GB (por ejemplo, A100 80 GB no es suficiente; se requiere una GPU con 96 GB, como H100 96 GB o equivalente).
- No cabe en GPU de consumo (RTX 4090, 24 GB; RTX 3090, 24 GB) en la configuración descrita.
- Despliegue: runtime propio `server.py` con flags `--backbone-a-dir`, `--backbone-b-dir`, `--host` y `--port`; endpoints `/v1/systemone`, `/systemone`, `/v1/models` y `/health`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimodels-ai/optical-dual | 59,055B totales / 56,348B activos | no disponible | Decisión multimodal calibrada (dual-backbone) | Apache 2.0 | Hugging Face, runtime propio |
| google/gemma-4-31B-it | 31B (aprox.) | no disponible | Generación multimodal de propósito general | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B (aprox.) | no disponible | Generación texto/visión | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado en decisión calibrada; no debe asumirse como sustituto de un modelo generativo de propósito general.
- La calibración está fijada a un panel de validación de 300 elementos; su generalización a dominios muy distintos no está garantizada.
- El contexto máximo no está documentado, lo que impide planificar el tamaño de las entradas multimodales.
- Los idiomas soportados no están declarados; el comportamiento multilingüe es incierto.
- Requiere una GPU de 96 GB, lo que limita su despliegue a infraestructura de gama alta.
- El repositorio pesa 118,2 GB, lo que implica requisitos de almacenamiento y tiempos de descarga considerables.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible, aunque heredables de los backbones base.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse las atribuciones de terceros en NOTICES.md.
- La fecha de creación (2026-12-01) y la ausencia de descargas y likes indican un modelo reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minimodels-ai/optical-dual
- Backbone base gemma-4-31B-it: https://huggingface.co/google/gemma-4-31B-it
- Backbone base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio optical (fusión de torres): https://huggingface.co/minimodels-ai/optical
- Checkout de evaluación S1MB: https://github.com/hotchpotch/S1MB
