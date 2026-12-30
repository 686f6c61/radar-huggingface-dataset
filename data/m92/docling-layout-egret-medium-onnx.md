# m92/docling-layout-egret-medium-onnx

## Resumen
`m92/docling-layout-egret-medium-onnx` es una exportación a ONNX Runtime en precisión FP32 del detector de layout documental `docling-project/docling-layout-egret-medium`, basado en la arquitectura D-FINE (variante Medium) con 19,5 millones de parámetros. Lo publica el usuario m92 el 26 de diciembre de 2026 y su propósito es eliminar la dependencia de PyTorch en pipelines de análisis de documentos: el modelo completo, incluyendo el post-procesado top-300 con focal loss, se empaqueta en un único `model.onnx` de 74,9 MB con opset 17 y eje de batch dinámico.

El problema que resuelve es la latencia y el peso de las dependencias en despliegues de Docling sobre CPU. Según la model card, el motor ONNX es 1,82 veces más rápido que PyTorch en CPU (801,38 ms frente a 1462,14 ms por página con batch=1 y 4 hilos), mantiene paridad en 29 de 29 PDFs de prueba (IoU medio de 0,999998 a umbral 0,3) y se integra directamente en `OnnxRuntimeObjectDetectionEngine` de Docling. Detecta 17 clases de layout canónicas (texto, título, tabla, figura, encabezado, pie de página, código, casillas, formularios, etc.) sobre imágenes de 640×640 RGB.

Es relevante ahora porque permite desplegar análisis de layout documental en entornos sin GPU y sin stack de PyTorch, algo habitual en servicios de extracción documental en producción, y porque la exportación es verificable y reproducible mediante scripts incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (Medium), `DFineForObjectDetection`, detector de objetos feed-forward |
| Parametros totales | 19,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 640×640 RGB) |
| Tipos de cuantizacion | FP32 únicamente (exportación sin calibración ni cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, opset 17, 74,9 MB); el modelo base usa safetensors |
| Numero de clases | 17 etiquetas de layout de Docling |
| Resolucion de entrada | 640×640 RGB, `do_rescale: true`, `do_normalize: false` |
| Batching dinamico | Verificado para batch=1 y batch=4 |

## Arquitectura y entrenamiento
El modelo es un detector D-FINE en variante Medium, exportado desde `docling-project/docling-layout-egret-medium` en el commit `77ede7cc7bed96d853c58f319734803d6ea2ea5c` (SHA-256 de `model.safetensors`: `e7fc5b9a353826c1...`). La exportación incluye la red feed-forward completa más el post-procesado de focal loss con top-300 consultas dentro de un solo grafo ONNX, lo que evita implementar el post-procesado fuera del runtime.

No se utilizó calibración ni cuantización: es una conversión pura a FP32 con opset 17. La interfaz del grafo es `images` (float32, `[batch, 3, 640, 640]`) y `orig_target_sizes` (int64, `[batch, 2]` en orden `[width, height]`), con salidas `labels` (int64, `[batch, 300]`), `boxes` (float32, `[batch, 300, 4]` en coordenadas de píxel de la imagen original) y `scores` (float32, `[batch, 300]`). No se dispone de información sobre el dataset, número de tokens o proceso de entrenamiento del modelo base en la información proporcionada.

## Capacidades
- Detección de objetos de layout documental en 17 clases: `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, `document_index`, `code`, `checkbox_selected`, `checkbox_unselected`, `form`, `key_value_region`.
- Inferencia sobre imágenes de página completa a 640×640 RGB con redimensionado bilineal y escalado a `[0, 1]`.
- Batching dinámico verificado para batch=1 y batch=4.
- Salida de hasta 300 detecciones por página con puntuaciones de confianza ordenadas de forma descendente.
- Integración directa con Docling mediante `OnnxRuntimeObjectDetectionEngine` y ejecución independiente con ONNX Runtime sin PyTorch.
- No dispone de generación de texto, tool calling, capacidades de agente, visión general, audio ni modo de razonamiento.

## Casos de uso
- Extracción documental en servidores sin GPU: el modelo corre en CPU con ONNX Runtime a 801,4 ms por página (batch=1, 4 hilos), sin instalar PyTorch, lo que reduce el tamaño de la imagen de contenedor y las dependencias en producción.
- Digitalización de PDFs y escaneos en pipelines de Docling: sustituye al motor PyTorch con paridad verificada (29/29 coincidencias de etiquetas y recuento, IoU medio 0,999998), permitiendo segmentar encabezados, párrafos, tablas y figuras antes de aplicar OCR o extracción de texto.
- Procesado por lotes de archivos administrativos: con batch=4 la latencia es de 4056,5 ms por página, adecuada para colas de trabajo offline de formularios, expedientes y facturas donde importan el throughput y la estabilidad en CPU.
- Enrutado previo a OCR selectivo: al detectar `text`, `table`, `picture`, `formula` y `key_value_region`, el modelo permite decidir qué regiones requieren OCR o extracción estructurada y cuáles se pueden omitir.
- Segmentación de documentos científicos: la detección de `section_header`, `caption`, `footnote`, `formula` y `document_index` sirve para construir índices y asociar leyendas a figuras en artículos y tesis.
- Detección de casillas y formularios: las clases `checkbox_selected`, `checkbox_unselected`, `form` y `key_value_region` permiten localizar campos rellenados en encuestas y formularios escaneados antes de aplicar clasificación o valores.
- Análisis de código en documentación técnica: la clase `code` aísla bloques de código en manuales y libros técnicos para preservar formato al convertir a Markdown.
- Despliegue en borde o entornos con recursos limitados: con 74,9 MB de pesos FP32 y 19,5 M de parámetros, el modelo cabe en equipos modestos y no requiere GPU.

## Benchmarks y rendimiento

Evaluado sobre los 29 PDFs de `docling/tests/data/pdf` (primera página de cada PDF), en CPU con 4 hilos y `ORT_ENABLE_ALL`:

| Metrica | Resultado |
|---|---|
| Coincidencia de recuento de detecciones (thr=0,3) | 29/29 |
| Coincidencia de recuento de detecciones (thr=0,5) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,3) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,5) | 29/29 |
| IoU medio (thr=0,3) | 0,999998 |
| Diferencia maxima de score (thr=0,3) | 1,234e-04 |
| Diferencia maxima de caja en pixeles (thr=0,3) | 0,0042 px |
| Diferencia maxima de score (todas las 300 consultas) | 1,077e-03 |
| Latencia batch=1 (PyTorch → ONNX) | 1462,1 ms → 801,4 ms (1,82×) |
| Latencia batch=4 (PyTorch → ONNX) | 7068,6 ms → 4056,5 ms (1,74×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no aplica de forma obligatoria; el modelo está pensado para CPU. En GPU, con 74,9 MB de pesos FP32 y entradas de 3×640×640, el consumo de memoria es muy reducido (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML), incluidas RTX 3060, RTX 4090, A10, L4, A100 o H100; no se han publicado cifras de latencia en GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (con `CPUExecutionProvider` como configuración verificada), integración con Docling mediante `OnnxRuntimeObjectDetectionEngine`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 801,4 ms por página en batch=1 y 4056,5 ms por página en batch=4 con CPU de 4 hilos (`ORT_ENABLE_ALL`).
- Reproducción: scripts `export_layout_onnx.py` y `verify_parity.py` incluidos en el repositorio, además de `inference_example.py` y `requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Latencia CPU | Notas |
|---|---|---|---|---|---|
| `m92/docling-layout-egret-medium-onnx` | 19,5 M | ONNX FP32 (opset 17) | Apache 2.0 | 801,4 ms/pagina (batch=1) | Exportación verificada, sin PyTorch, post-procesado top-300 integrado |
| `docling-project/docling-layout-egret-medium` | 19,5 M | safetensors (PyTorch) | Apache 2.0 | 1462,1 ms/pagina (batch=1) | Modelo base, requiere PyTorch |
| Otros detectores de layout (p. ej. modelos tipo LayoutLMv3 o DiT) | no disponible | no disponible | no disponible | no disponible | No se ha dispuesto de datos comparables en la información proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no se han documentado sesgos específicos; el modelo hereda los del dataset de entrenamiento del modelo base, no descrito en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir detecciones espurias en documentos con layouts atípicos o resoluciones muy bajas; se recomienda ajustar el umbral (0,3 o 0,5) según el caso.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje, solo geometría y apariencia visual; no se especifican idiomas soportados ni rendimiento por tipo de documento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución, sin restricciones adicionales conocidas.
- Caveats para producción: la entrada debe prepararse exactamente como se indica (RGB, 640×640 bilineal, división por 255, `do_normalize: false`); `orig_target_sizes` debe pasarse en orden `[width, height]`, no `[height, width]`; el eje de batch dinámico solo está verificado para batch=1 y batch=4; diferencias mínimas de FP32 pueden reordenar consultas de baja puntuación en el top-300.
- Solo se ha descargado 41 veces y no consta validación externa más allá de la paridad del autor; se recomienda verificar en el dominio propio antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/m92/docling-layout-egret-medium-onnx
- Modelo base: https://huggingface.co/docling-project/docling-layout-egret-medium
- Paper de referencia (tag `arxiv:2509.11720`): https://arxiv.org/abs/2509.11720
- Repositorio Docling (tests y datos usados para la paridad): no se proporciona URL específica en la información disponible.
