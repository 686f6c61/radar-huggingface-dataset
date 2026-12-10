# masahiroid/table-transformer-detection-coreml

## Resumen

`table-transformer-detection-coreml` es una conversión no oficial a Core ML del modelo `microsoft/table-transformer-detection`, desarrollada por el usuario masahiroid. El modelo original, creado por Microsoft Research, es un detector de tablas basado en la arquitectura DETR (ResNet-18 como backbone) que localiza tablas y tablas rotadas en imágenes de documentos. Esta versión empaqueta los pesos en formato Core ML (`mlprogram`) para su ejecución nativa en iOS y macOS, lo que permite integrar detección de tablas en aplicaciones Apple sin depender de PyTorch ni de un servidor remoto.

La relevancia de esta conversión es práctica: el modelo original está pensado para pipelines de Python, mientras que esta versión ofrece un artefacto de 0,1 GB con precisión float16 y entrada fija de 800x800 píxeles, listo para `coremltools` y para el runtime de Core ML en dispositivos Apple. Al tratarse de un modelo DETR de un solo paso (sin decodificador autorregresivo), la conversión es directa mediante `torch.jit.trace` y `coremltools`, sin necesidad de parches.

El modelo tiene 28,8 millones de parámetros, detecta dos clases ("table" y "table rotated") y genera 15 consultas de objeto por imagen. Es una pieza especializada dentro de un pipeline de análisis documental, no un modelo generativo: su función es exclusivamente la detección de regiones de tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (ResNet-18 backbone + transformer encoder-decoder de detección) |
| Parametros totales | 28,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | float16 (única precisión publicada en el repo) |
| Idiomas soportados | en, ja (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Core ML `mlpackage` (`mlprogram`, `minimum_deployment_target=macOS14`) |
| Entrada | 800x800, NCHW, tamaño fijo, más `pixel_mask` de 800x800 |
| Salidas | `logits` (15, 3) y `pred_boxes` (15, 4) normalizadas (cx, cy, w, h) |
| Clases | 0: table, 1: table rotated, 2: no object |
| Modelo base | microsoft/table-transformer-detection |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es DETR aplicado a detección de tablas: un backbone ResNet-18 extrae características de la imagen de entrada y un transformer encoder-decoder genera un conjunto fijo de 15 predicciones de objeto, cada una con logits de clase y una caja normalizada. Al no haber decodificador autorregresivo, la inferencia es un único forward pass, lo que simplifica tanto el despliegue como la conversión a Core ML. La conversión se realizó con `torch.jit.trace` y `coremltools`, sin monkeypatches, y asume que `pixel_mask` es siempre todo unos (una sola imagen, sin padding).

No se dispone de información sobre los datos de entrenamiento del modelo original en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO). El modelo base fue publicado por Microsoft Research dentro del proyecto Table Transformer, orientado a comprensión de documentos. La conversión conserva los pesos originales en float16 y no aplica destilación ni fine-tuning adicional.

## Capacidades

- Detección de tablas en imágenes de documentos, incluyendo tablas con orientación rotada.
- Salida de cajas delimitadoras normalizadas (centro, ancho y altura) y puntuaciones de clase para 15 consultas por imagen.
- Inferencia en un solo paso, apta para ejecución en dispositivo (on-device) en iOS y macOS.
- Ejecución nativa mediante Core ML, sin dependencias de PyTorch en el runtime de destino.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No procesa texto ni lenguaje natural: las etiquetas de idioma (en, ja) corresponden a la documentación, no a capacidades lingüísticas.
- No incluye visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de documentos en apps iOS: integrar el `.mlpackage` en una app de escaneo para localizar tablas antes de recortarlas y enviarlas a un OCR o a un modelo de extracción de tablas.
- Preprocesado en pipelines de OCR: usar las cajas detectadas para recortar regiones de tabla y alimentar un motor de reconocimiento estructurado, reduciendo el ruido de texto fuera de tabla.
- Archivado documental en macOS: procesar lotes de PDF o imágenes renderizadas en una herramienta de escritorio para indexar páginas que contienen tablas.
- Control de calidad de digitalizaciones: detectar páginas donde el detector no encuentra tablas esperadas para marcar revisiones manuales.
- Extracción de tablas rotadas: el modelo distingue la clase "table rotated", útil en escaneos de documentos girados que requieren corrección de orientación previa.
- Procesamiento offline y con privacidad: al ejecutarse on-device con Core ML, permite analizar documentos sensibles sin enviar imágenes a un servidor.
- Filtrado previo en sistemas de gestión documental: descartar o priorizar páginas con tablas antes de aplicar modelos más costosos de comprensión de documentos.

## Benchmarks y rendimiento

La model card solo reporta una comparación de fidelidad de la conversión frente a la referencia PyTorch en fp32 sobre una imagen de validación de COCO:

| Metrica | Resultado |
|---|---|
| Similitud coseno de logits | 0,9999995 |
| Similitud coseno de cajas | 1,0 |
| Acuerdo de etiquetas | 100% |

No se han publicado resultados de benchmarks estándar (mAP, precisión/recall en PubTables-1M u otros) en la información disponible. Tampoco se reportan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU dedicada; el modelo está pensado para el runtime de Core ML en Apple Silicon y GPUs integradas.
- Tamaño en disco: aproximadamente 0,1 GB para el repositorio; los pesos en float16 ocupan del orden de decenas de MB.
- GPU recomendadas: no disponible para CUDA; el destino es Apple Silicon (M1 en adelante) y GPUs integradas de Mac, además de los SoC de iPhone e iPad compatibles con `minimum_deployment_target=macOS14`.
- Cabe en hardware de consumo Apple: sí, por su tamaño (28,8 M de parámetros) y su entrada fija de 800x800.
- Opciones de despliegue: Core ML (`coremltools` en Python, Core ML framework en Swift/Objective-C). No se distribuye en GGUF ni en safetensors, por lo que vLLM, llama.cpp, Ollama y TGI no son aplicables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masahiroid/table-transformer-detection-coreml | 28,8 M | 800x800 fija | Core ML fp16 | MIT | Hugging Face |
| microsoft/table-transformer-detection | 28,8 M | 800x800 | PyTorch (safetensors/bin) | MIT | Hugging Face |
| microsoft/table-transformer-structure-recognition | no disponible | 1000x1000 | PyTorch | MIT | Hugging Face |

La comparación directa más relevante es con el modelo base de Microsoft: misma arquitectura y pesos, pero distinto formato y runtime. La variante de reconocimiento de estructura resuelve una tarea complementaria (identificar filas, columnas y celdas), no la detección de tablas. No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada ni validada por Microsoft; el soporte y las garantías dependen del autor de la conversión.
- Entrada fija de 800x800 y `pixel_mask` siempre a unos: el padding por lotes con preservación de aspecto no está verificado, lo que limita el procesamiento por lotes heterogéneo.
- Solo detecta tablas: no reconoce estructura interna (filas, columnas, celdas) ni extrae contenido; requiere modelos complementarios.
- Riesgo de falsos negativos y positivos en documentos con tablas parciales, muy pequeñas o con solapamientos; no se reportan métricas de precisión en producción.
- Solo se ha validado la fidelidad numérica frente a PyTorch en una única imagen de COCO, no en un conjunto amplio.
- Las etiquetas de idioma (en, ja) no implican capacidades multilingües del modelo, que no procesa texto.
- Licencia MIT: permite uso comercial, pero conviene conservar los avisos de copyright del modelo base y de la conversión.
- Al ser un artefacto Core ML, no es portable a entornos Linux/Windows con CUDA sin reconvertir el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/table-transformer-detection-coreml
- Modelo base: https://huggingface.co/microsoft/table-transformer-detection
- Documentación de Core ML: https://developer.apple.com/documentation/coreml
- Herramienta de auditoría del autor: https://github.com/masahiroid/model-audit-lite
- README en japonés: https://huggingface.co/masahiroid/table-transformer-detection-coreml/blob/main/README.ja.md
