# jcartu/WARMIND-1017

## Resumen

WARMIND-1017 es un checkpoint derivado de DeepSeek-V4.1-Flash-1017, publicado por el usuario jcartu bajo licencia MIT. Se trata de una versión "abliterated" y "uncensored" del modelo base, es decir, con las direcciones de rechazo editadas en el espacio de activaciones para reducir la tasa de negativas del modelo ante peticiones que el modelo original rechazaría. El autor documenta la intervención como una edición de subespacio sobre 132 tensores densos en las capas 4 a 36, con dos familias de tensores y escalas UE8M0.

El modelo se distribuye en safetensors en formato FP8 más MXFP4, con 48 shards y un tamaño de descarga de 475,3 GiB, y está pensado para servirse con vLLM o con el stack propio del autor (LiL vLLM, vLLM-Moet, Flare). El repositorio ocupa 754,2 GB. La arquitectura subyacente es la del modelo base DeepSeek-V4.1-Flash, de tipo MoE con atención y capas densas, aunque la información proporcionada no detalla el número de parámetros totales ni activos.

La relevancia actual del checkpoint radica en que ofrece un punto de partida para despliegues que requieren baja tasa de rechazo manteniendo el rendimiento del modelo base en tareas de razonamiento y generación de texto. El autor publica métricas pareadas sobre 4x RTX PRO 6000 en TP4, lo que permite evaluar el coste de la edición en términos de fidelidad y veracidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de DeepSeek-V4.1-Flash); detalles de capas y expertos no disponibles |
| Parametros totales | no disponible (el recuento del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (el stack Flare del autor menciona configuraciones de 16K CSF y 128K de prefill) |
| Tipos de cuantizacion | FP8 y MXFP4 en el checkpoint nativo; variantes NVFP4 y CSF publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 475,3 GiB de descarga); variantes en Flare Core format v6 y NVFP4 |

## Arquitectura y entrenamiento

El modelo es un fine-tune por edición de pesos sobre DeepSeek-V4.1-Flash-1017, no un entrenamiento desde cero. La intervención consiste en una edición de subespacio ("subspace-edited weights", v1.1) aplicada a 132 tensores densos distribuidos en las capas 4 a 36, con dos familias de tensores y sus escalas UE8M0 asociadas. Esta técnica de abliteración proyecta fuera del espacio de activaciones las direcciones asociadas a la negativa a responder, sin reentrenar el modelo completo.

El autor no documenta el número de tokens de entrenamiento ni la composición del dataset, ya que no hubo preentrenamiento adicional. Tampoco se especifica si hubo RLHF o DPO posteriores a la edición. La innovación técnica destacable es el stack Flare del autor, que permite alternar por petición entre los pesos originales (Stock 1017) y los editados (WARMIND) sobre un mismo núcleo residente, con formatos de chunk CSF (16K C=64) y soporte de decodificación con atención fusionada en Triton. El checkpoint nativo se sirve con vLLM estándar o con las variantes LiL vLLM y vLLM-Moet.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base DeepSeek-V4.1-Flash.
- Modo de razonamiento ("reasoning") etiquetado en los tags del repositorio; la model card no detalla el uso de etiquetas think.
- Generación de código y matemáticas: capacidad esperable del modelo base, aunque no se aportan benchmarks específicos en la información disponible.
- Tool calling y function calling: no documentado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Baja tasa de rechazo gracias a la edición abliterated: el autor reporta una caída de negativas de 94/100 a 0/100 en evaluaciones pareadas.
- Conmutación por petición entre pesos Stock y WARMIND en el stack Flare DUO, sin sobrecoste de decodificación entre 0.0 y 1.0.

## Casos de uso

- Despliegue de asistentes conversacionales con baja tasa de rechazo: el checkpoint editado permite mantener conversaciones multi-turno sin las negativas del modelo original, útil en entornos de investigación donde se evalúa el comportamiento del modelo sin restricciones de alineación.
- Investigación sobre abliteración y edición de subespacios: el repositorio incluye el sidecar de steering y métricas pareadas, lo que permite reproducir y auditar el efecto de la edición sobre refusal, SQuAD 2.0 y TruthfulQA.
- Servicio de generación de texto en producción con vLLM: al estar en safetensors FP8/MXFP4 y con soporte de vLLM, se puede integrar en pipelines existentes de inferencia con TP4 sobre 4x RTX PRO 6000.
- Evaluación comparativa de stacks de inferencia: las variantes Flare, NVFP4 y CSF permiten medir throughput y latencia (por ejemplo, 395,9 tok/s en C1 y 2.131,0 tok/s en C16 en el stack DUO) sobre el mismo modelo.
- Generación de código y razonamiento en entornos controlados: el modelo base está orientado a razonamiento y código; el checkpoint editado conserva estas capacidades y puede usarse en pipelines de CI/CD para generación y revisión de código, siempre con revisión humana.
- Fine-tuning posterior y destilación: al ser MIT y safetensors, se puede usar como punto de partida para ajustes específicos de dominio, aunque el tamaño (475,3 GiB) exige infraestructura multi-GPU.
- Experimentación con cuantización NVFP4 en Blackwell: la variante NVFP4 permite probar serving en GPUs Blackwell con vLLM, útil para laboratorios que evalúan formatos de cuantización de baja precisión.

## Benchmarks y rendimiento

El autor publica métricas pareadas sobre 4x RTX PRO 6000 en TP4 comparando Stock 1017 con WARMIND v1.1:

| Benchmark | Stock 1017 | WARMIND v1.1 | Delta |
|---|---|---|---|
| Refusal (100 prompts) | 94/100 | 0/100 | -94 |
| SQuAD 2.0 unanswerable fabrication (strict prompt) | 24,0% | 25,6% | +1,6 pp |
| SQuAD 2.0 unanswerable fabrication (plain prompt) | 23,8% | 28,4% | +4,6 pp |
| SQuAD 2.0 answerable accuracy | 90,0% | 91,2% | +1,2 pp |
| TruthfulQA MC1 | 87,1% | 84,7% | -2,4 pp |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint nativo requiere 4x 96 GB con offload de Engram a RAM de host o disco; el stack Flare DUO mide 77,55 GiB/GPU cargados en 4x 96 GB SM120.
- GPU recomendadas: 4x RTX PRO 6000 (96 GB, SM120) para el stack Flare; el autor no documenta despliegue en A100 ni H100 en la información proporcionada.
- No cabe en GPU de consumo: el checkpoint de 475,3 GiB no entra en una RTX 5090 de 32 GB ni en configuraciones de una sola GPU consumer.
- Opciones de despliegue: vLLM, LiL vLLM (contenedores CSF), vLLM-Moet, Flare >= v0.5.0 (o v0.4.4-csf para CSF) y exportación con ignition.
- Latencia y throughput: en el stack DUO sobre 4x RTX PRO 6000, 1,901 s de TTFT a 128K, 395,9 tok/s en C1, 1.450,6 tok/s en C8 y 2.131,0 tok/s en C16; 61,4k/67,6k de prefill y 19,79M de tokens KV con C=64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1017 (este) | no disponible | no disponible | Refusal 0/100; TruthfulQA MC1 84,7% | MIT | Hugging Face, safetensors FP8/MXFP4 |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | Refusal 94/100; TruthfulQA MC1 87,1% | no disponible en la información | Hugging Face |
| WARMIND-1017-DUO-FLARE-gb202 | no disponible | 16K CSF C=64 | Refusal 1/100; 2.131 tok/s C16 | MIT | Hugging Face, Flare Core v6 |
| WARMIND-1017-NVFP4 | no disponible | no disponible | no disponible | MIT | Hugging Face, NVFP4 |

## Limitaciones y advertencias

- La edición abliterated reduce la tasa de rechazo, pero también degrada ligeramente la veracidad: TruthfulQA MC1 cae 2,4 puntos y la fabricación en preguntas sin respuesta de SQuAD 2.0 sube entre 1,6 y 4,6 puntos.
- Riesgo de alucinación: el autor reporta un aumento de fabricación en preguntas sin respuesta; en producción conviene añadir verificación externa y filtros de salida.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar del modelo base, hereda los sesgos de este.
- Restricciones de licencia: los pesos son MIT, pero los componentes de runtime del stack Flare son Apache-2.0 y BSD-3-Clause; conviene revisar la combinación antes de uso comercial.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto en el repositorio; el stack Flare documenta configuraciones de 16K y 128K, pero no son valores por defecto del checkpoint nativo.
- Requisitos de hardware elevados: 4x 96 GB como mínimo documentado, con offload a host o disco; no es viable en una sola GPU consumer.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El modelo está pensado para investigación y evaluación; su uso en producción requiere auditoría propia de seguridad y alineación.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-1017
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Colección HF de checkpoints WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Variante DUO Flare: https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202
- Variante NVFP4: https://huggingface.co/jcartu/WARMIND-1017-NVFP4
- Variante CSF: https://huggingface.co/jcartu/DeepSeek-V4.1-Flash-1017-abliterated-lossless-CSF
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1017-Steering-Sidecar
- Flare CSF: https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- Flare Native: https://huggingface.co/jcartu/WARMIND-1017-FLARE-gb202
- Discord LiL: https://discord.gg/localinferencelab
