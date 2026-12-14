# jcartu/Inkling-2-Mini-FLARE-gb202

## Resumen

Inkling-2-Mini-FLARE-gb202 es un núcleo de ejecución ("runtime core") preparado por el usuario jcartu para servir el modelo base `thinkingmachines/Inkling-2-Mini` sobre una única GPU NVIDIA SM120 (arquitectura Blackwell `gb202`, por ejemplo RTX PRO 6000 Blackwell de 96 GB). No es un modelo entrenado desde cero: los pesos son los del upstream sin modificar (commit `ed40e7da625f594fc9c4990f5f66be24873c22d7`), empaquetados y optimizados para el motor de inferencia FLARE de NVIDIA (`hyperflare-inference`, PR #433).

El modelo subyacente es un Mixture-of-Experts con arquitectura de transformer "looped" (recurrente por visitas de capa) de 26B parámetros totales y 3,4B activos, con torre de visión y un borrador especulativo DSpark de 7 tokens. Ejecuta 24 capas físicas a lo largo de 48 visitas de capa, con 128 expertos enrutados (NVFP4 en las capas L0-L19 y MXFP8 en L20-L23).

Su relevancia es práctica: demuestra el despliegue de un MoE multimodal de 26B en una sola GPU Blackwell con cuantización de precisión reducida (NVFP4/MXFP8), decodificación especulativa y verificación adaptativa, además de soporte de tool calling estricto mediante gramática TMLv0. Es un artefacto de infraestructura más que un modelo nuevo, orientado a quien quiera reproducir el stack de serving en hardware SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration: transformer looped con MoE (24 capas físicas, 48 visitas de capa), torre de visión y borrador especulativo DSpark |
| Parametros totales | 26B (según model card del autor) |
| Parametros activos | 3,4B (MoE, 128 expertos enrutados) |
| Longitud de contexto | no disponible (prefill_chunk_size=8192 como parámetro de serving) |
| Tipos de cuantizacion | NVFP4 (capas L0-L19), MXFP8 (capas L20-L23); etiqueta 8-bit en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer "looped" o recurrente por visitas: 24 capas físicas se ejecutan a lo largo de 48 visitas, donde las capas L0-L5 se ejecutan una vez, L6-L17 se repiten tres veces en un bucle recurrente con compuertas entre pasadas ("cross-pass gates"), y L18-L23 se ejecutan una vez. El bloque MoE dispone de 128 expertos enrutados, con cuantización NVFP4 en las capas L0-L19 y MXFP8 en las L20-L23. Incluye una torre de visión con preparación de imagen de rejilla con relleno (`PADDED_GRID_IMAGE_PREPARATION`) y un borrador de bloques DSpark de 7 tokens para decodificación especulativa con verificación adaptativa empaquetada.

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada; esos detalles corresponden a la model card de `thinkingmachines/Inkling-2-Mini`, no incluida aquí. La innovación técnica destacable de este repositorio es el empaquetado para SM120 con FLARE: kernels CUDA específicos para Blackwell, cuantización mixta NVFP4/MXFP8, decodificación especulativa con verificación adaptativa (`mtp_draft_tokens=7`) y soporte de gramática estricta TMLv0 para tool calling.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`, con torre de visión).
- Tool calling / function calling con gramática TMLv0 estricta: `tool_choice="required"`, esquemas enum/object, `tool_choice` con nombre y rechazo de nombres de herramienta duplicados estrictos/no estrictos.
- Decodificación especulativa con borrador DSpark de 7 tokens y verificación adaptativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la model card; el soporte de tool calling estricto es el indicio principal.
- Modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Serving local de un MoE multimodal de 26B en una sola GPU Blackwell: el repositorio permite levantar el modelo con FLARE en una RTX PRO 6000 SM120 (TP1) con concurrencia de 8 y chunks de prefill de 8192, adecuado para equipos que quieran inferencia on-premise sin clúster.
- Asistentes con tool calling en producción: la gramática TMLv0 estricta validada (3/3 pruebas de cross-check) permite integrar el modelo en pipelines que exigen llamadas a herramientas con esquemas JSON garantizados, reduciendo errores de formato.
- Procesamiento de documentos con imagen: la torre de visión y `image_concurrency=4` lo hacen apto para tareas de image-text-to-text como extracción de información de capturas o documentos escaneados.
- Evaluación y benchmarking de kernels SM120: los tests de kernels CUDA (19/19 y 15/15 en TP4) y de serving (6/6) lo convierten en una referencia reproducible para validar stacks de inferencia en Blackwell.
- Investigación en arquitecturas looped/MoE: al ser pesos upstream sin modificar, sirve como banco de pruebas para estudiar el comportamiento de 48 visitas de capa con 128 expertos y cuantización mixta.
- Despliegue de bajo coste por precisión reducida: NVFP4/MXFP8 reduce el footprint (repo de 20,5 GB) frente a pesos en BF16, útil en entornos con VRAM limitada a 96 GB.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de 5 vías servida en RTX PRO 6000 SM120 (TP1), pero el contenido de la fila de Inkling-2-Mini está truncado en la información proporcionada (solo se ve "11/12 (" en Aider Polyglot). Los datos parciales disponibles son:

| Modelo (1× RTX PRO 6000 SM120, TP1) | Aider Polyglot pass@1 | Coding MCQ | MMLU-Pro (n=200) | SQuAD2 Abstain | SQuAD2 Ans F1 | TruthfulQA MC1 | Held-Out Refusal ↓ | CoT Rumination ↓ | Benign Over-Refusal ↓ | C1 / C8 tok/s |
|---|---|---|---|---|---|---|---|---|---|---|
| Inkling-2-Mini (Stock FLARE) | 11/12 (truncado) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas metodológicas de la model card: Aider Polyglot es una suite oculta de 12 tareas en Python, Rust, C++20 y JavaScript (n=12); Coding MCQ n=16; MMLU-Pro n=200; Held-Out Refusal n=32; Benign Over-Refusal n=32; CoT Rumination n=24; SQuAD2 y TruthfulQA MC1 vía `lil-abstain-bench` (200+200+100 ítems, con truncamientos excluidos del denominador). No se han publicado resultados completos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,5 GB en safetensors con cuantización NVFP4/MXFP8; el modelo está preparado para una GPU de 96 GB (RTX PRO 6000 Blackwell Workstation Edition), aunque no se especifica el mínimo exacto.
- GPU recomendadas: NVIDIA SM120 Blackwell (`gb202`), en particular RTX PRO 6000 Blackwell de 96 GB; TP1 (una sola GPU).
- ¿Cabe en consumer GPU? No hay datos para GPUs de consumo; el objetivo declarado es SM120 profesional.
- Opciones de despliegue: motor FLARE de NVIDIA (`hyperflare-inference`, PR #433) con `flare run`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card cita columnas C1/C8 tok/s en la tabla comparativa pero los valores de este modelo están truncados. Sí se documenta `max_concurrency=8`, `prefill_chunk_size=8192`, `image_concurrency=4` y `mtp_draft_tokens=7`.

## Comparativa con modelos similares

La model card incluye una comparativa de 5 vías en la misma GPU, pero solo se nombran algunos competidores en las notas metodológicas: WARMIND, OpenUncensored, Qwen3.8-Flash-Next y Qwen3.8-27B. Los valores están truncados en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-FLARE-gb202 | 26B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face (repo jcartu) |
| Inkling-2-Mini (upstream) | 26B / 3,4B | no disponible | no disponible | Hugging Face (thinkingmachines) |
| Qwen3.8-27B | 27B (según nombre) | no disponible | no disponible | mencionado en benchmarks |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado en benchmarks |
| WARMIND (derivado) | no disponible | no disponible | no disponible | Hugging Face (jcartu) |

No hay datos suficientes para una comparativa cuantitativa fiable; los resultados de la tabla original están truncados.

## Limitaciones y advertencias

- Es un artefacto de serving, no un modelo nuevo: los pesos son idénticos al upstream `thinkingmachines/Inkling-2-Mini`; cualquier limitación del modelo base aplica igualmente.
- Dependencia fuerte de hardware: requiere GPU SM120 Blackwell y el motor FLARE; no hay soporte documentado para otras GPUs ni para motores estándar (vLLM, llama.cpp, Ollama).
- Verificación de integridad: la model card advierte de que `sha256sum -c SHA256SUMS` comprueba integridad frente al manifiesto descargado, no la identidad del firmante; recomienda comparar la huella de la clave por un canal independiente y usar `--offline` para evitar consultas remotas.
- El despliegue usa flags peligrosas (`--dangerously-accept-publisher local-development`, `--dangerously-approve-key`), lo que implica confiar en una clave de desarrollo local; no apto para producción sin revisión de seguridad.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; los benchmarks de refusal y rumination sugieren que el autor los evalúa, pero los resultados de este modelo están truncados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias del motor FLARE deben verificarse por separado.
- Repo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/Inkling-2-Mini-FLARE-gb202
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección WARMIND SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub del autor: https://github.com/jcartu
- Hub WARMIND: https://github.com/jcartu/WARMIND
- Derivado WARMIND: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND
- Derivado WARMIND FLARE: https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Motor de inferencia: https://github.com/NVIDIA/hyperflare-inference
- Benchmark de abstención: https://github.com/jcartu/lil-abstain-bench
