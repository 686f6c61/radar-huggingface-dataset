# Aitherium/AitherApex-552B-1214-PTQ1_0-Full384

## Resumen

AitherApex-552B-1214-PTQ1_0-Full384 es una cuantizacion ternaria de tipo `PTQ1_0` (1,75 bits por peso) del modelo MoE `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por Aitherium el 14 de diciembre de 2026. El modelo conserva integramente las 40 capas y los 384 expertos enrutados por capa del modelo base (0 % de poda), comprimiendo el backbone a 118,873 GiB y manteniendo las tablas Engram en precision `Q8_0` (194,561 GiB adicionales), para un total de 313,434 GiB en 38 ficheros GGUF verificados por SHA-256.

El objetivo es hacer viable un MoE de 552.000 millones de parametros en hardware de escritorio o de gama alta asequible: dos nodos Blackwell (DGX Spark + RTX 5090), un servidor con 64 GB de RAM y NVMe mediante `io_uring`, o CPU nativa ARM64 con NEON SDOT sobre AWS Graviton 5. La relevancia inmediata es que demuestra que un modelo frontera puede servirse con decodificacion especulativa y pipeline parallelism en configuraciones que no llegan a 200 GB de VRAM, con una perdida de calidad medible pero acotada frente a cuantizaciones uniformes.

La ficha se publica en un contexto en el que el propio autor ya recomienda una version posterior (`MixedV3-Hadamard`) con menor divergencia KL, por lo que este repo debe entenderse como la variante con backbone de 1 bit mas ligero, no como la de maxima precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash-1214) con MLA, expertos compartidos y tablas Engram |
| Parametros totales | 552B (modelo base `DeepSeek-V4.1-Flash-1214`) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (ventana recomendada por el modelo base) |
| Tipos de cuantizacion | `PTQ1_0` (1,75 bpw, ggml type 150 / ALB2 v3) en expertos MoE; `Q8_0`, `Q4_K`, `Q6_K`, `BF16`, `F32` en atencion MLA, expertos compartidos, routers y normas; `Q8_0` (8,5 bpw) en tablas Engram |
| Idiomas soportados | en, zh |
| Licencia | orrl-1.0 (`license: other`); modelo base MIT |
| Formato de pesos | GGUF v3 (28 shards partidos por etapas + manifiestos y checksums) |
| Tamano del repo | 336,5 GB (313,434 GiB de pesos) |
| Distribucion por etapas | 118,873 GiB de backbone en GPU + 194,561 GiB de Engram en `Q8_0` |
| Tensores | 96.085 (layout identico al release 1017) |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atencion MLA (Multi-head Latent Attention), expertos compartidos y routers por capa, heredado de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. El modelo base se publico el 14 de diciembre de 2026 bajo licencia MIT y esta disenado para contexto de 1M tokens con `max_tokens >= 256K` y parametros de muestreo recomendados `temperature = 1.0`, `top_p = 1.0`. La cuantizacion de Aitherium no reentrena: aplica post-training quantization sobre los pesos del base, preservando los 96.085 tensores y las 40 capas (`L0..39`) con los 384 expertos enrutados intactos en cada una.

La innovacion tecnica principal es el esquema de proteccion de precision: los expertos MoE enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`, 120 tensores de 990.910.528 bytes cada uno) bajan a `PTQ1_0` dentro del tipo ggml 150 (`TYPE_LB2_BIN`, `ALB2` v3), mientras que las proyecciones MLA, expertos compartidos, routers y normas se mantienen en `Q8_0`/`Q4_K`/`Q6_K`/`BF16`/`F32`. Las tablas Engram (`blk.1` y `blk.14`) se almacenan en `Q8_0` y se sirven desde NVMe con `pread()` en cola QD=16 o desde RAM, con un coste de 0,0188 ms en CPU y 0,55-0,99 ms por token en 2x H100. El repo incorpora el `chat_template.jinja` actualizado de DeepSeek para el release 1214 (tool calling paralelo, conversaciones multi-turno, modo de razonamiento, esfuerzo numerico y mensajes de sistema a mitad de conversacion), parcheado en la cabecera GGUF v3 y renderizado con `gguf-jinja2`.

## Capacidades

- Generacion de texto en ingles y chino con ventana de contexto de hasta 1M tokens.
- Razonamiento numerico con esfuerzo configurable y modo de pensamiento (etiquetas think) segun la plantilla de chat del release 1214.
- Tool calling y function calling paralelo, con soporte de multi-turno y mensajes de sistema intercalados.
- Razonamiento agente en varios pasos: el base reporta mejoras sustanciales en `Terminal-Bench 4.1` (61,1 frente a 39,2), `Terminal-Bench Science 0.1` (46,5 frente a 11,3), `SWE-sweep` (13,1 frente a 4,9) y `OSWorld V2.1` (83,3 frente a 74,9).
- Codigo agente y matematicas de investigacion (`THU-ResearchMath`: 65,7 frente a 42,7).
- Recuperacion de aguja en contexto largo: 6/6 en las pruebas de needle recall del autor con las tablas Engram completas cargadas.
- Decodificacion especulativa (`dspark`) y pipeline parallelism entre nodos.
- Ejecucion en CPU nativa ARM64 con NEON SDOT y en GPU CUDA via `awzeal-core`.

## Casos de uso

- Servicio de agente de codigo en terminal: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y soporta tool calling paralelo, por lo que puede ejecutar tareas de shell, edicion de ficheros y pruebas dentro de un bucle agente controlado, con el template 1214 gestionando mensajes de sistema intercalados.
- Automatizacion de escritorio y navegador: con 83,3 en OSWorld V2.1 y ventana de 1M tokens, es adecuado para agentes que mantienen estado largo de una sesion de escritorio o navegador mientras encadenan acciones sobre herramientas.
- Analisis de repositorios completos: la ventana de 1M tokens y la recuperacion 6/6 en contexto largo permiten cargar arboles de codigo extensos, ficheros de configuracion y trazas de CI en una sola pasada sin troceado agresivo.
- Servicio en dos nodos de escritorio: con 118,873 GiB de backbone en GPU y las tablas Engram en NVMe o RAM, puede desplegarse en DGX Spark + RTX 5090 con pipeline parallelism para prototipos de agentes que no justifican un cluster H100.
- Inferencia en CPU ARM64: en un Graviton 5 de 96 nucleos (medio socket) el autor reporta 49,80 tok/s con batch=1, lo que lo hace util para backends de bajo coste en ARM donde no hay GPU disponible.
- Razonamiento cientifico y matematico asistido: con 65,7 en THU-ResearchMath y 46,5 en Terminal-Bench Science, encaja en pipelines de investigacion que combinan generacion de hipotesis con ejecucion de scripts.
- Evaluacion comparativa de cuantizaciones: por su layout de 96.085 tensores identico al release 1017, sirve como referencia controlada para medir el impacto de `PTQ1_0` frente a `UD-IQ1_M` o `MixedV3-Hadamard` en la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del modelo cuantizado en la informacion disponible. El autor si reporta metricas de calidad de la cuantizacion y de rendimiento de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| KLD (uniforme `PTQ1_0`) | 0,4603 | Referencia de este repo |
| KLD (`MixedV3-Hadamard`) | 0,0884 | Version posterior, -80,8 % frente a uniforme |
| PPL (`MixedV3-Hadamard`) | 5,6435 | Version posterior |
| Top-1 (`MixedV3-Hadamard`) | 88,28 % | Version posterior |
| KLD (Unsloth `UD-IQ1_M`) | 0,1093 | Comparativa del autor |
| Decode corto (2x H100 80GB SXM5) | 27,26-28,69 tok/s | `awzeal-core` e043591 |
| Decode a 2.811 tokens de contexto | 19,84 tok/s | 2x H100 |
| TTFT en frio (64 GB RAM, `MemoryMax=48G`, NVMe `io_uring`) | 15,38 s mediana | 1,92x mas rapido que `UD-IQ1_M` (29,56 s) |
| Arranque en frio | 3,5 s | Configuracion de escritorio |
| CPU ARM64 (Graviton 5, medio socket 96 nucleos) | 49,80 tok/s batch=1 | `awzeal-core` a6502bf |
| Recall de aguja en contexto largo | 6/6 | Con Engram `Q8_0` completo, 1,5-2,0 % de sobrecoste |

## Requisitos de hardware

- Backbone en GPU: 118,873 GiB de pesos, mas overhead de KV cache y activaciones; el autor lo verifica en 2x H100 80GB SXM5 (160 GB totales de VRAM).
- Tablas Engram: 194,561 GiB que pueden residir en RAM (gather en CPU) o en NVMe con `pread()` en cola QD=16; no consumen VRAM en clusters de escritorio.
- Configuracion de escritorio: 2 nodos Blackwell (DGX Spark + RTX 5090) con pipeline parallelism.
- Configuracion de memoria restringida: 64 GB de RAM con `MemoryMax=48G` y NVMe `io_uring` para TTFT en frio de 15,38 s.
- CPU pura: ARM64 con NEON SDOT, verificado en AWS Graviton 5 (96 nucleos, medio socket) a 49,80 tok/s con batch=1.
- Opciones de despliegue: `awzeal-core` (CUDA y ARM64), `tools/dsv4_mesh_pp.py` con `gguf-jinja2` para el template, pipeline parallelism entre nodos y decodificacion especulativa `dspark`.
- No cabe en una GPU de consumo individual: incluso el backbone de 118,873 GiB excede cualquier RTX 5090 (32 GB) por si solo; el caso de escritorio requiere repartir entre dos nodos.
- Throughput y latencia: 27,26-28,69 tok/s en decode corto y 19,84 tok/s a 2.811 tokens sobre 2x H100; no hay datos de throughput con batch > 1 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / calidad | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AitherApex-552B-1214-PTQ1_0-Full384 (este) | 552B MoE, 384/384 expertos | 1M | KLD 0,4603 (uniforme `PTQ1_0`) | 313,434 GiB (118,873 backbone + 194,561 Engram) | orrl-1.0 | Publico en HF, 0 descargas |
| AitherApex-552B-1214-MixedV3-Hadamard | 552B MoE | 1M | KLD 0,0884, PPL 5,6435, Top-1 88,28 % | 249,43 GB | orrl-1.0 (presumible) | Publico en HF, recomendado por el autor |
| Unsloth `UD-IQ1_M` (cuantizacion del mismo base) | 552B MoE | 1M | KLD 0,1093 | 22,25 GiB VRAM en el escenario medido | MIT (base) | Publico |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B MoE | no disponible | no disponible | no disponible | no disponible | Publico en HF, orientado a GPU unica |

El autor situa explicitamente `MixedV3-Hadamard` como la opcion de mayor precision por debajo de 250 GB, y este repo como la variante de backbone de 1 bit para dos nodos Blackwell o CPU ARM64. Frente a `UD-IQ1_M`, el autor reporta mejor TTFT en frio (15,38 s frente a 29,56 s) y menor arranque (3,5 s), aunque con KLD mas alto en la variante uniforme.

## Limitaciones y advertencias

- La cuantizacion uniforme `PTQ1_0` de este repo tiene un KLD de 0,4603, mas de cuatro veces el de `MixedV3-Hadamard` (0,0884); el propio autor recomienda la version posterior salvo que se necesite el backbone de 118,9 GiB.
- Solo se declaran ingles y chino como idiomas soportados; el rendimiento en castellano no esta documentado.
- El modelo base es MIT, pero la cuantizacion se distribuye bajo `orrl-1.0` (`license: other`), una licencia no estandar cuyo texto no se detalla en la informacion disponible; debe revisarse antes de cualquier uso comercial.
- Riesgo de alucinacion propio de un modelo de razonamiento agente con modo de pensamiento y tool calling paralelo; no hay evaluaciones independientes de factualidad en la informacion disponible.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni resultados de terceros.
- Requiere infraestructura no trivial: dos nodos Blackwell, 2x H100 o un servidor ARM64 con NVMe; no es desplegable en una GPU de consumo.
- El rendimiento en CPU ARM64 (49,80 tok/s) se midio con batch=1 en medio socket de 96 nucleos; no hay datos de concurrencia ni de latencia bajo carga.
- El esquema depende de kernels especificos (`awzeal-core`, tipo ggml 150 / ALB2 v3) y del renderizado de plantilla con `gguf-jinja2`; no es portable a llama.cpp estandar sin adaptacion.
- Los benchmarks del base (Terminal-Bench, OSWorld, THU-ResearchMath) son cifras reportadas por DeepSeek-AI para el modelo sin cuantizar y no deben atribuirse al modelo comprimido.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Plantilla de chat del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/blob/main/chat_template.jinja
- Version recomendada por el autor: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Release anterior 1017: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Modelo de escritorio de un solo GPU: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Repositorio de kernels: https://github.com/Aitherium/awzeal-core/commit/e043591
- Commit ARM64: https://github.com/Aitherium/awzeal-core/commit/a6502bf
- Resumen del release: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384/blob/main/RELEASE_SUMMARY.json
- Checksums: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384/blob/main/SHA256SUMS.txt
