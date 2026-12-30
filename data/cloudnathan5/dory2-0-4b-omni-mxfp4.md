# cloudnathan5/Dory2.0-4B-Omni-MXFP4

## Resumen

Dory2.0-4B-Omni-MXFP4 es una distribucion cuantizada en formato OCP microscaling (MXFP4 + MXFP8) del modelo multimodal any-to-any Dory2.0-4B-Omni, publicada por cloudnathan5 a partir del checkpoint BF16 original. El modelo combina un backbone LLM de NVIDIA (familia Nemotron-Labs Dory 2.0, 4B) con torres de vision y audio heredadas de Nemotron-3-Nano-Omni-30B-A3B-Reasoning, lo que le permite aceptar y generar texto, imagen y audio en un unico modelo de algo mas de 5.500 millones de parametros totales.

La cuantizacion mezcla 208 matrices en MXFP4 (E2M1 con exponentes compartidos UE8M0 por grupo de 32), 192 matrices en MXFP8 y 374 tensores que permanecen en BF16 (embeddings, norms, conv1d, gates y las torres multimodales completas). El resultado reduce el peso en disco de 10,36 GiB (BF16) a 5,90 GiB y la VRAM a 6,20 GiB, manteniendo compatibilidad con decodificacion especulativa propia mediante `loop_draft`.

Es relevante ahora porque permite servir un modelo omni (vision + ASR + texto) en GPUs de gama media con vLLM, empleando un formato abierto OCP con soporte via Marlin W4A16 en SM75+ y rutas nativas en Blackwell, y con una licencia permisiva (OpenMDW-1.1 para el LLM y NVIDIA Open Model Agreement para los encoders).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone LLM Dory 2.0 (loop recurrente controlado por `n_recurrent_loops`) + torres multimodales: vision `C-RADIOv4-H` (`vision_model` + `mlp1`) y audio `Parakeet-TDT-0.6B-v2` (`sound_encoder` + `sound_projection`) |
| Parametros totales | 4.424.624.960 (metadatos del Hub); la model card cita 5.56B totales |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de despliegue con `--max-model-len 8192`) |
| Tipos de cuantizacion | Mixta: 208 matrices OCP MXFP4 (E2M1, UE8M0 grupo 32), 192 matrices MXFP8, 374 tensores en BF16; torres de vision y audio en BF16 |
| Idiomas soportados | no disponible |
| Licencia | `openmdw-1.1-and-nvidia-open-model-agreement` (LLM backbone OpenMDW-1.1; encoders de vision y audio NVIDIA Open Model Agreement) |
| Formato de pesos | safetensors (repo de 6.3 GB; 5,90 GiB en disco / 6,20 GiB en VRAM) |

## Arquitectura y entrenamiento

El modelo es un any-to-any multimodal construido sobre el backbone LLM NVIDIA-Nemotron-Labs-Dory2.0-4B. La innovacion arquitectonica destacada por el autor es un mecanismo de bucle recurrente configurable en inferencia mediante `n_recurrent_loops` (valores 1 a 4), lo que permite intercambiar calidad por coste computacional sin cambiar los pesos. Ademas, el modelo es compatible con decodificacion especulativa auto-generada `loop_draft`, que reutiliza el propio bucle recurrente como borrador con 1 loop (`draft_loops: 1`) y varios tokens especulativos (`num_speculative_tokens: 3`).

Las torres multimodales no se cuantizan: `vision_model` (C-RADIOv4-H), `mlp1`, `sound_encoder` (Parakeet-TDT-0.6B-v2) y `sound_projection` permanecen en BF16, de modo que la cuantizacion solo afecta al LLM y no degrada los encoders. La asignacion de precision por tensor sigue una estrategia de sensibilidad `searched-3p5gb` (la misma que la build NVFP4) y se documenta en `quantization_allocation.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; el autor remite a las tablas de la BF16 para el detalle de razonamiento y multimodal.

## Capacidades

- Generacion de texto, razonamiento y matematicas (verificado con una prueba de GSM8K en modo sanity, 8/10 aciertos con `N=10`).
- Entrada y salida any-to-any: texto, imagen y audio (pipeline `any-to-any`).
- Vision: descripcion y comprension de imagenes (evaluado con captions MMStar, 5/5 correctas).
- Audio / ASR: reconocimiento de voz (evaluado en LibriSpeech clean con WER del 3,40 %).
- Decodificacion especulativa propia mediante `loop_draft` (verificada en texto, imagen y audio).
- Ajuste en inferencia de `n_recurrent_loops` (1, 2, 3 o 4) para equilibrar calidad y computo, con opcion `recurrent_kv_cache_mode: last_loop` para mantener la memoria de KV cache del modo 1 loop.
- Soporte de despliegue en vLLM (rama especifica `dory2-rebase-20261103`) con plugin `vllm_plugin`.
- Tool calling / function calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- ASR en produccion: transcribir audio a texto con el encoder Parakeet-TDT-0.6B-v2 integrado y latencia reducida gracias a la cuantizacion (6,20 GiB de VRAM). La verificacion reportada muestra un WER del 3,40 % en LibriSpeech clean, apto para transcripcion de reuniones o subtitulado.
- Atencion al cliente multimodal: recibir imagen (captura de pantalla, ticket) y audio del usuario y responder en texto con un solo modelo de 8192 tokens de contexto, sirviendo con vLLM y `--max-num-seqs 16` para throughput moderado en GPUs de gama media.
- Asistente de accesibilidad: describir imagenes e interpretar mensajes de voz de forma unificada, aprovechando que las torres de vision y audio se mantienen en BF16 sin degradacion por la cuantizacion.
- Razonamiento matematico ligero (GSM8K reproducido en 8/10 con N=10): util como asistente domestico o educativo desplegable en RTX 4090/A10 sin requisitos de VRAM alta.
- Evaluacion y benchmarking de cuantizacion: el repo incluye `quantization_allocation.json` y permite alternar `n_recurrent_loops` 1-4 y decodificacion `loop_draft`, sirviendo de banco de pruebas para estudiar el compromiso precision/coste en MXFP4+MXFP8.
- Despliegue en Blackwell con NVFP4/MXFP8 nativo: al ser compatible con SM100/SM120/SM121 y con Marlin W4A16 en SM75+, permite una misma build sobre Turing, Ampere, Ada, Hopper y Blackwell sin recompilar.
- Enrutado multimodal en pipelines de datos: clasificar o etiquetar contenido mixto (audio+imagen+texto) en procesos batch a traves de la API de vLLM.

## Benchmarks y rendimiento

Resultados reportados por el autor en la rama vLLM de Dory 2.0 (K=2 y K=4):

| Metrica | Resultado MXFP4 | Baseline BF16 |
|---|---|---|
| GSM8K sanity (N=10) | 8/10 | 3/3 (smoke check) |
| Vision MMStar (captions) | 5/5 correctas | 5/5 correctas |
| Audio WER LibriSpeech clean (20 clips) | 3,40 % (15/441) | 3,63 % (16/441) |
| Decodificacion `loop_draft` (K=4, k=1) | PASS (texto + imagen + audio) | PASS |

No se han publicado en la informacion disponible tablas comparativas frente a modelos de 12B–30B ni resultados de MMLU, HumanEval u otros benchmarks estandar; el autor remite a la model card de la BF16 para el escalado de `k`. No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada: 6,20 GiB (frente a 10,52 GiB en BF16); 5,90 GiB en disco.
- GPUs soportadas: Marlin W4A16 en SM75+ (Turing, Ampere, Ada, Hopper) y rutas nativas/aceleradas en Blackwell (SM100/SM120/SM121).
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) y en GPUs de 8–12 GB como RTX 3060 Ti/4060 Ti para inferencia con secuencias cortas; el modelo ocupa ~6,2 GiB mas KV cache.
- Opciones de despliegue: vLLM (rama `dory2-rebase-20261103` con `VLLM_USE_PRECOMPILED=1` y plugin `vllm_plugin`), con parametros sugeridos `--dtype bfloat16 --max-model-len 8192 --max-num-seqs 16 --hf-overrides '{"n_recurrent_loops": 4}'`. Existe tambien build GGUF en `cloudnathan5/Dory2.0-4B-Omni-GGUF` (8-pack + `mmproj`).
- Latencia y throughput: no disponibles como cifras; la verificación reporta PASS en `loop_draft` con K=4, k=1, pero sin mediciones explicitas de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Rendimiento multimodal |
|---|---|---|---|---|---|
| Dory2.0-4B-Omni-MXFP4 (este) | ~4,42B (5,56B citados) | 8192 | OpenMDW-1.1 + NVIDIA Open Model Agreement | safetensors MXFP4/MXFP8/BF16 | WER 3,40 % LibriSpeech clean; 5/5 MMStar captions |
| Dory2.0-4B-Omni-BF16 | mismo backbone | 8192 | OpenMDW-1.1 + NVIDIA Open Model Agreement | safetensors BF16 (10,36 GiB) | WER 3,63 %; 5/5 MMStar |
| Dory2.0-4B-Omni-FP8 | mismo backbone | 8192 | OpenMDW-1.1 + NVIDIA Open Model Agreement | safetensors FP8 E4M3 (6,96 GiB) | no disponible |
| Dory2.0-4B-Omni-NVFP4 | mismo backbone | 8192 | OpenMDW-1.1 + NVIDIA Open Model Agreement | NVFP4 + MXFP8 (5,97 GiB) | no disponible |
| Dory2.0-4B-Omni-GGUF | mismo backbone | 8192 | OpenMDW-1.1 + NVIDIA Open Model Agreement | GGUF 8-pack + mmproj | no disponible |

Comparativa externa con modelos de 12B–30B multimodales no disponible en la informacion.

## Limitaciones y advertencias

- El modelo es un derivado cuantizado del checkpoint BF16 de cloudnathan5; el autor ni el repositorio estan afiliados oficialmente a NVIDIA, aunque las licencias de origen son OpenMDW-1.1 y NVIDIA Open Model Agreement.
- La cuantizacion MXFP4 puede introducir degradacion en tareas sensibles; los benchmarks solo cubren GSM8K sanity (N=10), captions MMStar (5/5) y ASR (20 clips), muestras muy pequenas para conclusiones de produccion.
- Restricciones de licencia: el backbone LLM esta bajo OpenMDW-1.1 y los encoders de vision y audio bajo NVIDIA Open Model Agreement; el uso comercial exige cumplir ambas, incluida la atribucion a NVIDIA.
- Contexto limitado a 8192 tokens; no apto para documentos o conversaciones muy largas.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingue.
- Riesgo de alucinacion en generacion de texto y descripcion de imagenes no mitigado explicitamente.
- El uso requiere una rama especifica de vLLM (`dory2-rebase-20261103`, PR vllm-project/vllm#69214) y el plugin `vllm_plugin` del repo BF16; no es un despliegue estandar de vLLM sin parches.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face (repositorio): https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-MXFP4
- Modelo base BF16: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-BF16
- Build FP8: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-FP8
- Build NVFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-NVFP4
- Build GGUF: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-GGUF
- Backbone LLM original: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Encoders vision/audio: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Repositorio vLLM rama Dory 2.0: https://github.com/fladhak/vllm/tree/dory2-rebase-20261103 (commit `ff70447f1857821d232112f52091037130156fb5`)
