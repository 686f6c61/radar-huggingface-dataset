# jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

## Resumen

M5 Ultra 512 / 2×256 - CVQ-v2.3 - Amazon Ergo 1.1T es una cuantización del modelo Amazon-FMR/Ergo-bf16, un transformer de mezcla de expertos (MoE) de 1,1 billones de parametros totales con 8 expertos activos por token sobre 256 por capa. La desarrolla el usuario jcbtc (Ciru AI) y emplea el formato propietario CVQ-v2.3 (Ciru Vector Quantization, variante Slab-128 Trellis), disenado en exclusiva para Apple Silicon M5 Ultra y el motor Ciru RCS.

El modelo resuelve el problema de desplegar un MoE de escala trillonaria en hardware de consumo profesional de Apple: reduce el peso en disco a 417,76 GiB con una divergencia KL de 0,01771 frente al modelo BF16 de referencia, manteniendo el 96,48% de acierto top-1. Frente a la cuantizacion publicada Ergo-SiOQ-3.4bpw-nax, reduce el tamano en 23,93 GiB y la KL en un 49,0%.

Es relevante ahora porque demuestra que un MoE de 1,1T puede ejecutarse en un unico Mac de 512 GiB de memoria unificada o en dos de 256 GiB con RDMA por Thunderbolt 5, a velocidades de 25 tok/s en generacion simple y hasta 71 tok/s en codigo con decodificacion especulativa DSpark. La contrapartida es que los pesos solo cargan en Ciru RCS: no son compatibles con Transformers, MLX ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos por capa, 8 activos por token) |
| Parametros totales | 1,1 billones (445.466.402.816 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 8 expertos por token (parametros activos exactos no disponibles) |
| Longitud de contexto | 288K-512K durante inferencia segun la model card; modelo base con ventana de 262.144 tokens (vocabulario) |
| Tipos de cuantizacion | CVQ-v2.3 Slab-128 Trellis: 3,120 bpw en expertos MoE (R ∈ {4,5,6,7,8} por slab de 128 neuronas), W8 sin perdida en capas densas, 3,25 bpw efectivos totales |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (otra, ver LICENSE.md) |
| Formato de pesos | safetensors (65 shards, 1.659 tensores), formato `ciru_cvq_v23_slab128_sout_w8dense` |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer de mezcla de expertos de 64 capas con 256 expertos por capa y 8 activos por token, lo que da una relacion de activacion de 1/32. La cuantizacion CVQ-v2.3 aplica un esquema de trellis 1MAD con `V=2, L=15`, LUT Bennet-Gaussiana de 256 bytes y `H1024`, organizado en slabs de 128 neuronas con rangos de bits `R ∈ {4,5,6,7,8}` por slab (`min_r_up = 5`, `min_r_dn = 4`). Las capas densas se mantienen en W8 sin perdida sobre disco. El resultado son 3,120 bpw en expertos y 3,25 bpw efectivos totales.

La cuantizacion se realizo directamente desde `Amazon-FMR/Ergo-bf16` en la revision `173c7520`, sin doble cuantizacion MXFP4. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO). La innovacion tecnica destacable es el propio formato CVQ y el motor Ciru RCS, que incluye decodificacion especulativa DSpark, atencion con KV en INT8 y un mecanismo Auto-Fit de metadatos exactos para repartir pesos entre dos maquinas. La evaluacion de fidelidad se hizo sobre 65.472 posiciones predichas en cuatro dominios (codigo, matematicas, chat y prosa) contra un oraculo BF16 en FP64.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa.
- Razonamiento multi-paso con cadenas de pensamiento (modo CoT con velocidades medidas diferenciadas).
- Generacion de codigo, con el mayor throughput observado (57,40-71,05 tok/s a T=0).
- Razonamiento matematico (62,2 tok/s a T=0).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Decodificacion especulativa DSpark integrada en el motor de inferencia.

## Casos de uso

- Generacion de codigo en local sobre Apple Silicon: con 57-71 tok/s en dominios de codigo y una KL de 0,0 en la evaluacion de codigo, es adecuado para asistentes de programacion que deben operar sin conexion en un unico Mac de 512 GiB.
- Razonamiento matematico asistido: los 62,2 tok/s en matematicas y la baja divergencia en ese dominio permiten usarlo para resolver problemas paso a paso en entornos de investigacion con requisitos de privacidad.
- Procesamiento de documentos largos: la ventana efectiva de 288K-512K tokens admite analisis de contratos, informes o bases de codigo extensas en una sola pasada, con prefill de 1.040,8 tok/s en 4K y 535,1 tok/s a 250K.
- Despliegue en clúster de dos Macs: el reparto Auto-Fit (217,33 GiB en el rango 0 y 211,30 GiB en el rango 1) permite servir el modelo con pesos densos W8 sin perdida y DSpark activo sobre RDMA por Thunderbolt 5.
- Experimentacion con cuantizacion extrema: sirve como referencia para investigadores que estudian el compromiso entre bits por peso y divergencia KL en MoE de gran escala, con curvas comparativas publicadas frente a SiOQ, TFQ y CVQ-v1.
- Evaluacion de fidelidad de modelos: el conjunto de evaluacion de 65.472 tokens en cuatro dominios y el oraculo BF16 en FP64 permiten reproducir analisis de degradacion por cuantizacion.
- Generacion de prosa y chat a velocidad interactiva: 35,23-36,34 tok/s en CoT y prosa a T=0 y 34,66 tok/s a T=1,0 son suficientes para conversacion en tiempo real.

## Benchmarks y rendimiento

| Checkpoint | Disco | KL global | Top-1 | KL codigo | KL matematicas | KL chat | KL prosa | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CVQ-v1 (3,252 bpw MoE) | 453,74 GiB | 0,04053 | 94,90% | 0,00981 | 0,04947 | 0,01774 | 0,08509 | +3,12% |
| Ergo-SiOQ-3.4bpw-nax (3,129 bpw MoE) | 441,69 GiB | 0,03418 | 95,26% | no disponible | no disponible | no disponible | no disponible | no disponible |
| CVQ-v2.1 (2,972 bpw MoE) | 422,47 GiB | 0,02662 | 95,93% | 0,00697 | 0,01973 | 0,01259 | 0,06721 | +1,72% |
| Ergo-TFQ-3.00 (3,000 bpw MoE) | 426,38 GiB | 0,02551 | 96,33% | 0,00508 | 0,01819 | 0,00766 | 0,07112 | +1,69% |
| Ergo-SiOQ v0.6 (2,970 bpw MoE, no publicado) | 422,60 GiB | 0,02062 | 96,76% | 0,00493 | 0,01546 | no disponible | no disponible | no disponible |
| CVQ-v2.3 (3,120 bpw MoE, INT8-KV desplegado) | 417,76 GiB | 0,01771 | 96,48% | 0,0 (truncado en la fuente) | no disponible | no disponible | no disponible | +0,80% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de velocidad medidas en un unico Mac de 512 GiB son: 24,87-25,48 tok/s en generacion simple, 57,40-71,05 tok/s en codigo, 62,2 tok/s en matematicas, 35,23-36,34 tok/s en CoT y prosa a T=0, y 69,02 tok/s en codigo, 58,16 en matematicas y 34,66 en prosa a T=1,0. El prefill en frio alcanza 1.040,8 tok/s en 4K y 535,1 tok/s a 250K. Con concurrencia c=8 se obtienen 75,94 tok/s en simple y 83,35 tok/s con DSpark.

## Requisitos de hardware

- Memoria: minimo 1× Apple M5 Ultra con 512 GiB de memoria unificada, o 2× M5 Ultra de 256 GiB conectados por RDMA de doble carril Thunderbolt 5.
- VRAM estimada: el modelo ocupa 417,76 GiB en disco; en el despliegue de dos nodos residen 217,33 GiB (rango 0) y 211,30 GiB (rango 1) con KV INT8 de 65K, `cpuStageEmb=1` y `SIM_WIRED=224 GiB`.
- GPU recomendadas: exclusivamente Apple M5 Ultra (macOS 27.2 o superior, Metal 4.1). No hay soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no. Requiere silicio Apple de la familia M5 Ultra; no cabe en ninguna GPU consumer convencional.
- Opciones de despliegue: unicamente el motor Ciru RCS. No carga en Transformers, MLX ni llama.cpp.
- Latencia y throughput: 1.040,8 tok/s de prefill en 4K; 24,87-25,48 tok/s en generacion simple; hasta 83,35 tok/s con DSpark y concurrencia 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CVQ-v2.3 (este) | 1,1T MoE, 8 activos | 288K-512K | KL 0,01771, top-1 96,48% | amazon-ergo-open-weight-license | Solo Ciru RCS, Apple M5 Ultra |
| Ergo-SiOQ-3.4bpw-nax | 1,1T MoE (base Ergo) | no disponible | KL 0,03418, top-1 95,26% | no disponible | Publicado en Hugging Face |
| Ergo-TFQ-3.00 | 1,1T MoE (base Ergo) | no disponible | KL 0,02551, top-1 96,33% | no disponible | Publicado en Hugging Face |
| CVQ-v1 | 1,1T MoE (base Ergo) | no disponible | KL 0,04053, top-1 94,90% | amazon-ergo-open-weight-license | Solo Ciru RCS (Beta 25), Apple Silicon |

## Limitaciones y advertencias

- Los pesos solo cargan en Ciru RCS sobre Apple M5/M6 Silicon con Metal 4.1; no son portables a Transformers, MLX ni llama.cpp, lo que limita drasticamente el ecosistema de herramientas disponible.
- El hardware minimo (1× 512 GiB o 2× 256 GiB de M5 Ultra) es extremadamente caro y poco comun, lo que restringe el uso a entornos muy especializados.
- La licencia amazon-ergo-open-weight-license es de tipo "other": es imprescindible revisar LICENSE.md antes de cualquier uso comercial.
- La divergencia KL de 0,01771 implica una degradacion medible frente al BF16 de referencia (+0,80% de perplejidad), con mayor impacto en prosa (KL 0,06721 en CVQ-v2.1) que en codigo o matematicas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es esperable en un modelo de esta escala sin datos de alineacion publicados.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El rendimiento reportado proviene del autor del modelo y de su propio conjunto de evaluacion, sin validacion independiente.
- El dato de KL en codigo de la version desplegada aparece truncado en la fuente ("0,0"), por lo que no se puede citar con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcbtc/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de Ciru RCS y descargas: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano Inkling-2-Small: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small
- Checkpoint hermano DeepSeek-V4.1-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Checkpoint hermano GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano Qwen4-35B-A3B: https://huggingface.co/ciruai/M5-Ultra-64-CVQ-Qwen4-35B-A3B
- Checkpoint hermano Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Cuantizacion comparada Ergo-SiOQ-3.4bpw-nax: https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax
