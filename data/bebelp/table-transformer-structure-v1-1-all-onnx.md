# bebelp/table-transformer-structure-v1.1-all-onnx

## Resumen

`bebelp/table-transformer-structure-v1.1-all-onnx` es una exportación a ONNX (opset 17) del modelo `microsoft/table-transformer-structure-recognition-v1.1-all`, desarrollado originalmente por Microsoft Research. Se trata de un modelo de detección de objetos especializado en el reconocimiento de la estructura interna de tablas en documentos: identifica filas, columnas, celdas, encabezados y regiones con spanning (celdas combinadas). El problema que resuelve es la extracción fiable de la estructura tabular a partir de imágenes de documentos, un paso previo imprescindible para convertir tablas en datos estructurados (CSV, JSON, HTML).

Esta variante concreta no aporta pesos nuevos ni fine-tuning: es un volcado sin modificar del modelo original en formato ONNX, pensado para ejecutar inferencia con `onnxruntime` sin dependencia de PyTorch. El archivo pesa 115.816.374 bytes (aproximadamente 110 MiB) y el repositorio ocupa 0,1 GB. La arquitectura subyacente es un DETR (Detection Transformer) adaptado a tablas, con backbone ResNet y decoder transformer, entrenado sobre el dataset PubTables-1M. La licencia es MIT y el pipeline declarado es `object-detection`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer (DETR) con backbone ResNet y decoder transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en float32; sin variantes cuantizadas publicadas en este repo) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17), archivo `tatr-structure-v1.1-all.onnx` |

## Arquitectura y entrenamiento

El modelo base es un Table Transformer de Microsoft Research, derivado de la familia DETR (Detection Transformer). Emplea un backbone convolucional ResNet para extraer características de la imagen del documento y un decoder transformer que predice conjuntos de cajas delimitadoras y etiquetas de clase mediante matching bipartito, sin necesidad de anchors ni NMS. En la tarea de reconocimiento de estructura, las clases detectadas cubren elementos como fila, columna, celda, encabezado de tabla, encabezado de fila, encabezado de columna y regiones con spanning.

El entrenamiento del modelo original se realizó sobre PubTables-1M, un corpus de aproximadamente un millón de tablas extraídas de documentos científicos y técnicos, con anotaciones de estructura. La exportación ONNX se generó con `torch.onnx.export` en opset 17 a partir de los pesos originales de Hugging Face, sin modificar ni reentrenar los pesos, según indica la model card. La entrada es `pixel_values` (`float32`, forma `[1, 3, h, w]`, normalización ImageNet) y las salidas son `logits` y `boxes`.

## Capacidades

- Detección de estructura de tablas en imágenes de documentos: filas, columnas, celdas, encabezados y celdas combinadas.
- Predicción de cajas delimitadoras con etiquetas de clase (pipeline `object-detection`).
- Inferencia en ONNX Runtime sin PyTorch, lo que simplifica el despliegue en entornos de producción ligeros.
- Ejecución en CPU o GPU según el proveedor de ejecución de ONNX Runtime.
- Procesamiento sobre imágenes normalizadas con ImageNet (entrada `pixel_values`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de pensamiento ni de generación de texto.

## Casos de uso

- Digitalización de tablas en PDF escaneados: el modelo detecta filas, columnas y celdas sobre la imagen renderizada de cada página, y un postprocesado reconstruye la tabla en CSV o JSON para su ingesta en bases de datos.
- Extracción de tablas financieras en informes anuales: al identificar encabezados de fila y columna, permite mapear valores a métricas contables y alimentar pipelines de análisis financiero.
- Procesamiento de literatura científica: PubTables-1M procede de papers, por lo que el modelo es adecuado para extraer tablas de resultados de artículos y construir corpus estructurados.
- Integración en pipelines de Document AI con ONNX Runtime: al no requerir PyTorch, se puede desplegar en servicios ligeros, contenedores reducidos o entornos edge con `onnxruntime`.
- Automatización de extracción en facturas y albaranes con tablas: la detección de celdas y encabezados sirve de base para OCR posterior por celda y validación de importes.
- Enriquecimiento de repositorios documentales: indexar la estructura de tablas para búsqueda y recuperación (RAG) sobre documentos técnicos con tablas complejas.
- Control de calidad de digitalización: comparar la estructura detectada con la esperada para detectar páginas mal escaneadas o tablas truncadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX pesa aproximadamente 110 MiB en float32; en la práctica la inferencia cabe en menos de 1 GB de VRAM o RAM, dependiendo de la resolución de entrada y del proveedor de ejecución.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT), incluidas RTX 3060, RTX 4090, A100 y H100; el modelo es lo bastante pequeño para no requerir GPUs de gama alta.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), y cualquier runtime compatible con ONNX como OpenVINO o tract; no requiere vLLM, llama.cpp ni Ollama, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la resolución de la imagen y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bebelp/table-transformer-structure-v1.1-all-onnx | no disponible | no aplica (vision) | Deteccion de estructura de tablas | MIT | ONNX en Hugging Face |
| microsoft/table-transformer-structure-recognition-v1.1-all | no disponible | no aplica (vision) | Deteccion de estructura de tablas | MIT | Pesos originales en Hugging Face |
| microsoft/table-transformer-detection | no disponible | no aplica (vision) | Deteccion de tablas en pagina | MIT | Pesos originales en Hugging Face |

La diferencia principal entre esta variante y el modelo original de Microsoft es únicamente el formato: ONNX (opset 17) frente a pesos PyTorch/safetensors. El modelo de detección de tablas de Microsoft resuelve la tarea previa (localizar la tabla en la página), mientras que este resuelve la estructura interna de la tabla ya localizada.

## Limitaciones y advertencias

- Es una exportación sin modificar: no incorpora mejoras ni correcciones respecto al modelo original de Microsoft.
- Modelo puramente de visión: no procesa texto, no tiene capacidades multilingües ni de generación.
- Riesgo de detecciones imprecisas en tablas con layouts muy irregulares, baja resolución o escaneos ruidosos; el postprocesado de cajas y el umbral de confianza son críticos.
- La entrada está fijada a normalización ImageNet y forma `[1, 3, h, w]`; no se documentan tamaños máximos de imagen.
- No se publican métricas de rendimiento ni benchmarks en el repositorio; la evaluación debe realizarse sobre el conjunto de validación propio.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar los términos del modelo base de Microsoft y del dataset PubTables-1M.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026; no hay evidencia de mantenimiento ni de validación comunitaria.
- No se proporcionan variantes cuantizadas (int8, fp16) en este repositorio, por lo que el despliegue en edge debe cuantizar por su cuenta si lo necesita.

## Enlaces

- Repositorio ONNX: https://huggingface.co/bebelp/table-transformer-structure-v1.1-all-onnx
- Modelo base: https://huggingface.co/microsoft/table-transformer-structure-recognition-v1.1-all
- Modelo de detección de tablas relacionado: https://huggingface.co/microsoft/table-transformer-detection
