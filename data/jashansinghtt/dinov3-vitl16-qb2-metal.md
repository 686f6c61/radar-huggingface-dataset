# jashansinghTT/dinov3-vitl16-qb2-metal

## Resumen
`jashansinghTT/dinov3-vitl16-qb2-metal` es un paquete de despliegue (bundle) que ejecuta el codificador de imágenes DINOv3 ViT-L/16 de Meta sobre una única chip Tenstorrent Blackhole mediante TTNN 0.84.0 y lo sirve con una API HTTP compatible con el endpoint de embeddings de OpenAI. No es un modelo entrenado por el autor: los pesos son los de `timm/vit_large_patch16_dinov3.lvd1689m`, la copia sin gating de los pesos originales de Meta, y el aporte del repositorio es la implementación TTNN (código Apache-2.0) y el empaquetado para servir el modelo en hardware Tenstorrent.

El modelo subyacente es un Vision Transformer de 24 bloques, anchura 1024 y 16 cabezas de atención, con MLP GELU, 4 tokens de registro y RoPE axial 2D. El bundle está orientado a extracción de características de imagen (embeddings CLS, media de tokens de parche o vectores por parche) y no acepta entradas de texto. Resulta relevante para quien necesite inferencia de un encoder visual de referencia fuera de GPU, con un throughput medido de 416 img/s en dispositivo a 224 px (batch 10) y 227,5 img/s por HTTP con peticiones de 32 imágenes.

La licencia de los pesos es la DINOv3 License de Meta, que no se distribuye dentro del bundle (el servidor los descarga en el primer arranque), mientras que el código del repositorio es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16) con 24 bloques, anchura 1024, 16 cabezas, MLP GELU, 4 tokens de registro y RoPE axial 2D |
| Parametros totales | no disponible (el bundle declara pesos de 1,21 GB en safetensors fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución validada de 224 px y 512 px) |
| Tipos de cuantizacion | Precisión de ejecución en TTNN: `accurate` (pesos bf16, matmuls de atención HiFi4, matmuls MLP HiFi3, flujo residual fp32) y `fast` (pesos bfp8, HiFi2, residual bf16) |
| Idiomas soportados | no disponible (modelo exclusivamente de imagen; las entradas de texto devuelven HTTP 400) |
| Licencia | Pesos: DINOv3 License (Meta). Código del bundle: Apache-2.0 |
| Formato de pesos | safetensors fp32 (descargados desde `timm/vit_large_patch16_dinov3.lvd1689m`, revisión `30c1109559f65dea34316b0d4842d35c5771fe11`) |

## Arquitectura y entrenamiento
La arquitectura es la de DINOv3 ViT-L/16 de Meta: transformer de visión con 24 bloques, dimensión de modelo 1024, 16 cabezas de atención, MLP con activación GELU, 4 tokens de registro y RoPE axial 2D. La implementación del bundle (`extra_code/dinov3_tt/`) es una única implementación TTNN dirigida por configuración que cubre toda la familia DINOv3; este paquete sirve la variante L. El código se adapta de tt-metal v0.84.0 (bloque DINOv2 de OpenVLA y atención de visión de Pixtral) y de timm 1.0.32 (`eva.py`, tabla RoPE de DINOv3), según `PROVENANCE.json`.

No se proporcionan en la información disponible datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF o DPO), ya que el repositorio no entrena el modelo, sino que lo reempaqueta para ejecución. Como innovaciones técnicas del despliegue destacan: LayerScale plegado en los pesos, GELU fusionado de forma exacta, RoPE a HiFi2, flujo residual en fp32 para absorber un valor atípico de aproximadamente 1,6e5 en uno de los tokens de registro, activaciones de bloque en L1 cuando caben, micro-batching de imágenes de peticiones concurrentes y trazado (trace) de la ejecución en dispositivo.

## Capacidades
- Extracción de características de imagen: embeddings por imagen (token CLS tras la normalización final, o media de los tokens de parche) y vectores por parche.
- Pooling configurable por petición: `pooled` (por defecto, CLS), `cls`, `mean` y `patch`.
- Normalización opcional de los embeddings (`normalize: true`).
- Procesamiento por lotes: micro-batching de imágenes concurrentes y peticiones con múltiples imágenes.
- Servidor HTTP con API de embeddings estilo OpenAI: `POST /v1/embeddings`, `GET /v1/models` y `GET /health`.
- Resoluciones validadas de 224 px y 512 px.
- No soporta entrada de texto: devuelve HTTP 400 ante texto, por ser un modelo solo de imagen.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni audio.

## Casos de uso
- Búsqueda visual y recuperación de imágenes por similitud: los embeddings CLS normalizados permiten indexar un catálogo y recuperar vecinos cercanos; el rendimiento medido de 227,5 img/s por HTTP con peticiones de 32 imágenes hace viable indexar lotes grandes en una sola chip.
- Deduplicación y agrupación de imágenes en pipelines de datos: la salida `patch` o `mean` permite comparar imágenes por distancia coseno para detectar duplicados o casi duplicados en un corpus antes de entrenar.
- Clasificación y etiquetado con cabezas ligeras: usar los embeddings congelados como entrada de un clasificador lineal o kNN, evitando reentrenar el encoder; el propio bundle reporta una métrica de vecinos más cercanos top-5 como puerta de calidad.
- Control de calidad en visión industrial: extraer embeddings de imágenes de producto a 224 px o 512 px y detectar desviaciones respecto a una referencia mediante distancia en el espacio de características.
- Preprocesado para sistemas de visión aumentada: servir el encoder en la misma red que un servidor de inferencia posterior, aprovechando la API HTTP compatible con OpenAI para integrarlo sin cambiar el cliente.
- Segmentación y tareas densas basadas en parches: la opción `patch` devuelve un vector por parche, útil para clasificación densa o para alimentar cabezas de segmentación sobre las características del ViT-L/16.
- Evaluación de hardware Tenstorrent: el bundle sirve como referencia reproducible para medir latencia y throughput de un encoder visual en Blackhole con TTNN 0.84.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, ImageNet, etc.) en la información disponible. El autor sí publica una tabla de precisión numérica frente a la implementación de referencia de timm en fp32 sobre CPU, con 16 fotos reales, y una tabla de throughput:

| Resolución | Batch | Precisión | CLS cos min | Patch PCC min | Mean cos min | kNN top-5 | Puertas |
|---|---|---|---|---|---|---|---|
| 224 | 10 | accurate (MLP HiFi3), activaciones en L1, tal como se sirve | 0,99988 | 0,9979 | 0,99994 | 15/16 | pasa |
| 512 | 2 | accurate (MLP HiFi3), activaciones en L1, tal como se sirve | 0,99981 | 0,9998 | 0,99994 | 15/16 | pasa |

Puertas declaradas: PCC y coseno de CLS >= 0,99, PCC de tokens de parche >= 0,98, coseno de la media >= 0,99, top-5 de vecinos más cercanos idéntico para >= 90 % de las imágenes y PCC por bloque >= 0,999. En modo `fast`, el coseno de CLS se mantiene en torno a 0,999 pero la puerta de kNN baja a 13/16 en la variante L.

| Escenario | img/s |
|---|---|
| Dispositivo, 224 px, batch 10, accurate / fast | 416,3 / 475,8 |
| Dispositivo, 224 px, batch 1, accurate | 119,1 |
| Dispositivo, 512 px, batch 2, accurate / fast | 59,3 / 65,9 |
| Dispositivo, 512 px, batch 1, accurate | 49,7 |
| HTTP, 224 px, accurate, peticiones de 32 imágenes, una a la vez | 227,5 |

## Requisitos de hardware
- Una única chip Tenstorrent Blackhole; validado en una chip de un QuietBox 2 y en una p150, que monta la misma chip.
- SFPI >= 8.4.0 en el host (`/opt/tenstorrent/sfpi`): ttnn 0.84.0 declara SFPI 8.4.0 y sus kernels no compilan con una versión anterior. Un QuietBox 2 de fábrica trae 7.83.0, que es demasiado antigua; hay que instalar SFPI 8.4.0 antes de `tt-model pull`, o bien apuntar `TT_MODEL_SFPI_DIR` a un árbol de SFPI 8.4.0.
- Red en el primer arranque para descargar los pesos (1,21 GB en safetensors fp32), salvo que `HF_HOME` ya los contenga.
- No aplica VRAM de GPU: el despliegue es sobre acelerador Tenstorrent, no sobre CUDA. No se indica si el bundle puede ejecutarse en GPU o CPU.
- Despliegue: `tt serve jashansinghTT/dinov3-vitl16-qb2-metal` (instala en el primer uso y sirve en el puerto 8000), `tt-model serve` sin la CLI `tt`, o `./install.sh` y `./run.sh --port 8000`. El entorno se crea con `uv` y ttnn==0.84.0 fijado por `constraints.txt`.
- Variables de entorno relevantes: `TT_VISIBLE_DEVICES`, `DINOV3_VARIANT`, `DINOV3_RES` (224 por defecto; 512 también validado), `DINOV3_PRECISION` (`accurate` por defecto; `fast` da aproximadamente 1,15x de throughput en L/16), `DINOV3_BATCH_BUCKETS` (1 y 10 para esta variante a 224 px), `DINOV3_L1`, `DINOV3_SHARDED_BUCKETS` (vacío por defecto; el encoder con bloques shardeados midió más lento), `DINOV3_BATCH_WAIT_MS` (5), `DINOV3_TRACE` (1) y `DINOV3_DECODE_THREADS` (8).
- Latencia y throughput: los valores de la tabla de rendimiento anterior; el estado `/health` devuelve 200 tras carga, calentamiento y trazado, y 503 antes.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de terceros para comparar este bundle con otras implementaciones de DINOv3 (por ejemplo, la referencia de timm en CPU o GPU) más allá de la comparación de precisión numérica publicada por el autor. La única alternativa de la misma categoría descrita en la información es la implementación de timm `vit_large_patch16_dinov3.lvd1689m` en fp32 sobre CPU, que se usa como referencia de exactitud y no como comparación de rendimiento.

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov3-vitl16-qb2-metal (este bundle) | no disponible (pesos de 1,21 GB en fp32) | 224 y 512 px | 416,3 img/s en dispositivo a 224 px, batch 10 | Pesos DINOv3 License; código Apache-2.0 | Hugging Face, requiere chip Blackhole y TTNN 0.84.0 |
| timm/vit_large_patch16_dinov3.lvd1689m (referencia) | no disponible | 224 y 512 px | no disponible (referencia en CPU fp32) | DINOv3 License | Hugging Face / timm |

## Limitaciones y advertencias
- Modelo solo de imagen: cualquier entrada de texto devuelve HTTP 400.
- Precisión dependiente del modo: `fast` reduce la puerta de kNN top-5 a 13/16 en la variante L, por lo que no es adecuado si se necesita equivalencia estricta con la referencia.
- El flujo residual en fp32 es necesario por un valor atípico de aproximadamente 1,6e5 en un token de registro; cambiar la precisión sin validar puede degradar la salida.
- Requisito estricto de SFPI >= 8.4.0: un QuietBox 2 de fábrica (SFPI 7.83.0) no funciona sin actualizar o sin `TT_MODEL_SFPI_DIR`.
- Los pesos no se incluyen en el bundle y se descargan en el primer arranque; su uso implica aceptar la DINOv3 License de Meta, cuyos términos de uso comercial deben revisarse en el enlace de licencia.
- No se declaran sesgos conocidos ni tasas de alucinación en la información disponible; al ser un encoder de características, no genera texto y el riesgo de alucinación no aplica del mismo modo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es Meta: la validación se limita a 16 fotos reales y a una única chip.
- El modo con bloques shardeados (`DINOV3_SHARDED_BUCKETS`) midió más lento, por lo que no se recomienda para rendimiento.
- No se documenta soporte multilingüe ni otras tareas distintas de la extracción de características.

## Enlaces
- Hugging Face: https://huggingface.co/jashansinghTT/dinov3-vitl16-qb2-metal
- Modelo base en timm: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
