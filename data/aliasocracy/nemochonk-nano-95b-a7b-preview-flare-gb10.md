# aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Flare-GB10 es un paquete de despliegue ("unified core") publicado por el usuario aliasocracy sobre el checkpoint base mistralai/NemoChonk-Nano-95B-A7B-Preview. No es un modelo nuevo entrenado desde cero: se trata de una build optimizada del runtime Hyperflare (`flare`) empaquetada en un único repositorio de Hugging Face que cubre tanto despliegues sobre una NVIDIA DGX Spark (GB10, sm_121) como sobre dos Spark enlazadas por RoCEv2 con tensor parallelism (TP=2) y data context parallelism (DCP=2).

El modelo base tiene 95.000 millones de parámetros totales con 7.000 millones activos (MoE, según la nomenclatura A7B) y una longitud de contexto de 1.048.576 tokens en la build Flare. El paquete añade pesos cuantizados en BF12 (lm_head sin pérdida) y MXFP8 (draft_head y GDP), decodificación especulativa MTP-7, una torre de visión Pixtral de 30 capas activada y kernels específicos para SM121. El repositorio ocupa 120,8 GB, con unos 56,4 GiB descargados realmente en TP=1 y 56,9 GiB en TP=2.

Su relevancia es práctica: demuestra un flujo de despliegue de un modelo de 95B en hardware de escritorio (GB10) con un solo comando, seleccionando automáticamente la configuración TP=1 o TP=2 según el número de nodos, y con métricas de decodificación publicadas (55,7 tok/s de media en C=1 en un Spark y 98,1 tok/s en dos Sparks).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base mistral5, nomenclatura A7B) con decodificación especulativa MTP-7 y torre de visión Pixtral de 30 capas |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nomenclatura A7B) |
| Longitud de contexto | 1.048.576 tokens (chunk de prefill de 4.096 tokens) |
| Tipos de cuantizacion | BF12 bit-exact (lm_head), MXFP8 (draft_head, GDP), buffer BF16 (w_decay_beta) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; condiciones no detalladas en la información) |
| Formato de pesos | safetensors (librería flare, Hyperflare) |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview es un modelo Mixture-of-Experts derivado de la arquitectura mistral5 con 95B parámetros totales y 7B activos por token. Esta build añade la capa de inferencia Hyperflare: un head de borrador MXFP8 para decodificación especulativa MTP-7 (anchuras adaptativas 1, 2, 4 y 8, con capacidad de tokens especulativos de 128), un lm_head BF12 sin pérdida bit a bit, y cuantización MXFP8-GDP. Incluye además 26 kernels SM121 de streaming L2 y soporte de prefill empaquetado y mixto (Contract 3), con 166 grafos en TP=1 y 186 en TP=2.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La única referencia a la procedencia es el commit del checkpoint base (`9cd610c3`) y la rama `gb10` del core `gb10-tp1+tp2-202612240459`.

## Capacidades

- Generación de texto y código (los benchmarks internos incluyen cargas de Python, Rust, JSON y conteo).
- Modo de razonamiento especulativo MTP-7 con anchuras adaptativas, y opción `--include-no-mtp` para desactivarlo.
- Capacidad multimodal: torre de visión Pixtral de 30 capas activada, con concurrencia de imágenes de 4 y OCR vía Pixtral Vision (483 ms en 1 Spark, 247 ms en 2 Sparks con TP-sharding).
- Soporte de contexto largo: 1.048.576 tokens, con prefill empaquetado y mixto.
- Despliegue escalable: TP=1 en un solo nodo y TP=2 + DCP=2 con anillo RoCEv2 entre dos nodos, con embeddings particionados por columnas y all-reduce coalescido en los 28 bloques MoE.
- No se ha documentado en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Servicio de generación de código en local sobre hardware GB10: con 55,7 tok/s de media en C=1 (TP=1) y 98,1 tok/s en TP=2, el modelo es adecuado para asistentes de código on-premise donde la latencia importa más que el throughput agregado.
- Inferencia de contexto largo en una sola máquina: los 1.048.576 tokens de contexto y el pool de KV de ~8,30M tokens en TP=1 permiten resumir o indexar documentos extensos sin recurrir a la nube.
- Document parsing y OCR multimodales: la torre Pixtral con 483 ms de latencia en un Spark es viable para pipelines de digitalización de facturas, contratos o formularios.
- Batch de generación estructural (JSON, tablas): los picos de 113,0 tok/s en JSON en TP=2 y 123,8 tok/s en tareas de conteo encajan en pipelines de extracción de datos donde el formato es crítico.
- Despliegue en clúster de dos nodos para cargas concurrentes: con C=32 y 643,3 tok/s en pico (temp=0.0, TP=2), el modelo sirve a varios usuarios simultáneos sobre dos DGX Spark enlazadas por RoCEv2.
- Investigación y reproducción de técnicas de especulación: MTP-7 con anchuras adaptativas y `--include-no-mtp` permite comparar Acceptance Rate y throughput con y sin especulación en hardware consumer.
- Fine-tuning ligero como base: al ser un checkpoint base con licencia "other", puede servir de punto de partida para adaptaciones locales, siempre que se verifiquen las condiciones de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de throughput verificadas en hardware real:

| Workload | TP=1 temp=1.0 | TP=1 temp=0.0 | TP=2 temp=1.0 | TP=2 temp=0.0 |
|---|---:|---:|---:|---:|
| No-MTP (C=1) | 38,5 tok/s | 38,6 tok/s | 63,5 tok/s | 63,9 tok/s |
| C=1 Prosa (256 tok) | 44,1 tok/s | 43,3 tok/s | 74,6 tok/s | 77,8 tok/s |
| C=1 Python (256 tok) | 52,4 tok/s | 65,2 tok/s | 90,0 tok/s | 91,8 tok/s |
| C=1 Rust (512 tok) | 47,8 tok/s | 51,2 tok/s | 89,3 tok/s | 84,7 tok/s |
| C=1 JSON (256 tok) | 65,1 tok/s | 64,1 tok/s | 113,0 tok/s | 112,7 tok/s |
| C=1 Count (512 tok) | 69,2 tok/s | 69,4 tok/s | 123,8 tok/s | 121,8 tok/s |
| C=1 Media (5 workloads) | 55,7 tok/s | 58,7 tok/s | 98,1 tok/s | 97,8 tok/s |
| C=1 Contexto largo (75K/78K) | 45,5 tok/s | 44,7 tok/s | 80,0 tok/s | 80,9 tok/s |
| C=4 Batch (256 tok) | 115,4 tok/s | 110,2 tok/s | 181,7 tok/s | 201,0 tok/s |
| C=8 Batch (256 tok) | 166,0 tok/s | 172,0 tok/s | 266,7 tok/s | 299,6 tok/s |

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~56,4 GiB de pesos descargados en TP=1; ~28,4 GiB por nodo en TP=2. El repositorio completo almacena 112,5 GiB (el runtime descarga solo las particiones necesarias).
- GPU soportadas: Blackwell respaldado por el modelo (GB10, `sm_121`), con NVIDIA DGX Spark (121,6 GiB de memoria unificada por nodo) como referencia.
- ¿Cabe en consumer GPU? No es un objetivo soportado; el modelo requiere al menos un DGX Spark por nodo para su configuración prevista. No se documenta ni se recomienda su ejecución en GPUs consumer convencionales.
- Despliegue: runtime Hyperflare (`flare run`), con selección automática de TP=1 o TP=2+DCP=2 y descarga de solo las particiones relevantes.
- Pool de KV: ~8,30M tokens (~50 GiB) en 1 Spark; 25,71M tokens (155,4 GiB de clúster) en 2 Sparks.
- Interconexión para TP=2: Dual-Rail 200GbE ConnectX-7 con RoCEv2 (`--roce-ring`).
- Latencia y throughput: consultar la tabla de benchmarks de throughput; el pico de 643,3 tok/s se alcanza en TP=2 a C=32 con temp=0.0.
- Visión Pixtral: 483 ms en 1 Spark, 247 ms en 2 Sparks.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10 | 95B totales / A7B activos | 1.048.576 | Throughput: 55,7–643,3 tok/s según nodo y batch; sin benchmarks de calidad publicados | other | HF (repos con `-TP1` y `-TP2` legacy y repo unificado) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / A7B | no disponible en la info | no disponible | no disponible | HF (checkpoint base) |
| no disponible | | | | | |

No se dispone en la información de benchmarks de calidad ni de datos de otros modelos comparables de la misma familia, por lo que no es posible una comparativa cuantitativa con alternativas de terceros.

## Limitaciones y advertencias

- Licencia "other": no se detallan las condiciones de uso comercial ni las restricciones; es obligatorio revisar el README original y la licencia del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview antes de usarlo en producción.
- No hay resultados publicados de calidad (benchmarks) que respalden la precisión del modelo en tareas de razonamiento, código o matemáticas; solo se publican métricas de throughput.
- El repositorio no especifica los idiomas soportados; la multilingüidad no está verificada.
- No se documenta soporte de tool calling, function calling ni agentes; no asumir estas capacidades.
- Hardware específico: la build está orientada a `sm_121` (GB10) y a un runtime propietario (Hyperflare); no es portable a CUDA convencional sin adaptación.
- El modelo base es un "Preview"; el autor indica que las anotaciones de partición `mistral5` LCM están pendientes upstream, y que los repos legacy `-TP1`/`-TP2` siguen en línea para scripts ya fijados, lo que introduce riesgo de deriva de versiones.
- Uso de visión: la torre Pixtral está activada con concurrencia de 4; cargas de imagen muy altas pueden saturar el pool de KV y afectar al throughput de texto.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Repositorios legacy del mismo autor: `aliasocracy/NemoChonk-Nano-95B-A7B-Preview-Flare-GB10-TP1` y `...-TP2` (referenciados en la model card; enlaces no disponibles en la información)
- Checkpoint base: mistralai/NemoChonk-Nano-95B-A7B-Preview (commit `9cd610c3`)
- Papers, blogs y demos: no disponible en la información proporcionada
