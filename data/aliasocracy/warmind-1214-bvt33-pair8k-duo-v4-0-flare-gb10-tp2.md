# aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2

## Resumen

WARMIND-1214 v4.0 BVT33 PAIR8K DUO es un núcleo de ejecución "Hyperflare" publicado por el usuario aliasocracy, diseñado específicamente para dos nodos NVIDIA DGX Spark (GB10, sm_121) conectados mediante ConnectX-7 RoCEv2 y en paralelo de tensor grado 2 (TP=2). No es un modelo entrenado desde cero, sino un paquete de pesos preparado para ejecutar el modelo base DeepSeek-V4.1-Flash-1214 (543,6B parámetros totales) con cuantizaciones concretas: banco MoE BVT v3.3 PAIR8K a 2,600 bpw (164,53 GiB) y columna vertebral no-MoE QAD v2.2 a peso completo.

El núcleo añade varios elementos propios del autor: un sidecar de steering de 33 capas ("WARMIND DUO v3") controlado en tiempo de ejecución mediante `core_parameters.steering_scale ∈ [0.0, 1.0]` sin recarga de pesos, una ruta de visión 4-way y decodificación especulativa MTP-7 (cabecera de borrador MXFP8 y expertos de borrador MXFP4 sin pérdida). El repositorio ocupa 404,1 GB en total (376,3 GiB en la rama `gb10`) y está licenciado bajo MIT.

Es relevante ahora porque ejemplifica una tendencia concreta en IA open source: la publicación de artefactos de despliegue especializados por hardware (en este caso, el formato propietario del runtime Flare y las capacidades específicas de sm_121) con optimizaciones medidas y verificadas criptográficamente. El autor reporta 14,81M de tokens de caché KV en VRAM pura, concurrencia de 16 peticiones y hasta 686K tokens de contexto con aguja exacta 5/5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de DeepSeek-V4.1-Flash-1214 (patrón MLA, capa de atención de "cielo/cielo" no disponible), con banco MoE en 40 capas y columna no-MoE QAD v2.2 |
| Parametros totales | 543,6 B (dato declarado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens; chunk de prefill 4.096 con `--packed-prefill` y `--row-shard-prefill` |
| Tipos de cuantizacion | MoE a 2,600 bpw (BVT v3.3 PAIR8K); columna no-MoE a peso completo QAD v2.2; borrador MTP-7 con cabecera MXFP8 y expertos MXFP4 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere el runtime Flare v0.7.6+ o v0.7.10+; rama `gb10`) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos (MoE) derivada de DeepSeek-V4.1-Flash-1214, con 543,6B parámetros totales. El paquete de aliasocracy redistribuye el modelo en dos componentes: un banco MoE completo de 40 capas cuantizado a 2,600 bpw con el esquema BVT v3.3 PAIR8K (164,53 GiB) y una columna vertebral de capas no-MoE mantenida a peso completo mediante QAD v2.2, bit-exacta respecto al repositorio de referencia de jcartu. Adicionalmente se incluye la tabla de embeddings "Engram" de 188,8 GiB almacenada en disco NVMe con caché unificada de 1 GiB y prefetch con lookahead.

El entrenamiento, los datos de entrenamiento y si hubo RLHF/DPO no están documentados en la información disponible. Lo que sí se documenta son las innovaciones de despliegue: la sintonización del kernel SM121 BVT33 (con llama L2-aware para los 24 MiB de L2 del GB10, que reduce un 20,7% el tiempo a M=4096), la decodificación especulativa MTP-7 con anchuras adaptativas de 1 a 8 y capacidad de tokens especulativos de 64, el sidecar de steering DUO v3 de 33 capas con aislamiento por petición en lotes concurrentes, y el prefill empacado y particionado por filas.

## Capacidades

- Generación de texto, razonamiento y código (se citan benchmarks propios de Python, Rust, JSON y tareas de conteo).
- Modo de razonamiento explícito, activado con `reasoning_effort=high`.
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentado explícitamente en la información disponible.
- Visión 4-way activada (`image_concurrency = 4`, hasta 1.024 tokens por imagen).
- OCR concurrente: 4 imágenes OCR concurrentes en 1.564 ms según el autor.
- Decodificación especulativa MTP-7 con modo alternativo sin MTP (`--include-no-mtp`, 50 grafos sin MTP).
- Control de estilo de generación en vivo mediante `steering_scale` en [0,0, 1,0]; 0,0 corresponde al modelo base sin deriva y 1,0 al modelo con steering completo en las capas 4 a 36.
- Multilingüismo: no documentado.

## Casos de uso

- Atención al cliente multi-turno de alta concurrencia: el núcleo soporta 16 peticiones concurrentes y 14,81M de tokens de caché KV en VRAM pura, suficiente para mantener muchas sesiones largas simultáneas sin desalojar contexto a CPU.
- Procesamiento documental con OCR por lotes: la ruta de visión 4-way procesa 4 imágenes concurrentes en 1.564 ms, adecuada para pipelines de digitalización y extracción de campos estructurados.
- Generación de código en IDE o CI: el autor mide 78,4 tok/s en código Rust a C=1 y 96,9 tok/s en JSON, lo que permite autocompletados con ventana de hasta 1M de tokens sobre repositorios grandes.
- Recuperación sobre documentos masivos: con 1.048.576 tokens de contexto y aguja exacta 5/5 hasta 686K (según datos del autor), el modelo permite preguntas sobre bibliotecas enteras sin chunking agresivo.
- Personalización de estilo mediante steering: al ajustar `steering_scale` desde 0,0 hasta 1,0 en caliente, se puede variar el tono del asistente por petición sin cambiar pesos ni reiniciar el servicio.
- Servicio de razonamiento intensivo en un nodo dual: con `reasoning_effort=high` y prefill hasta 5.430 tok/s en frío, es viable procesar preguntas complejas con cadenas de razonamiento largas y latencia de primer token controlada.
- Evaluación y experimentación con técnicas de despliegue (TP=2, disco NVMe para tablas de embeddings, cuantizaciones mixtas) en un entorno reproducible de dos DGX Spark.

## Benchmarks y rendimiento

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible. El autor publica únicamente métricas de decodificación propias medidas en 2× DGX Spark a dos temperaturas.

| Carga | temp=1,0 (tok/s) | temp=0,0 (tok/s) |
|---|---|---|
| Sin MTP (C=1) | 32,2 | 32,1 |
| Prosa C=1, 256 tok | 35,7 | 39,5 |
| Python / Rust C=1 | 62,7 | 66,8 |
| JSON / Count C=1 | 108,0 | 102,1 |
| Contexto 128K C=1 | 43,6 | datos truncados en la fuente |
| Agregado C=16 | 213,4–220,6 | no disponible |
| Prefill en frío | 5.289–5.430 tok/s | no disponible |

El autor también reporta boot en caliente de 26,8 s (557,5 s en frío con `--verify-weights` y sincronización inicial de rangos por CX7) y una reducción del 20,7% en M=4096 gracias al kernel BVT33WaFc2M128Kernel con conciencia de la L2 del GB10.

## Requisitos de hardware

- VRAM/unified memory: 98,5 GiB por nodo cargado con MTP-7 (97,1 GiB sin MTP); 376,3 GiB en disco en la rama `gb10` (188,2 GiB por rango).
- RAM unificada del nodo: 121,6 GiB por DGX Spark utilizados en las mediciones del autor.
- GPU: exclusivamente 2× NVIDIA DGX Spark (GB10, sm_121, 48 SM); no cabe en GPUs de consumo como RTX 4090 por tamaño y porque el runtime está compilado para sm_121.
- Interconexión: dual-rail 200GbE ConnectX-7 con RoCEv2 (`--roce-ring`), necesario para el TP=2.
- Almacenamiento: NVMe para la tabla de embeddings Engram de 188,8 GiB (requiere `--embedding-table-storage disk`).
- Despliegue: runtime Flare v0.7.6+ o v0.7.10+ con `flare run --roce-ring --max-concurrency 16 --embedding-table-storage disk`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medidos por el autor como 75,4 tok/s de media a C=1 (96,9 JSON, 119,0 Count, 78,4 Rust) y 213,4–220,6 tok/s agregados a C=16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND-1214 v4.0 BVT33 PAIR8K DUO (este) | 543,6 B totales | 1.048.576 | MIT | Solo en Hugging Face, runtime Flare |
| jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202 | 543,6 B (misma base) | 1.048.576 | MIT (según este repo) | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | Hugging Face (no disponible) |
| "TrellisMX 2.65" (mencionado como referencia de KV) | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación concreto en la información disponible es el repositorio de jcartu del que este núcleo deriva: la model card indica que la columna no-MoE es bit-exacta con él. Para el resto de alternativas no hay datos suficientes.

## Limitaciones y advertencias

- Acoplamiento total al runtime Flare y a sm_121: no hay GGUF y el despliegue en vLLM, llama.cpp u otros motores no está documentado.
- El repositorio ocupa 404,1 GB y requiere dos DGX Spark y red RoCEv2; es inutilizable en un solo equipo convencional.
- 0 descargas y 0 "likes" en el momento de la ficha; el artefacto es reciente (creado el 2026-12-26) y sin validación externa publicada.
- Los benchmarks son autoinformados por el autor y de rendimiento, no de calidad de razonamiento; no hay MMLU ni HumanEval para evaluar la degradación respecto al modelo base.
- La cuantización MoE a 2,600 bpw implica pérdida de precisión frente al modelo original; la model card afirma "sin pérdida" solo para los expertos de borrador MXFP4.
- Riesgo de alucinación y sesgos: no documentados por el autor; al derivar de un modelo de fondo no auditado aquí, aplícense las precauciones habituales.
- Idiomas soportados: no documentados, lo que impide garantizar calidad multilingüe.
- Licencia MIT declarada, pero la cadena de licencias de los pesos base (DeepSeek-V4.1-Flash-1214) no está verificada en la información proporcionada; conviene revisarla antes de uso comercial.
- Las firmas Ed25519 cubren los contenidos de la rama `gb10`; comprobar las 4 firmas presupone confiar en la clave pública del autor (`dc259b77...f4b52b2`).
- La supervisión del throughput de C=1 (72,5 tok/s de media) proviene de mediciones con `enable_thinking=false`, por lo que el modo de razonamiento puede reducir esa cifra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aliasocracy/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-Flare-GB10-TP2
- Modelo base citado: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de referencia (jcartu): https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202
- Assets citados en la model card: `assets/warmind-1214-v4-bvt33-pair8k-duo-tp2-release-card.png` y `assets/warmind-1214-v4-bvt33-pair8k-duo-tp2-gains-card.png` (en el propio repositorio)
- Referencia técnica a `flashinfer#767` (kernel citado por el autor): repositorio flashinfer, issue/PR 767
