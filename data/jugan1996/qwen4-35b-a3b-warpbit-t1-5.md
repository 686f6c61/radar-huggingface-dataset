# Jugan1996/Qwen4-35B-A3B-WarpBit-T1.5

## Resumen

Qwen4-35B-A3B-WarpBit-T1.5 es una cuantización agresiva del modelo MoE Qwen/Qwen4-35B-A3B (56,8B parámetros totales, 35B activos según la nomenclatura del autor) desarrollada por Jugan1996 mediante el códec WarpBit v0.6. El objetivo del build es reducir el peso del modelo hasta un formato de 1,5 bits por peso efectivo (1,75 b/w considerando la información lateral) para que quepa íntegramente en una GPU de consumo de 12 GB, concretamente una RTX 3060, sin offload a CPU.

La cuantización se aplica de forma selectiva: los 256 expertos enrutados por capa del MoE se comprimen a 1,50 b/w (3 bits sobre una tabla de 1024 estados), mientras que las proyecciones densas GDN/QSA, el experto compartido y `lm_head` se mantienen a 4,125 b/w, y los embeddings PLE N-Gram (128 shards, ~40 GiB en BF16) se sirven por mmap desde NVMe o RAM con 0,00 GiB de VRAM. El proceso es 100 % data-free: sin conjunto de calibración ni destilación posterior.

El modelo es relevante porque demuestra que un MoE de casi 57B parámetros puede ejecutarse en hardware de gama media con VRAM residente de 8,84 GiB y pico de 9,32 GiB, con decodificación especulativa MTP nativa sin pérdida (bit-exact) y velocidades de hasta 60,27 tok/s en código Python. Está orientado a despliegue en el borde (edge deployment) y a entornos con GPUs NVIDIA Ampere/Ada/Hopper o AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrido: 40 capas (30 lineales GDN O(1) + 10 de atención completa indexada), 256 expertos enrutados por capa, experto compartido, MTP drafter nativo de 1 capa, 128 shards PLE N-Gram |
| Parametros totales | 56,8B |
| Parametros activos | 35B (según nomenclatura 35B-A3B del autor) |
| Longitud de contexto | No disponible en la información proporcionada (el runtime WarpInf-F2 permite 418K+ tokens GPU-resident y 1M–10M+ con spillover a NVMe) |
| Tipos de cuantizacion | WarpBit v0.6: expertos MoE 1,50 b/w (3-bit, 1024 estados F2-FastReg-v3), proyecciones densas 4,125 b/w H4-Chirp, PLE N-Gram 4-bit mmap (0 GiB VRAM); 1,75 b/w efectivo con side-info |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (pesos); runtime WarpBit AGPL-3.0 / licencia comercial |
| Formato de pesos | safetensors (repo de 20,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, de las cuales 30 emplean atención lineal GDN (coste O(1) por token) y 10 usan atención completa indexada. Cada capa contiene 256 expertos enrutados más un experto compartido, e incorpora un drafter MTP (multi-token prediction) nativo de una capa que permite decodificación especulativa sin pérdida. Los embeddings PLE N-Gram están particionados en 128 shards que en BF16 ocupan ~40 GiB.

La cuantización WarpBit v0.6 es 100 % data-free: no usa conjunto de calibración ni destilación post-hoc. Emplea un códec Viterbi de 1024 estados (`F2-FastReg-v3`) con un libro de códigos ofuscado de 384 bytes (VaultKey) y una pre-rotación ortogonal `F2-Chirp`. Los expertos MoE se comprimen a 1,50 b/w con una tabla de borde de 32 KB en SMEM; las proyecciones densas (GDN, QSA, experto compartido, `lm_head`) permanecen a 4,125 b/w H4-Chirp; los embeddings PLE N-Gram se sirven con mmap `POSIX_FADV_RANDOM` a 4 bits, ocupando 0,00 GiB de VRAM. El runtime incluye kernels Triton fusionados para GDN, CUDA Graphs estáticos de KV/GDN y decodificación especulativa MTP con 100 % de paridad bit-exacta.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código (Python, con ejemplo de `quicksort` en los benchmarks).
- Contenido técnico y científico (evaluado en inglés técnico y ciencia en chino).
- Decodificación especulativa MTP nativa sin pérdida (K=1 a K=4), con hasta 88,5 % de aceptación en código.
- Contexto extensible mediante el runtime WarpInf-F2: 418K+ tokens GPU-resident y 1M–10M+ con spillover a NVMe.
- Ejecución en GPUs NVIDIA (sm_80–sm_120) y AMD ROCm/HIP (gfx1100, gfx1201).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se menciona modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue en el borde con GPU de 12 GB: el modelo cabe íntegramente en una RTX 3060 con 8,84 GiB residentes y 9,32 GiB de pico, permitiendo inferencia local de un MoE de 56,8B sin offload a CPU.
- Generación de código en estación de trabajo: con 60,27 tok/s en código Python usando MTP K=3 y 88,5 % de aceptación especulativa, es adecuado para asistentes de código locales con latencia interactiva.
- Procesamiento de documentos largos: el runtime WarpInf-F2 permite 418K+ tokens GPU-resident y hasta 10M+ con spillover a NVMe, útil para análisis de repositorios, libros o transcripciones extensas.
- Servicio multilingüe inglés-chino: soporta ambos idiomas con velocidades de 37 tok/s en inglés técnico y 25,9–40,35 tok/s en ciencia en chino según configuración MTP.
- Investigación sobre cuantización extrema: sirve como referencia reproducible de cuantización data-free a 1,5 b/w sobre MoE, con telemetría en JSON público.
- Evaluación de decodificación especulativa MTP: el drafter nativo bit-exact permite medir ganancias de throughput (1,21×–1,63×) sin pérdida de calidad.
- Despliegue en AMD ROCm: validado en RX 7900 XTX / W7900D (48 GB, gfx1100) y RX 9070 XT (gfx1201), útil para entornos sin GPUs NVIDIA.

## Benchmarks y rendimiento

| Workload | B=1 CUDA-Graph | MTP K=1 | MTP K=2 | MTP K=3 | MTP K=4 | Speedup y paridad |
|---|---|---|---|---|---|---|
| Python Code (`quicksort`) | 36,93 tok/s | 47,92 tok/s | 53,61 tok/s | 60,27 tok/s | 56,11 tok/s | 1,63× · 88,5 % accept (τ=3,65) · bit-exact |
| English Technical | 37,02 tok/s | 43,77 tok/s | 44,89 tok/s | 44,79 tok/s | 42,92 tok/s | 1,21× · 70,0 % accept (τ=2,40) |
| Chinese Science | 25,90 tok/s | 34,36 tok/s | 40,35 tok/s | 36,52 tok/s | 33,57 tok/s | 1,56× · 62,8 % accept (τ=2,26) |

| Metrica | Valor |
|---|---|
| WikiText-2 Test PPL (no estándar: 16.352 tok, ctx=512) | 9,8967 (frente a 11,1704 en WarpBit-1Bit; caída de 1,2737) |
| VRAM residente (RTX 3060 12 GB) | 8,839 GiB |
| VRAM pico (CUDA Graphs + MTP) | 9,315 GiB |

Los benchmarks se han medido en una única NVIDIA GeForce RTX 3060 12 GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,84 GiB residentes y 9,32 GiB de pico en RTX 3060 12 GB; el repo de pesos ocupa 20,4 GB en disco (los shards PLE se sirven por mmap desde NVMe o RAM).
- GPU mínima: NVIDIA con >= 12 GB de VRAM y compute capability sm_80 / sm_86 / sm_89 / sm_90 (Ampere, Ada, Hopper, Blackwell hasta sm_120).
- GPUs AMD validadas: RX 7900 XTX / W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) vía ROCm/HIP.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con 2,7 GiB libres; no cabe en GPUs de 8 GB con este build (el tier WarpBit-1Bit de 8 GB es una variante distinta).
- Opciones de despliegue: runtime WarpBit v0.6 con kernels CUDA/HIP propios, Triton y Transformers (`qwen4_exp`); requiere Linux o WSL2, CUDA Toolkit (`nvcc`), PyTorch y Triton. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 25,9–37,0 tok/s en B=1 según carga; hasta 60,27 tok/s con MTP K=3 en código Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WarpBit-T1.5 (este) | 56,8B totales / 35B activos, cuantizado a 1,75 b/w efectivo | No disponible (runtime soporta 418K+ GPU / 10M+ NVMe) | PPL 9,8967 en WikiText-2 no estándar; 60,27 tok/s en código | Pesos Apache-2.0; runtime AGPL-3.0 / comercial | Hugging Face y ModelScope |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 35B activos | No disponible | Referencia sin cuantizar; requiere ~113 GiB en RTX 3060 (OOM) | Apache-2.0 | Hugging Face |
| WarpBit-1Bit (tier 8 GB del mismo autor) | 56,8B totales / 35B activos, 1,00 b/w expertos | No disponible | PPL 11,1704 en WikiText-2 no estándar; 7,20 / 7,51 GiB VRAM | Apache-2.0 (pesos) | Hugging Face |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) del modelo base ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La cuantización a 1,5 b/w sobre expertos MoE introduce degradación de calidad respecto al BF16; la única métrica publicada es PPL en WikiText-2 con configuración no estándar (16.352 tokens, ctx=512), no comparable con evaluaciones estándar.
- El proceso es data-free (sin calibración ni destilación), lo que puede producir mayor deriva en dominios alejados de la distribución de entrenamiento.
- El runtime WarpBit está bajo AGPL-3.0 o licencia comercial; el uso en producción puede requerir licencia comercial de Lishu-Technologies.
- El libro de códigos de 384 bytes (VaultKey) ofusca los pesos, pero el autor indica explícitamente que no es DRM autónomo.
- El checkpoint requiere el runtime WarpBit v0.6 con kernels CUDA/HIP propios; no es directamente compatible con vLLM, llama.cpp, Ollama o TGI.
- El rendimiento medido es en RTX 3060 12 GB; el autor advierte que el throughput por modelo y la calidad visual (si aplica) pueden variar en otras GPUs, y no se han publicado cifras para ROCm.
- El modelo tiene 176 descargas y 0 likes en Hugging Face; es un build reciente (creado el 14 de diciembre de 2026) sin validación comunitaria extensa.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda evaluación propia antes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen4-35B-A3B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría JSON v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/Qwen4-35B-A3B-WarpBit-T1.5
