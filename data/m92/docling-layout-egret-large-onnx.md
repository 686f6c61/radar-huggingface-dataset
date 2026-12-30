# m92/docling-layout-egret-large-onnx

## Resumen

`m92/docling-layout-egret-large-onnx` es la exportación a ONNX Runtime en precisión FP32 del modelo de detección de maquetación documental `docling-project/docling-layout-egret-large`, un detector D-FINE (variante Large) de 31,1 millones de parámetros desarrollado en el ecosistema Docling para análisis de disposición de documentos. Su función es localizar y clasificar regiones de una página (texto, tablas, figuras, encabezados, listas, fórmulas, casillas, etc.) sobre 17 etiquetas canónicas de Docling.

El problema que resuelve es la dependencia de PyTorch en pipelines de extracción documental: el autor ha empaquetado el detector completo, incluidas las consultas top-300 con pérdida focal, en un único `model.onnx` de 119,5 MB (opset 17) con eje de lote dinámico, listo para insertarse en `OnnxRuntimeObjectDetectionEngine`. Según las mediciones del autor sobre 29 PDFs de prueba, la exportación mantiene paridad prácticamente exacta (29/29 coincidencias de conteo y etiquetas, IoU medio 0,999998) y reduce la latencia en CPU de 2039,0 ms a 987,1 ms por página (2,07×) con batch=1.

Es relevante porque permite desplegar análisis de maquetación en entornos sin PyTorch, con menos dependencias y menor consumo de CPU, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (Large), `DFineForObjectDetection` |
| Parametros totales | 31,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640×640 RGB) |
| Tipos de cuantizacion | FP32 exclusivamente (sin cuantización; exportación pura FP32) |
| Idiomas soportados | no disponible (modelo visual independiente del idioma; 17 etiquetas de maquetación) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 119,5 MB, opset 17, eje de batch dinámico); `config.json`, `preprocessor_config.json` y `parity_report.json` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos D-FINE en configuración Large, con 31,1 millones de parámetros, que procesa imágenes RGB redimensionadas bilinealmente a 640×640 y normalizadas por 1/255 (`do_rescale: true`, `do_normalize: false`). La exportación incluye el detector feed-forward completo más el post-procesado top-300 basado en pérdida focal, de modo que las salidas son directamente `labels` (`[batch, 300]`, enteros 0..16), `boxes` (`[batch, 300, 4]`, coordenadas `[x1, y1, x2, y2]` en píxeles de la imagen original) y `scores` (`[batch, 300]`, sigmoides de pérdida focal ordenadas de forma descendente). La entrada adicional `orig_target_sizes` (`[batch, 2]`, orden `[ancho, alto]`) permite reescalar las cajas a las dimensiones originales.

La exportación procede del commit `fff417c78abd6bab338c87706c95a8d79dc68f1e` del modelo base, sin datos de calibración ni cuantización. Los detalles de entrenamiento del modelo base (número de tokens o imágenes, composición del dataset, uso de RLHF/DPO o técnicas de aumento de datos) no están disponibles en la información proporcionada. La innovación destacable de esta ficha es de ingeniería de despliegue: un único grafo ONNX autocontenido con post-procesado integrado y eje de lote dinámico verificado para batch=1 y batch=4, que elimina la necesidad de PyTorch en inferencia y logra una aceleración de 2,07× a 2,12× frente a PyTorch en CPU con 4 hilos.

## Capacidades

- Detección de regiones de maquetación documental sobre 17 clases canónicas de Docling: `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, `document_index`, `code`, `checkbox_selected`, `checkbox_unselected`, `form`, `key_value_region`.
- Salida de cajas delimitadoras en coordenadas de píxel de la imagen original, con puntuaciones de confianza (sigmoide de pérdida focal) ordenadas de forma descendente.
- Procesamiento por lotes dinámico (verificado para batch=1 y batch=4).
- Inferencia en CPU con ONNX Runtime sin dependencia de PyTorch.
- Integración directa con `OnnxRuntimeObjectDetectionEngine` de Docling.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües. No tiene modo de visión generativo ni audio.

## Casos de uso

- Digitalización de archivos y bibliotecas: el modelo localiza y clasifica regiones (texto, encabezados, tablas, pies de página) en páginas escaneadas antes de pasarlas a OCR y extracción de texto, lo que permite ordenar el contenido y descartar cabeceras y pies repetidos de forma sistemática.
- Pipeline de extracción de documentos con Docling sin PyTorch: al integrarse en `OnnxRuntimeObjectDetectionEngine`, permite desplegar el análisis de maquetación en contenedores ligeros (solo ONNX Runtime y NumPy) donde instalar PyTorch es inviable por tamaño o política de imagen.
- Procesamiento en servidor de CPU sin GPU: con 987,1 ms por página en CPU de 4 hilos (batch=1) y 2729,6 ms para 4 páginas (batch=4), es adecuado para tareas offline de conversión masiva de PDF a Markdown o JSON en máquinas sin acelerador gráfico.
- Enrutado de documentos de formularios: las clases `form`, `checkbox_selected`, `checkbox_unselected` y `key_value_region` permiten detectar regiones de formulario y casillas para automatizar la revisión de solicitudes y encuestas.
- Recuperación de estructura en artículos científicos: las clases `formula`, `caption`, `table` y `section_header` habilitan la detección de tablas, fórmulas y figuras para construir índices estructurados o alimentar pipelines de extracción de ecuaciones.
- Control de calidad en pipelines de OCR: comparar las regiones detectadas con el texto extraído ayuda a detectar tablas o figuras no reconocidas y a priorizar revisiones manuales.
- Extracción de fragmentos de código desde documentación técnica: la clase `code` permite aislar bloques de código en páginas de manuales y documentación escaneada para su posterior tratamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos disponibles son las métricas de paridad y latencia de la exportación ONNX frente a PyTorch, medidas por el autor sobre la primera página de los 29 PDFs de `docling/tests/data/pdf` en CPU con 4 hilos y `ORT_ENABLE_ALL`:

| Metrica | Resultado |
|---|---|
| Coincidencia de conteo de detecciones (thr=0,3 y thr=0,5) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,3 y thr=0,5) | 29/29 |
| IoU medio (thr=0,3) | 0,999998 |
| Diferencia máxima absoluta de score (thr=0,3) | 5,039e-04 |
| Diferencia máxima de caja (thr=0,3) | 0,0075 px |
| Diferencia máxima absoluta de score (todas las 300 consultas) | 1,401e-03 |
| Latencia batch=1 (PyTorch → ONNX) | 2039,0 ms → 987,1 ms (2,07×) |
| Latencia batch=4 (PyTorch → ONNX) | 5789,5 ms → 2729,6 ms (2,12×) |

No hay datos de mAP o comparativas con otros detectores de maquetación en la información proporcionada.

## Requisitos de hardware

- Modelo de 31,1 M de parámetros en FP32 (119,5 MB de pesos); la VRAM o RAM necesaria para la inferencia es moderada y está dominada por las activaciones de la imagen de 640×640, aunque no se proporciona una cifra exacta de memoria consumida.
- Funciona en CPU: las latencias medidas son 987,1 ms por página (batch=1) y 2729,6 ms para 4 páginas (batch=4) con 4 hilos.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y también en portátiles sin GPU dedicada, al ejecutarse con ONNX Runtime en CPU; no se proporcionan datos de latencia en GPU.
- Despliegue: ONNX Runtime (probado con `CPUExecutionProvider`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos ONNX.
- No se han publicado cifras de throughput en GPU ni de VRAM pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `m92/docling-layout-egret-large-onnx` | 31,1 M | imagen 640×640 RGB, batch dinámico | Apache 2.0 | ONNX FP32 (opset 17) | 2,07× más rápido que PyTorch en CPU, 29/29 paridad |
| `docling-project/docling-layout-egret-large` | 31,1 M | imagen 640×640 RGB | Apache 2.0 | safetensors (PyTorch) | Modelo base; requiere PyTorch; 2039,0 ms/página en CPU |
| Otros detectores de maquetación (p. ej. LayoutLMv3, DiT, YOLO-based) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La única alternativa directamente comparable con datos en la información es el modelo base en PyTorch, del que esta ficha es una reexportación funcionalmente equivalente con mejor rendimiento en CPU. No se han proporcionado comparativas con otros detectores de maquetación.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje: no genera texto ni responde preguntas; solo devuelve cajas, etiquetas y puntuaciones.
- Las 17 clases están fijadas a la taxonomía de Docling; regiones fuera de esa taxonomía no se detectarán correctamente.
- La entrada está fijada a 640×640 RGB con reescalado bilineal y normalización 1/255; documentos con resoluciones muy bajas o relaciones de aspecto extremas pueden degradar la detección.
- La exportación es FP32 pura; no se ofrece versión cuantizada (INT8/FP16), por lo que no se aprovechan aceleraciones de menor precisión.
- El orden de `orig_target_sizes` es `[ancho, alto]` para coincidir con el motor ONNX de Docling, al contrario que `post_process_object_detection` de Hugging Face (`[alto, ancho]`); un uso incorrecto produce cajas mal escaladas.
- Las diferencias numéricas frente a PyTorch son mínimas pero existen (score máximo 1,401e-03 en las 300 consultas); en la cola de consultas de baja puntuación puede haber intercambios de orden sin impacto práctico.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en idiomas o tipos de documento distintos de los PDFs de prueba de Docling.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; el modelo base también es Apache 2.0.
- El repositorio tiene un tamaño de 0,1 GB y muy pocas descargas (41) y likes (0); es una exportación reciente (diciembre de 2026) sin comunidad amplia que la valide más allá de la verificación del autor.
- No se han publicado métricas de precisión (mAP) del modelo base en esta información, por lo que la calidad de detección debe evaluarse en el dominio propio antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/docling-layout-egret-large-onnx
- Modelo base: https://huggingface.co/docling-project/docling-layout-egret-large
- Paper referenciado en los tags (arXiv:2509.11720): https://arxiv.org/abs/2509.11720
- Informe de paridad incluido en el repositorio: `parity_report.json` (en el repositorio de Hugging Face)
- Scripts de exportación y verificación (en el repositorio): `export_layout_onnx.py`, `verify_parity.py`, `inference_example.py`
