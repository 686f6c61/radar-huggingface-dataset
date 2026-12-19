# Grawnch/Qwen4-35B-A3B-2.95bpw-Weave

## Resumen

Qwen4-35B-A3B-2.95bpw-Weave es una cuantizacion de tercera generacion, en formato propietario Weave WV-v8.0, del modelo multimodal Qwen4-35B-A3B de Qwen. El checkpoint aplica un esquema mixto de bits sobre el tronco MoE enrutado (2,950 bpw efectivos en los expertos) manteniendo en precision alta (SWZ8, ~8,5 bpw) el nucleo denso, las embeddings en BF16 sin perdida y la torre de vision en SWZ8. El objetivo declarado por el autor es conseguir que un modelo de 56,82B parametros totales (incluyendo una tabla Per-Layer Embedding de 20,5B) quepa de forma 100% residente en una GPU de consumo de 16 GB, con un pico de VRAM medido de 14,77 GiB en CUDA.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una receta de compresion con evaluacion cuantitativa publicada: el autor reporta una divergencia KL (KLD) media de 0,07025 frente a los logits nativos BF16 del modelo base sobre 81.864 posiciones retenidas, y una KLD fuera de dominio (OOD-6) de 0,08295. Ademas incluye un drafter especulativo DFlash2 y un runtime propio (wv_runtime) con backends CUDA, Vulkan, Metal y CPU, lo que lo convierte en un caso interesante para estudiar cuantizacion extrema de MoE y despliegue en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE enrutado (40 capas, 256 expertos, top-8) con capas densas GDN + QSA, expertos compartidos y torre de vision de 27 bloques |
| Parametros totales | 56,82B (incluye tabla Per-Layer Embedding de 20,5B) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v8.0: QTIP-V2 V2_IRW8x4_S2 L=16 mixto 2B5..3B5 (2,950 bpw) en MoE enrutado; SWZ8 (~8,5 bpw) en nucleo denso y torre de vision; BF16 sin perdida en embeddings; SWZ4 en drafter; PLE en ple_q8_0 y ple_amax_lut4 |
| Idiomas soportados | no disponible (la evaluacion cubre ingles, chino, japones, aleman, espanol y frances) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (42 shards de nucleo, mas vision_swz8.safetensors, embed_head_global.safetensors, dflash2/ y tablas PLE) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer MoE con 40 capas y 256 expertos enrutados con activacion top-8, combinado con un nucleo denso formado por capas GDN (Gated DeltaNet) y QSA, expertos compartidos y la cabeza lm_head. Incluye una tabla Per-Layer Embedding de 20,5B parametros, que en esta cuantizacion se almacena en disco y se accede mediante mmap sin copia (zero-copy), de modo que no consume VRAM. La torre de vision tiene 27 bloques y se cuantiza en SWZ8 (~8,5 bpw) con verificacion VQA.

Sobre el entrenamiento del modelo base no se proporciona informacion en la model card. Respecto a la cuantizacion, el autor describe un esquema QTIP-V2 con bloques V2_IRW8x4_S2, L=16, bits mixtos 2B5..3B5 y un "R1 polish" posterior que mejora simultaneamente las diez metricas de dominio evaluadas (ALL-10 pasa de 0,07525 a 0,07025 de KLD). Se incluye un drafter DFlash2 en SWZ4 con paridad exacta 96/96 para decodificacion especulativa, y el runtime emplea SWAR puro en ALU sin memoria compartida (0 B SMEM) para el kernel de dequantizacion. La evaluacion se realiza directamente sobre los shards en disco frente a los logits BF16 nativos, sin solapamiento de 12-gramas con el conjunto de calibracion.

## Capacidades

- Generacion de texto conversacional en modo image-text-to-text.
- Razonamiento y matematicas: la evaluacion held-out de matematicas reporta Top-1 del 93,73% frente a los logits BF16.
- Generacion de codigo en Python, Rust, C++, TypeScript, SQL y Go, con Top-1 entre 92,86% y 96,68% en los dominios evaluados.
- Formato JSON y tool-call: dominio evaluado con Top-1 del 94,40% y KLD de 0,08899.
- Capacidades multilingues: evaluacion en chino, japones, aleman, espanol y frances (KLD 0,08846 en prosa multilingue).
- Vision: torre de vision de 27 bloques con verificacion VQA superada en todos los niveles.
- Decodificacion especulativa mediante drafter DFlash2 integrado (paridad exacta 96/96).
- Runtime multi-backend: CUDA (incluye Blackwell sm120), Vulkan 1.3, Metal y CPU con AVX-512 VBMI2+VNNI.
- No se menciona soporte explicito de agentes multi-paso ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: el checkpoint esta disenado para caber integramente en VRAM (14,77 GiB de pico en CUDA) con las tablas PLE en mmap desde disco, lo que permite servir un modelo de 56,82B en una RTX 4090 o similar sin offload de capas.
- Asistente multimodal de escritorio: la torre de vision en SWZ8 (0,56 GiB) permite consultas imagen-texto locales; el flag --no-vision libera esa VRAM si solo se necesita texto.
- Generacion de codigo asistida en estaciones de trabajo: los dominios de codigo evaluados (Python, Rust, C++, TypeScript, SQL, Go) muestran Top-1 superior al 92%, adecuado para autocompletado y revision en entornos con GPU unica.
- Servicio de tool calling y salida JSON: el dominio JSON/tool-call evaluado (Top-1 94,40%) respalda integraciones con APIs estructuradas en pipelines internos.
- Inferencia en CPU para entornos sin GPU: el backend CPU con AVX-512 VBMI2+VNNI reporta 44,75 tok/s en un EPYC 9654 de 48 nucleos, util para prototipado o servidores sin acelerador.
- Despliegue en Vulkan/Metal para hardware no NVIDIA: el backend Vulkan 1.3 alcanza 122,1 tok/s en RTX 6000 Ada y 150,0 tok/s con DFlash2, lo que abre el uso en GPUs AMD o en Mac con Metal.
- Evaluacion de tecnicas de cuantizacion extrema: la model card publica KLD por dominio frente a BF16, lo que sirve como referencia reproducible para investigacion en compresion de MoE.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a logits BF16 nativos (81.864 posiciones retenidas):

| Dominio | Posiciones | KLD | PPL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| WikiText-2 Test | 16.376 | 0,07958 | 6,4173 | 89,21% | 99,35% |
| C4 Validation | 16.376 | 0,05201 | 11,0194 | 89,74% | 99,54% |
| Math Held-Out | 8.184 | 0,05608 | 2,0178 | 93,73% | 99,85% |
| Code Held-Out (Python) | 8.184 | 0,05144 | 1,9413 | 95,26% | 99,68% |
| Media 4 dominios ciegos | 49.120 | 0,06179 | 5,1928 | 91,15% | 99,55% |
| Prosa en chino | 8.188 | 0,14089 | 10,9071 | 84,21% | 98,62% |
| Prosa multilingue (JA/DE/ES/FR) | 8.188 | 0,08846 | 7,3819 | 88,30% | 99,29% |
| Codigo Rust | 4.092 | 0,05747 | 3,1155 | 92,86% | 99,63% |
| Codigo C++ | 4.092 | 0,03710 | 2,4963 | 95,21% | 99,73% |
| TypeScript / SQL / Go | 4.092 | 0,02123 | 1,9189 | 96,68% | 99,88% |
| JSON / Tool-Call | 4.092 | 0,08899 | 1,7352 | 94,40% | 99,02% |
| Media OOD 6 dominios | 32.744 | 0,08295 | 4,4998 | 90,52% | 99,26% |
| Media combinada ALL-10 | 81.864 | 0,07025 | no disponible | no disponible | no disponible |

Rendimiento del runtime (wv_runtime >= v1.5.33):

| Backend y hardware | Raw B=1 (tok/s) | DFlash2 (tok/s) | Prefill PF-512 (tok/s) | Prefill PF-2048 (tok/s) |
|---|---:|---:|---:|---:|
| CUDA Blackwell (RTX PRO 6000) | 254,0-254,6 | 775,3-813,9 | 16.440-16.570 | 29.126-29.356 |
| Vulkan 1.3 (RTX 6000 Ada) | 122,1 | 150,0 | 2.346 | 3.872 |
| CPU (EPYC 9654, 48c AVX-512) | 44,75 | no disponible | 177,3 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden fidelidad de cuantizacion y velocidad, no calidad de tarea.

## Requisitos de hardware

- VRAM estimada: 14,77 GiB de pico en CUDA y 14,20-14,79 GiB en Vulkan con n_cold_in_ram=0, presupuesto de 15 GB (--vram-budget-gb 15).
- GPU recomendadas: RTX PRO 6000 (Blackwell, sm120) para maximo rendimiento; RTX 6000 Ada para Vulkan; cualquier GPU con 16 GB o mas de VRAM (RTX 4080/4090, RTX 5080, A4000 16GB).
- Cabe en GPU de consumo de 16 GB, que es el objetivo declarado del checkpoint. No cabe en GPUs de 12 GB (existe un tier separado de 2,10 bpw para 12 GB).
- Opciones de despliegue: runtime propio wv_runtime (>= v1.5.33) con backends CUDA, Vulkan, Metal y CPU. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI debido al formato propietario Weave.
- Latencia y throughput: ver tabla de benchmarks; el drafter DFlash2 multiplica por 3 el throughput de decodificacion en CUDA (254 a ~800 tok/s) con paridad exacta 96/96.
- Disco: 50,1 GB de repo; el nucleo ocupa 14,71 GiB y las tablas PLE 20,27 GiB (ple_q8_0) o 10,73 GiB (ple_amax_lut4), accedidas por mmap.
- Opciones de ahorro: --embed-in-ram mueve las embeddings BF16 (0,95 GiB) a RAM del host; --no-vision desactiva la torre de vision (0,56 GiB); --ple-mmap on mantiene las PLE fuera de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-2.95bpw-Weave (este) | 56,82B totales, MoE 40L x 256E top-8 | no disponible | KLD ALL-10 0,07025; 254 tok/s CUDA B=1; 14,77 GiB VRAM | apache-2.0 | Hugging Face, runtime wv_runtime |
| Qwen4-35B-A3B-2.10bpw-Weave | 56,82B totales | no disponible | KLD ALL-10 0,15150; 10,91 GiB VRAM | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-3.95bpw-WV8-Weave | 56,82B totales | no disponible | KLD ALL-10 0,03836; 20,09 GiB VRAM | apache-2.0 | Hugging Face |
| WV-v6.6 2.87bpw (generacion anterior) | 56,82B totales | no disponible | KLD ALL-10 0,13868; OOD-6 0,09595 | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (base BF16) | 56,82B totales | no disponible | Referencia de logits; sin cifras de KLD | apache-2.0 | Hugging Face |

Los tres tiers de la familia WV-v8.0 permiten elegir el compromiso VRAM/fidelidad: 12 GB (10,91 GiB, KLD 0,15150), 16 GB (14,77 GiB, KLD 0,07025) y ULTRA (20,09 GiB, KLD 0,03836).

## Limitaciones y advertencias

- El checkpoint usa un formato de cuantizacion propietario (Weave WV-v8.0) y una libreria custom; no es compatible con vLLM, llama.cpp, Ollama ni TGI, por lo que requiere el runtime wv_runtime >= v1.5.33 del autor.
- La evaluacion publicada mide fidelidad frente a los logits BF16 (KLD, PPL, Top-1/Top-5), no calidad en benchmarks de tarea como MMLU o HumanEval; no hay datos de rendimiento en tareas downstream.
- La KLD en prosa china (0,14089) y en JSON/tool-call (0,08899) es notablemente peor que en C4 o en codigo TypeScript/SQL/Go (0,02123), lo que sugiere mayor degradacion en esos dominios.
- El repo ocupa 50,1 GB en disco; el despliegue en 16 GB de VRAM depende de mantener las tablas PLE en mmap desde disco, con el coste de acceso que ello implica.
- El modelo tiene 17 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 17/12/2026) sin validacion independiente de la comunidad.
- No se detallan sesgos conocidos del modelo base ni restricciones adicionales; la licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- La longitud de contexto no esta documentada; no debe asumirse la del modelo base sin comprobarla en el repositorio.
- El drafter DFlash2 y el backend CUDA estan optimizados para Blackwell (sm120); en otras arquitecturas el rendimiento puede diferir de las cifras publicadas.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 12 GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Tier ULTRA: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
