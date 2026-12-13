# ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition

## Resumen

Qwen4-35B-A3B-CIRU-Blackwell-Edition es una cuantización y empaquetado de inferencia del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario ciruai. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a tareas multimodales (image-text-to-text) y de contexto largo. La edición Ciru no modifica los pesos conceptualmente: los cuantiza a NVFP4/W4A16 y los acompaña de un runtime SGLang optimizado para la arquitectura Blackwell (sm_120a) de NVIDIA.

El objetivo de esta edición es hacer viable la inferencia del modelo completo en una única GPU de consumo, concretamente una RTX 5090 de 32 GB de VRAM, mediante cuantización de pesos a 4 bits, decodificación especulativa MTP de 3 pasos y kernels CUDA personalizados para los tensor cores FP16 de Blackwell. El autor reporta cifras de throughput de 654,6 tok/s en generación de JSON tabular y 540,5 tok/s en código Python, además de recuperación exacta de información en contextos de hasta 990.555 tokens de entrada.

La relevancia actual del paquete reside en que combina un modelo MoE multimodal de 35B con un stack de despliegue llave en mano (Docker, SGLang, overlays de runtime) que aspira a reproducir en hardware de consumo lo que normalmente requiere GPUs de centro de datos. La licencia del modelo base y de esta edición es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención híbrida (GDN, QSA, Radix Linear Attention) y torre de visión |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B (aproximado, según nombre A3B) |
| Longitud de contexto | 512K (preset `512k`, 32 slots concurrentes) y 1M (preset `1m`, 8 slots) |
| Tipos de cuantización | NVFP4 / W4A16 (pesos 4 bits, activaciones 16 bits), KV cache FP8 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de ~41,9 GB, pesos cuantizados ~39 GB) + `model_mtp.safetensors` para el drafter |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con expertos enrutados y un experto compartido (`shared_expert`), atención lineal Radix (`RadixLinearAttention`), capas GDN con `out_proj` y QSA con `o_proj`, además de Hyper-Connections y una torre de visión para entrada image-text-to-text. El paquete Ciru añade un drafter MTP (Multi-Token Prediction) de 3 pasos (`MTP-3`) para decodificación especulativa, actualizado a los pesos oficiales de Alibaba `Qwen/Qwen4-35B-A3B@e45bb9529f` (revisión "Update MTP weights (1207)") y recuantizado con Hessians recogidos de esa revisión.

La innovación técnica principal es el runtime W4A16 "lossless" para Blackwell: sustituye la cuantización dinámica de activaciones W4A4 en `M >= 2` por tensor cores FP16 con dequantización hardware (`cos = 1.000000`), aplicado a Hyper-Connections, `out_proj` de GDN, `o_proj` de QSA, `shared_expert`, `lm_head` (shortlists de 248K y 48K) y `in_proj_qkvz`/`q_proj` en todos los `M >= 1`. Incluye correcciones de data-race en kernels Triton con PDL (`launch_pdl=False` donde falta `griddepcontrol.wait`), sincronización post-carga de `GemmaRMSNorm` y `RadixLinearAttention`, y un parser de tool-calling no streaming que emite un `tool_calls` completo por bloque `<tool_call>`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con suite de razonamiento reportada como 16/16 PASS (`c=8`).
- Generación de código (prompt de Python de 400 tokens usado en benchmarks) y matemáticas (perfil de throughput `math` a 612 tok/s).
- Visión: pipeline `image-text-to-text`, con soporte de entrada de imágenes y corrección de prefix-cache para conversaciones con capturas de pantalla.
- Contexto largo: recuperación exacta de fecha en 990.555 tokens de entrada y Needle HIT a 133.726 tokens.
- Tool calling / function calling, con streaming token a token de argumentos y parser para bloques `<tool_call>`.
- Decodificación especulativa MTP-3 para acelerar la generación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes con visión y contexto largo: conversaciones de agente que envían capturas de pantalla se benefician de la corrección de prefix-cache, que redujo el cálculo de 294K a 42K tokens de prompt (95,9% servido desde caché) en una conversación con nueve imágenes.
- Generación de JSON tabular de alta velocidad: con 654,6 tok/s en 512 tokens de JSON tabular, es adecuado para pipelines que producen salidas estructuradas a gran volumen en una sola RTX 5090.
- Asistencia de código en local: 540,5 tok/s en un prompt de Python de 400 tokens permite integrar el modelo en editores o pipelines de CI/CD con tool calling para ejecutar tests y comandos.
- Análisis de documentos extensos: el preset `1m` con 8 slots concurrentes permite procesar contratos, informes o bases de código de hasta un millón de tokens y recuperar datos exactos (verificado con 990.555 tokens de entrada).
- Razonamiento matemático y pruebas: el perfil `math` a 612 tok/s y la suite de razonamiento 16/16 PASS lo hacen apto para generación y verificación de demostraciones en local.
- Despliegue de agentes multi-turno con tool calling en streaming: el parser `stream=True` emite argumentos token a token, útil para asistentes que llaman APIs externas en tiempo real.
- Servicio de inferencia multimodal en una sola GPU de consumo: con 2,17 GiB de VRAM libre tras cargar 10 CUDA graphs y 32 slots concurrentes, puede atender cargas de trabajo de equipo pequeño sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 5090 de 32 GB (preset `512k`, `topk=2048`):

| Métrica | Resultado |
|---|---|
| Throughput JSON tabular (512 tokens) | 654,6 tok/s |
| Throughput código Python (400 tokens) | 540,5 tok/s |
| Throughput `B=1` (math / JSON / code) | 612 / 607 / 577 tok/s |
| Decode sostenido `B=8` | 2.181 tok/s |
| Decode `B=16` | 2.940 tok/s |
| Decode `B=32` | 3.094 tok/s |
| Prefill Needle 133.726 tokens | 15.537 tok/s en 8,61 s |
| Decode Needle 133.726 tokens | 535,7 tok/s |
| Recuperación en contexto largo | fecha exacta en 990.555 tokens de entrada |
| Calidad vs oráculo BF16 (9 dominios, 2.060 tokens, PPL BF16 3,9542) | mediana \|Δlogprob\| 0,0349; P90 0,661; media 0,2166 |
| PPL MAE en 9 pasajes | 0,155 (tech_1 4,8251 vs BF16 4,7508; python_code 1,2976 vs 1,2959; math_proof 2,7472 vs 2,7483) |
| Determinismo | 100% bit-exact (max_diff 0,000000 en 4× `/flush_cache`) |
| Radix hit `bs=1` | 48/48 bit-exact |
| Suite de razonamiento | 16/16 PASS (`c=8`) |
| Tokens greedy idénticos FP8-KV vs BF16-KV | 24/24 en 6 prompts cortos y 3 prompts KL de 3,5K tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: RTX 5090 (sm_120a, 32 GB VRAM) obligatoria para el runtime incluido; no se indica soporte para otras GPU.
- RAM de sistema: ≥ 32 GB, con ~21,5 GB de PLE + embeddings fijados en host (`host-pinned`).
- VRAM libre tras cargar 10 CUDA graphs (1–8, 16, 32): 2,17 GiB en el preset `512k`.
- Software: Docker con NVIDIA Container Toolkit e imagen `lmsysorg/sglang:qwen4`.
- Despliegue: SGLang con overlay de runtime v2.7 Blackwell (`serve.sh` / `Dockerfile`), kernels `sm120_tier_b_kernels.cu` recompilables con `--rebuild-ext`.
- Presets: `bash serve.sh 512k` (512K contexto, 32 slots, MTP-3, visión) y `bash serve.sh 1m` (1M contexto, 8 slots, MTP-3, visión).
- Throughput estimado: 490–626 tok/s en `B=1`, hasta 3.094 tok/s en `B=32` (datos del autor).
- No cabe en GPU de consumo distintas de la RTX 5090 según la información disponible; no se documentan opciones llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-CIRU-Blackwell-Edition | 35B totales / ~3B activos | 512K–1M | Apache 2.0 | Hugging Face (84 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / ~3B activos | no disponible | no disponible | Hugging Face (soporte opcional en este paquete) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Hardware restringido: el runtime está compilado para `sm_120a` (Blackwell) y requiere una RTX 5090; no se garantiza funcionamiento en otras GPU.
- La cuantización W4A16 introduce desviaciones frente a BF16 (mediana \|Δlogprob\| 0,0349, P90 0,661), aceptables según el autor pero no nulas.
- El paquete incluye overlays y parches de runtime propios (`processing_qwen4.py`, `schedule_batch_patched.py`, kernels CUDA); actualizar solo los pesos sin actualizar el runtime puede reproducir regresiones de versiones anteriores (v2.6b).
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el runtime ni sobre los kernels personalizados.
- El repositorio tiene 84 descargas y 0 likes, por lo que la validación comunitaria es mínima; conviene verificar `SHA256SUMS` antes de desplegar.
- El soporte de DFlash2 es opcional y depende de un repositorio externo (`RadixArk/Qwen4-35B-A3B-Dflash2`), cuya licencia no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-CIRU-Blackwell-Edition
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark completo Blackwell: https://llm.ciru.ai/research/qwen4-35b-blackwell/
- Datos medidos (`results.json`): incluido en el repositorio
- Guía de instalación (`INSTALL.md`): incluida en el repositorio
- DFlash2 opcional: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
