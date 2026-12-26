# Hug-medved/KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF

## Resumen

KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF es una version cuantizada en formato GGUF de un derivado del modelo de codigo KAT-Coder-V2.5-Dev (arquitectura MoE 35B-A3B, 256 expertos enrutados por capa) desarrollado originalmente por Kwaipilot. Este artefacto concreto ha sido publicado por el usuario Hug-medved y aplica sobre el checkpoint base una reduccion de expertos por capa de 256 a 128 (REAP-50), una ablacion heredada de checkpoints previos (eliminacion de rechazos), un cabezal MTP (Multi-Token Prediction) transplantado para decodificacion especulativa y una cuantizacion mixta Q4_K_M con el bloque MTP en Q6_K.

El objetivo es hacer viable un modelo MoE de codigo en una unica GPU consumer de 16 GB, manteniendo 131.072 tokens de contexto y la capacidad de decodificacion especulativa mediante el drafter `draft-mtp` de llama.cpp. Es relevante ahora porque existen muy pocos artefactos publicados de modelos de codigo MoE abliterados y podados con MTP funcional en ese rango de VRAM, y porque el autor aporta evidencia verificable (JSON de velocidad, sumas SHA-256 y resultados de un harness agente de cinco tareas).

No obstante, es importante subrayar que la informacion disponible no incluye evaluaciones de benchmarks estandar (SWE-bench, LiveCodeBench, etc.), que la calibracion del MTP se hizo sobre 64 secuencias de 1.024 tokens y que el cabezal MTP proviene de otro modelo sin reentrenamiento. Se trata, por tanto, de un artefacto experimental orientado a investigacion y uso local controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3.5-moe) con cabezal MTP; 40 capas MoE en el decoder |
| Parametros totales | 35B-A3B segun la nomenclatura del modelo base; recuento exacto no disponible |
| Parametros activos | A3B (aproximadamente 3B activos) segun nomenclatura del modelo base; no disponible el recuento verificado |
| Longitud de contexto | 131072 tokens |
| Tipos de cuantizacion | Q4_K_M base; bloque MTP en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Kwaipilot/KAT-Coder-V2.5-Dev es un MoE de 35B-A3B con 256 expertos enrutados por capa, especializado en generacion de codigo, y no incluia cabezal MTP en su version publicada. Sobre el se aplicaron, en cadena: una abliteracion de clase Philadelphia (KridgeDookie), la adicion de un cabezal MTP de 19 tensores (proveniente de Myric, que a su vez lo transfirio de Qwen3.6-35B-A3B sin fine-tuning), una poda REAP-50 de 256 a 128 expertos por capa en las 40 capas del decoder (con el conjunto de indices recuperado bit a bit de Ttimms REAP-50 base) y una poda adicional del cabezal MTP de 256 a 128 expertos mediante calibracion REAP propia.

La calibracion del MTP se realizo sobre los estados ocultos del backbone ya podado y abliterado, con 64 secuencias de hasta 1.024 tokens de `evol-codealpaca-v1` (seed 42), totalizando 290.864 incidencias token-experto enrutadas. El criterio REAP utilizado es la media de la norma L2 de la salida bruta del experto enrutado multiplicada por el peso normalizado del top-8 del router; se conservaron los 128 expertos de mayor saliencia. La cuantizacion final emplea Q4_K_M en el resto del modelo y sube a Q6_K los tensores de computo del bloque MTP (atencion, expertos, expertos compartidos y `nextn.eh_proj`) para incrementar la tasa de aceptacion de la decodificacion especulativa de 0,33–0,44 a 0,628–0,678 con `--spec-draft-n-max 1`. No se uso imatrix.

## Capacidades

- Generacion de texto y codigo, con orientacion a tareas de programacion.
- Decodificacion especulativa con `draft-mtp` en llama.cpp b13413, con aceptacion verificada entre 0,628 y 0,678.
- Contexto efectivo de 131.072 tokens, verificado hasta ~130.000 en el test de velocidad.
- Capacidad conversacional (tag `conversational`) y uso como endpoint compatible.
- Razonamiento multi-step agente en pruebas internas del autor (harness de 5 tareas, 20/25 a 25/25 puntos).
- Al estar abliterado, no aplica rechazos de contenido, aunque su utilidad real en tareas de programacion no esta validada frente al modelo base.
- No se declaran capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Autocompletado de codigo en IDE local: la ventana de 131k tokens permite mantener en contexto varios archivos del repositorio y el bloque MTP acelera la generacion de tokens repetitivos propios del codigo.
- Asistentes agenticos de refactorizacion: el modelo fue validado con un harness agente de cinco tareas (incluyendo herramientas CLI), lo que sugiere utilidad en bucles de edicion y ejecucion supervisados localmente.
- Evaluacion de seguridad y estudios de abliteracion: al heredar una ablacion de clase Philadelphia sobre un MoE de codigo, sirve para investigar como afecta la poda REAP y la ablacion a la calidad y a los sesgos.
- Experimentacion con decodificacion especulativa MTP: la combinacion Q4_K_M + MTP Q6_K con drafter `draft-mtp` es un caso concreto reproducible para medir aceptacion y throughput en llama.cpp.
- Inferencia en una sola RTX 4080 SUPER 16 GB: el autor reporta 14,2 GiB de VRAM a 131k de contexto, lo que encaja en estaciones de trabajo con una GPU consumer.
- Prototipado de pipelines internos de generacion de codigo sin acceso a APIs externas, con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (SWE-bench, LiveCodeBench, MMLU, HumanEval) en la informacion disponible. Los unicos datos aportados por el autor son:

| Prueba | Resultado |
|---|---|
| Harness agente 5 tareas (25 puntos) | 20/25 (run 1, con timeout de 300 s en `t08_cli`), 25/25 (run 2), 25/25 (run 3) |
| Aceptacion MTP (`--spec-draft-n-max 1`) | 0,628–0,678 (frente a 0,33–0,44 en variantes todo Q4) |
| Contexto probado en velocidad | 8.192 / 32.000 / 130.000 tokens, max 256 generados |
| Hardware de prueba | RTX 4080 SUPER 16 GB, llama.cpp b13413 |

## Requisitos de hardware

- VRAM: aproximadamente 14,2 GiB a 131.072 tokens de contexto con Q4_K_M + MTP Q6_K y un solo slot.
- GPU de 16 GB: validado en RTX 4080 SUPER; deberia funcionar tambien en RTX 4090, RTX 5070 Ti/5080 16 GB y GPUs profesionales con al menos 16 GB.
- GPUs mayores (A100 40/80 GB, H100, L40S) permitirian mayor paralelismo de slots y contextos, aunque no hay mediciones publicadas para ellas.
- No cabe en GPUs consumer de 8 o 12 GB a contexto completo; a contextos reducidos podria requerir pruebas adicionales no disponibles.
- Despliegue: llama.cpp b13413 (commit `b8d32bd4fb5af838843a6616776b9a44dc3ac`), con soporte de `draft-mtp`. No hay confirmacion de compatibilidad con Ollama, vLLM o TGI en la informacion disponible.
- Throughput: solo se reportan tasas de aceptacion de MTP; no se ofrecen tokens por segundo concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTP / especulacion | Licencia | Estado |
|---|---|---|---|---|---|
| Hug-medved/KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF (este) | 35B-A3B (post-poda REAP-50) | 131.072 | Si, `draft-mtp` funcional | Apache 2.0 | GGUF Q4_K_M/Q6_K |
| Kwaipilot/KAT-Coder-V2.5-Dev | 35B-A3B | no disponible | No (sin MTP en release base) | Apache 2.0 | Checkpoint original |
| Ttimms/KAT-Coder-V2.5-Dev-REAP-50-bf16 | 35B-A3B podado | no disponible | No | Apache 2.0 | BF16, mayor VRAM |
| jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED | 35B-A3B | no disponible | Si, MTP transplantado | Apache 2.0 | BF16 sin REAP |

## Limitaciones y advertencias

- Modelo abliterado: el rechazo de contenido ha sido eliminado; puede producir salidas no apropiadas y no es apto para despliegue sin filtrado adicional.
- Sin benchmarks estandar: no hay evidencia de que la poda REAP-50 al 50% y la ablacion preserven la calidad de codigo del modelo base.
- El cabezal MTP proviene de otro modelo (Qwen3.6-35B-A3B) y no se reentreno; su aceptacion cae a 0,33–0,44 si se cuantiza tambien como Q4_K, por lo que el rendimiento depende del bloque Q6_K.
- Calibracion MTP con solo 64 secuencias de 1.024 tokens; puede estar sesgada hacia codigo de `evol-codealpaca-v1`.
- El harness agente del autor solo pasa 25/25 en 2 de 3 ejecuciones y con 5 tareas; no es una evaluacion exhaustiva.
- El nombre incluye "heretic" pero la herramienta `p-e-w/heretic` no se utilizo; es una etiqueta heredada que puede confundir.
- Al no declarar idiomas soportados, la cobertura multilingue no esta garantizada.
- No se ha probado con mas de un slot ni con `--spec-draft-n-max` superior a 1.
- Licencia Apache 2.0 heredada del modelo base, pero la cadena de derivaciones (abliteracion, poda, MTP) no ha sido revisada juridicamente en dicha ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Hug-medved/KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF
- Carpeta de evidencia: https://huggingface.co/Hug-medved/KAT-Coder-V2.5-Dev-REAP-50-abliterated-MTP-GGUF/tree/main/evidence
- Modelo base: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Checkpoint abliterado origen: https://huggingface.co/KridgeDookie/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Checkpoint con MTP: https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED
- Checkpoint REAP-50: https://huggingface.co/Ttimms/KAT-Coder-V2.5-Dev-REAP-50-bf16
- Cabezal MTP original: https://huggingface.co/Myric/KAT-Coder-V2.5-Dev-MTP-head
- Modelo origen del cabezal MTP: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/theblackcat102/evol-codealpaca-v1
- Criterio REAP: https://github.com/CerebrasResearch/reap
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp usada: https://github.com/ggml-org/llama.cpp/releases/tag/b13413
