# arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF

## Resumen

Hy-Memory-30B-A3B-LibreChat-GGUF es la exportacion a formato GGUF (Q4_K_M con imatrix CUDA) del modelo profesor de memoria y titulos para LibreChat desarrollado por el usuario arvedo. No es un asistente conversacional de proposito general: es un modelo especializado en dos tareas concretas dentro de la integracion con LibreChat, la actualizacion de memoria persistente (operaciones `set_memory` y `delete_memory`) y la generacion de titulos de conversacion en 28 idiomas.

El modelo es un MoE de 30.064.725.888 parametros totales con aproximadamente 3B activos, construido sobre la arquitectura Hy-V3 y entrenado con contexto nativo de 262.144 tokens, incluyendo QAT a 32.768 tokens y QAT-DPO on-policy. La version publicada corresponde al checkpoint `v2-clean-b4` con DPO aplicado (`b4-dpo`), cuantizada a partir del padre NVFP4.

Su relevancia practica es que permite a colaboradores con GPUs de 16 GB o Macs generar trazas de entrenamiento para el dataset sintetico `librememo-v2-synth-factory`, sirviendo como profesor en un pipeline de destilacion hacia un estudiante compacto LibreMemo de 1.8B con embeddings offloaded a RAM/NVMe. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Hy-V3, tag `hy_v3`) |
| Parametros totales | 30.064.725.888 |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 262.144 tokens nativos; QAT a 32.768 |
| Tipos de cuantizacion | Q4_K_M con imatrix (CUDA SM120); padre en NVFP4 |
| Idiomas soportados | 28: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); padre en NVFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Hy-V3, con 30B parametros totales y aproximadamente 3B activos por token. Soporta 262.144 tokens de contexto nativo y fue entrenado con QAT (quantization-aware training) a 32.768 tokens, seguido de QAT-DPO on-policy, lo que da lugar al checkpoint `b4-dpo` publicado. La cuantizacion GGUF Q4_K_M se genero con imatrix calibrado en CUDA SM120 a partir del padre NVFP4, con el fichero de calibracion `imatrix_v2_b4.dat`.

El entrenamiento se centro en dos tareas especificas de LibreChat: operaciones de memoria (alta, borrado y disciplina de operacion cero) y generacion de titulos de conversacion multilingues. El dataset de entrenamiento auditado es `arvedo/librememo-v2-teacher-training-data`. El modelo forma parte de un pipeline de destilacion: este profesor de 30B se destila hacia el estudiante `LibreMemo_1.8B_E312.7M-642.0M`, un modelo `DDPLQwen4ExpForCausalLM` con Looped Per-Layer Embeddings que offloada ~1.47B parametros de embedding a RAM o NVMe y mantiene solo ~343.9M pesos activos en VRAM, repitiendo un nucleo compartido de 12 capas entre 1 y 3 veces por token.

## Capacidades

- Actualizacion de memoria persistente de LibreChat mediante operaciones estructuradas `set_memory` y `delete_memory`.
- Disciplina de operacion cero (no emitir operaciones cuando no procede), con 87,50% en el gate 6a.
- Generacion de titulos de conversacion en 28 idiomas (97,96% en gate 6d sobre 196 muestras).
- Manejo de titulos con entradas cortas (100% en gate 6m sobre 8 sondas).
- Razonamiento con esfuerzo configurable (reasoning effort), con 100% en gate 6c sobre 500 muestras.
- Tool calling / function calling dentro del flujo de LibreChat (65,62% en gate 6b sobre 160 muestras).
- Procesamiento de prompts largos en cuantizacion Q4 (69,05% en gate 6e sobre 126 muestras).
- Capacidad multilingue no inglesa (84,52% en gate 6f sobre 465 muestras).
- Soporte de etiquetas think mediante el parser `hy_v3_v2_reasoning_parser.py` incluido en el repo.

## Casos de uso

- Generacion de trazas de entrenamiento para destilacion: el modelo actua como profesor para producir datos sinteticos del dataset `librememo-v2-synth-factory`, permitiendo a colaboradores con GPU de 16 GB contribuir al pipeline sin necesidad de infraestructura de 30B en produccion.
- Gestion de memoria persistente en LibreChat: el modelo decide que hechos guardar, actualizar o borrar en las claves validas (`user_preferences`, `conversation_context`, `personal_information`, `learned_facts`) con un limite de 2000 tokens, manteniendo coherencia entre turnos.
- Titulacion automatica de conversaciones multilingues: genera titulos estructurados o por completion en cualquiera de los 28 idiomas soportados, integrandose en `librechat.yaml` con `titleConvo: true` y `titleMethod: structured`.
- Entorno de desarrollo local en GPU de consumo: con `-ngl 99 -ot ".ffn_.*_exps.=CPU"` y contexto de 32.768 tokens cabe en una RTX 4080 SUPER o 5060 Ti de 16 GB con al menos 32 GB de RAM del sistema.
- Validacion de calidad de un estudiante compacto: sirve como referencia para comparar las salidas del LibreMemo 1.8B en las mismas tareas de memoria y titulos antes de desplegarlo en produccion.
- Despliegue en Mac Studio o DGX Spark con contexto completo: usando `-c 0` se aprovechan los 262.144 tokens nativos para escenarios de memoria sobre conversaciones muy largas.
- Servicio OpenAI-compatible local: expuesto via `llama-server` en el puerto 8010 con endpoint `/v1`, se integra como endpoint custom en LibreChat sin dependencias externas.

## Benchmarks y rendimiento

Resultados del padre NVFP4 sobre 500 muestras no vistas (Gate-6) y Gate 6m, comparando checkpoints:

| Gate | `v2-clean-b2` | `v2-clean-b3` (b3-sft) | `v2-clean-b4` (b4-sft) | `v2-clean-b4` (b4-dpo, publicado) |
|---|---|---|---|---|
| 6a Disciplina de operacion cero | 93,06% (134/144) | 88,89% (128/144) | 75,00% | 87,50% (126/144) |
| 6b Tool calls | 63,12% (101/160) | 68,12% (109/160) | 63,75% | 65,62% (105/160) |
| 6c Reasoning effort | 99,40% (497/500) | 99,80% (499/500) | 100,00% | 100,00% (500/500) |
| 6d Titulos en 28 idiomas | 93,88% (184/196) | 97,96% (192/196) | 97,96% | 97,96% (192/196) |
| 6e Prompt largo (Q4) | 69,05% (87/126) | 73,02% (92/126) | 61,11% | 69,05% (87/126) |
| 6f Multilingue (no ingles) | 83,66% (389/465) | 85,81% (399/465) | 80,00% | 84,52% (393/465) |
| 6m Titulos de entrada corta (8 sondas) | — | — | 87,50% (7/8) | 100,00% (8/8) |

El autor indica que el benchmark de paridad GGUF frente a NVFP4 sobre 500 muestras de `v2-b4` esta pendiente. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M ocupa 18,24 GB (16,98 GiB); con offload de expertos a CPU cabe en 16 GB de VRAM.
- GPU de 16 GB: RTX 4080 SUPER o RTX 5060 Ti 16 GB, requieren al menos 32 GB de RAM del sistema y el flag `-ot ".ffn_.*_exps.=CPU"` con `-c 32768`.
- GPU de 24 GB o mas: RTX 4090, RTX 5090, A100 o H100; el autor recomienda usar el padre NVFP4 en vLLM para throughput FP4 nativo.
- Apple Silicon: Mac Studio con RAM alta para contexto completo; tambien Colab T4/L4 en modo hibrido CPU/GPU.
- Contexto completo de 262.144 tokens: requiere Mac Studio de RAM alta, DGX Spark o estacion de trabajo; se activa con `-c 0`.
- Opciones de despliegue: `llama-server` de llama.cpp con `--jinja -fa on`; el autor desaconseja fijar `max_tokens` en las peticiones. Compatible con endpoint OpenAI `/v1` para LibreChat. Para NVFP4, vLLM.
- Cuantizacion de KV cache: `-ctk q8_0 -ctv q8_0` con `--kv-unified` para reducir huella de contexto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales / ~3B activos | 262.144 | Memoria y titulos LibreChat (profesor) | Apache 2.0 | GGUF en HF, NVFP4 en HF |
| LibreMemo_1.8B_E312.7M-642.0M | 1.8B (343.9M activos en VRAM) | no disponible | Estudiante destilado para las mismas tareas | no disponible | Pendiente de publicacion segun model card |
| Hy-Memory-30B-A3B-LibreChat-NVFP4 | 30B totales / ~3B activos | 262.144 | Mismo modelo en formato NVFP4 para vLLM | Apache 2.0 | HF |

No se dispone de comparativas con modelos de proposito general comparables en la informacion proporcionada, dado que este modelo esta especializado en tareas concretas de LibreChat.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional de proposito general; su uso esta restringido a operaciones de memoria y generacion de titulos de LibreChat.
- El gate 6b (tool calls) se queda en 65,62%, y el gate 6e (prompt largo en Q4) en 69,05%, lo que indica margen de error relevante en produccion para esas tareas.
- El gate 6a (disciplina de operacion cero) baja del 93,06% de `b2` al 87,50% en el checkpoint publicado; el autor mantiene `b3` como build legacy por reproducibilidad.
- La paridad GGUF frente a NVFP4 no se ha validado aun sobre las 500 muestras de `v2-b4`; los resultados mostrados corresponden al padre NVFP4, no al GGUF.
- El rendimiento en prompts largos cae en cuantizacion Q4 respecto al padre, segun el propio gate 6e.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones generales (MMLU, HumanEval, GSM8K).
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta pensado como profesor de destilacion y su uso directo en produccion no es el objetivo declarado por el autor.
- El contexto completo de 262.144 tokens requiere hardware de gama alta (Mac Studio de RAM alta, DGX Spark o estacion de trabajo), no disponible en GPUs de consumo.
- El repo incluye ficheros de soporte especificos (`imatrix_v2_b4.dat`, `chat_template.jinja`, `hy_v3_v2_reasoning_parser.py`) necesarios para el correcto funcionamiento; su omision puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Modelo padre NVFP4: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Repositorio GitHub: https://github.com/Arvedo/librememo
- Dataset de entrenamiento limpio: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Dataset de entrenamiento auditado del profesor: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data
- Dataset sintetico de destilacion: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Tokenizer del estudiante: https://huggingface.co/arvedo/librememo-v2-tokenizer
