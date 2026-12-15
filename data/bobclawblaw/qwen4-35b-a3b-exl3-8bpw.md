# BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw

## Resumen

Qwen4-35B-A3B-EXL3-8bpw es una cuantización EXL3 de 8.00 bits por peso (bpw) del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor aplica una cuantización híbrida con codebook `mul1` y calibración Hessiana sobre las matrices de expertos enrutados del modelo MoE original, manteniendo el backbone, la torre de visión y la cabeza MTP en BF16/F32 sin pérdida.

El modelo base es un Mixture-of-Experts (MoE) de 40 capas con 256 expertos por capa, que según la model card original ocupa aproximadamente 105.9 GiB en BF16. Esta versión cuantizada reduce el tamaño en disco a 56.95 GiB (61.15 GB), con los expertos enrutados comprimidos a 8.00 bpw y la tabla PLE N-Gram en FP8 E4M3 con escalas por tensor. El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada de imagen y texto.

La relevancia de esta ficha radica en que documenta una cuantización de alta fidelidad orientada a Apple Silicon (Metal 4 NAX, memoria unificada), con métricas verificadas de divergencia KL frente al BF16 original y soporte de decodificación especulativa mediante un drafter DFlash2/MTP. Es un ejemplo de cómo se puede servir un MoE grande en hardware de consumo con pérdida mínima de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, 40 capas, 256 expertos por capa) con torre de visión de 27 capas y cabeza MTP embebida |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el nombre indica 35B-A3B, pero no se infiere tamaño de pesos a partir de él) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | 65.536 tokens (verificado en la evaluación de rendimiento) |
| Tipos de cuantizacion | EXL3 8.00 bpw (`mul1` codebook) para expertos enrutados; FP8 E4M3 con escala por tensor para la tabla PLE N-Gram; BF16/F32 sin pérdida para backbone, visión y MTP |
| Idiomas soportados | No disponible (la model card menciona texto multilingüe en la evaluación, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (shards `experts-L00..L39.safetensors`, `backbone-bf16.safetensors`, `ple-fp8-01..05.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, lo que da un total de 30.720 matrices de expertos (40 × 256 × 3). Incluye una torre de visión de 27 capas, una cabeza MTP (Multi-Token Prediction) embebida y una tabla PLE N-Gram de 128 shards. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; esos datos no están disponibles en la información proporcionada.

La innovación técnica de esta ficha está en el proceso de cuantización: el autor recolectó estadísticas de activación Hessiana capa por capa (65.536 tokens, 128 × 512) directamente del modelo BF16 y aplicó codificación QTIP con retícula (lattice) a 8.00 bpw, usando rotación Hadamard, realimentación de error LDLQ y Viterbi de trellis. El resultado son ratios de reconstrucción SQNR de 41,89 dB de media para `gate_up_proj` y 37,11 dB para `down_proj`. La decodificación especulativa se apoya en un drafter DFlash2 block-8 (NAX Q6/Q8) y en la cabeza MTP embebida.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento (thinking) activable y desactivable.
- Generación y comprensión de código (evaluado en Python y Zig en el corpus de fidelidad).
- Capacidades matemáticas y de lógica: supera una puerta de lógica de 10 preguntas con 10/10 (100%) en modo thinking.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`, torre de visión de 27 capas).
- Soporte de salidas estructuradas y tool calling / function calling (mencionado en la model card).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Decodificación especulativa con DFlash2 y MTP para acelerar la inferencia.
- Capacidades multilingües (evaluado con texto multilingüe en el corpus de fidelidad, sin listado de idiomas).

## Casos de uso

- Asistente de razonamiento en local sobre Apple Silicon: el modelo puede ejecutarse en memoria unificada con Metal 4 NAX y contexto de 65.536 tokens, adecuado para estaciones de trabajo Mac con M5 Ultra donde no se dispone de GPU NVIDIA.
- Generación de código en producción: el corpus de evaluación muestra un 98,43% de coincidencia top-1 en código frente al BF16, y el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión y generación de parches.
- Atención al cliente automatizada: la ventana de 65.536 tokens permite conversaciones multi-turno largas con historial extenso y documentos adjuntos, manteniendo coherencia gracias a la baja divergencia KL (0,0243 de media).
- Análisis de documentos con imágenes: la torre de visión de 27 capas y el pipeline image-text-to-text permiten extraer información de capturas, diagramas o PDFs escaneados en flujos de extracción estructurada.
- Agentes autónomos con tool calling: el modelo puede encadenar llamadas a herramientas y razonamiento multi-paso, con modo thinking para tareas que requieren planificación.
- Evaluación de fidelidad de cuantizaciones: este checkpoint sirve como referencia de 8 bpw para comparar contra la versión de 4 bpw del mismo autor y medir el impacto de la compresión en perplejidad y KL.
- Servicio de inferencia de alto rendimiento en Mac: con decodificación especulativa DFlash2 se alcanzan 106,9 tok/s (pico 167,5) en la puerta de lógica de 10 preguntas, útil para prototipado interactivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de fidelidad frente al BF16 original y de rendimiento en Apple M5 Ultra:

| Checkpoint | Overall PPL | Delta PPL | Mean KL | Median KL | p95 KL | Top-1 Match | Top-5 Match |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Reference | 5,5057 | 0,0000 | 0,000000 | 0,000000 | 0,000000 | 100,00% | 100,00% |
| EXL3 8.00 bpw (este repo) | 5,5049 | -0,0008 | 0,024309 | 0,005036 | 0,090383 | 94,28% | 99,80% |
| EXL3 4.00 bpw (referencia) | 5,4242 | -0,0815 | 0,048248 | 0,010496 | 0,193619 | 91,98% | 99,56% |

Desglose por dominio de EXL3 8.00 bpw frente a BF16:

| Dominio (511 tokens puntuados) | BF16 PPL | 8bpw PPL | Mean KL | Median KL | Top-1 Match | Top-5 Match |
|---|---:|---:|---:|---:|---:|---:|
| Code | 2,4520 | 2,4255 | 0,005604 | 0,000476 | 98,43% | 100,00% |
| Technical | 9,2478 | 9,3376 | 0,018367 | 0,012477 | 92,37% | 100,00% |
| Wikipedia | 6,2090 | 6,2104 | 0,027915 | 0,006123 | 93,74% | 99,41% |
| Multilingual | 6,5263 | 6,5291 | 0,045352 | 0,006990 | 92,56% | 99,80% |

Rendimiento verificado en Apple M5 Ultra (Metal 4 NAX, contexto 65.536, `--vision`):

| Prueba | Resultado | Velocidad |
|---|---|---:|
| 10-Q Logic Gate (Thinking On) | 10/10 (100,0%), 0 fugas, 0 cortes | 106,9 tok/s (pico 167,5) |
| Prefill 2.048 tokens | 653 ms | 3.136,9 tok/s (4,38x) |
| Prefill 8.192 tokens | 1,54 s | 5.303,7 tok/s (6,80x) |
| Prefill 16.384 tokens | 2,92 s | 5.610,7 tok/s |
| Steady-state | 32/32 tokens greedy idénticos | 5.955,3 tok/s (7,64x) |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 61,2 GB en disco (56,95 GiB). En Apple Silicon con memoria unificada se necesita al menos esa cantidad de RAM más overhead del sistema; no se ha proporcionado una estimación de VRAM específica para GPU discretas.
- GPU recomendadas: Apple Silicon con Metal 4 NAX (evaluado en Apple M5 Ultra). No se han verificado otras GPU en la información disponible.
- Cabe en GPU de consumo: el tamaño de 61,2 GB supera la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB); solo es viable en hardware con memoria unificada de gran capacidad (Mac Studio/MacBook Pro con M5 Ultra) o en configuraciones multi-GPU de servidor.
- Opciones de despliegue: TensorFold con Metal 4 NAX (rama `feat/qwen4-metal4-unified`), con soporte de decodificación especulativa DFlash2/MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput estimados: 3.136,9 tok/s de prefill a 2.048 tokens, 5.303,7 tok/s a 8.192 tokens, 5.955,3 tok/s en steady-state y 106,9 tok/s de generación (pico 167,5) en Apple M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8bpw (este) | No disponible (MoE 40 capas, 256 expertos) | 65.536 | PPL 5,5049; KL 0,0243 vs BF16; 94,28% top-1 | Apache 2.0 | Hugging Face, 106 descargas |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | No disponible (mismo base) | No disponible | PPL 5,4242; KL 0,0482 vs BF16; 91,98% top-1 | Apache 2.0 | Hugging Face (recomendado 4bpw por el autor) |
| Qwen4-35B-A3B-EXL3-4bpw (v1) | No disponible (mismo base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 original) | No disponible | No disponible | Referencia PPL 5,5057 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser una cuantización del modelo base, hereda los sesgos de Qwen/Qwen4-35B-A3B, que no están detallados.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la cuantización introduce una divergencia KL media de 0,0243 frente al BF16, con un 94,28% de coincidencia top-1, lo que implica que aproximadamente un 5,7% de las predicciones top-1 difieren del original.
- Limitaciones de contexto o idioma: el contexto verificado es de 65.536 tokens; no hay listado de idiomas soportados ni evaluación de calidad por idioma más allá del dominio multilingüe del corpus de fidelidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado; la model card no detalla condiciones adicionales.
- Caveats para producción: el formato EXL3 requiere el runtime TensorFold con Metal 4 NAX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI. El tamaño de 61,2 GB limita el despliegue a hardware con memoria unificada grande o servidores multi-GPU. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo. La model card está en inglés y no incluye datos de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold (rama Metal 4 NAX): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta y guía de serving para Apple Silicon: https://github.com/BobClawblaw/qwen4-35b-a3b-exl3-8bpw-metal
- Checkpoint hermano 4.00 bpw v2: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Checkpoint hermano 4.00 bpw v1: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw
- Recibo de ejecución `recipe-harness` (logic): https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-a3b-exl3-8bpw-m5/20261207-151124-logic/
- Puerta de lógica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-a3b-exl3-8bpw-m5/
- Ledger de estadísticas: https://github.com/BobClawblaw/recipe-harness/blob/main/stats/qwen4-35b-a3b-exl3-8bpw-m5.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
