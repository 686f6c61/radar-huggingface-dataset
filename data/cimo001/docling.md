# cimo001/docling

## Resumen

cimo001/docling es una exportación a ONNX de dos componentes del proyecto Docling (IBM Research), empaquetados por el usuario cimo001: Docling-Layout-Heron, un detector de layout de página completa, y TableFormer, un modelo de reconocimiento de estructura de tablas. El repositorio tiene un tamaño aproximado de 0,8 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales.

El modelo resuelve el problema de la extracción estructurada de información a partir de documentos escaneados o en PDF: primero localiza regiones (tablas, encabezados, pies de página, fórmulas, listas, etc.) sobre la página completa y después reconstruye la rejilla de cada tabla detectada en formato OTSL (tabla de estructura reconocida). Al estar exportado a ONNX con formas fijas, se puede ejecutar con `onnxruntime` en CPU o GPU sin depender de PyTorch, lo que simplifica el despliegue en entornos de producción.

Es relevante porque Docling se ha consolidado como una alternativa open source a soluciones comerciales de parsing de documentos, y esta exportación ONNX reduce la fricción para integrar el pipeline en servicios ligeros o en entornos con requisitos estrictos de portabilidad. No es un modelo de lenguaje: no genera texto ni razona, únicamente produce detecciones y etiquetas estructurales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detección de objetos tipo transformer (DETR-like) para layout y encoder-decoder para estructura de tablas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32 (exportación ONNX con pesos en FP32; no se documentan variantes INT8/FP16) |
| Idiomas soportados | Multilingüe (etiquetas estructurales independientes del idioma; el reconocimiento de texto requiere OCR externo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data`) |

## Arquitectura y entrenamiento

El componente Docling-Layout-Heron sigue el esquema de un detector de objetos basado en transformer con consultas aprendidas: recibe una imagen RGB redimensionada a 640x640 en formato CHW con dimensión de batch, y produce 300 consultas por imagen con `logits` de 17 clases y `pred_boxes` en formato `[centerX, centerY, width, height]` normalizado en el rango 0..1. No aplica NMS internamente, por lo que el filtrado por umbral de confianza y la resolución de solapamientos deben hacerse en el código de postprocesado. Las 17 clases incluyen `caption`, `footnote`, `formula`, `list_item`, `page_footer`, `page_header`, `picture`, `section_header`, `table`, `text`, `title`, entre otras.

TableFormer se divide en tres grafos ONNX con formas fijas: un encoder que procesa un recorte de tabla de 448x448 y devuelve `memory` y `box`; un decoder autorregresivo que genera un tag por llamada con estado en un buffer de 6 capas y 1024 posiciones; y un cabezal `tableFormer_box` que predice clase y coordenadas por celda. La decodificación es greedy, arrancando en `<start>` y terminando en `<end>` o al alcanzar 1024 tags. El vocabulario de tags es OTSL: `fcel` (celda con contenido), `ecel` (celda vacía), `lcel` (fusionada con la izquierda), `ucel` (fusionada con la superior), `xcel` (fusionada con ambas), `ched` (cabecera de columna), `rhed` (cabecera de fila), `srow` (fila de sección) y `nl` (fin de fila).

No se dispone de información sobre el número de tokens, composición del dataset de entrenamiento, ni si hubo etapas de ajuste fino con RLHF o DPO. Se trata de una exportación de modelos previamente entrenados por el proyecto Docling, no de un entrenamiento nuevo del autor del repositorio.

## Capacidades

- Detección de layout de página completa con 17 clases estructurales (tablas, encabezados, pies, fórmulas, listas, imágenes, títulos, texto, etc.).
- Reconocimiento de estructura de tablas en formato OTSL, incluyendo celdas fusionadas horizontal y verticalmente, cabeceras de fila y columna, y filas de sección.
- Predicción de cajas delimitadoras por celda en el espacio del recorte de la tabla.
- Procesamiento multilingüe a nivel estructural: las etiquetas de layout y los tags OTSL son independientes del idioma del documento.
- Ejecución en CPU o GPU mediante `onnxruntime` / `onnxruntime-gpu`, con selección de proveedor, hilos y opciones de memoria configurables.
- No incluye OCR: el texto debe extraerse con un modelo OCR externo y asignarse a las celdas por solapamiento de cajas.
- No dispone de tool calling, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Digitalización de facturas y documentos financieros: el detector de layout localiza las tablas de importes y TableFormer reconstruye la rejilla; un OCR posterior rellena el contenido. Adecuado porque el pipeline separa estructura y texto, facilitando el mantenimiento de cada etapa.
- Extracción de tablas de informes técnicos y científicos en PDF: se detectan las regiones `table` con Docling-Layout-Heron y se procesan individualmente con TableFormer para obtener una representación OTSL que se puede convertir a CSV, HTML o Markdown.
- Indexación de documentos para sistemas RAG: el layout permite segmentar el documento en bloques semánticos (títulos, secciones, listas, tablas) antes de trocearlo, lo que mejora la calidad de los chunks frente a un troceado ciego por caracteres.
- Procesamiento de formularios y documentos administrativos: la detección de `section_header`, `list_item` y `page_header`/`page_footer` permite descartar ruido (cabeceras repetidas, numeración de página) y conservar solo el contenido útil.
- Automatización de pipelines de archivo documental: al ejecutarse con `onnxruntime` sin dependencias de PyTorch, se puede integrar en servicios contenerizados ligeros o en entornos con GPU modesta, reduciendo el coste de infraestructura frente a soluciones basadas en modelos generativos.
- Extracción de tablas de estados de cuenta bancarios: TableFormer maneja celdas fusionadas (`lcel`, `ucel`, `xcel`) y cabeceras (`ched`, `rhed`), lo que es habitual en extractos bancarios con columnas de conceptos agrupadas.
- Control de calidad en digitalización masiva: las puntuaciones de confianza de las detecciones (por ejemplo, 0,95 para una tabla) permiten marcar páginas para revisión manual cuando la confianza cae por debajo de un umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 0,8 GB en disco, lo que da una cota superior del espacio de pesos en FP32; la VRAM en inferencia será del orden de 1-2 GB incluyendo activaciones y buffers de `onnxruntime`.
- GPU recomendadas: cualquier GPU con soporte CUDA para `onnxruntime-gpu`; el modelo es lo suficientemente pequeño como para ejecutarse en GPUs de gama media. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos 2-4 GB de VRAM, aunque no se documenta una cifra exacta.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (GPU), con selección de proveedor de ejecución, número de hilos y opciones de memoria. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El ejemplo del repositorio muestra la inferencia sobre una página completa y sobre un recorte de tabla, pero sin mediciones de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| cimo001/docling (este) | Detección de layout + estructura de tablas en ONNX | Imagen 640x640 (layout) y 448x448 (tabla) | Apache 2.0 | Hugging Face |
| Docling original (docling-project) | Pipeline completo de parsing de documentos | Documento completo (PDF, DOCX, imágenes) | MIT / Apache 2.0 según componente | GitHub y Hugging Face |
| LayoutLMv3 | Modelo multimodal texto+layout | Texto + cajas + imagen | Licencia propia (no comercial en algunas variantes) | Hugging Face |
| Table Transformer (Microsoft) | Detección de tablas y estructura | Imagen de página o tabla | MIT | Hugging Face |

La comparativa se basa en características públicas de los proyectos; no se dispone de datos de rendimiento comparativo en la información proporcionada. La principal diferencia de esta ficha frente a Docling original es que aquí se ofrece únicamente la exportación ONNX de dos componentes (layout y tablas), sin el resto del pipeline (OCR, conversión a Markdown, etc.).

## Limitaciones y advertencias

- No incluye OCR: el texto de las celdas debe obtenerse con un modelo externo y asignarse por solapamiento de cajas, lo que añade una etapa y posibles errores de alineación.
- El detector de layout no aplica NMS internamente; una misma caja puede aparecer con dos etiquetas distintas y el solapamiento debe resolverse en el postprocesado.
- La salida del detector está limitada a 300 consultas por imagen, lo que puede ser insuficiente en páginas muy densas.
- TableFormer está limitado a 1024 tags por tabla; tablas muy grandes pueden truncarse.
- TableFormer espera un recorte de una sola tabla, no una página completa: es necesario encadenar primero el detector de layout y recortar cada región `table`.
- Los grafos ONNX tienen formas fijas (640x640 para layout, 448x448 para tabla), lo que impide procesar entradas de resolución arbitraria sin reescalado previo.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre documentos mayoritariamente occidentales puede tener un rendimiento inferior en layouts no representados en su dataset de entrenamiento.
- Riesgo de alucinación estructural: el modelo puede predecir etiquetas o tags OTSL incorrectos en documentos con layouts atípicos o baja calidad de escaneo; se recomienda umbral de confianza y revisión humana en casos críticos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de docling-project y conviene verificar las condiciones de los componentes originales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere que es una exportación reciente y poco validada por la comunidad; no hay evidencia pública de su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cimo001/docling
- Repositorio de ejemplos y pruebas: https://github.com/cimo/One_workspace
- Imagen de prueba (página completa): https://github.com/cimo/One_workspace/blob/main/file/test/invoice/jp_1.jpg
- Imagen de prueba (tabla): https://github.com/cimo/One_workspace/blob/main/file/test/table/1.jpg
- Proyecto Docling (modelo base): https://github.com/docling-project/docling
