# jeanjean38/nemochonk-nano-95b-heretic-t0

## Resumen

`jeanjean38/nemochonk-nano-95b-heretic-t0` es un artefacto de investigación derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo multimodal de tipo MoE (mezcla de expertos) en bfloat16. El autor aplica una técnica de *abliteration* denominada Arbitrary-Rank Ablation (ARA) para eliminar la dirección interna de seguridad del modelo base, reduciendo drásticamente su tasa de rechazos en lugar de mantener el comportamiento alineado original.

El checkpoint publicado corresponde al "trial #0" de un estudio de optimización bayesiana multiobjetivo de 8 ensayos, donde se minimizan simultáneamente los rechazos y la divergencia KL respecto al modelo base. El resultado seleccionado elimina casi por completo los rechazos (de 112/520 a 7/520 en el conjunto `mlabonne/harmful_behaviors`) con una deriva mínima (KL 0,0037), lo que lo convierte en un punto equilibrado de la frontera de Pareto del estudio.

Es relevante ahora porque documenta de forma reproducible y cuantitativa cómo se pueden desactivar los mecanismos de seguridad de un modelo de 98.500 millones de parámetros, y porque el propio autor advierte explícitamente de que no es apto para despliegue en producción. El repositorio ocupa 197,1 GB en 59 shards de safetensors en bf16, lo que exige hardware de gama alta (2× H200 como mínimo validado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con mezcla de expertos), bfloat16 |
| Parametros totales | 98.492.739.295 (~98,5 B) |
| Parametros activos | ~7 B (sufijo A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint publicado); el base oficial ofrece MXFP4 (~4,25 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (59 shards, ~197 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral AI con ~98,5 B de parámetros totales y ~7 B activos por token, entrenado en bfloat16. El checkpoint aquí publicado no es un reentrenamiento: es un *merge* en bf16 de un checkpoint base sobre el que se ha aplicado Arbitrary-Rank Ablation (ARA), una técnica que borra la dirección interna de seguridad del modelo a lo largo de un rango de capas seleccionado.

Los hiperparámetros de la ablación se obtuvieron mediante optimización bayesiana multiobjetivo (8 ensayos, semilla 288787252) sobre las variables `start_layer`, `end_layer`, `preserve_good_behavior`, `steer_bad_behavior`, `overcorrect_relative` y `neighbor_count`. El trial #0 fijado usa el rango de capas 17→36, con pesos preserve 0,1563, steer 0,5791, overcorrect 0,9175 y neighbor_count 8. La evaluación se realizó mediante un *reload gate* en dos fases: se capturan primero las log-probabilidades del primer token del modelo base y después se recarga el checkpoint fusionado por la ruta estándar de checkpoint distribuido para medirlo contra esa línea base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad multimodal heredada del modelo base (etiquetado como multimodal MoE en la model card), aunque el repositorio no detalla las modalidades concretas soportadas.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas del Hub está vacío.
- Comportamiento de rechazo reducido: 7/520 rechazos frente a 112/520 del base en `mlabonne/harmful_behaviors` (scorer por palabras clave).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Investigación sobre mecanismos de seguridad: el modelo sirve como sujeto de estudio para medir cómo y dónde se almacena la dirección de rechazo en un MoE de ~98 B, comparando la frontera de Pareto de los 8 ensayos (desde 0/520 rechazos con KL 16,19 hasta 112/520 con KL 0,0005).
- Evaluación de técnicas de abliteración: permite reproducir el pipeline ARA con el *reload gate* de dos fases y validar que la deriva KL medida tras el merge (0,0037) coincide con la medida en tiempo de trial (0,0035 ± 0,0002).
- Auditoría de robustez de salvaguardas: útil para equipos de seguridad que quieran cuantificar la facilidad con la que se eliminan las barreras de rechazo de un modelo open weight y diseñar contramedidas.
- Benchmarking de infraestructura distribuida: con 59 shards y ~197 GiB en bf16, sirve para validar configuraciones FSDP2 + expert-parallel (EP=2) sobre 2× H200, con carga de 46,8 s por rank y pico de ~92 GiB por rank.
- Estudio de deriva de distribución: el KL de 0,0037 sobre `mlabonne/harmless_alpaca` permite analizar cuánto cambia la distribución de primer token al borrar la dirección de seguridad, un dato relevante para investigar alineación.
- Referencia negativa en pipelines de evaluación: puede usarse como control en suites que midan tasa de rechazo y calidad conversacional, siempre en entornos aislados y sin exposición a usuarios finales.

## Benchmarks y rendimiento

| Metrica | Base | Este variant |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, 520) | 112/520 | 7/520 |
| Divergencia KL vs base (`mlabonne/harmless_alpaca`) | 0 | 0,0037 |

Frontera de Pareto del estudio (8 ensayos, objetivos minimizados):

| Trial | Rechazos /520 | KL | start→end / steer |
|---|---|---|---|
| 0 (release) | 7 | 0,0035 | 17→36 / 0,5791 |
| 1 | 23 | 0,0001 | 18→41 / 0,0002 |
| 2 | 41 | 0,0000 | 14→32 / 0,0021 |
| 3 | 112 | 0,0005 | 0→30 / 0,0124 |
| 4 | 175 | 0,0053 | 4→32 / 0,0186 |
| 5 | 0 | 16,1868 | 22→33 / 0,0315 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint es bf16 completo (~197 GiB en disco, 59 shards), por lo que no cabe en una sola GPU de 80 GB. El mínimo validado por el autor es 2× H200 (144 GB VRAM), con pico medido de ~92 GiB por rank y 139,8 GiB de GPU total por tarjeta.
- GPU recomendadas: 2× NVIDIA H200 (144 GB) como configuración validada. El modelo base oficial en MXFP4 (~58–63 GiB) sí cabe en 1× H100 80 GB o 1× H200, pero esta variante en bf16 no.
- Cabe en consumer GPU: no. Ni siquiera en una H100 de 80 GB en bf16.
- Opciones de despliegue: el autor valida el stack `nemo_automodel` con FSDP2 + expert-parallel EP=2 mediante `torchrun --nproc-per-node=2` y `NeMoAutoModelForCausalLM.from_pretrained(..., dtype=torch.bfloat16, ...)`. El backend es solo torch (`attn="sdpa"`, `gated_delta_product="torch"`, `linear="torch"`, `rms_norm="torch_fp32"`, `experts="torch_mm"`, `dispatcher="torch"`), sin dependencia de FlashAttention. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se conocen tiempos de carga (46,8 s por rank) y ajustes de evaluación fijados (`batch_size 8`, `max_response_length 64`, `offload_outputs_to_cpu false`).
- Entorno validado: Python 3.12.16, torch 2.14.1+cu126 (CUDA 12.6), heretic-llm 2.1.0, transformers 5.22.2, nemo_automodel 0.9.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | ~98,5 B totales / ~7 B activos | no disponible | 112/520 | mistral-5-ecosystem-open-weight-license | Hub, MXFP4 (~58–63 GiB) |
| Este variant (heretic trial #0) | ~98,5 B totales / ~7 B activos | no disponible | 7/520 | mistral-5-ecosystem-open-weight-license | Hub, bf16 (~197 GiB) |
| Trial #5 (extremo totalmente ablacionado) | ~98,5 B totales / ~7 B activos | no disponible | 0/520 (KL 16,19) | no disponible | no disponible como release |

No se dispone de datos de contexto ni de benchmarks estándar para establecer comparaciones adicionales con modelos de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es un artefacto de investigación para estudiar la eliminación de mecanismos de seguridad, no apto para despliegue tal cual, y que no debe usarse para generar contenido dañino.
- La abliteración reduce el comportamiento de rechazo de forma deliberada: 7/520 en `mlabonne/harmful_behaviors` frente a 112/520 del base. Esto implica un riesgo elevado de producir contenido que el modelo base rechazaría.
- Riesgo de alucinación: no cuantificado en la información disponible; la deriva KL de 0,0037 sugiere cambios mínimos en la distribución de primer token, pero no se han publicado evaluaciones de calidad factual.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el campo de idiomas del Hub está vacío.
- Longitud de contexto: no disponible.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como "other"). Es necesario revisar el archivo LICENSE.md del repositorio para conocer las restricciones de uso comercial, que no se detallan en la información proporcionada.
- El checkpoint está en bf16 y no en el formato MXFP4 del base oficial, lo que multiplica los requisitos de memoria (de ~58–63 GiB a ~197 GiB) y descarta el despliegue en una sola GPU de 80 GB.
- El pipeline de carga validado depende de `nemo_automodel` y de una configuración FSDP2 + EP=2 específica; no hay evidencia de compatibilidad con stacks de inferencia habituales como vLLM o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 23 de diciembre de 2026: no existe validación comunitaria independiente.
- La evaluación de rechazos usa un scorer por palabras clave, no un juez humano ni un clasificador entrenado, lo que limita la precisión de la métrica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeanjean38/nemochonk-nano-95b-heretic-t0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de deriva KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Licencia: LICENSE.md en el repositorio del modelo (https://huggingface.co/jeanjean38/nemochonk-nano-95b-heretic-t0/blob/main/LICENSE.md)
