# asf0/Qwen4-35B-A3B-Strix-W8

## Resumen

Qwen4-35B-A3B-Strix-W8 es una cuantización a 8 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario asf0. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos, orientado a tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con generación de texto. La cuantización aplica SmoothQuant, escalado calibrado por experto y rotaciones Walsh-Hadamard en línea de 128 puntos (H128) sobre los expertos MoE enrutados, con el objetivo de reducir el uso de memoria y mantener la fidelidad numérica en hardware AMD Strix Halo (gfx1151).

La relevancia de este checkpoint radica en que permite ejecutar un modelo MoE multimodal de 35B en un APU con memoria unificada, algo inviable en precisión BF16 o FP8 completa. El autor ofrece dos modos de ejecución: W8A8 (por defecto) y W8A16 (recomendado), este último manteniendo las activaciones MoE en bf16 mediante kernels nativos `i8_w8a16` y `moe_gemm_i8_w8a16`. El checkpoint requiere una build específica de vLLM (`asf0/libstrix`, imagen `ghcr.io/asf0/strix-vllm:0.3.4`) y no funciona en CUDA estándar ni en ROCm upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas GDN (gated delta network), expertos compartidos y 40 capas MoE enrutadas; incluye shards PLE n-gram en float8_e4m3fn |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | No disponible explícitamente; los benchmarks cubren hasta 120k tokens (NIAH) |
| Tipos de cuantizacion | int8 por canal calibrado (W8A8 y W8A16), SmoothQuant, rotaciones H128; shards PLE en float8_e4m3fn; KV cache en fp8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de expertos enrutados, expertos compartidos y capas GDN (gated delta network), además de shards PLE (probablemente positional/language embeddings) en formato n-gram float8_e4m3fn. La cuantización de asf0 aplica int8 por canal calibrado a atención, GDN, expertos compartidos y las 40 capas MoE enrutadas, con SmoothQuant y rotaciones Walsh-Hadamard H128 en línea sobre los expertos enrutados para mitigar outliers de activación.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, si hubo RLHF o DPO). La innovación técnica destacable de este checkpoint es la doble modalidad W8A8/W8A16 con kernels específicos para AMD Strix Halo, que reduce el delta de perplejidad a 8k de +1,14% (W8A8) a +0,58% (W8A16) manteniendo las activaciones MoE en bf16.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Modo de razonamiento extendido ("thinking ON") verificado en MATH-500 con 4096 tokens de generación.
- Generación de código (evaluado en HumanEval).
- Matemáticas y razonamiento aritmético (GSM8K, MATH-500).
- Seguimiento de instrucciones (IFEval).
- Manejo de contexto largo: NIAH con 100% de acierto hasta 120k tokens.
- Decodificación especulativa con MTP=2 (multi-token prediction).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo lo permiten.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imagen y texto, y con contexto verificado de hasta 120k tokens puede gestionar conversaciones multi-turno largas con historial extenso e imágenes adjuntas (capturas, documentos).
- Análisis de documentos con imágenes en local: despliegue en un APU Strix Halo con 28,4 GiB de KV cache libre permite procesar lotes de documentos escaneados sin depender de la nube, con cuantización int8 que reduce el delta de perplejidad a +0,58%.
- Generación de código asistida: HumanEval de 91,5% (150/164) en W8A16, adecuado para autocompletado y revisión de código en entornos con restricciones de hardware.
- Razonamiento matemático con modo thinking: MATH-500 de 67,6% y GSM8K de 98,0% (245/250) permiten usarlo en tutoría o resolución de problemas paso a paso con 4096 tokens de razonamiento.
- Procesamiento de contexto largo para análisis de repositorios o contratos: NIAH 15/15 a 120k tokens lo hace apto para recuperación de información en documentos extensos.
- Evaluación de instrucciones en pipelines internos: IFEval de 80,0% (541 prompts) permite usarlo como generador controlado en tareas de extracción y formateo.
- Despliegue en borde con memoria unificada: la imagen Docker `strix-vllm` y el flag `STRIX_MOE_INT8_W8A16=1` facilitan servir el modelo en un único nodo AMD Strix Halo con 28,4 GiB de KV cache a `GPU_UTIL=0.80`.

## Benchmarks y rendimiento

| Metrica | BF16 oficial | FP8 oficial | W8A8 | W8A16 (recomendado) |
|---|---|---|---|---|
| KV cache libre (GPU_UTIL=0.80) | — | — | 28,41 GiB (1,92M tok) | 28,39 GiB (1,92M tok) |
| MTP=2 decode (n=1/4/8) | — | — | 73,7 / 135,8 / 177,7 tok/s | 71,2 / 124,4 / 176,1 tok/s |
| WikiText-2 8k KLD / PPL (Δ) | Ref / 3,166 | 0,01939 / +0,70% | 0,01496 / +1,14% | 0,01583 / +0,58% (3,184) |
| WikiText-2 32k KLD / PPL (Δ) | Ref / 3,334 | 0,01555 / +0,29% | 0,01398 / -0,60% | 0,01283 / -0,93% |
| Multi-Domain 8k KLD / PPL | Ref / 1,460 | 0,01088 / -0,23% | — | 0,01055 / +0,01% (97,83% Top-1) |
| GSM8K (n=250, greedy) | 240/250 (96,0%) | 239/250 (95,6%) | 241/250 (96,4%) | 245/250 (98,0%) |
| HumanEval (n=164) | 151/164 (92,1%) | 152/164 (92,7%) | — | 150/164 (91,5%) |
| IFEval (541 prompt / 834 inst) | 78,7% / 85,5% | 80,4% / 86,6% | — | 80,0% / 85,9% |
| MATH-500 (thinking ON, 4096 tok) | 343/500 (68,6%) | 344/500 (68,8%) | — | 338/500 (67,6%) |
| NIAH (32k/64k/120k × 5) | 15/15 (100%) | 15/15 (100%) | — | 15/15 (100%) |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 61,0 GB en disco; en ejecución se reportan 28,39 GiB de KV cache libre con `GPU_UTIL=0.80`, lo que implica que el modelo cabe en la memoria unificada de un AMD Strix Halo con al menos 64 GB.
- GPU recomendadas: exclusivamente AMD Strix Halo (gfx1151) con ROCm; no funciona en CUDA estándar ni en ROCm upstream.
- Cabe en GPU consumer: sí, en APUs Strix Halo; no se indica compatibilidad con RTX 4090 ni otras GPU consumer.
- Opciones de despliegue: `strix-vllm` (imagen Docker `ghcr.io/asf0/strix-vllm:0.3.4`), receta `qwen4-35b-a3b-int8.yaml` en `libstrix/docker/recipes`. Flags: `--kv-cache-dtype=fp8 --trust-remote-code --engram-config={"disk_offload": false, "cpu_offload": false}`. Variables: `STRIX_MOE_INT8_W8A16=1`, `MTP=2`.
- Latencia y throughput: MTP=2 decode de 71,2 / 124,4 / 176,1 tok/s para n=1/4/8 en W8A16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strix-W8 (este) | 35B totales / 3B activos | hasta 120k verificado | GSM8K 98,0%, HumanEval 91,5%, MATH-500 67,6% | Apache 2.0 | HF, requiere libstrix |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | no disponible | GSM8K 96,0%, HumanEval 92,1%, MATH-500 68,6% | Apache 2.0 | HF |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B | no disponible | GSM8K 95,6%, HumanEval 92,7%, MATH-500 68,8% | Apache 2.0 | HF |
| Qwen4-35B-A3B-Strix-W4-G16 | 35B / 3B | no disponible | no disponible | Apache 2.0 | HF, requiere libstrix |
| Qwen4-35B-A3B-Strix-Mixed16 | 35B / 3B | no disponible | no disponible | Apache 2.0 | HF, requiere libstrix |

## Limitaciones y advertencias

- Requiere la build específica `asf0/libstrix` (`strix-vllm:0.3.4`); no funciona en CUDA estándar ni en ROCm vLLM upstream, lo que limita su portabilidad.
- Solo soporta AMD Strix Halo (gfx1151); no hay soporte documentado para otras GPU.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y procede del nombre del modelo.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinación no cuantificado en la información disponible; el delta de perplejidad de +0,58% en 8k indica una degradación pequeña pero no nula respecto a BF16.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de `libstrix` y del hardware Strix Halo condiciona el despliegue en producción.
- El checkpoint ocupa 61,0 GB en disco, lo que exige almacenamiento considerable.
- El modo W8A16 reduce ligeramente el throughput de decode (71,2 vs 73,7 tok/s a n=1) frente a W8A8, aunque mejora la fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio libstrix: https://github.com/asf0/libstrix
- Variante W4-G16: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W4-G16
- Variante Mixed16: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Mixed16
