# Grawnch/Qwen4-35B-A3B-2.10bpw-Weave

## Resumen

Grawnch/Qwen4-35B-A3B-2.10bpw-Weave es una cuantizacion de muy baja precision (2,096 bits por peso en los expertos enrutados) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Grawnch bajo el formato propietario Weave WV-v8.0. El objetivo es claro: comprimir un MoE de gran tamano hasta que quepa en una GPU de consumo de 12 GB de VRAM, manteniendo una fidelidad de logits medida frente al modelo original en BF16.

El modelo base declara 56,82B de parametros totales, incluyendo una tabla de embeddings por capa (PLE) de 20,5B de parametros y una torre de vision de 27 bloques. La cuantizacion combina QTIP-V2 de precision mixta para los expertos enrutados (40 capas x 256 expertos, top-8), SWZ8 para el nucleo denso y la torre de vision, NVFP4 para las capas GDN/QSA intermedias, y mantiene los embeddings en BF16 sin perdida. Incluye ademas un drafter DFlash2 empaquetado para decodificacion especulativa.

Su relevancia practica radica en la relacion calidad/tamano: segun la model card, mejora un 22,9 % el KLD combinado de 10 dominios respecto a la version WV-v6.6 de 2,32 bpw, con 0,22 bpw menos de tamano y 10,91 GiB de VRAM CUDA en vivo. Es un ejemplo de cuantizacion agresiva orientada a despliegue local en hardware asequible, con soporte declarado para CUDA, Vulkan, Metal y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), con capas GDN/QSA, expertos compartidos y tabla PLE; base Qwen4-35B-A3B |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE y torre de vision de 27 bloques) |
| Parametros activos | No disponible (top-8 sobre 256 expertos por capa, 40 capas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QTIP-V2 2,096 bpw (expertos MoE), SWZ8 (~8,5 bpw en vision), NVFP4 (capas GDN/QSA), BF16 sin perdida (embeddings), SWZ4 (drafter DFlash2), ple_q8_0 / ple_amax_lut4 (tabla PLE) |
| Idiomas soportados | No disponible (la evaluacion cubre ingles, chino, japones, aleman, espanol y frances) |
| Licencia | Apache-2.0 |
| Formato de pesos | .safetensors (42 shards de nucleo, vision_swz8.safetensors, embed_head_global.safetensors, ple_q8_0.safetensors, ple_amax_lut4.safetensors, dflash2/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo MoE multimodal de Qwen con 40 capas y 256 expertos enrutados por capa, seleccion top-8, expertos compartidos y un nucleo denso con capas GDN y QSA. La cuantizacion WV-v8.0 reparte la precision por componente: los expertos enrutados usan QTIP-V2 en formato V2_IRW8x4_S2 con L=16 y cuantizacion mixta entre 2 y 3,125 bits; el nucleo denso y la torre de vision usan SWZ8; las capas GDN/QSA intermedias (L04 a L38) usan NVFP4; los embeddings de tokens se conservan en BF16 sin perdida. La tabla PLE de 20,5B de parametros se almacena aparte en dos variantes (ple_q8_0 y ple_amax_lut4) con acceso por mmap sin copia.

No hay informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). La innovacion tecnica destacable de esta ficha es la propia cuantizacion: el runtime wv_runtime (>= v1.5.33) soporta decodificacion especulativa con el drafter DFlash2 SWZ4 (paridad exacta 96/96), acceso mmap de la tabla PLE con identidad de logits a 0 ULP y sin penalizacion de velocidad, y ejecucion multi-backend en CUDA (Blackwell sm120), Vulkan 1.3, Metal y CPU. La model card reporta cero errores en compute-sanitizer (memcheck, racecheck, synccheck, initcheck) y en la capa de validacion de Vulkan.

## Capacidades

- Generacion de texto conversacional y razonamiento, con evaluacion de fidelidad en dominios de matematicas, codigo y prosa.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text), con torre de vision de 27 bloques verificada en pruebas VQA.
- Generacion de codigo en Python, Rust, C++, TypeScript, SQL y Go, segun los dominios evaluados en la model card.
- Soporte de JSON y tool-call, con un dominio especifico de evaluacion para llamadas a herramientas.
- Capacidades multilingues: la evaluacion incluye chino, japones, aleman, espanol y frances.
- Decodificacion especulativa integrada mediante el drafter DFlash2, con hasta 686,2 tok/s en RTX PRO 6000.
- Ejecucion en multiples backends: CUDA, Vulkan, CPU y Metal (etiqueta declarada).

## Casos de uso

- Asistente multimodal local en GPU de 12 GB: el modelo cabe en 10,91 GiB de VRAM CUDA con n_cold_in_ram=0, por lo que puede ejecutar tareas de imagen-texto y conversacion en tarjetas como RTX 3060 12 GB o RTX 4070, sin depender de la nube.
- Generacion de codigo en estaciones de trabajo: los dominios de codigo evaluados (Python, Rust, C++, TypeScript, SQL, Go) muestran KLD entre 0,048 y 0,124, adecuado para autocompletado y generacion asistida en entornos con GPU limitada.
- Agentes con tool calling: el dominio JSON/tool-call obtiene 92,55 % de top-1 y 98,31 % de top-5, lo que permite integrar el modelo en pipelines de agentes que emiten llamadas estructuradas.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, sirve para extraccion de informacion de capturas, formularios o graficos en flujos locales de oficina.
- Servicio de inferencia de alta concurrencia en servidor: con prefill de 14.588 a 15.961 tok/s (PF-512) y 25.523 a 27.619 tok/s (PF-2048) en RTX PRO 6000, es viable para cargas de servidor con muchas peticiones cortas.
- Despliegue en CPU para entornos sin GPU: en un EPYC 9654 de 48 nucleos con AVX-512 VBMI2+VNNI alcanza 45,82 tok/s en B=1 y 185,2 tok/s de prefill PF-512, suficiente para uso interactivo individual.
- Evaluacion e investigacion de cuantizacion: la ficha proporciona KLD, PPL y top-1/top-5 por dominio frente a logits BF16, util para estudiar el impacto de precisiones de 2 bits en MoE.

## Benchmarks y rendimiento

Evaluacion ciega de 10 dominios sobre 81.864 posiciones retenidas, medida frente a logits BF16 nativos de Qwen/Qwen4-35B-A3B:

| Dominio | Posiciones | KLD | PPL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| WikiText-2 Test | 16.376 | 0,17135 | 6,2455 | 83,81 % | 98,25 % |
| C4 Validation | 16.376 | 0,11937 | 10,8340 | 84,64 % | 98,63 % |
| Math Held-Out | 8.184 | 0,10482 | 1,9926 | 91,39 % | 99,38 % |
| Code Held-Out (Python) | 8.184 | 0,10128 | 1,9616 | 93,11 % | 99,16 % |
| Media 4 dominios ciegos | 49.120 | 0,13126 | 5,1152 | 86,89 % | 98,72 % |
| Prosa en chino | 8.188 | 0,32745 | 10,1092 | 75,78 % | 96,12 % |
| Prosa multilingue (JA/DE/ES/FR) | 8.188 | 0,20934 | 7,0382 | 82,00 % | 97,92 % |
| Codigo Rust | 4.092 | 0,12406 | 3,1214 | 89,17 % | 99,10 % |
| Codigo C++ | 4.092 | 0,07901 | 2,5029 | 93,08 % | 99,49 % |
| TypeScript / SQL / Go | 4.092 | 0,04813 | 1,9284 | 94,62 % | 99,78 % |
| JSON / Tool-Call | 4.092 | 0,13003 | 1,6855 | 92,55 % | 98,31 % |
| Media 6 dominios OOD | 32.744 | 0,18187 | 4,3522 | 85,62 % | 98,09 % |
| Media combinada 10 dominios | 81.864 | 0,15150 | — | — | — |

Rendimiento por backend segun la model card:

| Backend | B=1 raw | DFlash2 | Prefill PF-512 | Prefill PF-2048 |
|---|---:|---:|---:|---:|
| CUDA Blackwell (RTX PRO 6000) | 262,2-270,4 tok/s | 500,3-686,2 tok/s | 14.588-15.961 tok/s | 25.523-27.619 tok/s |
| Vulkan 1.3 (RTX 6000 Ada) | 125,5 tok/s | 230,2 tok/s | 2.575 tok/s | 3.965 tok/s |
| CPU (48c EPYC 9654) | 45,82 tok/s | no disponible | 185,2 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas de fidelidad de cuantizacion y de velocidad.

## Requisitos de hardware

- VRAM en vivo: 10,91 GiB en CUDA y 11,05 GiB en Vulkan con n_cold_in_ram=0, por lo que cabe en GPUs de 12 GB.
- Reparto de memoria: expertos MoE 7,91 GiB, nucleo denso 1,62 GiB, embeddings BF16 0,95 GiB (pueden ir a RAM con --embed-in-ram), torre de vision 0,56 GiB (opcional con --no-vision) y drafter DFlash2 0,40 GiB.
- Tabla PLE: 20,27 GiB (ple_q8_0) o 10,73 GiB (ple_amax_lut4), con acceso por mmap sin copia desde disco (0 VRAM, --ple-mmap on); reduce el VmRSS del proceso de 11,72 a 0,97 GiB.
- Tamano en disco del repositorio: 46,1 GB, con 10,99 GiB de nucleo en 42 shards.
- GPUs recomendadas: RTX PRO 6000 (Blackwell sm120) para maximo rendimiento; RTX 6000 Ada con Vulkan; cualquier GPU de 12 GB o mas para CUDA.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (por ejemplo, RTX 3060 12 GB o RTX 4070) siempre que se use mmap para la tabla PLE.
- Opciones de despliegue: runtime propio wv_runtime (>= v1.5.33) con backends CUDA, Vulkan, CPU y Metal. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es propietario y la libreria declarada es "custom".
- Latencia y throughput: ver la tabla de benchmarks; el modo DFlash2 multiplica por aproximadamente 1,8-2,5 el throughput raw en B=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grawnch/Qwen4-35B-A3B-2.10bpw-Weave (esta ficha) | 56,82B totales (MoE top-8) | no disponible | KLD 0,15150 (10 dominios) | Apache-2.0 | Hugging Face, runtime propio |
| Grawnch/Qwen4-35B-A3B-2.95bpw-Weave | 56,82B totales | no disponible | KLD 0,07025; 14,77 GiB VRAM | Apache-2.0 | Hugging Face |
| Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave | 56,82B totales | no disponible | KLD 0,03836; 20,09 GiB VRAM | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16 de referencia) | 56,82B totales | no disponible | Referencia de logits | Apache-2.0 | Hugging Face |

La comparativa se limita a la propia familia WV-v8.0 y al modelo base, porque no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,096 bpw introduce degradacion medible: KLD de 0,15150 en la media de 10 dominios, con el peor resultado en prosa en chino (0,32745 y top-1 del 75,78 %). Si el caso de uso es sensible a la precision, considerar las variantes de 2,95 bpw o 3,95 bpw.
- La model card no documenta sesgos del modelo base ni evaluaciones de seguridad; al ser un derivado de Qwen4-35B-A3B, hereda los sesgos del original, que no se detallan.
- Riesgo de alucinacion no cuantificado en la informacion disponible; las metricas publicadas son de fidelidad de logits, no de veracidad.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en ventanas largas.
- El formato de pesos es propietario (Weave WV-v8.0) y la libreria es "custom": requiere el runtime wv_runtime, lo que limita la portabilidad frente a GGUF o safetensors estandar.
- La tabla PLE ocupa 10,73-20,27 GiB en disco y depende de mmap; sin --ple-mmap el proceso consume unos 11,72 GiB de RSS en host.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 49 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 17 de diciembre de 2026) con validacion comunitaria limitada.
- Las etiquetas incluyen soporte para Metal y CPU, pero solo se publican cifras de rendimiento para CUDA, Vulkan y CPU AVX-512; el rendimiento en Metal no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 16 GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
- Variante ULTRA: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
