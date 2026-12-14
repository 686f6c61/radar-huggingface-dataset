# ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T

## Resumen

M5-Ultra-512-CVQ-Amazon-Ergo-1.1T es una cuantización vectorial del modelo Amazon Ergo 1.1T-A55B (un transformer de mezcla de expertos de 1,1 billones de parametros, 64 capas y 256 expertos por capa con 8 activos por token), publicada por el usuario ciruai en Hugging Face. El checkpoint aplica CVQ-v2.3 (Ciru Vector Quantization, variante Slab-128 Trellis), un formato propietario disenado exclusivamente para ejecutarse en el motor Ciru RCS sobre Apple Silicon M5/M6 con Metal 4.1. No es un modelo nuevo: es una compresion agresiva del base Amazon-FMR/Ergo-bf16 en formato de pesos de 8 bits con expertos MoE a 3,120 bits por peso.

El interes de esta ficha es doble. Por un lado, demuestra que un modelo de 1,1T puede caber en un unico Mac de 512 GiB (o en dos de 256 GiB) manteniendo una divergencia KL de 0,01771 frente al oraculo BF16, con un 96,48% de acierto top-1. Por otro, evidencia el ecosistema cerrado que rodea a CVQ: los pesos no cargan en Transformers, MLX ni llama.cpp, solo en Ciru RCS, lo que limita drasticamente su portabilidad.

La relevancia actual radica en la presion por desplegar modelos de escala frontera en hardware de consumo o de estacion de trabajo. Este checkpoint concreto ocupa 417,76 GiB en disco (65 shards safetensors, 1.659 tensores) y alcanza 24,87-25,48 tok/s en generacion plana y hasta 71 tok/s en codigo con decodificacion especulativa DSpark en un solo Mac de 512 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos por capa, 8 activos por token) |
| Parametros totales | 1,1 billones (1.1T); metadatos del Hub: 445.466.402.816 tensores de pesos |
| Parametros activos | 55B (denominacion A55B del modelo base) |
| Longitud de contexto | Hasta 512K tokens (evaluado en 288K-512K; ventana nativa del base no confirmada en la informacion) |
| Tipos de cuantizacion | CVQ-v2.3 Slab-128 Trellis: 3,120 bpw en expertos MoE (R entre 4 y 8 por slab de 128 neuronas, min_r_up=5, min_r_dn=4), W8 lossless en capas densas, 3,25 bpw efectivos totales |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (65 shards, formato `ciru_cvq_v23_slab128_sout_w8dense`); solo cargable en Ciru RCS |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer de mezcla de expertos con 64 capas, 256 expertos por capa y enrutamiento de 8 expertos activos por token, lo que da lugar a la denominacion A55B (55 mil millones de parametros activos sobre 1,1 billones totales). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El checkpoint CVQ parte de la revision `173c7520` del base, descrita como libre de doble cuantizacion MXFP4.

La innovacion tecnica central es el esquema de cuantizacion CVQ-v2.3: un trellis 1MAD de V=2 y L=15 con LUT Bennet-Gaussiana de 256 bytes, dimension H1024, estructura Slab-128 y salida libre (s_out). Los expertos MoE se codifican a una tasa variable de 4 a 8 bits por peso segun el slab de 128 neuronas, mientras que las capas densas se mantienen en W8 sin perdida. El motor Ciru RCS incorpora decodificacion especulativa DSpark, que multiplica el throughput en codigo y matematicas (hasta 71 tok/s frente a 25 tok/s en modo plano). El resultado es un checkpoint de 417,76 GiB, un 23,93 GiB mas pequeno que Ergo-SiOQ-3.4bpw-nax y 165 GiB mas pequeno que el MXFP4 nativo.

## Capacidades

- Generacion de texto conversacional y de prosa, con velocidades sostenidas de 35-36 tok/s en modo DSpark.
- Generacion de codigo de alto rendimiento: 57,40-71,05 tok/s a temperatura 0 y 69,02 tok/s a temperatura 1,0.
- Razonamiento matematico: 62,2 tok/s en modo DSpark.
- Razonamiento multi-paso con cadena de pensamiento (CoT) a 35,23-36,34 tok/s.
- Procesamiento de contextos largos: evaluado entre 288K y 512K tokens, con prefill en frio de 1.040,8 tok/s a 4K y 535,1 tok/s a 250K.
- Capacidad multilingue: no disponible en la informacion.
- Soporte de tool calling y function calling: no confirmado en la informacion.
- Capacidades de agente y vision/audio: no disponibles en la informacion.
- Modo de decodificacion especulativa DSpark activable, con ganancias de 2-3x en dominios estructurados.

## Casos de uso

- Generacion de codigo en estaciones de trabajo Apple de gama alta: un Mac Studio o Mac Pro con M5 Ultra de 512 GiB puede servir como entorno de autocompletado y generacion de funciones a 57-71 tok/s, suficiente para integracion en editores y pipelines de revision.
- Razonamiento matematico asistido en investigacion: los 62,2 tok/s en modo DSpark permiten iterar sobre demostraciones y calculos simbolicos sin salir de hardware local, evitando enviar datos sensibles a la nube.
- Procesamiento de documentacion extensa: la ventana de 288K-512K tokens admite analisis de repositorios completos, expedientes o corpus legales en una sola pasada, con prefill de 535 tok/s a 250K.
- Servicio conversacional de alta fidelidad: la divergencia KL de 0,01771 y el 96,48% top-1 frente al oraculo BF16 hacen viable desplegar chat de produccion con calidad casi identica al modelo completo en un unico equipo.
- Despliegue en clúster de dos Macs de 256 GiB: mediante RDMA sobre Thunderbolt 5 en dos railes, se reparten 217,33 GiB y 211,30 GiB por rango, habilitando inferencia distribuida sin perdida en capas densas.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de trellis de 3,12 bpw en modelos MoE de escala frontera, con metricas KL por dominio (codigo, matematicas, chat, prosa).
- Evaluacion comparativa de formatos de compresion: permite contrastar CVQ-v2.3 con SiOQ, TFQ y MXFP4 sobre el mismo base y el mismo conjunto de 65.472 tokens.

## Benchmarks y rendimiento

Evaluacion sobre 65.472 tokens (64 × 1.023 posiciones predichas) en cuatro dominios (codigo, matematicas, chat y prosa) frente al oraculo BF16 de 64 capas con KL FP64 sobre vocabulario completo de 262.144 tokens:

| Checkpoint | Disco (GiB) | KL global | Top-1 | KL codigo | KL matematicas | KL chat | KL prosa | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CVQ-v1 (3,252 bpw MoE) | 453,74 | 0,04053 | 94,90% | 0,00981 | 0,04947 | 0,01774 | 0,08509 | +3,12% |
| Ergo-SiOQ-3.4bpw-nax (3,129 bpw MoE) | 441,69 | 0,03418 | 95,26% | — | — | — | — | — |
| CVQ-v2.1 (2,972 bpw MoE) | 422,47 | 0,02662 | 95,93% | 0,00697 | 0,01973 | 0,01259 | 0,06721 | +1,72% |
| Ergo-TFQ-3.00 (3,000 bpw MoE) | 426,38 | 0,02551 | 96,33% | 0,00508 | 0,01819 | 0,00766 | 0,07112 | +1,69% |
| Ergo-SiOQ v0.6 (2,970 bpw MoE, no publicado) | 422,60 | 0,02062 | 96,76% | 0,00493 | 0,01546 | — | — | — |
| **CVQ-v2.3 (3,120 bpw MoE, W8 dense, INT8-KV)** | **417,76** | **0,01771** | **96,48%** | — | — | — | — | **+0,80%** |

Rendimiento en vivo con un solo Mac de 512 GiB (copy=0):

| Metrica | Valor |
|---|---|
| Generacion plana | 24,87-25,48 tok/s |
| Codigo (T=0) | 57,40-71,05 tok/s |
| Matematicas (T=0) | 62,2 tok/s |
| CoT y prosa (T=0) | 35,23-36,34 tok/s |
| Codigo (T=1,0) | 69,02 tok/s |
| Matematicas (T=1,0) | 58,16 tok/s |
| Prosa (T=1,0) | 34,66 tok/s |
| Prefill 4K en frio | 1.040,8 tok/s |
| Prefill 250K | 535,1 tok/s |
| Contexto 288K-512K | soportado |
| Concurrencia c=8 | 75,94 tok/s plano / 83,35 tok/s DSpark |

## Requisitos de hardware

- Memoria en disco: 417,76 GiB (448.569.952.320 bytes) en 65 shards safetensors.
- Memoria residente en configuracion de dos nodos: 217,33 GiB en rango 0 y 211,30 GiB en rango 1, con W8 denso sin perdida, DSpark completo y KV INT8 de 65K; SIM_WIRED de 224 GiB.
- Hardware minimo: un Apple M5 Ultra con 512 GiB de memoria unificada, o dos M5 Ultra de 256 GiB conectados por RDMA sobre Thunderbolt 5 en dos railes, con macOS 27.2 o superior.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el formato CVQ solo carga en Ciru RCS sobre Metal 4.1.
- Cabe en GPU de consumo: no; excede cualquier VRAM consumer disponible actualmente.
- Opciones de despliegue: exclusivamente Ciru RCS (motor propio). No compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni Transformers.
- Latencia y throughput: ver tabla de benchmarks; prefill de 1.040,8 tok/s a 4K y generacion de 24,87-25,48 tok/s en modo plano, hasta 71 tok/s en codigo con DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL vs BF16 | Disco | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **CVQ-v2.3 (este)** | 1,1T (55B activos) | 288K-512K | 0,01771 | 417,76 GiB | amazon-ergo-open-weight-license | Solo Ciru RCS / Apple Silicon |
| Ergo-SiOQ-3.4bpw-nax | 1,1T (55B activos) | no disponible | 0,03418 | 441,69 GiB | amazon-ergo-open-weight-license | Hugging Face (publicado) |
| Ergo-TFQ-3.00 | 1,1T (55B activos) | no disponible | 0,02551 | 426,38 GiB | amazon-ergo-open-weight-license | no disponible |
| CVQ-v2.1 | 1,1T (55B activos) | no disponible | 0,02662 | 422,47 GiB | amazon-ergo-open-weight-license | Hugging Face (historico) |
| Amazon-FMR/Ergo-bf16 | 1,1T (55B activos) | no disponible | 0 (referencia) | no disponible | amazon-ergo-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- Portabilidad nula: los pesos solo cargan en Ciru RCS sobre Apple M5/M6 con Metal 4.1. No funcionan en Transformers, MLX, llama.cpp, vLLM ni TGI, lo que descarta su uso en infraestructura x86 o GPU NVIDIA.
- Requisito de hardware extremo: un Mac de 512 GiB o dos de 256 GiB con Thunderbolt 5; no hay alternativa en GPU de consumo.
- Licencia restrictiva: amazon-ergo-open-weight-license (license: other) impone condiciones especificas que deben revisarse en LICENSE.md antes de cualquier uso comercial.
- Idiomas soportados no documentados: la model card no especifica cobertura linguistica, por lo que el rendimiento fuera del ingles es incierto.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion introduce un delta de perplexidad de +0,80% y una divergencia KL de 0,01771, con degradacion relativa mayor en prosa (KL 0,06721 en CVQ-v2.1) que en codigo.
- Dependencia de un motor propietario: Ciru RCS y el formato CVQ no son estandares abiertos; la continuidad del proyecto condiciona la viabilidad a largo plazo.
- Sin datos de sesgos: la informacion disponible no incluye evaluaciones de sesgo, toxicidad ni seguridad.
- Tool calling y capacidades de agente no confirmadas: no se documentan en la model card.
- Repositorio de 1.421,6 GB: el espacio en disco necesario para descargar y operar el checkpoint es muy superior al tamano de los pesos por el historial de versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Amazon-Ergo-1.1T
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pagina de lanzamiento de CVQ: https://downloads.ciru.ai/cvq
- Guia de Ciru RCS y descargas: https://downloads.ciru.ai/share/c562af68d9434b33e3139f2950ce0dc0/guide.html
- Checkpoint hermano M5 Ultra 256 CVQ-v2.3 Inkling-2-Small: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Small
- Checkpoint hermano M5 Ultra 256 CVQ-v2 DeepSeek-V4.1-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-DeepSeek-V4.1-Flash
- Checkpoint hermano M5 Ultra 256 CVQ GLM-5.3-Flash: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-GLM-5.3-Flash
- Checkpoint hermano M5 Ultra 64 CVQ Qwen4-35B-A3B: https://huggingface.co/ciruai/M5-Ultra-64-CVQ-Qwen4-35B-A3B
- Checkpoint hermano M5 Ultra 256 CVQ Inkling 2 Mini: https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Inkling-2-Mini
- Checkpoint Ergo-SiOQ-3.4bpw-nax (comparativa): https://huggingface.co/unigilby/Ergo-SiOQ-3.4bpw-nax
