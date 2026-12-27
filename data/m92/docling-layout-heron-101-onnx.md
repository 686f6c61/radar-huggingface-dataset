# m92/docling-layout-heron-101-onnx

## Resumen

`m92/docling-layout-heron-101-onnx` es una exportación a ONNX FP32 del modelo de detección de layout documental `docling-project/docling-layout-heron-101`, basado en RT-DETRv2 con backbone ResNet-101 y 76,4 millones de parámetros. Lo publica el usuario `m92` y su función es localizar y clasificar regiones estructurales en páginas de documento (texto, tablas, títulos, listas, cabeceras, formularios, etc.) sobre 17 etiquetas canónicas de Docling.

El problema que resuelve es doble: por un lado, permite ejecutar el detector de layout de Docling sin depender de PyTorch, usando únicamente ONNX Runtime; por otro, integra en un único grafo `model.onnx` de 292,6 MB tanto el detector feed-forward como el post-procesado top-300 con pérdida focal. La exportación declara paridad prácticamente exacta con el modelo original sobre 29 PDFs de prueba (IoU medio de 0,999994) y una aceleración de 4,38× en inferencia con `batch=1` en CPU.

Es relevante ahora porque los pipelines de extracción documental (PDF a Markdown, RAG sobre documentos, digitalización de formularios) necesitan componentes de layout ligeros y desplegables en entornos sin GPU ni stack de PyTorch. La licencia Apache 2.0 y un contrato de entrada/salida compatible con `OnnxRuntimeObjectDetectionEngine` lo hacen apto para integración directa en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-101 (`RTDetrV2ForObjectDetection`) |
| Parametros totales | 76,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 640 × 640 RGB) |
| Tipos de cuantizacion | solo FP32 (sin calibración ni cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX FP32 (opset 17), fichero `model.onnx` de 292,6 MB |
| Clases | 17 etiquetas de layout de Docling (`id2label` en `config.json`) |
| Entrada | `images` float32 `[batch, 3, 640, 640]` y `orig_target_sizes` int64 `[batch, 2]` |
| Salida | `labels` int64 `[batch, 300]`, `boxes` float32 `[batch, 300, 4]`, `scores` float32 `[batch, 300]` |
| Batch dinámico | verificado para `batch=1` y `batch=4` |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El detector subyacente es RT-DETRv2, un transformer de detección en tiempo real con decodificador DETR y backbone ResNet-101. La exportación conserva el grafo completo y añade el post-procesado top-300 con pérdida focal dentro del propio `model.onnx`, de modo que las salidas ya vienen ordenadas por puntuación descendente y en coordenadas de la imagen original gracias a `orig_target_sizes`.

La exportación se hizo desde `docling-project/docling-layout-heron-101` en el commit `2e4993cf6bb211112084a2f80938f26138008917`, con el tensor `model.safetensors` de checksum SHA-256 que comienza por `c11fe1df2087f29c`. No se usaron datos de calibración ni cuantización: es FP32 puro con opset 17. El preprocesado redimensiona bilinealmente a 640 × 640, aplica `do_rescale: true` (división por 255) y `do_normalize: false`. Detalle importante: `orig_target_sizes` espera el orden `[width, height]`, a diferencia de `post_process_object_detection` de Hugging Face, que usa `[height, width]`. No se dispone de información sobre el conjunto de datos, número de tokens, composición del dataset ni fases de entrenamiento o ajuste del modelo upstream.

## Capacidades

- Detección de objetos de layout documental en 17 clases: `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, `document_index`, `code`, `checkbox_selected`, `checkbox_unselected`, `form`, `key_value_region`.
- Salida de hasta 300 detecciones por imagen con etiqueta, caja delimitadora en píxeles de la imagen original y puntuación de confianza sigmoide (pérdida focal).
- Ejecución sin PyTorch mediante ONNX Runtime (`CPUExecutionProvider` y otros proveedores de ORT).
- Batch dinámico, verificado para `batch=1` y `batch=4`.
- Compatible con `OnnxRuntimeObjectDetectionEngine` de Docling, con contrato de entrada y salida coincidente.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas ni tool calling: es un detector puramente visual.
- No se declara soporte multilingüe (es un modelo de visión; los idiomas no aplican o no están disponibles en la información).

## Casos de uso

- Extracción de estructura PDF a Markdown en pipelines de Docling: el modelo identifica títulos, párrafos, listas, tablas y figuras antes de la conversión, permitiendo que el conversor reconstruya el orden de lectura y aplique el serializador adecuado a cada bloque.
- Despliegue en servidores sin GPU: al estar en ONNX FP32 y funcionar con `CPUExecutionProvider` en 1,87 s por página con 4 hilos, encaja en servicios de ingestión documental que no tienen acceso a aceleradores.
- Indexación para RAG sobre documentos: la detección de `section_header`, `title`, `table` y `caption` permite trocear el contenido en fragmentos semánticamente coherentes antes de generar embeddings, en lugar de cortar por número de caracteres.
- Digitalización de formularios y documentos administrativos: las clases `form`, `checkbox_selected`, `checkbox_unselected` y `key_value_region` permiten localizar casillas y pares clave-valor para su posterior OCR u verificación.
- Detección de tablas y figuras para análisis científico: las clases `table`, `picture`, `formula` y `caption` aíslan regiones que después se envían a modelos especializados de reconocimiento de tablas o descripción de imágenes.
- Priorización y enrutado de documentos: clasificar la estructura de una página (presencia de `table`, `document_index`, `code`, etc.) para decidir qué pipeline procesar, por ejemplo enviar páginas con tablas a un extractor tabular y las de texto plano al OCR estándar.
- Aplicaciones de accesibilidad o reflow: extraer las cajas y etiquetas de cada región para reordenar el contenido de un PDF en una vista móvil o en audio, aprovechando que las coordenadas se devuelven en píxeles de la imagen original.

## Benchmarks y rendimiento

Evaluación de paridad entre PyTorch y ONNX declarada por el autor sobre los 29 PDFs de `docling/tests/data/pdf` (primera página de cada uno), en CPU con 4 hilos y `ORT_ENABLE_ALL`:

| Metrica | Resultado |
|---|---|
| Coincidencia de número de detecciones (`thr=0.3`) | 29/29 |
| Coincidencia de número de detecciones (`thr=0.5`) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (`thr=0.3`) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (`thr=0.5`) | 29/29 |
| IoU medio (`thr=0.3`) | 0,999994 |
| Diferencia máxima absoluta de puntuación (`thr=0.3`) | 1,963e-04 |
| Diferencia máxima de caja (`thr=0.3`) | 0,0057 px |
| Diferencia máxima absoluta de puntuación (300 queries) | 7,190e-04 |
| Latencia `batch=1` (PyTorch a ONNX) | 8192,4 ms a 1872,2 ms (4,38×) |
| Latencia `batch=4` (PyTorch a ONNX) | 27516,5 ms a 6649,6 ms (4,14×) |

No se han publicado resultados de benchmarks estándar (mAP, mIoU sobre datasets externos) en la información disponible. Las diferencias de caja en el top-300 pueden reflejar intercambios de orden entre consultas de baja puntuación por empates en precisión FP32, según indica el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 76,4 M de parámetros en FP32 y un grafo ONNX de 292,6 MB, el consumo de memoria es del orden de unos pocos cientos de MB más las activaciones de una imagen de 640 × 640.
- GPU recomendadas: no disponibles en la documentación. El autor solo reporta cifras en CPU con 4 hilos y `ORT_ENABLE_ALL`.
- Cabida en GPU de consumo: previsiblemente cualquier GPU con 1-2 GB de memoria, aunque no hay medición publicada que lo confirme.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (verificado en el README) y otros proveedores de ORT no documentados; integración con Docling mediante `OnnxRuntimeObjectDetectionEngine`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput: 1872,2 ms por página con `batch=1` y 6649,6 ms con `batch=4` en CPU de 4 hilos. No se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Entrada | Formato | Licencia |
|---|---|---|---|---|---|
| `m92/docling-layout-heron-101-onnx` | 76,4 M | RT-DETRv2 ResNet-101 | 640 × 640 | ONNX FP32 | Apache 2.0 |
| `docling-project/docling-layout-heron-101` | 76,4 M | RT-DETRv2 ResNet-101 | 640 × 640 | safetensors (PyTorch) | Apache 2.0 |
| `docling-layout-heron` (otras variantes de Heron del proyecto Docling) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros detectores de layout (por ejemplo, modelos de DocLayNet) no está disponible en la información proporcionada. Los datos sobre las demás variantes de la familia Heron y sus diferencias de backbone o de tamaño no se detallan en la model card.

## Limitaciones y advertencias

- Modelo exclusivamente de detección de regiones: no genera texto, no responde a instrucciones y no tiene capacidades de razonamiento ni de tool calling.
- Solo se ofrece FP32: no hay versiones cuantizadas (INT8, FP16) publicadas en el repositorio, lo que limita la reducción de huella y el rendimiento si no existen otras fuentes.
- Orden de `orig_target_sizes` distinto al de Hugging Face: espera `[width, height]`, no `[height, width]`. Reutilizar código de post-procesado estándar de transformers puede producir cajas erróneas o desalineadas.
- Preprocesado específico: redimensión bilineal a 640 × 640, reescalado a [0, 1] pero sin normalización (`do_normalize: false`). Aplicar normalización estándar de ImageNet degradaría las detecciones.
- Latencia moderada en CPU: 1,87 s por página en 4 hilos. Para volúmenes grandes de documentos conviene validar throughput en el hardware objetivo o disponer de un proveedor de ejecución acelerado.
- Sin datos de evaluación externa: los únicos números publicados son de paridad con el modelo PyTorch, no de precisión sobre DocLayNet u otros datasets, por lo que la calidad real de detección debe validarse en el dominio de aplicación.
- Sesgos y alucinaciones: no hay información específica sobre sesgos del modelo. Al ser un detector, el riesgo de "alucinación" equivale al de falsos positivos con puntuaciones bajas; el post-procesado top-300 siempre devuelve 300 consultas, por lo que es necesario aplicar un umbral (0,3 o 0,5 en los ejemplos del autor).
- No se declaran idiomas soportados ni limitaciones de idioma; el rendimiento puede depender de la tipografía y del idioma del documento, aunque no hay datos al respecto.
- Licencia Apache 2.0: permite uso comercial, pero las etiquetas y convenciones provienen de Docling y podrían requerir coherencia con la versión de Docling utilizada.
- Repositorio recién creado y sin descargas ni likes: no hay validación comunitaria ni soporte de terceros confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m92/docling-layout-heron-101-onnx
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron-101
- Commit upstream: `2e4993cf6bb211112084a2f80938f26138008917`
- Artículo referenciado (arXiv): https://arxiv.org/abs/2509.11720
- Informe de paridad citado en el repositorio: `parity_report.json`
- Scripts de exportación y verificación citados: `export_layout_onnx.py`, `verify_parity.py`, `inference_example.py`
