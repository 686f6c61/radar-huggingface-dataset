# Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave

## Resumen
`Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave` es una cuantizacion de terceros del modelo multimodal `Qwen/Qwen4-35B-A3B`, publicada por el usuario Grawnch bajo el formato propietario Weave `WV-v8.0`. El checkpoint reduce el modelo base a un promedio de 3,951 bits por peso (bpw) en los expertos enrutados del bloque MoE, manteniendo en 8,5 bpw (SWZ8) el nucleo denso, la torre de vision y el `lm_head`, y embeddings en BF16 sin perdida. El objetivo es ejecutar un modelo de 56,82 B parametros totales (de los cuales 20,5 B corresponden a una tabla PLE por capa) en GPU de 24 GB o mas, con un pico de VRAM medido de 20,09 GiB en CUDA y 18,51 GiB en Vulkan.

La relevancia de esta ficha radica en que demuestra una via practica para servir modelos MoE grandes en hardware de consumo, combinando cuantizacion mixta por capa (`V2_IRW8x4_S2`, `L=16`, bits `3B5..5B0`), tablas PLE mapeadas en disco con `mmap` sin copia y un drafter especulativo `DFlash2` incluido. El autor reporta una divergencia KL de 0,03836 en una evaluacion ciega de 81.864 posiciones frente a los logits BF16 nativos, y velocidades de hasta 245,9 tok/s en RTX PRO 6000 con decodificacion especulativa de 814,6 tok/s.

Conviene senalar que se trata de un formato custom que requiere un runtime especifico (`wv_runtime >= v1.5.33`) y no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas GDN/QSA, 256 expertos top-8) con torre de vision de 27 bloques |
| Parametros totales | 56,82 B (incluye 20,5 B de tabla PLE por capa) |
| Parametros activos | 3 B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave `WV-v8.0`: MoE en `QTIP-V2` 3,951 bpw (`V2_IRW8x4_S2`, `L=16`, mixta `3B5..5B0`); nucleo denso, torre de vision y `lm_head` en `SWZ8` (~8,5 bpw); embeddings en BF16; drafter `DFlash2` en `SWZ4`; PLE en `ple_q8_0` o `ple_amax_lut4` |
| Idiomas soportados | no disponible (la evaluacion cubre ingles, chino, japones, aleman, espanol y frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (42 shards de nucleo, `vision_swz8.safetensors`, `embed_head_global.safetensors`, `ple_q8_0.safetensors`, `ple_amax_lut4.safetensors`, `dflash2/`) |
| Tamano del repositorio | 54,2 GB |
| Libreria | custom (`wv_runtime >= v1.5.33`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base `Qwen/Qwen4-35B-A3B` es un transformer MoE multimodal con 40 capas que alternan mecanismos GDN (Gated Delta Net) y QSA (atención de tipo linear/selectiva), 256 expertos enrutados con top-8 activos por token, expertos compartidos y un `lm_head` denso. Ademas incorpora una tabla de Per-Layer Embeddings (PLE) de 20,5 B parametros y una torre de vision de 27 bloques para entrada image-text-to-text. La cuantizacion Weave `WV-v8.0` es una tecnica de compresion post-entrenamiento: no hay reentrenamiento del modelo, sino una asignacion diferenciada de precision por componente (3,951 bpw en los expertos enrutados, 8,5 bpw en el nucleo denso y la vision, BF16 en embeddings).

La innovacion tecnica principal del checkpoint es el esquema `QTIP-V2` con `V2_IRW8x4_S2` y `L=16`, que utiliza aritmetica SWAR pura en ALU sin memoria compartida (`0 B`-SMEM) y codebooks de 16 entradas, junto con tablas PLE servidas por `mmap` en disco sin copia a VRAM (`--ple-mmap on`). Se incluye un drafter `DFlash2` en `SWZ4` (`b_draft=8`) para decodificacion especulativa con paridad exacta 96/96. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional multi-turno en modo chat.
- Razonamiento y resolucion de problemas de codigo (evaluado en LiveCodeBench v6 Hard).
- Generacion y comprension de codigo en Python, Rust, C++, TypeScript, SQL y Go.
- Matematicas (evaluacion en dominio Math Held-Out con PPL 2,1082 y Top-1 95,58%).
- Capacidades multimodales de vision: entrada image-text-to-text con torre de vision de 27 bloques, verificada en VQA smoke check.
- Soporte de tool calling y salida estructurada JSON (evaluado en dominio JSON/Tool-Call).
- Capacidades multilingues: evaluacion en chino, japones, aleman, espanol y frances.
- Decodificacion especulativa integrada mediante el drafter `DFlash2` incluido en el repositorio.
- Ejecucion en multiples backends: CUDA (sm_60 a sm_120a, incluido Blackwell sm120), Vulkan 1.3, CPU AVX-512/AVX2 y ARM64.

## Casos de uso
- Asistente de codigo en local para desarrolladores con GPU de 24 GB: el checkpoint cabe en RTX 4090/3090/5090 con `n_cold_in_ram=0` y `--ple-mmap on`, ofreciendo generacion de codigo en Python, Rust, C++ y TypeScript con un KLD de 0,02774 en Python held-out.
- Atencion al cliente automatizada multilingue: el modelo cubre conversaciones multi-turno en espanol, frances, aleman, japones y chino con Top-1 superior al 89% en prosa multilingue, adecuado para despliegues donde la privacidad exige inferencia local.
- Analisis de documentos con imagenes (VQA): la torre de vision `vision_swz8.safetensors` (0,56 GiB, carga perezosa) permite extraer informacion de capturas, formularios o diagramas en pipelines documentales.
- Agentes con tool calling y salida JSON: el dominio JSON/Tool-Call obtiene Top-1 94,84%, lo que lo hace util para orquestacion de agentes que invocan APIs estructuradas.
- Servicio de inferencia en servidor Vulkan o CPU sin GPU dedicada: con 43 tok/s en CPU EPYC 9654 (48 nucleos AVX-512) y 122,5 tok/s en Vulkan sobre RTX 6000 Ada, es viable para entornos sin CUDA.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden usar este checkpoint como referencia reproducible de cuantizacion mixta MoE con metricas KLD publicadas frente a BF16 nativo.
- Despliegue en estaciones de trabajo con GPU Blackwell (RTX PRO 6000): alcanza 245,9 tok/s en bruto y 814,6 tok/s con `DFlash2`, adecuado para prototipado rapido de aplicaciones de razonamiento.

## Benchmarks y rendimiento

Evaluacion ciega de 10 dominios (81.864 posiciones) frente a logits BF16 nativos:

| Dominio | Posiciones | KLD | PPL | Top-1 |
|---|---:|---:|---:|---:|
| WikiText-2 Test | 16.376 | 0,04535 | 6,7275 | 91,29% |
| C4 Validation | 16.376 | 0,02915 | 11,4122 | 91,99% |
| Math Held-Out | 8.184 | 0,03599 | 2,1082 | 95,58% |
| Code Held-Out (Python) | 8.184 | 0,02774 | 1,9895 | 96,76% |
| 4-Domain Blind Micro Mean | 49.120 | 0,03546 | 5,3982 | 93,15% |
| Chinese Prose (zh) | 8.188 | 0,06210 | 11,7890 | 89,61% |
| Multilingual Prose (JA/DE/ES/FR) | 8.188 | 0,04015 | 7,8195 | 92,03% |
| Rust Code | 4.092 | 0,02969 | 3,1776 | 94,48% |
| C++ Code | 4.092 | 0,01683 | 2,5274 | 96,65% |
| TypeScript / SQL / Go | 4.092 | 0,00880 | 1,9331 | 97,78% |
| JSON / Tool-Call | 4.092 | 0,08184 | 1,8321 | 94,84% |
| 6-Domain OOD Micro Mean | 32.744 | 0,04271 | 4,7096 | 93,38% |
| ALL-10 Combined Micro Mean | 81.864 | 0,03836 | no disponible | no disponible |

Comparativa de calidad frente a otras variantes de la misma familia:

| Tier | BPW MoE | VRAM CUDA | ALL-10 KLD | OOD-6 KLD |
|---|---:|---:|---:|---:|
| 12GB (`2.10bpw-Weave`) | 2,096 | 10,91 GiB | 0,15150 | 0,18187 |
| 16GB (`2.95bpw-Weave`) | 2,950 | 14,77 GiB | 0,07025 | 0,08295 |
| ULTRA (este repo) | 3,951 | 20,09 GiB | 0,03836 | 0,04271 |

LiveCodeBench v6 Hard (`12x2`, `xhigh`, limite de 49.152 tokens):

| Modelo | pass@1 | pass@2 | Precision en problemas terminados |
|---|---:|---:|---:|
| Este checkpoint | 33,3% (8/24) | 41,7% (5/12) | 88,9% (8/9) |
| Qwen4-35B-A3B BF16 stock | 25,0% | 25,0% | 66,7% |

Velocidades publicadas por backend (`wv_runtime >= v1.5.33`):

| Backend | Raw B=1 | DFlash2 | Prefill PF-512 | Prefill PF-2048 |
|---|---:|---:|---:|---:|
| CUDA Blackwell (RTX PRO 6000) | 245,9 tok/s | 814,6 tok/s | 16.182 tok/s | 29.209 tok/s |
| Vulkan 1.3 (RTX 6000 Ada) | 122,5 tok/s | 170,5 tok/s | 2.432 tok/s | 3.919 tok/s |
| CPU (EPYC 9654 AVX-512) | 43,00 tok/s | no disponible | 175,6 tok/s | no disponible |

## Requisitos de hardware
- VRAM pico en CUDA: 20,09 GiB con `n_cold_in_ram=0` y `--ple-mmap on`; 18,51 GiB en Vulkan.
- VRAM pico en CUDA con la tabla PLE en disco: la PLE (20,27 GiB con `ple_q8_0` o 10,73 GiB con `ple_amax_lut4`) no ocupa VRAM gracias al `mmap` sin copia.
- Desglose de huella: MoE enrutado 14,88 GiB, nucleo denso 2,06 GiB, embeddings BF16 0,95 GiB, torre de vision 0,56 GiB, drafter `DFlash2` 0,40 GiB, shards de nucleo en disco 18,47 GiB.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 5090, RTX PRO 6000 y RTX 6000 Ada; requiere 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090/3090/5090 con 24 GB.
- Opciones de despliegue: runtime propio `wv_runtime >= v1.5.33` (wheels precompilados y binario `wv-serve` en Rust para CUDA sm_60 a sm_120a, Vulkan 1.3, CPU AVX-512/AVX2 y ARM64). No compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 245,9 tok/s en bruto en RTX PRO 6000, 814,6 tok/s con `DFlash2` (factor de aceptacion AL=3,251 segun LiveCodeBench), 122,5 tok/s en Vulkan sobre RTX 6000 Ada, 43 tok/s en CPU EPYC 9654.
- Verificacion: 0 errores en `compute-sanitizer` (memcheck, racecheck, synccheck, initcheck) y 0 avisos en `VK_LAYER_KHRONOS_validation`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD vs BF16) | Licencia | Disponibilidad de runtime |
|---|---|---|---|---|---|
| Este checkpoint (WV-v8.0) | 56,82 B totales / 3 B activos | no disponible | 0,03836 (ALL-10) | Apache 2.0 | Solo `wv_runtime` |
| `Qwen4-35B-A3B-2.95bpw-Weave` | 56,82 B / 3 B activos | no disponible | 0,07025 (ALL-10) | Apache 2.0 | Solo `wv_runtime` |
| `Qwen4-35B-A3B-2.10bpw-Weave` | 56,82 B / 3 B activos | no disponible | 0,15150 (ALL-10) | Apache 2.0 | Solo `wv_runtime` |
| `Qwen/Qwen4-35B-A3B` BF16 | 56,82 B / 3 B activos | no disponible | referencia (0) | Apache 2.0 | Ecosistema estandar (vLLM, TGI, etc.) |

## Limitaciones y advertencias
- Formato propietario: requiere el runtime `wv_runtime >= v1.5.33`, no disponible en los frameworks habituales (vLLM, llama.cpp, Ollama, TGI); la integracion en produccion exige adaptar la infraestructura.
- Repositorio de 54,2 GB en disco, con la tabla PLE adicional de 10,73 a 20,27 GiB en almacenamiento mapeado; el almacenamiento debe tener latencia suficiente para el `mmap`.
- Riesgo de alucinacion: la cuantizacion introduce una divergencia KL de 0,03836 frente a BF16; el dominio JSON/Tool-Call es el peor (KLD 0,08184) y el chino el peor en prosa (0,06210), por lo que la salida estructurada y los textos en chino pueden degradarse mas.
- La evaluacion se basa en metricas de distribucion (KLD, PPL, Top-1) y en LiveCodeBench con 12 problemas por ejecucion: el tamano muestral de evaluacion de codigo es bajo.
- No se dispone de informacion sobre sesgos, idiomas oficialmente soportados ni longitud de contexto del modelo base en la informacion proporcionada.
- El checkpoint tiene 16 descargas y 0 likes en el momento de la consulta: es un artefacto reciente, con poca validacion comunitaria independiente.
- La licencia Apache 2.0 del checkpoint cubre la cuantizacion, pero conviene verificar la licencia del modelo base `Qwen/Qwen4-35B-A3B` antes de uso comercial.
- No se ha publicado informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de alineacion (RLHF/DPO).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 12GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Variante 16GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
