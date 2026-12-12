# augen6/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable es una compilacion cuantizada del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La publica el usuario independiente augen6 en Hugging Face, empleando la herramienta de cuantizacion LookAtMyQuant v4 (compilador con decodificadores trellis periodicos personalizados) para reducir los pesos del transformer de 69,06 GB a 14,02 GB en memoria de GPU, manteniendo intacta al 100% en BF16 de 16 bits la tabla n-gram de hechos del modelo base.

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto, razonamiento largo y codigo. Esta variante concreta ("FullTable") conserva la tabla n-gram de 160 millones de filas (40,96 GB) en disco y la carga de forma compartida, de modo que el checkpoint completo ocupa 56,03 GB en disco pero solo requiere 14,02 GB de VRAM en inferencia. Es relevante porque demuestra que es posible ejecutar un MoE de 35B con calidad cercana al original (83,30% de media en AIME 2025, GPQA Diamond y LiveCodeBench v6 frente al 85,28% del BF16 intacto) en una sola GPU de 16 GB.

La ficha describe exclusivamente la informacion publicada en la model card del autor; los datos sobre arquitectura interna, composicion del dataset de entrenamiento y licencia no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con tabla n-gram de hechos de 160 millones de filas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant v4 con decodificadores trellis periodicos; pesos del transformer a 14,02 GB; tabla n-gram intacta en BF16 de 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint LookAtMyQuant (libreria `trellis`, `lookatmyquant >= 0.6.2`); tabla n-gram compartida en BF16 |
| Tamano en disco | 56,03 GB total (14,02 GB de pesos comprimidos + 40,96 GB de tabla n-gram BF16 compartida + 1,02 GB de embedding de entrada) |
| VRAM en inferencia | 15,06 GB pico (medido en H100 80 GB con KV cache, drafter de 51,9 MB y tabla compartida) |
| Backends soportados | MLX (Apple Silicon) y CUDA (NVIDIA) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. La innovacion principal de esta variante no reside en el entrenamiento, sino en la compresion: LookAtMyQuant v4 aplica decodificadores trellis periodicos para comprimir los pesos del transformer de 69,06 GB a 14,02 GB, mientras que la tabla n-gram de hechos (160 millones de filas, 40,96 GB en BF16) se mantiene sin tocar en disco y se carga de forma compartida entre todas las variantes "-FullTable", con 0 MB de RAM adicional y sin consumir VRAM extra.

El autor no detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta el uso de decodificacion especulativa mediante un drafter separado (51,9 MB) que preserva la paridad exacta de tokens en modo greedy con 1,42 tokens por paso de verificacion. La evaluacion de razonamiento se realizo con `GSQ-RCO-eval` en modo `xhigh`, con 1.419 completaciones por tirada y un limite de 128.000 tokens.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos con modo de pensamiento (`thinking=True` en la API MLX).
- Razonamiento matematico de nivel de competicion (AIME 2025) y de posgrado (GPQA Diamond).
- Generacion de codigo evaluada en LiveCodeBench v6.
- Recuperacion factual de cola larga mediante la tabla n-gram de hechos (PopQA, SimpleQA).
- Razonamiento largo con hasta 128.000 tokens de generacion por completacion.
- Inferencia en Apple Silicon (MLX) y NVIDIA CUDA con la misma API.
- Decodificacion especulativa con drafter para acelerar la generacion preservando la salida greedy.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Multilingue: solo se declara ingles (`en`).

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de nivel AIME (94,00% de media en 2025) y ecuaciones algebraicas paso a paso, adecuado para tutoria o generacion de soluciones verificables con hasta 128.000 tokens de cadena de razonamiento.
- Analisis de codigo en produccion: con 68,19% en LiveCodeBench v6, puede integrarse en pipelines de revision o generacion de codigo en una unica GPU de 16 GB, reduciendo el coste frente a un despliegue BF16 de 69 GB.
- Respuesta a preguntas de dominio factual: la tabla n-gram intacta permite responder consultas de cola larga (42,00% en PopQA completo) sin sacrificar el conocimiento raro del modelo base, util en asistentes de documentacion tecnica.
- Despliegue en estaciones de trabajo con Apple Silicon: la API MLX permite ejecutar el modelo en Macs con memoria unificada suficiente, sin necesidad de GPU dedicada, para prototipado e investigacion local.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia reproducible para comparar LookAtMyQuant v4 frente a IQ3_XXS o UD-Q2_K_XL en tareas de razonamiento y recall factual.
- Generacion de razonamiento largo en lote: con 60,8 tokens/s en H100 y decodificacion especulativa, es viable procesar lotes de completaciones de hasta 128.000 tokens para sintesis de datos o evaluacion automatizada.
- Investigacion en compresion de MoE: el checkpoint documenta el impacto medido de preservar la tabla n-gram en BF16 (reduccion de KL de 0,5209 a 0,4839 nats por token), util para estudiar el trade-off entre VRAM y fidelidad factual.

## Benchmarks y rendimiento

Recall factual retenido (300 items: 200 PopQA + 100 SimpleQA):

| Modelo | Tabla n-gram en disco | KL cola larga (nats/tok) | PopQA raro (90) | PopQA total (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 intacto | 40,96 GB BF16 | 0,0000 | 26,67% | 41,50% | 6,00% | 29,67% |
| 14,0 GB FullTable (este repo) | 40,96 GB BF16 (compartida) | 0,4839 | 25,56% | 42,00% | 3,00% | 29,00% |
| 14,0 GB Compact | 6,88 GB v2 (2,66 bits/peso) | 0,5209 | 24,44% | 40,50% | 3,00% | 28,00% |

Suite de razonamiento largo (`GSQ-RCO-eval` `xhigh`, 1.419 completaciones por tirada, limite de 128.000 tokens):

| Modelo | VRAM (GB) | Disco total (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 intacto | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | 85,28% |
| LookAtMyQuant v4 14,0 GB FullTable (este repo) | 14,02 | 56,03 | 94,00% | 87,71% | 68,19% | 83,30% |
| LookAtMyQuant v4 14,0 GB Compact (tabla 6,88 GB) | 14,02 | 21,94 | 95,33% | 87,88% | 72,00% | 85,07% |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00% | 87,54% | 71,24% | 84,59% |
| Unsloth Dynamic 2.0 UD-Q2_K_XL | 16,16 | 27,67 | 93,33% | 86,03% | 69,71% | 83,02% |

Rendimiento medido (single-stream, checkpoint subido, `lookatmyquant v0.6.2`):

| Hardware | Backend | VRAM pico asignada (GB) | Velocidad de decodificacion (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA | 15,06 | 60,8 |

La diferencia emparejada en LiveCodeBench v6 frente a la variante Compact es de -1,77 ± 1,12 puntos porcentuales, dentro de la varianza de muestreo.

## Requisitos de hardware

- VRAM estimada: 15,06 GB pico medidos en H100 80 GB, incluyendo KV cache, drafter de 51,9 MB y la tabla n-gram compartida de 40,96 GB (que no consume VRAM adicional).
- GPU recomendadas: NVIDIA H100 80 GB (medido); cualquier GPU CUDA con al menos 16 GB de VRAM deberia ser suficiente segun el pico medido, aunque no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB), siempre que el backend CUDA soporte la carga de la tabla compartida; no se aportan mediciones concretas en estas GPU.
- Apple Silicon: soportado via MLX; requiere memoria unificada suficiente para los pesos y el contexto.
- Opciones de despliegue: `lookatmyquant >= 0.6.2` (CLI `lamq generate` y API Python `runtime_cuda` / `runtime_mlx`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 60,8 tokens/s en H100 80 GB con CUDA; decodificacion especulativa con drafter a 1,42 tokens por paso de verificacion preservando paridad greedy.
- Almacenamiento: 56,03 GB en disco para el checkpoint completo, incluyendo la tabla n-gram BF16 de 40,96 GB que se descarga y cachea una sola vez entre todas las variantes FullTable.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM (GB) | Disco (GB) | AIME 2025 | GPQA Diamond | LiveCodeBench v6 | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| LookAtMyQuant v4 14,0 GB FullTable (este repo) | 35B MoE / 3B activos | 14,02 | 56,03 | 94,00% | 87,71% | 68,19% | no disponible |
| LookAtMyQuant v4 14,0 GB Compact | 35B MoE / 3B activos | 14,02 | 21,94 | 95,33% | 87,88% | 72,00% | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B MoE / 3B activos | 14,03 | 56,50 | 95,00% | 87,54% | 71,24% | no disponible |
| Unsloth Dynamic 2.0 UD-Q2_K_XL | 35B MoE / 3B activos | 16,16 | 27,67 | 93,33% | 86,03% | 69,71% | no disponible |
| BF16 intacto (Qwen4-35B-A3B) | 35B MoE / 3B activos | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | no disponible |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe verificarse en el repositorio del modelo base.
- Riesgo de alucinacion: el recall factual en SimpleQA cae al 3,00% frente al 6,00% del BF16 intacto, y el KL de cola larga aumenta a 0,4839 nats por token.
- La tabla n-gram BF16 de 40,96 GB debe descargarse y cachearse; sin ella el modelo pierde la ventaja de recall factual de la variante FullTable.
- Requiere `lookatmyquant >= 0.6.2`; no hay soporte documentado para runtimes estandar como vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructura existente.
- Solo se han publicado mediciones de rendimiento en H100 80 GB; el comportamiento en GPU de consumo o en Apple Silicon no esta cuantificado.
- El checkpoint se creo el 12 de diciembre de 2026 y no registra descargas ni likes; es un artefacto de investigacion sin validacion comunitaria.
- La diferencia en LiveCodeBench v6 frente a la variante Compact (-1,77 pp) esta dentro de la varianza de muestreo, pero indica que la eleccion FullTable frente a Compact no mejora uniformemente todas las tareas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Variante Compact (21,94 GB): https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
