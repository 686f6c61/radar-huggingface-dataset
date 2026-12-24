# JMNI-Labs/NemoChonk-Nano-95B-A7B-FLARE

## Resumen

NemoChonk-Nano-95B-A7B-FLARE es un paquete de inferencia firmado para producción del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por JMNI-Labs el 18 de diciembre de 2026. El modelo base es un MoE híbrido de 95.000 millones de parámetros totales con 7.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (visión + lenguaje) con una ventana de contexto que el paquete permite escalar hasta 1 millón de tokens en VRAM.

El paquete FLARE (`gb202-tp1`, revisión `v7h2`) no es un modelo nuevo, sino un empaquetado de pesos y recetas de ejecución optimizado para correr en una única RTX 5090 de 32 GiB mediante offloading jerárquico de expertos MoE a RAM del host. Incluye cuantizaciones MXFP4, MXFP8, NVFP4 y BF12, un cabezal de decodificación especulativa MTP de profundidad 3 con borradores NVFP4 y un subsistema de visión Pixtral mapeado en memoria del host.

Su relevancia actual radica en que demuestra que un modelo MoE de 95B con visión y contexto de hasta 1M de tokens puede servirse con latencias de generación de 180-260 tok/s en hardware de consumo, a costa de requerir al menos 64 GiB de RAM del sistema y PCIe Gen5. Es un caso de estudio de ingeniería de sistemas (gestión de pools de expertos, overlays de memoria, DMA asíncrono) más que una nueva arquitectura de modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 32 bloques Gated DeltaProduct + 8 bloques Sparse MQA (KV FP8 block-128, indexador DSA NoPE de 4 cabezales) + 28 bloques Shortcut Latent MoE + MTP de profundidad 3 + visión Pixtral |
| Parámetros totales | 95B |
| Parámetros activos | 7B |
| Longitud de contexto | Hasta 1.048.576 tokens en VRAM (tiers configurables de 256K, 512K y 1M) |
| Tipos de cuantización | MXFP4 (expertos enrutados), MXFP8 (mixers GDP), NVFP4 (cabezal borrador MTP), BF12 (lm_head con CSR, sin pérdida frente a BF16), FP8 (KV cache) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors (repo de 117,2 GB) |
| Expertos por bloque MoE | 512 expertos enrutados OCP MXFP4 con activación `clamped_relu2(16.0)` |
| Requisito de ejecución | Flare >= v0.7.7 con soporte de transferencia asíncrona de MoE por tiers |
| Huella GPU fija | 7,29 GiB (más pool de expertos calientes en VRAM y para KV cache) |
| RAM mínima del host | 64 GiB (46,2 GiB pool de expertos en RAM + 4,6 GiB de embeddings/visión mapeados) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un diseño híbrido que combina tres tipos de bloques: 32 bloques Gated DeltaProduct (una familia de atención lineal o SSM recurrente), 8 bloques de Sparse MQA con atención seleccionada en Tensor Cores FP8, KV cache en FP8 con bloque de 128 y un indexador DSA "lightning" de 4 cabezales sin codificación posicional (NoPE), y 28 bloques Shortcut Latent MoE con 512 expertos enrutados por bloque. A esto se añade un módulo MTP (multi-token prediction) de profundidad 3 para decodificación especulativa y una torre de visión Pixtral completa. La composición exacta de los datos de entrenamiento, el número de tokens y el uso de RLHF o DPO no están documentados en la información disponible.

Las innovaciones destacables del paquete FLARE no residen en el entrenamiento sino en el sistema de inferencia: offloading jerárquico de expertos MoE con un pool en VRAM (hasta 20,96 GiB para el tier de 256K) y otro en RAM del host (46,2 GiB); decodificación W4A8 cero-copia en dos pasadas que lee los slabs MXFP4 directamente desde el pool sin copias VRAM-a-VRAM (eliminando ~1,6 GB por ronda); solapamiento de los hits en VRAM con el DMA PCIe Gen5 de los misses (~56,9 GB/s de línea); cabezal de borrador MTP en NVFP4 matemáticamente sin pérdida frente al objetivo; mixers GDP en MXFP8 en línea; y un knapsack calibrado de 29 capas que reubica los 512 expertos enrutados del MTP en el pool compartido (top-256 cubre el 91,18% de las rutas). El `lm_head` en BF12 con CSR logra 12,015 bits por peso con coincidencia de argmax del 100% frente a BF16.

## Capacidades

- Generación de texto, razonamiento y matemáticas, con modo de razonamiento activable o desactivable (`reasoning_effort="none"` verifica cero fuga de razonamiento).
- Comprensión de imágenes mediante torre Pixtral completa (ejemplo validado: identificación de color en un PNG de 128x128).
- Generación de código y llamadas a herramientas (tool calling) en paralelo con argumentos JSON delimitados.
- Razonamiento multi-paso y ejecución de agentes, apoyado en la decodificación especulativa MTP de profundidad 3 (anchuras adaptativas 1-4, 3 tokens de borrador).
- Recuperación de contexto largo: needle-in-a-haystack superado con 19.307 tokens de prompt.
- Capacidad de visión y texto combinados (pipeline `image-text-to-text`).
- Ventana de contexto escalable hasta 1.048.576 tokens en VRAM con el servidor compilado único.

## Casos de uso

- Asistente multimodal sobre documentos: el modelo procesa imágenes y texto con contexto de hasta 1M de tokens, lo que permite cargar informes con figuras, capturas o diagramas y consultar sobre ellos en una sola pasada sin fragmentar el documento.
- Atención al cliente automatizada: conversaciones multi-turno largas con memoria de hasta 256K o 512K tokens en VRAM, mantenidas en una única RTX 5090 con latencias de 180-260 tok/s en C=1.
- Generación de código en pipelines de CI/CD: soporta tool calling paralelo con argumentos JSON, por lo que puede invocarse desde agentes de despliegue que ejecuten herramientas externas.
- Agentes autónomos con ámbito local: el modo think-off permite respuestas directas y el modo think-on razonamiento; la ventana de 1M con cuatro streams simultáneos de 256K facilita agentes que mantienen varios hilos de contexto sin perder estado.
- Análisis de imagen en entornos con hardware de consumo: una RTX 5090 con la torre Pixtral mapeada en RAM del host (~3,11 GiB) permite clasificación y descripción de imágenes sin GPU de datacenter.
- Evaluación de investigación sobre inferencia MoE de bajo coste: el paquete incluye predictores y knapsack para reproducir la ejecución jerárquica con offload, útil para experimentos de tiering de expertos y de decodificación especulativa MTP.
- Procesamiento de documentos jurídicos o técnicos extensos: con contexto de 512K-1M y burbuja de prefijo cache de 16G se pueden reutilizar prefijos largos entre consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, etc.) en la información disponible. El autor publica mediciones de sistema y evaluaciones internas:

| Medición | Tier 256K | Tier 512K | Tier 1M |
|---|---:|---:|---:|
| KV cache en VRAM | 1,70 GiB (262K tok) | 3,27 GiB (524K tok) | 6,41 GiB (1,05M tok) |
| Pool VRAM de expertos calientes | 20,96 GiB (45,3%) | 19,40 GiB (42,0%) | 16,26 GiB (35,2%) |
| C=1 prosa (mediana / máxima) | 232,3 / 264,1 tok/s | 211,5 / 225,8 tok/s | 181,4-191,2 / 202,0 tok/s |
| C=4 agregado (por stream) | 388,5 (119,5/s) | 338,5 (107,7/s) | 317,1 (93,3/s) |
| Prefill 8K en frío | 7.732 tok/s | 7.472 tok/s | 6.993-7.091 tok/s |
| H2D en caliente | 79,5 MiB/tok | 87,9 MiB/tok | 115,7-134,2 MiB/tok |

Mejoras frente a la versión `v5`: +32% en C=1 y +49% en C=4 con KV de 256K, +33% en C=1 con 512K y +47% en C=4 con 1M. En GSM8K emparejado (N=115, greedy, C=4): 109/115 (94,8%) frente a 110/115 (95,7%) de `v6b`, McNemar p=1,0000, a 349,6 tok/s sostenidos (+42,5% frente a los 245,4 tok/s de `v6b`). Suite de sanidad: `600*531=True`, xtalk 8/8 sin fugas, math 20/20, hard 10/10, cjk 0. Batería: think-off devuelve 'Tokyo' sin fuga, tool calls paralelos 2/2, needle 16K exacto y visión Pixtral da 'Red' en un PNG 128x128.

## Requisitos de hardware

- GPU: una única NVIDIA RTX 5090 de 32 GiB (GB202) con PCIe Gen5 x16; el paquete apunta explícitamente a `gb202-tp1`.
- VRAM fija: 7,29 GiB para pesos no enrutados, `lm_head` y buffers; el resto se reparte entre KV cache y pool de expertos calientes (con `--pool-vram 24G` se recorta automáticamente a lo disponible).
- RAM del host: mínimo 64 GiB (46,2 GiB para el pool de expertos + 4,6 GiB en embeddings y visión mapeados); con 64 GiB hay que bajar `--prefix-cache-memory` a 4G.
- Almacenamiento: el repo pesa 117,2 GB en safetensors.
- Configuraciones de KV: `--kv-cache-limit 262144` (máxima velocidad), `524288` (equilibrado) o `1048576` (cuatro streams de 256K simultáneos).
- Software: Flare >= v0.7.7 con soporte de transferencia asíncrona por tiers; se recomienda Helios con `BATCH_BYTES=64 MiB` y cola DMA de profundidad 64. El stack aguas arriba citado incluye flashinfer#604/#610/#616 y recipes#543/#551/#556/#557/#558/#561/#565.
- Latencias y throughput: 232-264 tok/s en C=1 (tier 256K), 388,5 tok/s agregados en C=4, prefill de ~7.000-7.700 tok/s y ancho de banda H2D de 79,5-134,2 MiB/token.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI; el único runtime documentado es FLARE.

## Comparativa con modelos similares

No hay información comparativa frente a otros modelos en la documentación proporcionada. Como referencia estructural del propio paquete:

| Versión | Memoria GPU fija | GSM8K (N=115, C=4) | Throughput C=4 sostenido | Notas |
|---|---:|---:|---:|---|
| v7h2 (este paquete) | 7,29 GiB | 109/115 (94,8%) | 349,6 tok/s | MTP offload calibrado, BF12 lm_head, W4A8 sin copia |
| v6b | No disponible | 110/115 (95,7%) | 245,4 tok/s | Sin las optimizaciones anteriores |
| v5 | 9,80 GiB | No disponible | No disponible | ~32-49% más lento según tier |

## Limitaciones y advertencias

- El modelo está empaquetado para una arquitectura concreta (RTX 5090 GB202, PCIe Gen5, >64 GiB RAM). En GPU Blackwell de datacenter (B300, GB202 server) se mencionan los pesos entrenados, pero el paquete `gb202-tp1` no ha sido validado fuera de ese perfil.
- El offloading de expertos MoE introduce transferencias DMA por token (79-134 MiB/token) con un pico de ~56,9 GB/s; la latencia depende críticamente del bus PCIe y de la RAM del host, por lo que en hosts de 64 GiB hay que reducir la caché de prefijos.
- Los expertos MXFP4 y el borrador NVFP4 introducen cuantización; aunque el autor reporta coincidencia argmax del 100% en el `lm_head` y McNemar p=1,0000 frente a BF16 en GSM8K, no hay evaluación exhaustiva frente al modelo base en otras tareas.
- Riesgo de alucinación: no hay estudio publicado de tasas de alucinación más allá de los tests de needle y de recuperación de color; en usos de producción con contexto largo conviene validar con la caché de prefijos limitada.
- Idiomas: no se declaran idiomas soportados; la suite indica `cjk=0`, por lo que el comportamiento en chino, japonés y coreano no está validado y el soporte multilingüe del modelo base no está documentado.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`): hay que revisar `LICENSE.md` antes de uso comercial; no es una licencia permisiva estándar.
- El paquete incluye artefactos de calibración y predictores (`predictor/`) que condicionan los resultados de rendimiento; cambiar el knapsack o los predictores puede alterar las cifras publicadas.
- La revisión `v7h2` depende de versiones específicas de FlashInfer y de recetas; actualizar el stack sin validar puede invalidar las ganancias de memoria y rendimiento.
- Huella de almacenamiento alta (117,2 GB) y requisito de RAM del host mínimo de 64 GiB limitan su uso en estaciones de trabajo estándar.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/NemoChonk-Nano-95B-A7B-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de inferencia Hyperflare/Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia (referenciada en la model card): `LICENSE.md` en el repositorio del modelo
- Referencias citadas en la model card: flashinfer#604, flashinfer#610, flashinfer#616, recipes#543, recipes#551, recipes#556, recipes#557, recipes#558, recipes#561, recipes#565 (ubicaciones de repositorio no disponibles en la información proporcionada)
