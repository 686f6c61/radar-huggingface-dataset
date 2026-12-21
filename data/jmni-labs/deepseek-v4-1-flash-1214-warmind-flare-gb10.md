# JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10 es un paquete de inferencia en produccion, publicado por JMNI-Labs, que empaqueta el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` junto con un sidecar de direccionamiento (`jcartu/WARMIND-1214-Steering-Sidecar`) en un nucleo de ejecucion firmado para el runtime NVIDIA Hyperflare / Flare. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion cuantizada y optimizada para un hardware muy concreto: cuatro nodos NVIDIA DGX Spark / GB10 (arquitectura SM121, 128 GB de memoria unificada por nodo) interconectados mediante RoCEv2 dual-rail sobre ConnectX-7.

El interes practico reside en que un unico nucleo TP=4 sirve dos modos seleccionables por peticion HTTP: el modelo stock sin deriva (`steering_scale = 0.0`, con 0.000000 de drift en el top-3 de logprobs) y el modo con direccionamiento WARMIND activo (`steering_scale = 1.0`), ambos dentro del mismo lote de decodificacion en GPU y con aislamiento de cache de prefijo por parametro. El paquete incluye cuantizacion MXFP4-CSF para expertos, cabeza draft NVFP4, cabeza Markov FP8 y MLA en BF16, con decodificacion especulativa MTP adaptativa de hasta 7 tokens draft.

La relevancia actual es de nicho pero clara: demuestra un despliegue de contexto de 1.048.576 tokens sobre hardware de escritorio/edge de NVIDIA con 73.9 GiB de huella GPU fija por rank, 26-30 s de arranque en caliente y soporte de hasta 26.25M de tokens en cache KV respaldada en disco. La licencia es MIT y el repo ocupa 836.3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (multi-head latent attention), mezcla de expertos (MoE) y tablas Engram; runtime NVIDIA Hyperflare / Flare |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4-CSF (expertos), NVFP4 (cabeza draft), FP8 (cabeza Markov), BF16 (MLA); etiquetas del repo: 8-bit, fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors; runtime propio `flare` (Execution ABI 6, RoCE Proxy ABI 15) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522) |
| Sidecar | jcartu/WARMIND-1214-Steering-Sidecar (668.1 KiB, SHA-256 eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f) |
| Hardware objetivo | 4x NVIDIA GB10 (SM121, DGX Spark / ASUS Ascent GX10), RoCEv2 dual-rail CX7, reloj 0-2350 MHz (bin 2333 MHz) |
| Paralelismo | TP=4 con `--row-shard-prefill`, `--row-shard-attention`, `--packed-prefill`, `--vocabulary-parallel-sampling` |
| Decodificacion especulativa | DSpark MTP adaptativa, `--mtp-draft-tokens 7` (widths 1..8), capacidad 256, presupuesto de grafo 80 |
| Concurrencia y prefill | `--max-concurrency 32`, `--prefill-chunk-size 8192`, 5 grafos empaquetados de prefill multi-peticion |
| Huella GPU fija | 73.9 GiB por rank (557.3 MiB de host mapeado, 140 grafos, 4.929 kernels en 3.373 modulos) |
| Cache KV | Perfil hibrido: 5.65M tokens (4.8 GiB, 0 B swap); perfil disco: 26.25M tokens (21.9 GiB, 0 B swap) |
| Arranque en caliente | 26-30 s en los 4 nodos |
| Runtime requerido | `flare` v0.7.7 o superior |
| Stack upstream | hyperflare-inference 651d2b7, hyperflare-recipes 833a3a5, flashinfer 99b0b71d, torch 2.14.1+cu132, triton 3.8.0 |
| Firma del publicador | JMNI-Labs Ed25519 (SHA-256 db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d) |
| Tamano del repo | 836.3 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de DeepSeek con atencion latente multi-cabeza (MLA) y capas de mezcla de expertos (MoE), complementadas por tablas Engram que actuan como memoria de contexto extendida. Esta distribucion concreta no entrena pesos nuevos: reempaqueta los pesos del modelo base en un nucleo de ejecucion Flare con cuantizacion mixta (MXFP4-CSF para expertos con compresion de escalas, NVFP4 para la cabeza draft de especulacion, FP8 para la cabeza Markov y BF16 para las capas MLA) y anade un sidecar de direccionamiento de 668.1 KiB que permite activar o desactivar el comportamiento WARMIND por peticion.

La innovacion tecnica del paquete esta en el runtime, no en el modelo: prefill asimetrico sobre RoCEv2 (media atencion y un solo MoE por paso), prefetch de pesos a L2 mediante TMA con ritmo ajustado dentro del poll-RTT de RoCE y de MLA, fusion de mHC post-Y RMSNorm con Sinkhorn oculto en un solo paso de RoCE, flags persistentes de split-K por llamada, prefill en linea W4A8-MX CSF M128 para SM121, y direccionamiento DUO aplicado en linea durante el prefill. La decodificacion especulativa usa MTP adaptativa con hasta 7 tokens draft y capacidad de 256 tokens especulativos, con grafos dedicados para reducir el coste de verificacion. El aislamiento de cache de prefijo por parametro de direccionamiento evita que peticiones con distinto `steering_scale` compartan entradas de cache.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con entrada multimodal.
- Contexto extremadamente largo: hasta 1.048.576 tokens declarados, con cache KV de 5.65M a 26.25M de tokens segun perfil.
- Decodificacion especulativa MTP adaptativa con hasta 7 tokens draft por paso y verificacion en lote.
- Doble modo por peticion: comportamiento stock del modelo base o comportamiento con direccionamiento WARMIND, con aislamiento de cache de prefijo.
- Servicio concurrente de hasta 32 peticiones simultaneas con grafos de prefill empaquetados multi-peticion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el repo).
- Etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en un solo paso: con 1.048.576 tokens de contexto y 251.481 tokens procesados en 19 s de TTFT en frio, el modelo puede ingerir contratos, expedientes o codebases completos sin fragmentacion ni recuperacion externa.
- Atencion al cliente automatizada de largo alcance: la concurrencia de 32 peticiones y la cache KV de millones de tokens permiten mantener historiales multi-turno muy largos por sesion sin reenviar el contexto completo en cada turno.
- Procesamiento multimodal en edge: el pipeline `image-text-to-text` sobre cuatro DGX Spark (128 GB de memoria unificada por nodo) permite desplegar analisis de imagen y texto en instalaciones sin centro de datos dedicado.
- Evaluacion A/B de comportamiento en produccion: el doble modo stock/WARMIND seleccionable por peticion permite comparar el modelo base frente al direccionado en el mismo lote de GPU, con cache de prefijo aislada, sin levantar dos despliegues.
- Generacion de codigo asistida con contexto de repositorio: el contexto de un millon de tokens y el prefill empaquetado facilitan tareas de autocompletado y revision sobre ficheros y dependencias completas.
- Investigacion sobre direccionamiento de activaciones: el sidecar de 668.1 KiB y el parametro `steering_scale` ofrecen un punto de control limpio para estudiar efectos de steering con deriva nula verificada en el modo stock.
- Servicio de inferencia con retencion masiva de prefijos: el perfil High-KV Disk con 26.25M tokens de cache KV y 0 B de swap es adecuado para cargas con prefijos repetidos (prompts de sistema, documentos compartidos) donde el ahorro de prefill domina el coste.

## Benchmarks y rendimiento

Datos publicados en la model card para 4x GB10 con TP=4, RoCEv2 dual-rail CX7, reloj 0-2350 MHz y 0 B de swap, en prefill en frio con prosa en ingles y aguja perdida a 256K, perfil hibrido de 25 GiB:

| Contexto | Tokens de prompt | TTFT | tok/s cliente | Notas |
|---|---:|---:|---:|---|
| 8K | 7.990 | 0,69 s | 11.632 | Prosa en frio (`cached_tokens=1`) |
| 32K | 31.974 | 2,46 s | 13.020 | Prosa en frio (`cached_tokens=1`) |
| 64K | 63.953 | 4,75 s | 13.464 | Prosa en frio (`cached_tokens=1`) |
| 128K | 127.914 | 9,48 s | 13.493 | Prosa en frio (`cached_tokens=1`) |
| 256K (aguja) | 251.481 | 19,00 s | no disponible | El dato de tok/s queda truncado en la informacion disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las metricas de prefill y TTFT anteriores, mas los tiempos de arranque en caliente (26-30 s) y la reduccion de esperas de Engram de 2,67 s a 0,05 s (factor 50x) al promover una de las dos tablas Engram a RAM del host.

## Requisitos de hardware

- Hardware objetivo declarado: 4x NVIDIA GB10 (SM121, DGX Spark o ASUS Ascent GX10), con 128 GB de memoria unificada por nodo e interconexion RoCEv2 dual-rail sobre ConnectX-7.
- Huella GPU fija: 73.9 GiB por rank, mas 557.3 MiB de host mapeado; el despliegue esta dimensionado para TP=4 sobre los cuatro nodos.
- VRAM para otras configuraciones: no disponible. El paquete esta construido y firmado especificamente para GB10 SM121 con TP=4; no se documentan perfiles para A100, H100 ni RTX 4090.
- GPU de consumo: no disponible. No hay evidencia en la informacion proporcionada de que el paquete pueda ejecutarse en GPUs consumer.
- Opciones de despliegue: exclusivamente el runtime `flare` v0.7.7 o superior (Execution ABI 6, RoCE Proxy ABI 15) con el stack hyperflare-inference, hyperflare-recipes, flashinfer, torch 2.14.1+cu132 y triton 3.8.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria del host: los perfiles recomiendan `--memory-limit=-6GiB` para dejar 5,7-6,6 GiB de margen al sistema operativo por Spark.
- Cache KV: perfil hibrido de 25 GiB (5.65M tokens, 0 B swap) o perfil disco de 8 GiB (26.25M tokens, 0 B swap); con `--embedding-table-cache-size 2GiB` se alcanzan 33.45M tokens de KV.
- Latencia y throughput: TTFT de 0,69 s a 19,00 s segun contexto (8K a 256K) y 11.632-13.493 tok/s de cliente en prefill; no se publican cifras de decodificacion por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10 (este) | no disponible | 1.048.576 | MIT | Hugging Face, runtime `flare` v0.7.7+ | Paquete TP=4 para 4x GB10 con sidecar de direccionamiento |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base sin cuantizar ni empaquetar para Flare |
| jcartu/WARMIND-1214-Steering-Sidecar | 668.1 KiB (sidecar) | no aplica | no disponible en esta ficha | Hugging Face | Sidecar de direccionamiento, no es un modelo autonomo |

No se dispone de datos suficientes en la informacion proporcionada para comparar este paquete con alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto, rendimiento o licencia. Cualquier comparacion con otros modelos de la familia DeepSeek o con despliegues equivalentes en otros hardware requeriria datos que no aparecen en la ficha.

## Limitaciones y advertencias

- El paquete esta atado a hardware y software muy especificos: 4x GB10 SM121 con RoCEv2 dual-rail y `flare` v0.7.7 o superior. No es portable a otras GPUs ni a otros runtimes sin reexportacion.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- Los datos de benchmarks publicados cubren solo prefill y TTFT; no hay metricas de calidad (razonamiento, codigo, matematicas) ni de decodificacion, por lo que el rendimiento real en tareas generativas no esta documentado.
- El benchmark de 256K aparece truncado en la informacion disponible: falta el throughput de cliente para ese caso.
- El modo WARMIND aplica direccionamiento sobre las activaciones; aunque el modo stock declara 0.000000 de deriva en el top-3 de logprobs, el modo con `steering_scale = 1.0` modifica el comportamiento del modelo y debe validarse por caso de uso antes de produccion.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no hay evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; los benchmarks solo cubren prosa en ingles.
- Licencia MIT: permisiva para uso comercial, pero el cumplimiento debe verificarse tambien frente a las licencias del modelo base y del sidecar, que no se detallan en esta informacion.
- El repo ocupa 836.3 GB, lo que implica requisitos de almacenamiento y de transferencia considerables para el despliegue.
- El arranque en caliente es de 26-30 s en los cuatro nodos; no se documenta el tiempo de arranque en frio.
- La firma Ed25519 del publicador (JMNI-Labs) debe verificarse antes de ejecutar el nucleo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de direccionamiento: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Runtime NVIDIA Hyperflare / Flare: https://github.com/NVIDIA/hyperflare-inference
