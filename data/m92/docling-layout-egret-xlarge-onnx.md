# m92/docling-layout-egret-xlarge-onnx

## Resumen

`m92/docling-layout-egret-xlarge-onnx` es una exportación verificada a ONNX en precisión FP32 del detector de layout documental `docling-project/docling-layout-egret-xlarge`, basado en la arquitectura D-FINE (variante XLarge) con 62,5 millones de parámetros. Lo publica el usuario `m92` y su propósito es permitir la ejecución del detector dentro de Docling y en ONNX Runtime sin dependencia de PyTorch, integrándose directamente en `OnnxRuntimeObjectDetectionEngine`.

El modelo resuelve la detección de regiones de layout en páginas de documentos (texto, tablas, figuras, encabezados, formularios, casillas, etc.) sobre 17 clases canónicas de Docling, con entrada fija de 640 × 640 píxeles RGB. El grafo ONNX incluye la cabeza completa del detector y el postprocesado de focal loss con top-300 en un único `model.onnx` de 239,4 MB (opset 17, eje de batch dinámico).

Su relevancia es práctica: elimina la dependencia de PyTorch en pipelines de extracción documental, reduce el peso del despliegue y ofrece una mejora medida de 1,92× en latencia frente a la versión PyTorch sobre CPU (4 hilos), manteniendo una paridad prácticamente exacta en etiquetas y cajas delimitadoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (XLarge), clase `DFineForObjectDetection` |
| Parametros totales | 62,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos; entrada 640 × 640 RGB) |
| Tipos de cuantizacion | no (exportación FP32 pura, sin calibración ni cuantización) |
| Idiomas soportados | no disponible (modelo visual independiente del idioma; no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (FP32, opset 17), archivo único `model.onnx` de 239,4 MB |
| Tarea | object-detection (layout analysis documental, 17 clases) |
| Librería | onnxruntime |
| Modelo base | `docling-project/docling-layout-egret-xlarge` (commit `23857d16596e...`) |
| Tamaño del repositorio | ~0,3 GB |

## Arquitectura y entrenamiento

El modelo es un detector de objetos D-FINE en configuración XLarge (`DFineForObjectDetection`), con 62,5 millones de parámetros. La exportación a ONNX integra en un mismo grafo la parte feed-forward completa del detector más el postprocesado de focal loss con selección top-300 de consultas, de modo que la salida ya entrega etiquetas, cajas en coordenadas de la imagen original y puntuaciones sigmoideas ordenadas de forma descendente. El grafo se exportó con opset 17 y eje de batch dinámico verificado para `batch=1` y `batch=4`.

La entrada esperada son imágenes RGB redimensionadas de forma bilineal a 640 × 640 y reescaladas por 1/255 (`do_rescale: true`, `do_normalize: false`), junto con `orig_target_sizes` en orden `[width, height]` para reescalar las cajas a píxeles originales. Las 17 clases canónicas de Docling incluyen `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, `document_index`, `code`, `checkbox_selected`, `checkbox_unselected`, `form`, y `key_value_region`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La model card tampoco documenta innovaciones específicas de entrenamiento más allá de la propia arquitectura D-FINE.

## Capacidades

- Detección de layout documental sobre imágenes de página completa con 17 clases de Docling.
- Salida directa de etiquetas, cajas delimitadoras en coordenadas de la imagen original y puntuaciones de confianza, sin postprocesado adicional.
- Batching dinámico verificado para `batch=1` y `batch=4`.
- Ejecución en ONNX Runtime sin dependencia de PyTorch, sobre CPU o proveedores alternativos del runtime.
- Integración directa con `OnnxRuntimeObjectDetectionEngine` de Docling.
- Compatibilidad con `AutoImageProcessor` y `config.json` de Hugging Face (conserva `model_type`, `architectures` e `id2label`).
- Capacidad de detección en documentos con formularios, casillas (`checkbox_selected`, `checkbox_unselected`), tablas, fórmulas, código y regiones clave-valor.
- No soporta generación de texto, razonamiento lingüístico, tool calling, agentes ni conversación multi-turno, al ser un modelo de visión para detección.

## Casos de uso

- Extracción documental en pipelines de Docling: el modelo puede sustituir al detector PyTorch dentro de `OnnxRuntimeObjectDetectionEngine`, reduciendo la dependencia de PyTorch y manteniendo la misma salida de etiquetas y cajas, lo que simplifica el despliegue en entornos ONNX Runtime.
- Digitalización de archivos escaneados: detección de `page_header`, `page_footer`, `text`, `title` y `table` para segmentar páginas antes de realizar OCR selectivo solo sobre las regiones de texto, ahorrando cómputo en documentos con muchas figuras o tablas.
- Procesamiento de formularios administrativos: identificación de `form`, `key_value_region`, `checkbox_selected` y `checkbox_unselected` para localizar campos antes de extraer valores con OCR o modelos de visión-lenguaje.
- Servicios de extracción con requisitos de latencia: con latencia de 1910,6 ms en `batch=1` y 7478,7 ms en `batch=4` sobre CPU de 4 hilos, es adecuado para pipelines por lotes que procesan cientos o miles de PDFs una vez y no requieren inferencia en tiempo real.
- Enriquecimiento de corpus científicos: detección de `formula`, `table`, `caption` y `picture` para segmentar artículos antes de extraer expresiones matemáticas o tablas mediante módulos específicos.
- Indexación de documentación técnica y código: localización de `code`, `section_header` y `text` para separar bloques de código de la prosa antes de construir índices de búsqueda o embeddings por sección.
- Validación de pipelines de conversión: el modelo exportado sirve como referencia para verificar paridad entre la versión PyTorch y ONNX (29/29 detecciones coincidentes, IoU media 0,999998) en entornos de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre datasets estándar (por ejemplo, PubLayNet o DocLayNet) en la información disponible. La model card sí publica una verificación de paridad PyTorch frente a ONNX sobre los 29 PDFs de `docling/tests/data/pdf` (primera página de cada PDF, CPU con 4 hilos, `ORT_ENABLE_ALL`):

| Metrica | Resultado |
|---|---|
| Coincidencia de número de detecciones (`thr=0.3`) | 29/29 |
| Coincidencia de número de detecciones (`thr=0.5`) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (`thr=0.3`) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (`thr=0.5`) | 29/29 |
| IoU media (`thr=0.3`) | 0,999998 |
| Diferencia máxima absoluta de score (`thr=0.3`) | 2,303e-04 |
| Diferencia máxima de caja (píxeles, `thr=0.3`) | 0,0041 |
| Latencia `batch=1` (PyTorch → ONNX) | 3661,6 ms → 1910,6 ms (1,92×) |
| Latencia `batch=4` (PyTorch → ONNX) | 14350,6 ms → 7478,7 ms (1,92×) |

Las métricas completas por página se encuentran en `parity_report.json` del repositorio.

## Requisitos de hardware

- El modelo pesa 239,4 MB en FP32, por lo que su huella en VRAM o memoria RAM es baja (por debajo de 1 GB en inferencia típica).
- Se ejecuta en CPU con ONNX Runtime, con latencias medidas de 1910,6 ms en `batch=1` y 7478,7 ms en `batch=4` sobre un procesador de 4 hilos con `ORT_ENABLE_ALL`.
- Cabe en cualquier GPU de consumo (RTX 3090, RTX 4090, etc.), aunque la model card no reporta latencias medias con `CUDAExecutionProvider`.
- También es viable en aceleradores dedicados de ONNX Runtime (DirectML, CoreML, OpenVINO) por ser un grafo ONNX estándar con opset 17.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración dentro de Docling mediante `OnnxRuntimeObjectDetectionEngine`, y cualquier runtime que acepte ONNX opset 17 (no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos).
- Throughput no documentado explícitamente más allá de los tiempos de latencia indicados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/docling-layout-egret-xlarge-onnx` | D-FINE XLarge, ONNX FP32 | 62,5 M | 640 × 640 RGB, 17 clases | Apache 2.0 | Hugging Face, ONNX Runtime |
| `docling-project/docling-layout-egret-xlarge` | D-FINE XLarge, PyTorch | 62,5 M | 640 × 640 RGB, 17 clases | Apache 2.0 | Hugging Face, safetensors |
| Otros detectores de layout (por ejemplo DocLayout-YOLO, LayoutLMv3) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación documentada se limita a la versión PyTorch del mismo modelo, con idénticas predicciones y una penalización de latencia de 1,92× frente a la exportación ONNX. No hay datos internos sobre modelos alternativos.

## Limitaciones y advertencias

- El modelo es exclusivamente de detección de layout; no realiza OCR, reconocimiento de texto ni generación de texto.
- La entrada está fijada a 640 × 640 RGB con reescalado bilineal y `do_rescale: true`, `do_normalize: false`; usar una configuración diferente produce resultados incorrectos.
- `orig_target_sizes` debe pasarse en orden `[width, height]` (convención de Docling), no `[height, width]` como espera `post_process_object_detection` de Hugging Face.
- Las cajas son predicciones del detector; en documentos con maquetación atípica, solapamientos o textos muy pequeños puede haber falsos positivos y negativos, especialmente en las consultas de score bajo del top-300 (tie-swaps de FP32 puntuales).
- No se han publicado evaluaciones de sesgos ni de rendimiento específico por tipo de documento o idioma, ya que el modelo no depende del lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos, pero no se detallan condiciones adicionales del modelo base más allá del commit referenciado (`23857d16596e0106716b3162d132212d733769e7`).
- El repositorio es un mirror no oficial (`m92`); conviene verificar el hash del `model.safetensors` del upstream (`2549a568dc9adb77...`) y la reproducibilidad mediante `export_layout_onnx.py`.

## Enlaces

- [Hugging Face: m92/docling-layout-egret-xlarge-onnx](https://huggingface.co/m92/docling-layout-egret-xlarge-onnx)
- [Modelo base: docling-project/docling-layout-egret-xlarge](https://huggingface.co/docling-project/docling-layout-egret-xlarge)
- Paper asociado referenciado en el repositorio: arXiv 2509.11720, disponible en https://arxiv.org/abs/2509.11720
- Proyecto Docling: https://github.com/docling-project/docling
- Archivos auxiliares del repositorio: `model.onnx`, `config.json`, `preprocessor_config.json`, `parity_report.json`, `inference_example.py`, `export_layout_onnx.py`, `verify_parity.py`
