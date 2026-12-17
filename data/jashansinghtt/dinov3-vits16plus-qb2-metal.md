# jashansinghTT/dinov3-vits16plus-qb2-metal

## Resumen

DINOv3 ViT-S+/16 es un codificador de imágenes basado en Vision Transformer desarrollado por Meta AI, empaquetado aquí por el usuario jashansinghTT para su ejecución sobre un único chip Tenstorrent Blackhole mediante la pila TTNN. El modelo original (timm/vit_small_plus_patch16_dinov3.lvd1689m) es un ViT-S+/16 de 12 bloques, anchura 384, 6 cabezas de atención, activación SwiGLU, 4 tokens de registro y RoPE axial 2D, entrenado con el objetivo de autoaprendizaje DINOv3 para extraer representaciones visuales densas y de alta calidad sin supervisión.

Este paquete no contiene los pesos: es un bundle de código (Apache-2.0) que implementa el modelo en TTNN y lo sirve a través de una API HTTP compatible con el formato de embeddings de OpenAI. La relevancia radica en que demuestra la inferencia de un encoder de visión moderno sobre hardware Tenstorrent (alternativa a GPU de NVIDIA), con métricas de fidelidad numérica frente a la referencia en CPU y cifras de rendimiento medidas (hasta 977 imágenes por segundo por HTTP con peticiones concurrentes).

El modelo está pensado exclusivamente para extracción de características de imagen: no procesa texto ni genera lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-S+/16), 12 bloques, anchura 384, 6 cabezas, SwiGLU, 4 tokens de registro, RoPE axial 2D |
| Parametros totales | no disponible (pesos fp32 de 0,11 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen; resolución por defecto 224 px, 512 px validada para la variante L) |
| Tipos de cuantizacion | bf16 (modo accurate), bfp8 (modo fast); pesos de referencia en fp32 |
| Idiomas soportados | no aplica (modelo de imagen, sin entrada de texto) |
| Licencia | Pesos: DINOv3 License (Meta); código del bundle: Apache-2.0 |
| Formato de pesos | safetensors (fp32, 0,11 GB, descargados desde timm en el primer arranque) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeño-plus con parche de 16x16, 12 bloques transformer, dimensión de embedding 384 y 6 cabezas de atención. Incorpora SwiGLU en el bloque MLP, 4 tokens de registro (register tokens) y codificación posicional rotatoria axial 2D (RoPE). El entrenamiento original corresponde al paradigma DINOv3 de Meta AI, un método de autoaprendizaje sin etiquetas que produce representaciones visuales densas de alta calidad; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO (no aplicables a un encoder de visión).

La innovación técnica de este paquete es la implementación completa del encoder en TTNN 0.84.0 para un chip Blackhole. El modo `accurate` (por defecto) usa pesos bf16, matmuls de atención en HiFi4, matmuls de MLP en HiFi3, flujo residual en fp32 (necesario porque DINOv3 presenta un valor atípico de ~1,6e5 en un token de registro), LayerScale plegado en los pesos, GELU fusionada de forma exacta y RoPE en HiFi2. El modo `fast` usa pesos bfp8, HiFi2 y residual bf16, con una caída en la puerta kNN. El servidor expone una API HTTP con micro-batching de imágenes concurrentes y pooling configurable (`pooled`, `cls`, `mean`, `patch`).

## Capacidades

- Extracción de embeddings de imagen: devuelve vectores por imagen (pooling `pooled` por defecto, `cls`, `mean`) o un vector por parche (`patch`).
- Normalización opcional de los embeddings (`normalize: true`).
- Procesamiento por lotes (buckets de batch 1 y 32 a 224 px) con micro-batching de peticiones concurrentes.
- Entrada de imágenes por data URL, base64 o URL HTTP(S).
- API compatible con el formato de embeddings de OpenAI (`POST /v1/embeddings`, `GET /v1/models`, `GET /health`).
- No soporta texto: las entradas de texto devuelven HTTP 400.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica).

## Casos de uso

- Búsqueda visual y recuperación por similitud: los embeddings normalizados permiten indexar catálogos de imágenes y recuperar las más cercanas mediante kNN o búsqueda vectorial, con la puerta kNN validada (15/16 coincidencias top-5 frente a la referencia).
- Clasificación de imágenes por vecino más cercano: usando los embeddings CLS o mean-pooled como características para un clasificador ligero (kNN, regresión logística), sin necesidad de reentrenar el encoder.
- Deduplicación y detección de imágenes casi idénticas en pipelines de datos: la alta fidelidad numérica (coseno CLS ≥ 0,9997) garantiza que las distancias coincidan con las de la referencia en CPU.
- Segmentación densa y tareas por parche: el pooling `patch` devuelve un vector por parche, útil para segmentación semántica, detección de cambios o etiquetado denso.
- Servicio de embeddings en producción sobre hardware Tenstorrent: el bundle expone una API HTTP con hasta 977 img/s con peticiones concurrentes, adecuado para pipelines que quieran evitar GPU de NVIDIA.
- Filtrado y curación de datasets de visión: procesar grandes volúmenes de imágenes (2520 img/s en dispositivo a batch 32) para clustering, selección de muestras representativas o detección de outliers.
- Prototipado de sistemas de recomendación visual: embeddings de producto para similitud entre artículos en catálogos de comercio electrónico.

## Benchmarks y rendimiento

Fidelidad numérica frente a la referencia timm `vit_small_plus_patch16_dinov3` en fp32 sobre CPU (16 fotos reales, resolución 224 px, batch 16, modo accurate):

| Metrica | Valor | Puerta |
|---|---|---|
| Coseno CLS mínimo | 0,99971 | ≥ 0,99 |
| PCC de tokens de parche mínimo | 0,9995 | ≥ 0,98 |
| Coseno mean-pooled mínimo | 0,9998 | ≥ 0,99 |
| kNN top-5 idéntico | 15/16 | ≥ 90% |
| Resultado de puertas | pass | — |

Rendimiento medido en un chip Blackhole:

| Escenario | img/s |
|---|---|
| Dispositivo, 224 px, batch 32, accurate (activaciones en L1) | 2520,3 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, una a una | 581,7 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, 4 en vuelo | 977,6 |
| HTTP, 224 px, accurate, 32 peticiones concurrentes de 1 imagen | 437,9 |
| Referencia CPU fp32 (timm, 8 hilos), 224 px | 39,13 |

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (validado en un chip de un QuietBox 2; el p150 usa el mismo chip).
- SFPI ≥ 8.4.0 en el host (`/opt/tenstorrent/sfpi`); un QuietBox 2 de fábrica trae 7.83.0, por lo que hay que instalar SFPI 8.4.0 o indicar `TT_MODEL_SFPI_DIR` con un árbol 8.4.0.
- TTNN 0.84.0 (instalado desde PyPI por `install.sh` en un venv con uv).
- Conexión de red en el primer arranque para descargar los pesos (0,11 GB, safetensors fp32) desde `timm/vit_small_plus_patch16_dinov3.lvd1689m`, salvo que `HF_HOME` ya los tenga.
- No cabe en GPU de consumo: el despliegue es específico para Tenstorrent Blackhole; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Despliegue mediante `tt serve`, `tt-model serve` o los scripts `install.sh` y `run.sh`; el servidor escucha en el puerto 8000 y `/health` devuelve 200 tras carga, calentamiento y trazado.
- Variables de entorno relevantes: `TT_VISIBLE_DEVICES`, `DINOV3_RES` (224 por defecto), `DINOV3_PRECISION` (`accurate`/`fast`), `DINOV3_BATCH_BUCKETS` (1,32), `DINOV3_L1`, `DINOV3_SHARDED_BUCKETS`, `DINOV3_BATCH_WAIT_MS` (5), `DINOV3_TRACE` (1), `DINOV3_DECODE_THREADS` (8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-S+/16 (este bundle, Tenstorrent) | 0,11 GB en fp32 | Imagen 224 px (512 px validada para L) | 2520 img/s en dispositivo; coseno CLS 0,99971 frente a referencia | DINOv3 License (pesos) + Apache-2.0 (código) | Hugging Face, requiere chip Blackhole |
| timm/vit_small_plus_patch16_dinov3.lvd1689m (referencia) | 0,11 GB en fp32 | Imagen 224 px | 39,13 img/s en CPU fp32 (8 hilos) | DINOv3 License | Hugging Face, ejecutable en CPU/GPU |
| DINOv2 ViT-S/14 | no disponible en la información | Imagen | no disponible | Apache-2.0 (según información pública de Meta; no verificada aquí) | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks comparativos con otros encoders (CLIP, SigLIP, DINOv2) sobre tareas estándar como ImageNet lineal o segmentación.

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: cualquier entrada de texto devuelve HTTP 400.
- Los pesos no están incluidos en el bundle; se descargan desde timm en el primer arranque y su uso implica aceptar la DINOv3 License de Meta, cuyos términos comerciales deben revisarse antes de un despliegue en producción.
- Requiere hardware Tenstorrent Blackhole y SFPI ≥ 8.4.0; no es ejecutable en GPU de consumo ni en CPU sin adaptar el código.
- El modo `fast` reduce la fidelidad: el coseno CLS baja a ~0,999 y la puerta kNN cae a 13/16 en la variante L; para aplicaciones sensibles a la similitud se recomienda `accurate`.
- El modo `accurate` necesita flujo residual en fp32 por un valor atípico de ~1,6e5 en un token de registro; simplificar la precisión puede degradar la salida.
- No se han publicado datos sobre sesgos del modelo ni sobre el dataset de entrenamiento en la información disponible.
- No hay datos de benchmarks estándar (ImageNet, ADE20K) en la información proporcionada.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.
- La resolución por defecto es 224 px; el soporte de 512 px solo se ha validado para la variante L, no para esta S+.

## Enlaces

- Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vits16plus-qb2-metal
- Modelo base en timm: https://huggingface.co/timm/vit_small_plus_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Repositorio tt-metal (referencia de código): https://github.com/tenstorrent/tt-metal
- Repositorio timm (referencia de código): https://github.com/huggingface/pytorch-image-models
