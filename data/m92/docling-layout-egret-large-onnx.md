# m92/docling-layout-egret-large-onnx

## Resumen

`m92/docling-layout-egret-large-onnx` es una exportación a ONNX en precisión FP32 del modelo de detección de layout documental `docling-project/docling-layout-egret-large`, desarrollado en el ecosistema Docling de IBM. El modelo original emplea la arquitectura D-FINE (variante Large) con 31,1 millones de parámetros y resuelve la tarea de análisis de layout: localizar y clasificar regiones de una página (texto, tablas, figuras, encabezados, listas, casillas, etc.) sobre 17 etiquetas canónicas.

La relevancia de esta ficha concreta reside en el formato: un único `model.onnx` de 119,5 MB que integra el detector completo junto con el post-procesado top-300 de focal loss, listo para ejecutarse en ONNX Runtime sin dependencia de PyTorch y compatible con `OnnxRuntimeObjectDetectionEngine` de Docling. El exportador verificó paridad numérica frente al modelo original sobre 29 PDFs de prueba, con coincidencia exacta en número y orden de etiquetas e IoU medio de 0,999998.

El modelo está pensado para pipelines de extracción de documentos (PDF digitalizados, escaneos de formularios, informes) donde el coste de inferencia y la portabilidad importan más que la generación de lenguaje natural. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (Large), `DFineForObjectDetection` (detector basado en transformer) |
| Parametros totales | 31,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 640 × 640 RGB) |
| Tipos de cuantizacion | FP32 únicamente (sin cuantización; el autor indica que no se usó calibración ni cuantización) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo `model.onnx` de 119,5 MB con eje de batch dinámico |

## Arquitectura y entrenamiento

El modelo es un detector de objetos D-FINE en su configuración Large, con 31,1 millones de parámetros, exportado a ONNX en FP32 con opset 17. El grafo ONNX incluye tanto el detector feed-forward completo como el post-procesado top-300 de focal loss, de modo que la salida ya viene ordenada por confianza descendente. La entrada es una imagen RGB redimensionada bilinealmente a 640 × 640 y escalada a [0, 1] (`do_rescale: true`, `do_normalize: false`), acompañada de un tensor `orig_target_sizes` con las dimensiones originales [ancho, alto] para reescalar las cajas de salida a píxeles de la imagen de origen.

La exportación se realizó desde el commit `fff417c78abd6bab338c87706c95a8d79dc68f1e` del repositorio `docling-project/docling-layout-egret-large`, cuyo `model.safetensors` tenía SHA-256 `f79def9d4a0d4e6e...`. No se aplicó cuantización: el exportador es puramente FP32, sin datos de calibración. El autor verificó el eje de batch dinámico para `batch=1` y `batch=4`. No hay información disponible sobre el dataset de entrenamiento original, número de tokens o imágenes, ni sobre si se empleó RLHF o ajuste por refuerzo.

La verificación de paridad se realizó sobre los 29 PDFs de `docling/tests/data/pdf` (primera página de cada PDF), ejecutando en CPU con 4 hilos y `ORT_ENABLE_ALL`:

| Métrica | Resultado |
|---|---|
| Coincidencia de número de detecciones (thr=0,3) | 29/29 |
| Coincidencia de número de detecciones (thr=0,5) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,3) | 29/29 |
| Coincidencia exacta de etiquetas ordenadas (thr=0,5) | 29/29 |
| IoU medio (thr=0,3) | 0,999998 |
| Diferencia máxima absoluta de score (thr=0,3) | 5,039e-04 |
| Diferencia máxima de caja en píxeles (thr=0,3) | 0,0075 px |
| Diferencia máxima absoluta de score (300 queries) | 1,401e-03 |
| Latencia batch=1 (PyTorch → ONNX) | 2039,0 ms → 987,1 ms (2,07×) |
| Latencia batch=4 (PyTorch → ONNX) | 5789,5 ms → 2729,6 ms (2,12×) |

## Capacidades

- Detección de objetos sobre imágenes de página con salida de hasta 300 cajas con etiqueta, coordenadas y score.
- Clasificación en 17 clases canónicas de Docling: `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, `document_index`, `code`, `checkbox_selected`, `checkbox_unselected`, `form`, `key_value_region`.
- Post-procesado integrado de focal loss (top-300, scores sigmoide ordenados de forma descendente).
- Soporte de batching dinámico (verificado para batch 1 y 4).
- Ejecución autónoma con ONNX Runtime, sin PyTorch ni GPU (el benchmark se realizó en CPU con 4 hilos).
- Integración directa como `OnnxRuntimeObjectDetectionEngine` en pipelines de Docling.
- No dispone de capacidades de generación de texto, razonamiento, tool calling, agentes ni visión general más allá de la detección de regiones de layout.

## Casos de uso

- Conversión de PDFs a Markdown estructurado: Docling usa este detector para segmentar cada página antes de aplicar OCR o extracción de tablas; el modelo identifica `section_header`, `text`, `table` y `list_item` para reconstruir la jerarquía documental.
- Extracción de formularios administrativos: las clases `form`, `checkbox_selected`, `checkbox_unselected` y `key_value_region` permiten localizar campos y respuestas en documentos escaneados antes de aplicar OCR campo a campo.
- Digitalización de artículos científicos: detección de `formula`, `caption`, `picture` y `document_index` para separar contenido matemático y figuras del cuerpo del texto.
- Procesamiento de contratos y facturas en pipelines batch: el batching dinámico (hasta batch=4 verificado) y el formato ONNX permiten desplegar en servidores CPU sin GPU, con latencias de ~1 s por página en CPU de 4 hilos.
- Indexación de repositorios documentales: uso del modelo como paso previo a la extracción de texto para alimentar motores de búsqueda o pipelines RAG con metadatos de tipo de región.
- Análisis de publicaciones técnicas con código: la clase `code` permite detectar y aislar bloques de código fuente en informes o manuales antes de aplicar OCR específico con monoespaciado.
- Despliegue en entornos con restricciones de memoria: al ser un único archivo ONNX de 119,5 MB en FP32, cabe en contenedores ligeros sin CUDA y sin necesidad de instalar el stack de PyTorch.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son los de la verificación de paridad frente al modelo PyTorch original, ya incluidos en la sección de arquitectura (latencia CPU ×2,07–2,12 respecto a PyTorch; IoU medio 0,999998 sobre 29 PDFs). No se han publicado resultados de benchmarks estándar (mAP, F1 por clase, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo corre en CPU con ONNX Runtime; en GPU, el conjunto de pesos FP32 ocupa ~119,5 MB más activaciones para resolver la entrada 640 × 640, por lo que el requisito de VRAM es inferior a 1 GB para batch=1 en la práctica.
- GPU recomendadas: no hay benchmarks GPU publicados; el autor solo proporciona mediciones en CPU (4 hilos, ~987 ms por página). Por tamaño, cualquier GPU con ≥2 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, holgadamente, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU de portátil para pipelines offline.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` u otros de la API `ort.InferenceSession`), integrado en Docling mediante `OnnxRuntimeObjectDetectionEngine`. No consta soporte específico en vLLM, llama.cpp, Ollama ni TGI (son herramientas de modelos de lenguaje y no aplican a este detector).
- Latencia y throughput: ~987 ms/página con batch=1 y CPU de 4 hilos; ~2,73 s para un batch de 4 (es decir, ~683 ms por página). No hay mediciones GPU publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `docling-project/docling-layout-egret-large` | Detector D-FINE Large (PyTorch) | 31,1 M | 640 × 640 | Apache 2.0 | Hugging Face |
| `m92/docling-layout-egret-large-onnx` (este) | Exportación ONNX FP32 del anterior | 31,1 M | 640 × 640 | Apache 2.0 | Hugging Face |
| Otros detectores de layout habituales (LayoutLMv3, DiT, YOLO-doc) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos con otros detectores de layout (LayoutLMv3, DiT, YOLO, etc.) para elaborar una comparativa numérica.

## Limitaciones y advertencias

- El modelo solo detecta regiones de layout; no extrae texto ni realiza OCR por sí mismo. El contenido textual debe obtenerse con un motor posterior.
- No hay información disponible sobre sesgos del modelo, idiomas o dominios documentales de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de lenguaje (no es un LLM), pero sí puede producir falsos positivos o etiquetas erróneas en regiones ambiguas; las puntuaciones están ordenadas por confianza sigmoide y el umbral (0,3 o 0,5) debe calibrarse según el caso.
- Las coordenadas de salida requieren `orig_target_sizes` en orden [ancho, alto] para coincidir con el motor de Docling; el orden [alto, ancho] de `post_process_object_detection` de Hugging Face causaría desalineación de cajas.
- Diferencia numérica residual frente al modelo PyTorch original: hasta 5,039e-04 en scores y 0,0075 px en cajas (thr=0,3); aceptable para producción, pero a tener en cuenta si se replica el comportamiento exacto.
- No hay restricciones de licencia conocidas para uso comercial: Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el repositorio fue creado el 2026-12-26; no existe comunidad ni soporte documentado más allá de la model card.
- El tamaño del repositorio es 0,1 GB; no se han publicado pesos cuantizados (int8, fp16) que puedan reducir aún más el footprint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/docling-layout-egret-large-onnx
- Modelo base: https://huggingface.co/docling-project/docling-layout-egret-large
- Paper referenciado en tags: arxiv:2509.11720
- Archivo de paridad: `parity_report.json` en el repositorio
- Scripts de exportación y verificación en el repositorio: `export_layout_onnx.py`, `verify_parity.py`, `inference_example.py`, `requirements.txt`
