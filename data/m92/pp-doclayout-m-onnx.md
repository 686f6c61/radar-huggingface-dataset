# m92/pp-doclayout-m-onnx

## Resumen

PP-DocLayout-M en formato ONNX es una conversión no oficial del detector de layout documental `PaddlePaddle/PP-DocLayout-M`, publicada por el usuario m92. Resuelve la tarea de análisis de maquetación de documentos (detección de bloques como párrafos, tablas, figuras, fórmulas o encabezados) mediante un detector de objetos PicoDet-L/GFL con 23 clases, distribuido como grafo ONNX FP32 de 22,41 MB y ejecutable con ONNX Runtime sin dependencia alguna de PaddlePaddle.

Su relevancia radica en que permite ejecutar el detector íntegramente en CPU con una latencia medida de unos 346 ms por página en un portátil (Intel Core i3-1215U), lo que lo convierte en una pieza adecuada para pipelines de extracción de documentos (PDF nativos y escaneados) en entornos sin GPU. Es, además, el detector de layout por defecto del motor ParseExtract, y se ofrece una variante más ligera (`m92/pp-doclayout-s-onnx`, 4,69 MB, ~48 ms/página).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PicoDet-L / GFL (deteccion de objetos, 23 clases de layout documental) |
| Parametros totales | no disponible (el grafo ONNX ocupa 22,41 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | FP32 (unico formato publicado en este repositorio) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opsets 14, IR version 7); incluye `inference.yml`, `config.json` y `checksums.sha256` |
| Entrada | `image` float32 [1, 3, 640, 640], RGB, /255, normalizacion ImageNet; `scale_factor` float32 [1, 2] |
| Salida | `boxes` (clase, score, x1, y1, x2, y2) y `num` |
| Tamano del fichero | 22,41 MB (23.499.360 bytes) |
| Lote recomendado | batch_size = 1 (por `multiclass_nms3`) |

Clases detectadas (23): `paragraph_title`, `image`, `text`, `number`, `abstract`, `content`, `figure_title`, `formula`, `table`, `table_title`, `reference`, `doc_title`, `footnote`, `header`, `algorithm`, `footer`, `seal`, `chart_title`, `chart`, `formula_number`, `header_image`, `footer_image`, `aside_text`.

## Arquitectura y entrenamiento

El modelo subyacente es `PaddlePaddle/PP-DocLayout-M`, un detector de objetos de una etapa basado en PicoDet-L con cabeza GFL (Generalized Focal Loss), diseñado específicamente para detección de layout documental en 23 clases. La conversión a ONNX se realizó con `paddle2onnx==2.1.0`, `paddlepaddle==3.1.0` y `onnx==1.17.0`, generando un grafo FP32 con operador `multiclass_nms3` que incluye la fase de NMS dentro del propio grafo.

No se dispone en la información proporcionada de detalles sobre el conjunto de entrenamiento (número de tokens o imágenes, composición del dataset, técnicas de aumento de datos o procesos de ajuste posteriores). El único dato de rendimiento reportado por el autor original es un mAP(0.5) de 75,2 % sobre un benchmark de 500 imágenes de PaddlePaddle. La conversión preserva los pesos originales bajo licencia Apache 2.0 y añade `inference.yml` con la lista de etiquetas y el umbral de dibujo (`draw_threshold`, 0,5 por defecto).

## Capacidades

- Detección de 23 clases de elementos de layout documental (texto, títulos, tablas, figuras, gráficos, fórmulas, encabezados, pies de página, sellos, referencias, etc.).
- Salida de cajas delimitadoras con clase, puntuación de confianza y coordenadas, más el contador `num`.
- Escalado de coordenadas mediante el tensor `scale_factor` para mapear las detecciones a la resolución original de la página.
- Ejecución íntegra en CPU con ONNX Runtime (`CPUExecutionProvider`), sin PaddlePaddle.
- Integración con `paddleocr`/PaddleX mediante `LayoutDetection(..., engine="onnxruntime")`.
- Uso directo como detector por defecto en ParseExtract (Python + Rust) para conversión de PDFs e imágenes a Markdown/JSON.
- Compatibilidad declarada con Python, Rust, C#, Go y Node.js a través de ONNX Runtime.
- NMS integrado en el grafo (`layout_nms`/`multiclass_nms3`), con batch fijo a 1.
- Capacidades multilingües limitadas a en y zh en la metadata del modelo.

## Casos de uso

- Digitalización de PDFs escaneados a Markdown: el detector identifica bloques (títulos, párrafos, tablas, figuras) y permite ordenar el contenido antes de aplicar OCR, mejorando la estructura del resultado final.
- Extracción estructurada de documentos financieros o administrativos: al localizar tablas, encabezados y pies, se puede segmentar la página y aplicar extracción específica por tipo de bloque.
- Procesado por lotes en servidores sin GPU: con ~346 ms por página en CPU de portátil y 22,41 MB de peso, es viable procesar grandes volúmenes documentales en infraestructura CPU estándar.
- Preprocesado para pipelines RAG: la detección de layout permite trocear documentos respetando la estructura (tablas aisladas, títulos como encabezados de sección) antes de generar embeddings.
- Integración en ParseExtract como motor por defecto: permite convertir PDFs nativos y escaneados a Markdown/JSON con `DocumentConverter` sin configurar modelos adicionales.
- Servicios de extracción vía API (FastAPI, CLI o servidor MCP) sobre documentos cargados por el usuario, usando el detector como fase previa de segmentación.
- Análisis de documentos científicos: detección específica de fórmulas, números de fórmula, títulos de figura y referencias para reconstruir la estructura de artículos.
- Portabilidad multiplataforma: al ser ONNX, se puede incrustar en aplicaciones de escritorio o servicios en Rust, C#, Go o Node.js sin dependencias de PaddlePaddle.

## Benchmarks y rendimiento

Datos reportados en la model card para la conversión ONNX:

| Benchmark | Tamano | Latencia media CPU / pagina |
|---|---:|---:|
| 40 paginas estratificadas (layout, table, chart, text; 150 DPI) | 22,41 MB | 345,9 ms (376 cajas detectadas) |
| Una pagina PDF de politica | 22,41 MB | 210,2 ms (6,6x mas rapido que PP-DocLayout_plus-L FP32) |

Entorno de medida: Intel Core i3-1215U (12.ª generación), Windows, `onnxruntime 1.32.0`, `intra_op_num_threads=4`, `batch_size=1`, `layout_nms=True`.

| Metrica reportada por el autor original | Valor |
|---|---|
| mAP(0.5) en benchmark de 500 imagenes (PaddlePaddle) | 75,2 % |

## Requisitos de hardware

- Inferencia en CPU: sin necesidad de GPU; se recomienda al menos 4 hilos (`intra_op_num_threads=4`) para acercarse a las latencias medidas.
- VRAM estimada para GPU: no disponible en la documentación; el grafo FP32 ocupa 22,41 MB, por lo que cabe holgadamente en cualquier GPU consumer (incluso en tarjetas de gama baja).
- GPU recomendadas: cualquiera con soporte de ONNX Runtime (CUDA/TensorRT), aunque el caso de uso declarado es CPU.
- Cabe en GPU consumer: sí, con margen amplio (tamaño del grafo muy reducido).
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), `paddleocr`/PaddleX con `engine="onnxruntime"`, ParseExtract (Python + Rust), FastAPI, CLI, Docker y servidor MCP según la documentación de ParseExtract.
- Latencia medida: ~346 ms/página (40 páginas estratificadas, 150 DPI) y ~210 ms en una página suelta en i3-1215U.
- Throughput: no disponible de forma explícita; se puede estimar a partir de la latencia por página con batch 1.
- Restricción de lote: batch_size = 1 por el operador `multiclass_nms3` incluido en el grafo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/pp-doclayout-m-onnx` (este) | 22,41 MB FP32 ONNX | Deteccion de layout, 23 clases | ~346 ms/pagina en i3-1215U; mAP(0.5) 75,2 % (autor original) | Apache 2.0 | ONNX + ParseExtract + PaddleOCR |
| `m92/pp-doclayout-s-onnx` | 4,69 MB | Deteccion de layout (variante ligera) | ~48 ms/pagina | Apache 2.0 (presumible, misma base) | ONNX |
| `PaddlePaddle/PP-DocLayout-M` (original) | no disponible | Deteccion de layout, 23 clases | mAP(0.5) 75,2 % | Apache 2.0 | PaddlePaddle/PaddleX |
| `PP-DocLayout_plus-L` (FP32) | mayor que este | Deteccion de layout | 6,6x mas lento que este segun la model card | no disponible en la informacion | PaddlePaddle |

## Limitaciones y advertencias

- Es una conversión de terceros no oficial: los pesos pertenecen a PaddlePaddle (`PaddlePaddle/PP-DocLayout-M`), con licencia Apache 2.0; conviene verificar la procedencia y las condiciones en el repositorio upstream.
- La metadata declara idiomas en y zh; no hay evidencia de entrenamiento específico para otros idiomas.
- El grafo incluye `multiclass_nms3`, por lo que hay que usar batch_size = 1; no admite procesar varias imágenes simultáneamente en una misma ejecución.
- Es un detector de layout, no un modelo de OCR: no reconoce texto ni contenido semántico, solo regiones.
- No se publican datos detallados de entrenamiento, sesgos ni evaluación en dominios diversos; el mAP reportado proviene del autor original y no está desglosado por clase.
- El preprocesado debe replicarse exactamente (redimensionado 640x640 con interpolación bicúbica, conversión BGR a RGB, normalización /255 con media y desviación ImageNet, tensor `scale_factor`); cualquier desviación degrada las detecciones.
- Riesgo de falsos positivos y falsos negativos en documentos con maquetaciones atípicas o mal escaneados; conviene ajustar `draw_threshold` (0,5 por defecto).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución del proyecto upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción fuera del proyecto ParseExtract.
- Verificar la integridad del grafo con `sha256sum -c checksums.sha256` antes de desplegarlo.
- La latencia reportada depende del hardware y de los hilos configurados; no es extrapolable directamente a otros procesadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/pp-doclayout-m-onnx
- Modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayout-M
- Variante ligera: https://huggingface.co/m92/pp-doclayout-s-onnx
- ParseExtract (repositorio): https://github.com/parseextract/parseextract
- ParseExtract (documentación): https://parseextract.com/docs
- ParseExtract (ejemplos): https://parseextract.com/examples
- Licencia Apache 2.0: https://huggingface.co/PaddlePaddle/PP-DocLayout-M
