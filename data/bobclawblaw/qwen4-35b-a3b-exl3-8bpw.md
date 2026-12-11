# BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-EXL3-8bpw es una cuantizacion de 8 bits por peso (8.00 bpw, codebook `mul1`) del modelo oficial Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma BobClawblaw y esta optimizada especificamente para Apple Silicon mediante el formato EXL3 y el stack TensorFold con soporte de Metal 4 NAX. El objetivo es ofrecer una inferencia practicamente indistinguible del BF16 original reduciendo el peso en disco de unos 105,9 GiB a 56,95 GiB.

El modelo base combina 40 capas con 256 expertos enrutados por capa (30.720 matrices de expertos en total), una torre de vision de 27 capas, una cabeza MTP (multi-token prediction) embebida y una tabla PLE N-gram de 128 shards. El checkpoint cuantizado conserva en BF16/F32 sin perdida el backbone, la vision y la MTP, mientras que los expertos enrutados se codifican con EXL3 8.00 bpw y la tabla PLE se comprime a FP8 E4M3 con escala por tensor.

Es relevante ahora porque demuestra que es posible ejecutar un MoE multimodal de ~40.800 millones de parametros totales en hardware Apple Silicon con memoria unificada, manteniendo una divergencia KL media de solo 0,0243 frente al BF16 y una coincidencia top-1 del 94,28% en un corpus held-out de cuatro dominios, con decodificacion especulativa DFlash2/MTP y salidas estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP; cuantizacion EXL3 |
| Parametros totales | 40.795.777.683 (~40,8 B) |
| Parametros activos | 3 B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (verificado en la model card) |
| Tipos de cuantizacion | EXL3 8.00 bpw `mul1` (expertos), FP8 E4M3 per-tensor (tabla PLE), BF16/F32 sin perdida (backbone, vision, MTP) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 + BF16 + FP8), tokenizer y chat template en JSON/Jinja |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas y 256 expertos enrutados por capa, lo que da 30.720 matrices de expertos, mas un backbone denso y una torre de vision de 27 capas. Incluye una cabeza MTP embebida para decodificacion especulativa y una tabla PLE N-gram de 128 shards. La cuantizacion EXL3 aplica rotacion de Hadamard, feedback de error LDLQ y codificacion de trellis Viterbi sobre un codebook `mul1` de 8.00 bpw, calibrada con 65.536 tokens (128 x 512) de estadisticas de activacion Hessian recogidas capa a capa del modelo BF16 original.

La reconstruccion por capa alcanza un SQNR medio de 41,89 dB en `gate_up_proj` (rango 41,14-42,87 dB) y de 37,11 dB en `down_proj` (rango 36,38-37,38 dB). El checkpoint mantiene el backbone, la vision y la MTP en BF16/F32 verbatim, de modo que la perdida se concentra en los expertos enrutados y en la tabla PLE (FP8). El stack de inferencia anade prefill Metal 4 NAX de 2048 filas, fusion HC `down+inject`, kernel EXL3 MoE `p64` con `BK=32`, GDN-v3 y FlashAttention QSA dispersa con GQA-8, ademas de decodificacion especulativa con el drafter oficial RadixArk/Qwen4-35B-A3B-Dflash2 en Q6/Q8.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (thinking) activable y desactivable.
- Capacidades multimodales image-text-to-text gracias a la torre de vision de 27 capas incluida en el checkpoint.
- Generacion de codigo, con coincidencia top-1 del 98,43% frente a BF16 en el dominio de codigo.
- Salidas estructuradas y tool calling mediante `xgrammar` (18/18 verificados en la model card).
- Decodificacion especulativa DFlash2 y MTP para acelerar la generacion.
- Soporte multilingue en la evaluacion (dominio multilingual del corpus held-out), aunque la lista oficial de idiomas no esta disponible.
- Cache KV BF16 sin perdida.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta disenado para memoria unificada con Metal 4 NAX; un Mac con suficiente RAM puede servir el modelo a 8K-16K de contexto con throughput de prefill de 5.303-5.610 tok/s y decodificacion de ~107 tok/s en el banco de pruebas del autor.
- Asistente de codigo en estacion de trabajo: la coincidencia top-1 del 98,43% en codigo frente a BF16 permite usar el modelo para autocompletado y refactorizacion sin depender de la nube.
- Procesamiento de documentos con vision: la torre de vision integrada permite extraccion de informacion de imagenes y PDFs renderizados en pipelines de digitalizacion.
- Agentes con tool calling: las salidas estructuradas verificadas con `xgrammar` (18/18) lo hacen apto para orquestacion de funciones y APIs en flujos agenticos.
- Razonamiento con contexto largo: la ventana de 65.536 tokens verificada sirve para analisis de repositorios, contratos o informes extensos en una sola pasada.
- Prototipado de investigación en cuantizacion: sirve como referencia de fidelidad (KL media 0,0243) para comparar tecnicas EXL3 frente a BF16 y frente al checkpoint hermano de 4 bpw.
- Servicio de chat multilingue de baja latencia en hardware de sobremesa, apoyado en la decodificacion especulativa para reducir el coste por token.

## Benchmarks y rendimiento

Fidelidad frente a BF16 en corpus held-out de 4 dominios (2.048 tokens, 512 por dominio):

| Checkpoint | PPL global | Delta PPL | KL media | KL mediana | KL p95 | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 5,5057 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8.00 bpw (este repo) | 5,5049 | -0,0008 | 0,024309 | 0,005036 | 0,090383 | 94,28% | 99,80% |
| EXL3 4.00 bpw (referencia) | 5,4242 | -0,0815 | 0,048248 | 0,010496 | 0,193619 | 91,98% | 99,56% |

Desglose por dominio del checkpoint 8 bpw frente a BF16:

| Dominio (511 tokens) | PPL BF16 | PPL 8bpw | KL media | KL mediana | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Code | 2,4520 | 2,4255 | 0,005604 | 0,000476 | 98,43% | 100,00% |
| Technical | 9,2478 | 9,3376 | 0,018367 | 0,012477 | 92,37% | 100,00% |
| Wikipedia | 6,2090 | 6,2104 | 0,027915 | 0,006123 | 93,74% | 99,41% |
| Multilingual | 6,5263 | 6,5291 | 0,045352 | 0,006990 | 92,56% | 99,80% |

Rendimiento medido en Apple M5 Ultra con Metal 4 NAX y contexto de 65.536 tokens:

| Prueba | Resultado | Velocidad |
|---|---|---|
| Logic gate con thinking activado | 10/10 (100,0%), 0 fugas | 106,9 tok/s (pico 167,5) |
| Logic gate con thinking desactivado | 9/10 (90,0%), igual que BF16 | 94,1 tok/s (pico 156,2) |
| Salidas estructuradas (`xgrammar`) | 18/18 | no disponible en el extracto |
| Prefill a 2.048 tokens | 653 ms | 3.136,9 tok/s (4,38x) |
| Prefill a 8.192 tokens | 1,54 s | 5.303,7 tok/s (6,80x) |
| Prefill a 16.384 tokens | 2,92 s | 5.610,7 tok/s |
| Estado estacionario | 32/32 tokens greedy identicos | 5.955,3 tok/s (7,64x) |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 61,2 GB en disco (56,95 GiB); para inferencia con cache KV BF16 y contexto largo se necesita memoria unificada o VRAM del orden de 64 GB o superior.
- Hardware objetivo: Apple Silicon con Metal 4 NAX y memoria unificada; el autor verifico el rendimiento en un Apple M5 Ultra.
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el formato EXL3 y los kernels TensorFold estan orientados a Metal, por lo que el soporte CUDA no esta disponible en la informacion proporcionada.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB; requiere equipos con 64 GB o mas de memoria.
- Despliegue: TensorFold (rama `feat/qwen4-metal4-unified`) con drafter DFlash2; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 3.136,9 tok/s a 2.048 tokens y 5.955,3 tok/s en estado estacionario; decodificacion de 106,9 tok/s (pico 167,5) con thinking activado en el banco de pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8bpw | ~40,8 B totales, 3 B activos | 65.536 | KL media 0,0243; top-1 94,28% | apache-2.0 | Hugging Face (87 descargas) |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | ~40,8 B totales, 3 B activos | no disponible | KL media 0,0482; top-1 91,98% | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | ~40,8 B totales, 3 B activos | no disponible | referencia (KL 0) | apache-2.0 | Hugging Face |

Las alternativas de otros fabricantes en la misma categoria no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: KL media de 0,0243 y coincidencia top-1 del 94,28%, con peor comportamiento relativo en el dominio multilingual (top-1 92,56%).
- El checkpoint esta optimizado exclusivamente para Apple Silicon y Metal 4 NAX; no hay evidencia de funcionamiento en CUDA, ROCm u otras plataformas.
- La lista de idiomas soportados no esta disponible; el soporte multilingue solo se infiere de la evaluacion held-out.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la cuantizacion.
- No se han publicado resultados en benchmarks academicos estandar, por lo que la comparacion con otros modelos se limita a metricas de fidelidad de cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter DFlash2 antes de desplegar en produccion.
- El numero de descargas (87) y de likes (0) es bajo, por lo que la validacion comunitaria es escasa.
- La model card incluye enlaces a repositorios personales y recibos de evaluacion del autor; no hay validacion independiente de las cifras de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama TensorFold Metal 4 NAX: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Guia de despliegue en Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-8bpw-metal
- Checkpoint hermano 4 bpw v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Checkpoint hermano 4 bpw v1: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Recibo de ejecucion logic: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-8bpw-m5/20261207-151124-logic/
- Logic gate de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-8bpw-m5/
- Ledger de estadisticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-8bpw-m5.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
