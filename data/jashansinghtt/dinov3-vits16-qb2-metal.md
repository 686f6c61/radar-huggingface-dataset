# jashansinghTT/dinov3-vits16-qb2-metal

## Resumen

`dinov3-vits16-qb2-metal` es un paquete de despliegue (bundle) que permite ejecutar el codificador de imágenes DINOv3 ViT-S/16 de Meta sobre un único chip Tenstorrent Blackhole mediante la librería TTNN 0.84.0. No es un modelo nuevo: los pesos son los de `timm/vit_small_patch16_dinov3.lvd1689m` (copia sin gating de los pesos oficiales de Meta, bajo licencia DINOv3), y lo que aporta el autor, `jashansinghTT`, es una implementación config-driven en TTNN del conjunto completo de la familia DINOv3, junto con un servidor HTTP con API de embeddings al estilo OpenAI.

El modelo resuelve un problema de infraestructura: llevar la extracción de características visuales de un ViT-S/16 (12 bloques, anchura 384, 6 cabezas, MLP con GELU, 4 register tokens y RoPE axial 2D) a aceleradores Tenstorrent con precisión numérica casi idéntica a la referencia fp32 de timm. Es relevante porque demuestra que modelos de visión de Meta pueden servirse en hardware no-GPU con un rendimiento medido de hasta 2582,4 imágenes por segundo en dispositivo (batch 32, 224 px) y 1019,6 imágenes por segundo por HTTP con 4 peticiones en vuelo, frente a 55,64 imágenes por segundo de la referencia en CPU.

El bundle está pensado para inferencia de embeddings de imagen (no genera texto), con soporte de pooling CLS, medio y por patch, y requiere un chip Blackhole y SFPI 8.4.0 en el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S/16) con 4 register tokens y RoPE axial 2D |
| Parametros totales | no disponible (pesos de 0,09 GB en safetensors fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 224 px por defecto, 512 px validada para la variante L) |
| Tipos de cuantizacion | Precisión de ejecución en TTNN: `accurate` (pesos bf16, matmuls de atención HiFi4, matmuls de MLP HiFi3, stream residual fp32) y `fast` (pesos bfp8, HiFi2, residual bf16); pesos publicados en fp32 safetensors |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | Pesos: DINOv3 License (Meta); código del bundle: Apache-2.0 |
| Formato de pesos | safetensors fp32 (descargados en el primer arranque desde `timm/vit_small_patch16_dinov3.lvd1689m`, revisión `3bf4720a82ec2066db88137180ff1f83a675cef0`) |

## Arquitectura y entrenamiento

La arquitectura es un ViT-S/16 estándar de DINOv3: 12 bloques transformer, dimensión de modelo 384, 6 cabezas de atención, MLP con activación GELU, 4 register tokens y RoPE axial 2D. La implementación TTNN replica esta estructura de forma config-driven, de modo que el mismo código sirve para toda la familia DINOv3 y este bundle sirve la variante S. El código se adapta de tt-metal v0.84.0 (bloque DINOv2 de OpenVLA, atención de visión de Pixtral) y de timm 1.0.32 (`eva.py`, tabla RoPE de DINOv3); la procedencia está documentada en `PROVENANCE.json`.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible. La innovación técnica destacable del bundle es la gestión numérica: DINOv3 presenta un valor atípico de ~1,6e5 en uno de los register tokens, lo que obliga a mantener el stream residual en fp32; además, el modo `accurate` pliega LayerScale en los pesos, fusiona GELU de forma exacta y ejecuta RoPE a HiFi2. El servidor soporta micro-batching de imágenes de peticiones concurrentes y tracing de la ejecución.

## Capacidades

- Extracción de embeddings de imagen: devuelve un vector por imagen con pooling configurable (`pooled` por defecto, que usa el token CLS tras la normalización final; también `cls`, `mean` sobre tokens de patch y `patch` con un vector por patch).
- Normalización opcional de los embeddings (`normalize: true`).
- API HTTP compatible con la forma de `/v1/embeddings` de OpenAI, con endpoints `/health` y `/v1/models`.
- Procesamiento por lotes: buckets de batch 1 y 32 a 224 px, con micro-batching de peticiones concurrentes.
- Entrada de imagen por data URL, base64 o URL HTTP(S).
- No soporta entrada de texto: las peticiones con texto devuelven HTTP 400.
- No es un modelo generativo: no hay generación de texto, razonamiento, código, tool calling ni capacidades de agente.

## Casos de uso

- Búsqueda visual y recuperación por similitud: los embeddings normalizados de CLS permiten indexar catálogos de imágenes y recuperar las más cercanas con kNN; el rendimiento de 1019,6 img/s por HTTP con 4 peticiones en vuelo hace viable reindexar colecciones grandes.
- Deduplicación de imágenes en pipelines de datos: comparar embeddings medios o por patch para detectar duplicados y casi-duplicados en datasets de entrenamiento antes de pasar a anotación.
- Clasificación con cabezal ligero: usar los embeddings congelados como características de entrada para un clasificador lineal o MLP entrenado aparte, evitando reentrenar el backbone.
- Segmentación y correspondencia densa: el pooling `patch` devuelve un vector por parche, útil para tareas de correspondencia entre imágenes o segmentación por agrupamiento de parches.
- Filtrado de contenido en plataformas: calcular embeddings de imágenes subidas y comparar contra un índice de referencia para moderación o detección de material no permitido.
- Servicio de características para otros modelos: exponer el encoder como microservicio HTTP interno que alimente a modelos downstream (por ejemplo, pipelines de visión-lenguaje) con la API de embeddings estándar.
- Evaluación comparativa de hardware: usar el bundle como referencia de rendimiento y fidelidad numérica de TTNN frente a timm en CPU, dado que las métricas de precisión están documentadas y verificadas con gates.

## Benchmarks y rendimiento

Precisión frente a la referencia `timm/vit_small_patch16_dinov3` en fp32 sobre CPU, con 16 fotos reales:

| Resolución | Batch | Precisión | CLS cos min | Patch PCC min | Mean cos min | kNN top-5 | Gates |
|---|---|---|---|---|---|---|---|
| 224 | 16 | accurate (MLP HiFi3) | 0,99984 | 0,9998 | 0,99991 | 15/16 | pass |

Rendimiento medido en un chip Blackhole con el código de este bundle:

| Escenario | img/s |
|---|---|
| Dispositivo, 224 px, batch 32, accurate (activaciones en L1) | 2582,4 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, una a la vez | 581,0 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, 4 en vuelo | 1019,6 |
| HTTP, 224 px, accurate, 32 peticiones concurrentes de 1 imagen | 465,3 |
| Referencia CPU fp32 (timm, 8 hilos), 224 px | 55,64 |

El modo `fast` (pesos bfp8, HiFi2, residual bf16) obtiene una similitud coseno de CLS de ~0,999, pero el gate de kNN baja a 13/16 en la variante L. No se han publicado resultados de benchmarks estándar (ImageNet, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (validado en un chip de un QuietBox 2; una p150 tiene el mismo chip).
- SFPI >= 8.4.0 en el host (`/opt/tenstorrent/sfpi`); un QuietBox 2 de fábrica trae 7.83.0, que es demasiado antiguo y hace fallar la compilación de kernels. Se puede apuntar a un árbol SFPI 8.4.0 alternativo con `TT_MODEL_SFPI_DIR`.
- No cabe en GPU consumer: no es un modelo para CUDA, requiere hardware Tenstorrent.
- Despliegue: `tt serve jashansinghTT/dinov3-vits16-qb2-metal` (instala en el primer uso y sirve en el puerto 8000) o `tt-model serve`; también `./install.sh` (entorno uv con ttnn 0.84.0 y cierre de dependencias fijado en `constraints.txt`) y `./run.sh --port 8000`.
- Selección de chip con `TT_VISIBLE_DEVICES=<chip>`; red disponible en el primer arranque para descargar los pesos (0,09 GB, fp32 safetensors) salvo que `HF_HOME` ya los contenga.
- Latencia y throughput: ver la tabla de benchmarks (hasta 2582,4 img/s en dispositivo y 1019,6 img/s por HTTP con 4 peticiones en vuelo).
- Variables de entorno relevantes: `DINOV3_VARIANT`, `DINOV3_RES` (224 por defecto), `DINOV3_PRECISION`, `DINOV3_BATCH_BUCKETS` (1,32), `DINOV3_L1`, `DINOV3_SHARDED_BUCKETS` (por defecto vacío; el encoder con bloques particionados midió más lento), `DINOV3_BATCH_WAIT_MS` (5), `DINOV3_TRACE` (1), `DINOV3_DECODE_THREADS` (8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov3-vits16-qb2-metal (este bundle) | no disponible (0,09 GB en fp32) | Imagen 224 px (512 px validada para L) | 2582,4 img/s en dispositivo; CLS cos 0,99984 frente a timm fp32 | Pesos DINOv3 License; código Apache-2.0 | Hugging Face, requiere chip Blackhole |
| timm/vit_small_patch16_dinov3.lvd1689m (referencia) | no disponible | Imagen 224 px | 55,64 img/s en CPU fp32 (8 hilos) | DINOv3 License | timm / Hugging Face, ejecutable en CPU y GPU |
| DINOv3 ViT-L/16 (misma familia, variante L) | no disponible | Imagen 224 px (512 px validada) | Modo fast ~1,15x throughput sobre L/16; kNN gate 13/16 en fast | DINOv3 License | Soportado por el mismo código TTNN del bundle |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo solo de imagen: cualquier entrada de texto devuelve HTTP 400; no sirve para tareas de texto, generación ni razonamiento.
- Requiere hardware Tenstorrent Blackhole y SFPI >= 8.4.0; no es desplegable en GPU ni CPU sin la referencia de timm.
- Los pesos no están incluidos en el bundle: se descargan en el primer arranque desde timm y su uso implica aceptar la DINOv3 License de Meta, que no es Apache-2.0 y puede restringir el uso comercial; conviene revisar sus términos antes de producción.
- El modo `fast` reduce la fidelidad de los vecinos más cercanos (kNN top-5 baja a 13/16 en la variante L), por lo que no es adecuado para tareas sensibles a la recuperación exacta.
- El modelo base DINOv3 puede presentar sesgos heredados de sus datos de entrenamiento; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios muy alejados de la distribución de entrenamiento.
- El encoder con bloques particionados (`DINOV3_SHARDED_BUCKETS`) midió más lento que el layout por defecto; no usarlo salvo necesidad de memoria.
- El paquete tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- El servidor tarda en estar listo: `/health` devuelve 503 hasta completar carga, warm-up y trace.

## Enlaces

- Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vits16-qb2-metal
- Modelo base en timm: https://huggingface.co/timm/vit_small_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Repositorio tt-metal (referencia de código): https://github.com/tenstorrent/tt-metal
- Repositorio timm (referencia de código): https://github.com/huggingface/pytorch-image-models
