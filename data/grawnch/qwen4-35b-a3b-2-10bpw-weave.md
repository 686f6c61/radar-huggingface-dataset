# Grawnch/Qwen4-35B-A3B-2.10bpw-Weave

## Resumen

Qwen4-35B-A3B-2.10bpw-Weave es una cuantizacion agresiva de 2,096 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el formato propietario Weave WV-v8.0. El modelo original es un transformer de mezcla de expertos (MoE) con 56,82B parametros totales, de los cuales 20,5B corresponden a una tabla de embeddings por capa (PLE) y el resto a un tronco de 40 capas con 256 expertos enrutados y top-8 activos, mas una torre de vision de 27 bloques. La cuantizacion reduce el peso en GPU a 10,91 GiB en CUDA, lo que permite ejecutar un modelo de esta escala en tarjetas consumer de 12 GB.

La relevancia de esta ficha radica en que demuestra una via practica para servir modelos MoE multimodales de gran tamano en hardware de consumo mediante tecnicas de cuantizacion mixta (QTIP-V2 con precision variable por bloque, NVFP4 para capas densas, BF16 sin perdida para embeddings y tablas PLE mapeadas en disco con mmap sin copia). El autor reporta una degradacion de perplexidad y divergencia KL medida frente a los logits del modelo BF16 nativo en 81.864 posiciones held-out, con un KLD combinado de 0,15150 en diez dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas, 256 expertos enrutados, top-8) con torre de vision de 27 bloques y tablas PLE por capa |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE y torre de vision) |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, pero la model card no detalla el numero exacto de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MoE enrutado: 2,096 bpw QTIP-V2 (V2_IRW8x4_S2, L=16, mixta 2B0..3B125); capas densas: SWZ8 (L00-L03, L39, expertos compartidos, lm_head) y NVFP4 (L04-L38 GDN/QSA); embeddings: BF16 sin perdida; torre de vision: SWZ8 (~8,5 bpw); drafter DFlash2: SWZ4; tabla PLE: ple_q8_0 o ple_amax_lut4 |
| Idiomas soportados | No disponible en la model card; la evaluacion incluye dominios en chino, japones, aleman, espanol y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (42 shards para el nucleo, mas vision_swz8.safetensors, embed_head_global.safetensors, dflash2/ y tablas PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados con activacion top-8, combinada con capas densas que incluyen GDN (probablemente gated delta network o similar) y QSA, expertos compartidos y una torre de vision de 27 bloques para entrada image-text-to-text. La cuantizacion Weave WV-v8.0 aplica precision mixta diferenciada por componente: el bloque MoE enrutado usa QTIP-V2 con precision variable entre 2 y 3,125 bits segun el bloque, las capas densas centrales usan NVFP4 mientras que las capas de entrada/salida y expertos compartidos usan SWZ8, y los embeddings de tokens se mantienen en BF16 sin perdida. Las tablas PLE de 20,5B parametros no se cargan en VRAM: se mapean desde disco con mmap sin copia mediante ple_q8_0 (20,27 GiB) o ple_amax_lut4 (10,73 GiB), lo que reduce el RSS del proceso en 10,75 GiB con identidad de logits de 0 ULP.

La evaluacion de calidad se realizo midiendo divergencia KL y perplexidad frente a los logits del modelo BF16 nativo en 81.864 posiciones held-out sin solapamiento de 12-gramas con el conjunto de calibracion. El autor reporta un KLD combinado de 0,15150 en diez dominios, con mejoras del 22,9% en KLD respecto a la version WV-v6.6 2.32bpw a pesar de ocupar 0,22 bpw menos. Incluye un drafter DFlash2 (decodificacion especulativa) en SWZ4 con paridad exacta 96/96, y soporte para CUDA Blackwell (sm120), Vulkan 1.3, CPU AVX-512 y Metal.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes y respuesta visual a preguntas (VQA verificado en la model card).
- Razonamiento y generacion de codigo en multiples lenguajes: Python, Rust, C++, TypeScript, SQL y Go, segun los dominios evaluados.
- Razonamiento matematico (dominio Math Held-Out evaluado).
- Soporte de tool calling y salida estructurada JSON (dominio JSON/Tool-Call evaluado con KLD 0,13003).
- Capacidades multilingues: chino, japones, aleman, espanol y frances evaluados en la model card.
- Decodificacion especulativa integrada mediante drafter DFlash2 (SWZ4, b_draft=8, paridad exacta 96/96), con aceleracion de hasta 2,5x sobre la generacion directa.
- Ejecucion multiplataforma: CUDA (incluido Blackwell sm120), Vulkan 1.3, CPU AVX-512 VBMI2+VNNI y Metal.
- Carga de tablas PLE por mmap sin copia (--ple-mmap on) con 0 VRAM adicional y 0,97 GiB de RSS en host.

## Casos de uso

- Atencion al cliente multimodal en hardware de consumo: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, documentos, fotos de producto) en una GPU de 12 GB, gracias a que el tronco MoE ocupa 10,91 GiB y la torre de vision se carga de forma perezosa solo cuando hay entrada visual.
- Generacion de codigo asistida en estaciones de trabajo: con soporte de tool calling y evaluacion verificada en Python, Rust, C++, TypeScript, SQL y Go, puede integrarse en un IDE o pipeline local que invoque herramientas externas sin depender de la nube.
- Analisis de documentos y extraccion estructurada: la evaluacion del dominio JSON/Tool-Call (KLD 0,13003, Top-1 92,55%) indica que es adecuado para tareas de extraccion de campos con esquemas JSON en flujos automatizados.
- Razonamiento matematico en entornos educativos o de investigacion: el dominio Math Held-Out presenta KLD 0,10482 y Top-1 91,39%, lo que permite desplegar tutoria o resolucion de problemas en un portatil con GPU de 12 GB.
- Prototipado de agentes con decodificacion especulativa: el drafter DFlash2 integrado (96/96 paridad exacta) acelera la generacion hasta 500-686 tok/s en Blackwell, adecuado para bucles de agente con multiples pasos y llamadas a herramientas.
- Despliegue en servidores sin GPU dedicada: la ejecucion en CPU AVX-512 alcanza 45,82 tok/s en generacion directa y 185,2 tok/s en prefill PF-512 sobre un EPYC 9654 de 48 nucleos, lo que permite servir el modelo en entornos con solo CPU.
- Evaluacion comparativa de cuantizaciones: investigadores que necesiten medir el impacto de la cuantizacion a 2,1 bpw pueden usar este checkpoint junto a las variantes 2,95 bpw y 3,95 bpw de la misma familia para trazar curvas de calidad frente a tamano.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), pero si una evaluacion de fidelidad frente al modelo BF16 nativo en 81.864 posiciones held-out:

| Dominio | Posiciones | KLD | PPL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| WikiText-2 Test | 16.376 | 0,17135 | 6,2455 | 83,81% | 98,25% |
| C4 Validation | 16.376 | 0,11937 | 10,8340 | 84,64% | 98,63% |
| Math Held-Out | 8.184 | 0,10482 | 1,9926 | 91,39% | 99,38% |
| Code Held-Out (Python) | 8.184 | 0,10128 | 1,9616 | 93,11% | 99,16% |
| Media micro 4 dominios | 49.120 | 0,13126 | 5,1152 | 86,89% | 98,72% |
| Chino (zh) | 8.188 | 0,32745 | 10,1092 | 75,78% | 96,12% |
| Multilingue (JA/DE/ES/FR) | 8.188 | 0,20934 | 7,0382 | 82,00% | 97,92% |
| Rust Code | 4.092 | 0,12406 | 3,1214 | 89,17% | 99,10% |
| C++ Code | 4.092 | 0,07901 | 2,5029 | 93,08% | 99,49% |
| TypeScript / SQL / Go | 4.092 | 0,04813 | 1,9284 | 94,62% | 99,78% |
| JSON / Tool-Call | 4.092 | 0,13003 | 1,6855 | 92,55% | 98,31% |
| Media micro 6 dominios OOD | 32.744 | 0,18187 | 4,3522 | 85,62% | 98,09% |
| Combinado ALL-10 | 81.864 | 0,15150 | no disponible | no disponible | no disponible |

Rendimiento de inferencia reportado por el autor (runtime wv_runtime >= v1.5.33):

| Backend | Generacion directa B=1 | DFlash2 | Prefill PF-512 | Prefill PF-2048 |
|---|---:|---:|---:|---:|
| CUDA Blackwell (RTX PRO 6000) | 262,2-270,4 tok/s | 500,3-686,2 tok/s | 14.588-15.961 tok/s | 25.523-27.619 tok/s |
| Vulkan 1.3 (RTX 6000 Ada) | 125,5 tok/s | 230,2 tok/s | 2.575 tok/s | 3.965 tok/s |
| CPU EPYC 9654 (48c, AVX-512) | 45,82 tok/s | no disponible | 185,2 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 10,91 GiB en CUDA y 11,05 GiB en Vulkan con n_cold_in_ram=0, lo que cabe en GPUs de 12 GB.
- Componentes en VRAM: MoE enrutado 7,91 GiB, nucleo denso 1,62 GiB, embeddings 0,95 GiB (o en RAM host con --embed-in-ram), torre de vision 0,56 GiB (carga perezosa, opcional con --no-vision), drafter DFlash2 0,40 GiB.
- Tablas PLE: 20,27 GiB (ple_q8_0) o 10,73 GiB (ple_amax_lut4) en disco, mapeadas con mmap sin copia y 0 VRAM con --ple-mmap on.
- GPU recomendadas: RTX PRO 6000 (Blackwell, sm120) para maximo rendimiento CUDA; RTX 6000 Ada para Vulkan; GPUs consumer de 12 GB como RTX 3060 12GB, RTX 4070, RTX 4080 o RTX 5070 son compatibles por VRAM, aunque el rendimiento concreto no esta medido en la model card.
- Si cabe en GPU consumer: si, en tarjetas de 12 GB o mas, siempre que se disponga de suficiente RAM host y espacio en disco para el mmap de PLE (~11-21 GiB).
- Opciones de despliegue: runtime propio wv_runtime >= v1.5.33 con backends CUDA, Vulkan 1.3, CPU AVX-512 y Metal. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en CUDA Blackwell 262-270 tok/s directo y hasta 686 tok/s con DFlash2; en CPU 45,82 tok/s directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD ALL-10) | VRAM en GPU | Licencia |
|---|---|---|---:|---:|---|
| Qwen4-35B-A3B-2.10bpw-Weave | 56,82B totales (MoE) | no disponible | 0,15150 | 10,91 GiB | Apache 2.0 |
| Qwen4-35B-A3B-2.95bpw-Weave | 56,82B totales (MoE) | no disponible | 0,07025 | 14,77 GiB | Apache 2.0 |
| Qwen4-35B-A3B-3.95bpw-WV8-Weave | 56,82B totales (MoE) | no disponible | 0,03836 | 20,09 GiB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16 nativo) | 56,82B totales (MoE) | no disponible | referencia | no disponible | Apache 2.0 |

La familia Weave WV-v8.0 del mismo autor ofrece tres niveles de cuantizacion; la variante de 2,10 bpw es la que menor VRAM consume (10,91 GiB) a cambio de un KLD de 0,15150 frente al 0,03836 de la variante ULTRA de 3,95 bpw. No se dispone de datos en la informacion proporcionada sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2,096 bpw introduce una divergencia medible frente al modelo BF16 nativo (KLD 0,15150 ALL-10); en dominios como chino el KLD asciende a 0,32745 y el Top-1 baja al 75,78%, por lo que el rendimiento en ese idioma puede degradarse de forma apreciable.
- El modelo base Qwen4-35B-A3B puede alucinar y heredar sesgos de sus datos de entrenamiento; la cuantizacion agresiva puede amplificar estos efectos en tareas de razonamiento largo o generacion abierta.
- No se especifica la longitud de contexto soportada, lo que impide garantizar el comportamiento en ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el runtime wv_runtime, el formato Weave y los codebooks son especificos de este ecosistema; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad en infraestructuras estandar.
- El modelo depende de un runtime propio (wv_runtime >= v1.5.33) y de archivos auxiliares (codebooks, tablas PLE, drafter DFlash2) que deben desplegarse junto a los shards; el repo ocupa 46,1 GB.
- La model card tiene muy pocas descargas (12) y ningun like, por lo que no hay validacion independiente de la comunidad sobre las cifras reportadas.
- El autor solo verifica la paridad de logits y el smoke check de VQA; no se publican evaluaciones de seguridad, sesgos ni robustez frente a jailbreaks.
- El uso de mmap para las tablas PLE requiere almacenamiento local rapido y suficiente RAM host; en entornos con disco lento o contenedores con restricciones de mmap el rendimiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2,95 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
- Variante 3,95 bpw ULTRA: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
- Paper, blog, repositorio de runtime y demos: no disponibles en la informacion proporcionada.
