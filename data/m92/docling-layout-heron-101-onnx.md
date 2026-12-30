# m92/docling-layout-heron-101-onnx

## Resumen

`m92/docling-layout-heron-101-onnx` es una exportación a ONNX en precisión FP32 del modelo de detección de layout documental `docling-project/docling-layout-heron-101`, publicado por el usuario m92 el 26 de diciembre de 2026. El modelo original emplea la arquitectura RT-DETRv2 con backbone ResNet-101 y 76,4 millones de parámetros, y está entrenado para localizar y clasificar 17 tipos de regiones en páginas de documentos (texto, tablas, títulos, figuras, encabezados, pies de página, fórmulas, código, casillas, etc.).

La relevancia de esta variante radica en que elimina la dependencia de PyTorch en tiempo de inferencia: todo el detector, incluido el post-procesado top-300 con pérdida focal, se empaqueta en un único `model.onnx` de 292,6 MB (opset 17, eje de lote dinámico) que se integra directamente en `OnnxRuntimeObjectDetectionEngine` de Docling. El autor reporta una aceleración de 4,38× frente a PyTorch en CPU (1872,22 ms frente a 8192,43 ms por página con lote 1 y 4 hilos) con paridad prácticamente exacta en 29 de 29 PDFs de prueba.

El modelo está pensado para pipelines de análisis de documentos (Docling y equivalentes) que necesitan detectar estructura de página antes de aplicar OCR o extracción de contenido, con licencia Apache 2.0 y sin datos de calibración ni cuantización: es una conversión pura de FP32.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (ResNet-101), `RTDetrV2ForObjectDetection` |
| Parametros totales | 76,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 640 × 640 RGB) |
| Tipos de cuantizacion | FP32 (sin cuantización; no se usó calibración) |
| Idiomas soportados | no disponible (modelo visual independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo `model.onnx` de 292,6 MB; repo de 0,3 GB |

Datos adicionales de la ficha del modelo: 17 clases canónicas de layout de Docling, post-procesado top-300 con pérdida focal incluido en el grafo, eje de lote dinámico verificado para lote 1 y lote 4.

Contrato de entrada y salida ONNX:

| Tensor | Dtype | Forma | Notas |
|---|---|---|---|
| `images` | float32 | `[batch, 3, 640, 640]` | RGB redimensionado bilinealmente, reescalado por 1/255 |
| `orig_target_sizes` | int64 | `[batch, 2]` | `[ancho, alto]` originales (orden compatible con Docling) |
| `labels` | int64 | `[batch, 300]` | Índice de clase 0..16 |
| `boxes` | float32 | `[batch, 300, 4]` | `[x1, y1, x2, y2]` en píxeles de la imagen original |
| `scores` | float32 | `[batch, 300]` | Confidencias sigmoideas ordenadas de forma descendente |

Etiquetas de clase (`id2label`): 0 `caption`, 1 `footnote`, 2 `formula`, 3 `list_item`, 4 `page_footer`, 5 `page_header`, 6 `picture`, 7 `section_header`, 8 `table`, 9 `text`, 10 `title`, 11 `document_index`, 12 `code`, 13 `checkbox_selected`, 14 `checkbox_unselected`, 15 `form`, 16 `key_value_region`.

## Arquitectura y entrenamiento

El modelo subyacente es un detector de objetos de la familia RT-DETR v2 con backbone ResNet-101 y cabeza de detección de consultas de 300 elementos. La exportación mantiene el grafo de alimentación completa del detector más el post-procesado de selección top-300 con puntuaciones sigmoideas de pérdida focal, de modo que la salida ya viene filtrada y ordenada por confianza. Se exportó desde el commit `2e4993cf6bb2` del modelo upstream `docling-project/docling-layout-heron-101` (SHA-256 de `model.safetensors`: `c11fe1df2087f29c...`), con opset 17 y sin cuantización ni datos de calibración.

No se dispone en la información proporcionada de detalles del corpus de entrenamiento del modelo original (número de páginas, composición del dataset, uso de RLHF o ajuste posterior), ni de innovaciones de entrenamiento más allá de la arquitectura RT-DETRv2 y la pérdida focal mencionada en la documentación del export. La preconfiguración de imagen conserva `do_rescale: true` y `do_normalize: false` del modelo upstream, por lo que `AutoImageProcessor` genera exactamente el tensor `float32` esperado por `model.onnx`.

## Capacidades

- Detección de 17 clases de regiones de layout documental: texto, títulos, encabezados de sección, tablas, figuras, pies de página, listas, fórmulas, código, índice, formularios, casillas marcadas y sin marcar, notas al pie y regiones clave-valor.
- Localización de cajas delimitadoras en coordenadas de la imagen original (`orig_target_sizes`), lista para recortes posteriores.
- Procesamiento por lotes dinámico, verificado para lotes de 1 y 4 páginas.
- Inferencia sin PyTorch: ejecutable únicamente con ONNX Runtime (CPU).
- Integración directa con Docling (`OnnxRuntimeObjectDetectionEngine`) como etapa de análisis de layout.
- Salida determinista ordenada por confianza con umbral configurable (por ejemplo, 0,3 o 0,5).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, tool calling, agentes ni traducción. El identificador del documento no corresponde al "Heron" del fabricante francés; es un detector visual.

## Casos de uso

- Digitalización de archivos PDF en masa: el modelo detecta regiones de texto, tablas y figuras en cada página antes de aplicar OCR o extracción de contenido, sirviendo como etapa de segmentación en un pipeline Docling. Su coste de 1,87 s por página en CPU permite procesar lotes grandes sin GPU.
- Extracción de tablas y figuras para informes financieros: al detectar la región `table` o `picture` con cajas precisas, el pipeline puede recortar y aplicar después un modelo de reconocimiento de tablas o un extractor de imágenes para generar activos estructurados.
- Indexación semántica de documentos regulatorios: los encabezados (`section_header`, `title`) y el índice (`document_index`) permiten reconstruir la jerarquía del documento y segmentar por sección antes de pasar los textos a un modelo de embeddings.
- Procesamiento de formularios y encuestas: las clases `form`, `checkbox_selected`, `checkbox_unselected` y `key_value_region` permiten identificar campos y valores en formularios escaneados, alimentando un motor de extracción de datos estructurados.
- Análisis de artículos académicos: las clases `formula`, `caption`, `footnote` y `section_header` ayudan a separar ecuaciones, pies de figura y citas del cuerpo del texto, lo que resulta útil antes de aplicar un modelo de comprensión de documentos científicos.
- Despliegue en entornos sin PyTorch o de recursos limitados: el paquete ONNX de 292,6 MB y el uso exclusivo de ONNX Runtime permiten integrar el detector en contenedores ligeros, servicios en CPU o pipelines CI/CD de QA de documentos sin instalar el stack de PyTorch.
- Validación automática de maquetación: comparar las regiones detectadas con la estructura esperada de una plantilla para detectar desbordamientos, regiones vacías o páginas mal compuestas en un flujo editorial.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a paridad funcional y latencia en CPU (4 hilos, `ORT_ENABLE_ALL`) sobre los 29 PDFs de `docling/tests/data/pdf` (primera página de cada PDF), comparando PyTorch frente a ONNX:

| Metrica | Resultado |
|---|---|
| Coincidencia de recuento de detecciones (`thr=0.3`) | 29/29 |
| Coincidencia de recuento de detecciones (`thr=0.5`) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (`thr=0.3`) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (`thr=0.5`) | 29/29 |
| IoU medio (`thr=0.3`) | 0,999994 |
| Diferencia máxima absoluta de puntuación (`thr=0.3`) | 1,963e-04 |
| Diferencia máxima de caja (`thr=0.3`) | 0,0057 px |
| Diferencia máxima absoluta de puntuación (300 consultas) | 7,190e-04 |
| Latencia `batch=1` (PyTorch → ONNX) | 8192,4 ms → 1872,2 ms (4,38×) |
| Latencia `batch=4` (PyTorch → ONNX) | 27516,5 ms → 6649,6 ms (4,14×) |

No se han publicado resultados de benchmarks estándar de detección de layout (por ejemplo, mAP sobre DocLayNet o PubLayNet) en la información disponible. Las métricas completas por página están en `parity_report.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete es FP32 de 292,6 MB, por lo que la huella en memoria suele situarse en el orden del gigabyte cuando se ejecuta en memoria principal o GPU.
- GPU recomendadas: no se especifican en la información disponible; el autor valida el rendimiento en CPU con 4 hilos, que es el escenario de referencia (1,87 s por página con lote 1).
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090, A100 o H100 para esta variante ONNX.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` verificado), con `providers` sustituibles por ejecutores CUDA o TensorRT; integración directa con Docling (`OnnxRuntimeObjectDetectionEngine`). No requiere PyTorch en tiempo de inferencia.
- Latencia y throughput: 1,87 s por página a lote 1 en CPU de 4 hilos; 6,65 s para un lote de 4 páginas. El throughput en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Arquitectura y parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/docling-layout-heron-101-onnx` | RT-DETRv2 + ResNet-101, 76,4 M | 640 × 640 RGB | 17 clases de layout, top-300 | Apache 2.0 | ONNX Runtime, integrado en Docling |
| `docling-project/docling-layout-heron-101` | RT-DETRv2 + ResNet-101, 76,4 M | 640 × 640 RGB | 17 clases de layout | no disponible en la ficha | PyTorch, Hugging Face Transformers |
| Otros detectores de layout de Docling (por ejemplo, variantes Heron anteriores) | no disponible | no disponible | layout documental | no disponible | no disponible |
| Detectores generales de objetos COCO (YOLO, RT-DETR) | similares en arquitectura, clases distintas | resoluciones variadas | clases genéricas, no layout | según modelo | no son equivalentes |

La comparación cuantitativa con alternativas de detección de layout no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de detección visual, no de lenguaje: no genera texto, no responde preguntas y no comprende contenido semántico más allá de la clase de región.
- La información no incluye detalles de sesgos del conjunto de entrenamiento del modelo original ni de posibles sesgos de idioma o tipo de documento.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos o cajas mal localizadas; se recomienda filtrar por umbral de confianza (el autor usa 0,3 y 0,5) y revisar muestras.
- La resolución de entrada está fijada en 640 × 640; los documentos con texto muy pequeño o denso pueden requerir pre- procesado o segmentación previa.
- La salida está limitada a 300 regiones por página; páginas con más elementos pueden sufrir omisiones.
- Licencia Apache 2.0: permitido el uso comercial con atribución, pero se debe conservar el aviso de licencia y verificar la licencia del modelo upstream `docling-project/docling-layout-heron-101` antes de redistribuir.
- El orden de `orig_target_sizes` es `[ancho, alto]` para compatibilidad con Docling, distinto de la convención `[alto, ancho]` de `post_process_object_detection` de Hugging Face Transformers; el uso mixto puede producir cajas mal escaladas.
- La exportación es FP32 sin cuantizar; no hay variantes INT8 disponibles y no se ha validado en GPU.
- El repositorio tiene un tamaño de 0,3 GB y no reporta idiomas; no está orientado a entrada de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m92/docling-layout-heron-101-onnx
- Modelo base: https://huggingface.co/docling-project/docling-layout-heron-101
- Referencia arXiv citada en los tags: arxiv:2509.11720
- Repositorio de Docling (proyecto upstream): no disponible en la información proporcionada
- Paper de RT-DETRv2: no disponible en la información proporcionada
