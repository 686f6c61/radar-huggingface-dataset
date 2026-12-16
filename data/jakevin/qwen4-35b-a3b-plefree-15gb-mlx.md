# Jakevin/Qwen4-35B-A3B-PLEFree-15GB-MLX

## Resumen

Qwen4-35B-A3B-PLEFree-15GB-MLX es una compilación independiente en formato MLX del modelo Qwen4-35B-A3B, desarrollada por el usuario Jakevin para Apple Silicon. Su rasgo distintivo es la eliminación completa de la tabla N-gram PLE (41 GB, 20B parámetros) del modelo original, sustituyéndola por un adaptador neuronal en la capa 1 y una cabeza de refinamiento de salida, lo que reduce el peso total de ~110 GB en BF16 a unos 15,9 GB.

El modelo conserva, según su autor, el 96,6 % de la capacidad de benchmark del modelo nativo con PLE completo, y añade decodificación especulativa mediante Multi-Token Prediction (MTP) de 3 bits con rollback de estado, además de un filtro para restringir la generación a chino tradicional y un solucionador adaptativo de preguntas tipo test. Está pensado para ejecutarse íntegramente en memoria unificada de equipos Apple Silicon sin acceso a SSD durante la decodificación.

La relevancia actual radica en que demuestra una técnica de compresión agresiva (370× a 725× sobre la tabla PLE) que permite desplegar un MoE de 35B parámetros totales en un portátil con 16 GB de RAM, manteniendo métricas cercanas al modelo original en tareas de razonamiento y conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4) con backbone Speed-D3 v2 de bloques mixtos 4/3/2-bit Block-128 RHT + LoRA denso P2; adaptador neuronal PLE-Free en capa 1 y cabeza de refinamiento de salida |
| Parametros totales | 35B (según el nombre del modelo base Qwen/Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta 4/3/2-bit (Block-128 RHT); parche PLE-Free en BF16 (111,66 MB) o 4-bit (56,50 MB); MTP en 3-bit (367 MB) |
| Idiomas soportados | No disponibles (la model card menciona chino tradicional y simplificado en el filtro tw_filter) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE, y aplica una destilación con LoRA denso (checkpoint `p2_dense_distill_best_bf16.safetensors`, 26,75 MB) sobre un backbone cuantizado de forma mixta en bloques de 128 con transformada RHT (Random Hadamard Transform) a 4, 3 y 2 bits. La innovación principal es la eliminación de la tabla N-gram PLE (41 GB, 20B parámetros) del modelo original: en su lugar se introduce un adaptador neuronal de capa 1 con convolución causal depthwise (k=4) y residual con puerta signed-sqrt que opera sobre `h_l0` sin tabla de IDs de token (41,08M parámetros), más una cabeza de refinamiento de salida pre-`lm_head` (14,75M parámetros). El resultado es un modelo de ~15,9 GB con 0 GB de tabla PLE y 0 accesos a SSD.

Incluye además decodificación especulativa mediante Multi-Token Prediction (MTP) de 3 bits (`mtp_3bit.safetensors`, 367 MB) con rollback de estado conv/GDN mediante `VerifyTape` causal, verificado sin pérdida (max_tie_gap = 0,125 en BF16). Se acompañan extras: `tw_filter/` para bloquear 27.835 tokens exclusivos de chino simplificado y forzar chino tradicional, y `smart_solver_mlx.py` con un solucionador adaptativo de 3 marchas para preguntas tipo test A/B/C/D. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional y de razonamiento (pipeline text-generation).
- Razonamiento y conocimiento evaluado en MMLU, ARC y HellaSwag (ver sección de benchmarks).
- Capacidad de código: el benchmark de velocidad incluye un caso de "Python Code Peak".
- Decodificación especulativa con MTP configurable (`--mtp-n 0..7`, `--mtp-margin 2.0`), con modo adaptativo.
- Filtro de idioma para chino tradicional (`--tw-lock`).
- Solucionador adaptativo de preguntas de opción múltiple (`--auto-gear`).
- Capacidades multilingües: no detalladas; la model card solo hace referencia a chino tradicional y simplificado.
- No se mencionan tool calling, function calling, capacidades de visión, audio ni modo thinking.

## Casos de uso

- Inferencia local en portátiles Apple Silicon: el modelo cabe en ~16,6 GB de RAM pico en un M4 Pro, lo que permite ejecutar un MoE de 35B en un equipo de consumo sin GPU dedicada ni acceso a SSD durante la decodificación.
- Generación de código en local: con 80,26 tok/s en modo adaptativo MTP para Python, es viable para autocompletado y generación de scripts en un flujo de trabajo de desarrollo en Mac.
- Evaluación de razonamiento y conocimiento en entornos sin conexión: las métricas de MMLU-570 (74,21 %), ARC-500 (92,80 %) y HellaSwag-500 (77,40 %) lo hacen adecuado para pruebas de conocimiento en entornos aislados.
- Procesamiento de texto en chino tradicional: el filtro `tw_filter` bloquea 27.835 tokens simplificados, útil para productos dirigidos a Taiwán o Hong Kong que requieran salida estrictamente en tradicional.
- Resolución automatizada de cuestionarios de opción múltiple: el solucionador de 3 marchas (`--auto-gear`) está diseñado para preguntas A/B/C/D, aplicable a sistemas de evaluación o tutoría.
- Prototipado de decodificación especulativa: el checkpoint MTP de 3 bits con rollback verificado sirve como referencia para investigar técnicas de aceleración de inferencia en MLX.
- Despliegue con presupuesto de memoria estricto: la versión con parche 4-bit (56,50 MB) reduce el peso a 15,86 GB, útil cuando el margen de memoria unificada es limitado.

## Benchmarks y rendimiento

Resultados verificados por el autor en Apple M4 Pro con 0 GB de PLE:

| Variante | Tamano total (con MTP) | RAM pico | WT-2 (30 EN) ↓ | eval_zh (42 ZH) ↓ | MMLU-570 (Debiased) | ARC-500 (Debiased) | HellaSwag-500 (acc_norm) | Pooled 1.570 Macro |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Native Full BF16 PLE | 56,9 GB (41 GB PLE) | — | 11,985 | 11,132 | 75,61 % | 92,80 % | 78,60 % | 82,34 % |
| Unplugged (No-PLE) | 15,4 GB | — | 92,521 | 70,324 | 50,53 % | 75,00 % | 45,40 % | 56,98 % |
| PLEFree-15GB (parche BF16) | 15,92 GB | 16,62 GB | 13,365 (94,7 % rec) | 13,408 (89,9 % rec) | 74,21 % | 92,80 % | 77,40 % | 81,47 % (96,6 % rec) |
| PLEFree-15GB (parche 4-bit) | 15,86 GB | 16,62 GB | 13,437 | 13,386 | — | — | — | — |

Velocidad de decodificación en vivo (0 SSD I/O, Apple M4 Pro, max_tokens=128):

| Modo | Decode medio (tok/s) | Pico en código Python (tok/s) | Prefill medio (tok/s) | Verificado sin pérdida |
|---|---:|---:|---:|---|
| mtp0 (AR puro) | 36,73 | 36,60 | 250,7 | Referencia |
| mtp3 (MTP 3-bit fijo) | 47,36 | 64,78 | 254,3 | Sí (max_tie_gap = 0,125) |
| mtp7_m2 (MTP adaptativo) | 55,92 | 80,26 | 251,9 | Sí (max_tie_gap = 0,125) |

## Requisitos de hardware

- VRAM/RAM estimada: ~16,62 GB de RAM pico en Apple M4 Pro según el autor; el repo pesa 16,0 GB.
- GPU recomendadas: Apple Silicon (M4 Pro verificado por el autor); no se proporcionan datos para NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~17 GB de memoria unificada; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: librería MLX (`run_ple_free.py` incluido en el repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,73 tok/s en AR puro, 47,36 tok/s con MTP fijo y 55,92 tok/s con MTP adaptativo (hasta 80,26 tok/s en código Python); prefill ~250 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (PLE completo, BF16) | 35B (3B activos) | No disponible | Pooled Macro 82,34 % | Apache 2.0 | Requiere ~56,9 GB (41 GB de tabla PLE) |
| Qwen4-35B-A3B-PLEFree-15GB-MLX | 35B (3B activos) | No disponible | Pooled Macro 81,47 % (96,6 % del nativo) | Apache 2.0 | ~15,9 GB, MLX para Apple Silicon |
| Qwen4-35B-A3B Unplugged (No-PLE) | 35B (3B activos) | No disponible | Pooled Macro 56,98 % | Apache 2.0 | ~15,4 GB |
| Otros modelos de ~35B MoE | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La reducción de la tabla PLE implica una pérdida medible: 96,6 % de recuperación en el Pooled Macro y 89,9 % en `eval_zh`, con WT-2 degradado de 11,985 a 13,365.
- El recuento de parámetros (35B totales, 3B activos) procede del nombre del modelo base y no está verificado; no debe inferirse VRAM a partir de él.
- La model card no detalla sesgos conocidos, riesgo de alucinación ni limitaciones de contexto.
- Los idiomas soportados no están disponibles; solo se documenta el filtro de chino tradicional/simplificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no hay pesos GGUF ni safetensors estándar para otros backends.
- Los benchmarks son autoinformados por el autor en un único hardware (M4 Pro) y con tamaños de muestra moderados (570, 500, 42 y 30 ítems), por lo que la varianza puede ser apreciable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de la comunidad.
- La decodificación especulativa con MTP está verificada como sin pérdida solo hasta max_tie_gap = 0,125 en BF16; no se garantiza en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-PLEFree-15GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección del autor: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
