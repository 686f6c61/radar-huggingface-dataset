# m92/docling-layout-egret-medium-onnx

## Resumen
`m92/docling-layout-egret-medium-onnx` es una exportación a ONNX en precisión FP32 del detector de layout documental `docling-project/docling-layout-egret-medium`, basado en la arquitectura D-FINE en su variante Medium (19,5 millones de parámetros). Lo publica el usuario `m92` como artefacto autocontenido para su uso con Docling y con ONNX Runtime sin dependencias de PyTorch. El modelo resuelve la tarea de análisis de layout: localiza y clasifica regiones de una página (texto, títulos, tablas, figuras, listas, formularios, etc.) sobre 17 etiquetas canónicas de Docling.

La relevancia de esta ficha está en que integra en un único `model.onnx` de 74,9 MB tanto el detector feed-forward como el post-procesado de focal loss con top-300, con eje de batch dinámico verificado para batch 1 y batch 4. Se exportó desde el commit `77ede7cc7bed` del modelo original sin calibración ni cuantización, y mantiene una paridad prácticamente exacta con la versión PyTorch sobre los 29 PDFs de prueba de Docling, con una mejora de latencia de entre 1,74× y 1,82× en CPU.

El modelo está pensado para pipelines de extracción de documentos a escala, donde ejecutar inferencia ONNX en CPU libera GPU y evita empaquetar el stack de PyTorch. No es un modelo generativo: es un detector de objetos de una sola pasada orientado exclusivamente a regiones de documento.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | D-FINE (Medium), clase `DFineForObjectDetection`, detector de objetos feed-forward |
| Parámetros totales | 19,5 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por píxeles, entrada 640×640 RGB) |
| Tipos de cuantización | FP32 únicamente (exportación sin cuantización ni calibración) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma del documento) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, opset 17, 74,9 MB), repo total ~0,1 GB |

## Arquitectura y entrenamiento
Se trata de un detector D-FINE, familia derivada de los detectores DETR con decodificador de distribución de refinamiento de cajas (Distribution Focal Loss + refinamiento iterativo), en configuración Medium de 19,5 millones de parámetros. La entrada es una imagen RGB redimensionada bilinealmente a 640×640, reescalada a `[0, 1]` con `do_rescale: true` y sin normalización. La salida incluye 300 consultas ordenadas por score descendente, cada una con etiqueta (0..16), caja `[x1, y1, x2, y2]` en píxeles de la imagen original y confianza sigmoide de focal loss. El modelo consume además `orig_target_sizes` en orden `[width, height]` para reescalar las cajas, una peculiaridad de Docling distinta del orden `[height, width]` habitual en Hugging Face.

La exportación a ONNX incrusta el post-procesado completo (top-300 con focal loss) dentro del grafo, de modo que el consumidor obtiene etiquetas, cajas y scores directamente sin código Python adicional. No se aplicó calibración, cuantización ni reentrenamiento: los pesos provienen directamente del checkpoint `77ede7cc7bed` del modelo original, y se verificó la paridad frente a PyTorch con una coincidencia de 29/29 en número de detecciones y etiquetas ordenadas a umbrales 0,3 y 0,5, un IoU medio de 0,999998 y una diferencia máxima de caja de 0,0042 px. No hay datos disponibles sobre el dataset de entrenamiento original (número de tokens de imagen, composición, uso de RLHF o ajuste fino).

## Capacidades
- Detección de objetos de layout sobre páginas de documento: devuelve hasta 300 regiones con etiqueta, caja y confianza.
- Clasificación en 17 clases canónicas de Docling: caption, footnote, formula, list_item, page_footer, page_header, picture, section_header, table, text, title, document_index, code, checkbox_selected, checkbox_unselected, form y key_value_region.
- Procesado por lotes con eje de batch dinámico, verificado para batch 1 y batch 4.
- Post-procesado integrado (focal loss top-300) dentro del grafo ONNX; no requiere `post_process_object_detection`.
- Ejecución sin PyTorch mediante ONNX Runtime (CPU o GPU según proveedor disponible).
- Trazabilidad de las cajas en coordenadas originales de la imagen a través de `orig_target_sizes`.
- No incluye capacidades de generación de texto, razonamiento, tool calling, agentes, visión generativa ni multilingüismo semántico.

## Casos de uso
- Enriquecimiento de PDFs en Docling: sustituir el motor PyTorch por `OnnxRuntimeObjectDetectionEngine` para clasificar y localizar regiones antes de la extracción de texto y tablas, con paridad verificada frente al modelo original.
- Extracción de tablas y formularios en pipelines de digitalización: detectar `table`, `form`, `checkbox_selected`, `checkbox_unselected` y `key_value_region` permite dirigir el OCR y el parser adecuado a cada región.
- Procesamiento de facturas y documentos administrativos: las clases `key_value_region`, `document_index` y `form` ayudan a segmentar campos estructurados antes de aplicar reglas de extracción.
- Indexación de archivos escaneados en CPU: el modelo corre en ONNX Runtime CPU con latencia de ~801 ms por página a batch 1 (cada página 640×640) en un equipo de 4 hilos, lo que permite indexar lotes sin GPU.
- Pipelines de publicación científica: detección de `formula`, `picture`, `caption` y `table` para separar contenido de figuras y fórmulas en documentos arXiv.
- Clasificación previa de contenido de código en manuales técnicos: la etiqueta `code` permite dirigir esas regiones a un bloque de resaltado o a un parser de código.
- Filtrado de cabeceras y pies de página: las clases `page_header` y `page_footer` permiten eliminar ruido antes de la extracción de texto principal.
- Despliegue en contenedores ligeros: al eliminar PyTorch y pesar 74,9 MB el modelo cabe en una imagen Docker mínima con `onnxruntime` y `huggingface_hub`.

## Benchmarks y rendimiento
Evaluación de paridad PyTorch vs ONNX sobre los 29 PDFs de `docling/tests/data/pdf` (primera página de cada uno), en CPU con 4 hilos y `ORT_ENABLE_ALL`:

| Métrica | Resultado |
|---|---|
| Coincidencia de número de detecciones (umbral 0,3) | 29/29 |
| Coincidencia de número de detecciones (umbral 0,5) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (0,3) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (0,5) | 29/29 |
| IoU medio (umbral 0,3) | 0,999998 |
| Diferencia máxima de score (umbral 0,3) | 1,234e-04 |
| Diferencia máxima de caja en píxeles (umbral 0,3) | 0,0042 px |
| Diferencia máxima de score (todas las 300 consultas) | 1,077e-03 |
| Latencia batch=1 (PyTorch → ONNX) | 1462,1 ms → 801,4 ms (1,82×) |
| Latencia batch=4 (PyTorch → ONNX) | 7068,6 ms → 4056,5 ms (1,74×) |

No se han publicado métricas absolutas de precisión (mAP, recall) sobre datasets externos en la información disponible. Las cifras anteriores miden paridad y latencia, no calidad predictiva del detector.

## Requisitos de hardware
- VRAM estimada para inferencia: no crítica; el modelo es de 19,5M parámetros en FP32 (~75 MB en disco) y puede ejecutarse en CPU. En GPU el consumo de memoria es del orden de cientos de MB según batch.
- GPU recomendadas: no disponibles de forma específica; cualquier GPU compatible con ONNX Runtime (CUDA o ROCm) sirve. Por tamaño del modelo no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, cualquier RTX o incluso iGPU, aunque su uso natural es CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o proveedor GPU); integrado en el `OnnxRuntimeObjectDetectionEngine` de Docling; llama.cpp, vLLM, Ollama y TGI no son aplicables porque no es un modelo de lenguaje.
- Latencia y throughput: 801,4 ms por página a batch 1 con ONNX Runtime CPU (4 hilos), 4056,5 ms a batch 4 (~1,0 s por página) según la evaluación del autor; PyTorch daba 1462,1 ms y 7068,6 ms respectivamente.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto/entrada | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| `m92/docling-layout-egret-medium-onnx` | 19,5 M | 640×640 RGB, hasta 300 regiones | ONNX FP32 | Apache 2.0 | Paridad 0,999998 IoU vs PyTorch; 801 ms/pág CPU batch 1 |
| `docling-project/docling-layout-egret-medium` (origen) | 19,5 M | 640×640 RGB, hasta 300 regiones | safetensors (PyTorch) | Apache 2.0 | Referencia; 1462,1 ms/pág CPU batch 1 |
| Otros detectores de layout de Docling | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa directamente comparable en la información disponible es el modelo original en PyTorch, con las mismas prestaciones predictivas, misma licencia y mayor requerimiento de dependencias y latencia. No se han aportado datos de otras familias de detectores de layout (por ejemplo, variantes de DETR o RT-DETR) para esta ficha.

## Limitaciones y advertencias
- Modelo estrictamente de visión: no genera texto ni mantiene contexto; la "longitud de contexto" no aplica.
- Sesgos conocidos: no disponibles en la información proporcionada; como todo detector entrenado sobre documentos mayoritariamente impresos, puede degradarse en manuscritos, documentos muy degradados o layouts atípicos.
- Riesgo de alucinación: no aplica al no generar texto; sí puede producir detecciones falsas positivas en regiones ambiguas, controlables con umbral (0,3 o 0,5 recomendados por doctrina del repo).
- Restricciones de idioma: el modelo etiqueta regiones visuales, no depende del idioma del contenido, pero no se ha evaluado su comportamiento en documentos en alfabetos no latinos ni en diseños no occidentales.
- Licencia Apache 2.0: permite uso comercial sin obligación de compartir derivados, con atribución y conservación de la nota de licencia.
- Consumo de API propio: `orig_target_sizes` debe pasarse como `[width, height]`, distinto de la convención de Hugging Face; si se invoca con `[height, width]` las cajas salen mal reescaladas.
- La exportación es pura FP32 sin cuantización; no hay variantes INT8 ni QDQ publicadas, por lo que el ahorro de memoria en CPU es limitado.
- Repo sin descargas ni likes en el momento de la ficha (0/0), creado y actualizado el 2026-12-26; no ha pasado por un proceso de validación amplio de la comunidad.
- La paridad se verificó sobre 29 páginas; no hay evidencia de paridad sobre datasets más amplios ni sobre GPUs.

## Enlaces
- Modelo ONNX en Hugging Face: https://huggingface.co/m92/docling-layout-egret-medium-onnx
- Modelo original en Hugging Face: https://huggingface.co/docling-project/docling-layout-egret-medium
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2509.11720
- Commit upstream: 77ede7cc7bed96d853c58f319734803d6ea2ea5c
- Ficheros referenciados en la model card: `model.onnx`, `config.json`, `preprocessor_config.json`, `parity_report.json`, `inference_example.py`, `export_layout_onnx.py`, `verify_parity.py`, `requirements.txt` (disponibles en el repo)
