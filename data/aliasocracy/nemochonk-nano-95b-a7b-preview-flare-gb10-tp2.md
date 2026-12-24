# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 es un paquete de pesos e inferencia para el modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview`, adaptado por el usuario `aliasocracy` al runtime NVIDIA Hyperflare (`flare`, version 0.7.6+ y 0.7.10+). Se trata de una compilacion "core" especifica para un cluster de 2x NVIDIA DGX Spark (GB10, `sm_121`, 121.6 GiB de memoria unificada por nodo) conectados por Dual-Rail 200GbE ConnectX-7 RoCEv2, con paralelismo tensor y de contexto TP=2 + DCP=2. El modelo base sigue una arquitectura Mistral 5 con mezcla de expertos (MoE), ~95B de parametros con ~7B activos segun los identificadores del repositorio.

La relevancia del repo no reside en un nuevo entrenamiento, sino en el trabajo de kernel y colectivo RoCE: fusiona los all-reduce de expertos compartidos y enrutados en un unico colectivo por bloque (28 bloques MoE), fragmenta por columnas los embeddings de tokens, emplea decodificacion especulativa MTP-7 adaptativa con draft head MXFP8 y sharda el codificador de vision Pixtral en 30 capas. Sobre el cluster se declara un contexto de 1,048,576 tokens, 25,71M tokens de KV en pool y hasta 32 peticiones concurrentes.

Es un artefacto altamente especializado (243,4 GB de repo, sin pipeline declarado ni datos de evaluacion generica conocidos) y su licencia es `other` heredada del modelo base, por lo que conviene revisar los terminos del checkpoint Mistral antes de cualquier uso productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Mistral 5), multimodal con torre de vision Pixtral de 30 capas |
| Parametros totales | 95B (denotado en la nomenclatura del repo; no desglosado en la model card) |
| Parametros activos | 7B (denotado en la nomenclatura; no desglosado) |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill 4.096) |
| Tipos de cuantizacion | BF12 exacto en `lm_head`, MXFP8-GDP, draft head MXFP8, checkpoints BF12; no se listan GGUF ni cuantizaciones de usuario |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | `other` |
| Formato de pesos | safetensors en layout particionado para TP=2 (repo 243,4 GB; core 56,9 GiB) |

## Arquitectura y entrenamiento

El repo no aporta informacion sobre el pipeline de entrenamiento del modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`, commit `9cd610c3`): no se detallan volumenes de tokens, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni procesos de preentrenamiento. Lo que si describe es la arquitectura de la variante: backbone MoE Mistral 5 con 28 bloques de mezcla, torre de vision Pixtral de 30 capas operando en modo TP-sharded, y un modulo de especulacion MTP-7 (multi-token prediction) con anchuras adaptativas 1, 2, 4 y 8.

Las innovaciones tecnicas documentadas pertenecen al runtime Hyperflare y se concentran en distribucion y especulacion. Incluyen: coalesced shared+routed MoE RoCE all-reduce por bloque (PR #632), embeddings de token shardados por columnas con `PreparedShardedEmbedding` (PR #619, -1,2 GiB en disco), top-k local al rango por busqueda binaria para el merge de DCP (PR #629), prefill empaquetado y mixto (`--packed-prefill` y `--mixed-prefill`, PRs #609/#610) con 186 grafos preparados, y sampling `raw_lse` (PR #683). Se declara un protocolo de precision mixta con BF12 bit-exacto en `lm_head`, `w_decay_beta` en BF16 y draft head MXFP8.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa MTP-7 y hasta 32 peticiones concurrentes (`speculative_token_capacity = 128`).
- Razonamiento de contexto largo: el prefill alcanza 631K tokens con `needle PASS` documentado en pruebas del autor.
- Codigo y Python: el autor reporta throughput especifico para generacion de codigo (C=1 Python/Code en 89,6 tok/s a `temp=1.0`).
- Salida estructurada (JSON) y tareas de conteo de tokens: throughput medido de 118,4 tok/s en JSON y 123,8 tok/s en Count (C=1).
- Vision multimodal: torre Pixtral de 30 capas activa con `image_concurrency = 4` y OCR verificado en 247 ms.
- Tool calling y uso de agentes: no disponible (no declarado en la informacion).
- Capacidades multilingues: no disponible.
- Modo pensamiento o etiquetas think: no mencionado en la model card.

## Casos de uso

- Procesamiento de documentos largos con OCR integrado: la combinacion de torre Pixtral (OCR en 247 ms) y contexto de 1.048.576 tokens permite procesar expedientes o libros completos en una sola pasada. Adecuado porque el propio repo reporta `needle PASS` a 631K tokens y prefill sostenido a ~6K tok/s.
- Pipelines de extraccion estructurada: la generacion JSON a 113-118 tok/s en C=1 y un draft head MXFP8 optimizado para patrones JSON (+16%-26% segun el autor) lo hacen apto para ingestion de formularios, facturas o informes en lote dentro del cluster de dos Sparks.
- Servicio de chat multiusuario de baja latencia en infraestructura edge: con 32 peticiones concurrentes y throughput agregado de 578,5 tok/s a `temp=1.0` (643,3 tok/s a `temp=0.0`), es viable atender un equipo pequeno sin recurrir a GPUs de centro de datos.
- Razonamiento sobre bases de codigo moderadas con contexto muy extendido: aunque no es un modelo de codigo especializado, el throughput de Python (89,6 tok/s) y el contexto de ~1M tokens permiten analisis de repositorios completos en una unica ventana.
- Evaluacion de modelos Mistral 5 MoE en entornos Blackwell SM121: el paquete sirve como banco de pruebas reproducible para medir efectos de especulacion MTP-7, pack y coalesced all-reduce antes de extrapolar a clusters mayores.
- Despliegue air-gapped en un nodo dual DGX Spark con RoCE de 200GbE: el arranque en caliente se documenta en 19,2 s (cold 60,2 s con verificacion de pesos), lo que permite reinicios rapidos en entornos sin conectividad externa.
- Investigacion sobre tecnicas de paralelismo tensor y contexto: TP=2 + DCP=2 con embeddings shardados y top-k local son candidatos de estudio para quienes trabajan en inferencia distribuida sobre memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de throughput y latencia del propio runtime en 2x DGX Spark GB10 (121,6 GiB por nodo, `--roce-ring`):

| Carga | `temp=1.0` | `temp=0.0` |
|---|---:|---:|
| No-MTP (C=1) | 63,5 tok/s | 63,9 tok/s |
| C=1 Prose | 74,6 tok/s | 77,8 tok/s |
| C=1 Python / Code | 89,6 tok/s | 88,2 tok/s |
| C=1 JSON | 118,4 tok/s | 117,2 tok/s |
| C=1 Count | 123,8 tok/s | 117,2 tok/s |
| C=1 con 78K de contexto | 80,0 tok/s | 80,9 tok/s |
| C=4 (por req) | 46,4-52,9 | 181,7 tok/s totales |
| C=8 (por req) | 35,1-39,8 | 299,6 tok/s totales |
| C=16 | 27,8 tok/s/req | 418,2 tok/s totales |
| C=32 | 19,9-21,3 tok/s/req | 578,5 tok/s (1.0) / 643,3 tok/s (0.0) |

Prefill en frio:

| Longitud de prompt | Prefill (tok/s) | Notas |
|---|---:|---|
| 19K | 6.735 | 19.227 tok en 2,85 s, needle PASS |
| 74K | 6.709 | 73.740 tok en 10,99 s, needle PASS |
| 314K | 6.278 | 314.318 tok en 50,07 s, needle PASS |
| 631K | 5.981 | 630.974 tok en 105,5 s, needle PASS |

## Requisitos de hardware

- Hardware objetivo unico: 2x NVIDIA DGX Spark con GB10 (`sm_121`) y 121,6 GiB de memoria unificada por nodo, enlazados por Dual-Rail 200GbE ConnectX-7 RoCEv2. No se soporta en otras GPU dentro del alcance documentado.
- Memoria: core almacenado de 56,9 GiB; pesos por nodo de 28,4 GiB; 34,09 GiB por nodo con MTP y 33,10 GiB por nodo en No-MTP cargado. Pool de KV de 155,4 GiB totales en cluster (25,71M tokens, 3.562 snaps).
- Viabilidad en GPU de consumo: no disponible, porque el paquete exige SM121 y colectivos RoCE especificos; no hay ruta GGUF llama.cpp declarada.
- Opciones de despliegue: exclusivamente el runtime Hyperflare (`flare`, versiones 0.7.6+ y 0.7.10+) construido sobre `local-inference-lab/flashinfer` y las recetas Blackwell, con flags `--roce-ring`, `--packed-prefill` y `--mixed-prefill`.
- Latencia y arranque: warm boot 19,2 s; cold boot 60,2 s con `--verify-weights` y transferencia CX7. Especulacion con 186 grafos preparados y cubins podados de 71,28 MiB.
- Escalado: version TP=1 (un solo Spark) disponible en `aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2 (este) | 95B totales / 7B activos | 1.048.576 | `other` | safetensors + Hyperflare, TP=2 en 2x GB10 | 0 descargas, 1 like; HF |
| NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1 | 95B / 7B activos | no disponible | no disponible | safetensors + Hyperflare, TP=1 | HF bajo el mismo autor |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B / 7B activos (nomenclatura) | no disponible | no disponible | safetensors | HF, checkpoint oficial |
| Modelos MoE de ~90-100B con ~7B activos (p. ej. familia open-weight tipo Qwen o Mixtral) | no disponible | no disponible | no disponible | safetensors, GGUF en algunas variantes | no disponible en la informacion proporcionada |

El unico comparable contrastado con datos propios es la variante TP=1 del mismo autor y el checkpoint base, ambos sin metricas de calidad publicas en esta ficha. La comparativa frente a otros MoE open-weight no se puede cerrar con numeros porque no hay resultados de benchmarks en la informacion proporcionada; ademas, este paquete esta atado a hardware GB10 y runtime Hyperflare, lo que lo hace menos portable que pesos Nativo/GGUF equivalentes en tamano.

## Limitaciones y advertencias

- Licencia `other`: heredada del checkpoint Mistral y no detallada en la model card; es obligatorio revisar los terminos del modelo base antes de uso comercial o redistribucion.
- Dependencia total de hardware: solo se soporta en 2x DGX Spark GB10 (`sm_121`) con RoCEv2; no hay documentadas rutas a CUDA/Hopper/Blackwell de centro de datos ni conversion a GGUF.
- Sin capacidad de calidad verificada: no se publican benchmarks de razonamiento, codigo o multilingue; las cifras reportadas miden throughput y needles de contexto, no tareas cognitivas.
- Idiomas no declarados: no se especifica cobertura multilingue; no asumir rendimiento en castellano o idiomas de baja representacion.
- Contexto de 1M tokens: su uso realista requiere prompts grandes y presupone los 155,4 GiB de KV en cluster; en configuraciones reducidas el contexto efectivo sera menor.
- Riesgo de alucinacion: inherente a modelos generativos; no hay informacion sobre calibracion, verificacion ni evaluaciones de factualidad.
- Sesgos: no disponibles; el repo no incluye informes de evaluacion de sesgo ni de seguridad.
- Traslado a produccion: la model card proviene de un autor individual (`aliasocracy`) y se apoya en PRs de Hyperflare no necesariamente fusionados en upstream; la reproducibilidad depende de fijar versiones concretas del runtime (0.7.6+, 0.7.10+) y de las recetas SM121.
- Sin pipeline declarado en Hugging Face ni datos de descargas: madurez y soporte comunitario muy limitados (1 like, 0 descargas).
- El modelo es una receta de inferencia sobre pesos ajenos: cualquier cambio en el checkpoint base o en `hyperflare-inference` puede invalidar la configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP2
- Variante TP=1: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (commit `9cd610c3`)
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Referencia a FlashInfer (local-inference-lab/flashinfer, `040a51d9b`), recetas Blackwell (local-inference-lab/hyperflare-blackwell-recipes, `92d9f7f3`) y PRs #552, #609, #610, #619, #629, #630, #632, #683: mencionados en la model card, sin URL directa proporcionada.
- Paper, blog o demo: no disponible.
