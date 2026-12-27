# m92/pp-doclayout-m-onnx

## Resumen

PP-DocLayout-M ONNX es una conversión a formato ONNX del modelo PaddlePaddle PP-DocLayout-M, un detector de maquetación de documentos basado en la arquitectura PicoDet-L/GFL con 23 clases de layout. Lo publica el usuario m92 como conversión de terceros no oficial, manteniendo la licencia Apache 2.0 del modelo original. Su propósito es permitir la inferencia en CPU sin dependencia de PaddlePaddle, usando únicamente ONNX Runtime.

El modelo detecta y clasifica regiones de una página como párrafos, títulos, tablas, figuras, fórmulas, encabezados o pies de página, lo que lo hace útil como etapa previa en pipelines de extracción de documentos (parse/extract). La conversión FP32 ocupa 22,41 MB, opera con entrada fija de 640x640 y, según la model card, alcanza 159,81 ms por página en una CPU Intel i3-1215U, unas 9,92 veces más rápido que PaddlePaddle en CPU sin MKLDNN.

Es relevante ahora por la proliferación de flujos de extracción documental (Docling, PaddleOCR, parse/extract) que necesitan modelos de layout ligeros y portables. La paridad reportada con el modelo original es prácticamente exacta (IoU medio de 0,9999996 en 29 PDFs) y no requiere GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PicoDet-L / GFL (detección de objetos) |
| Parametros totales | no disponible en la informacion proporcionada (tamano del fichero ONNX FP32: 22,41 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión sin ventana de contexto textual) |
| Tipos de cuantizacion | FP32 (unica version disponible en este repositorio) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 14, IR version 7) |

## Arquitectura y entrenamiento

El modelo subyacente es PP-DocLayout-M, un detector PicoDet-L con cabeza GFL orientado a análisis de maquetación documental, con 23 clases de layout (para más detalle: paragraph_title, image, text, number, abstract, content, figure_title, formula, table, table_title, reference, doc_title, footnote, header, algorithm, footer, seal, chart_title, chart, formula_number, header_image, footer_image, aside_text). La entrada es una imagen RGB de 640x640 normalizada con media y desviación estándar de ImageNet en formato CHW, más un tensor `scale_factor` con las relaciones de reescalado respecto a las dimensiones originales. La salida consta de una matriz `[N, 6]` con clase, puntuación y coordenadas de caja en píxeles de la imagen original, y un entero con el número de detecciones.

La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o ajuste fino específico. La conversión a ONNX se realizó con `paddle2onnx==2.1.0`, `paddlepaddle==3.1.0` y `onnx==1.17.0`. Debido a la operación `multiclass_nms3`, la inferencia está restringida a `batch_size=1`. Se incluyen `inference.yml`, `config.json` y sumas de verificación SHA-256.

## Capacidades

- Detección de 23 clases de layout documental en páginas escaneadas o PDFs rasterizados.
- Localización de cajas con puntuación de confianza y NMS integrado.
- Inferencia en CPU sin dependencia de PaddlePaddle, mediante ONNX Runtime y `CPUExecutionProvider`.
- Integración con PaddleOCR/PaddleX usando `engine="onnxruntime"`.
- Ejecución desde Python, Rust, C#, Go y Node.js a través de ONNX Runtime.
- Entrada de imagen de 640x640 con reescalado interno; salida en coordenadas de la imagen original.
- Idiomas declarados en, zh (los nombres de clase están en inglés; el idioma refleja el dominio de los documentos).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multietapa.

## Casos de uso

- Digitalización de facturas y formularios: el modelo puede segmentar encabezados, tablas y campos de texto en páginas escaneadas para alimentar un OCR posterior, con 23 categorías de layout y ejecución en CPU sin GPU.
- Preprocesado en pipelines de extracción documental (parse/extract): colegir bloques de texto, tablas, figuras y títulos antes de aplicar OCR o modelos de comprensión de documentos, usando la API de ONNX Runtime directamente.
- Integración con PaddleOCR/PaddleX: sustituir la inferencia nativa de Paddle por ONNX Runtime con `engine="onnxruntime"` para reducir la huella de dependencias en servidores.
- Procesamiento de PDFs en lotes en servidores sin GPU: la latencia reportada de 159,81 ms por página en un i3-1215U permite procesar cientos de páginas por minuto en hardware modesto.
- Análisis de maquetación en documentos académicos o técnicos: detectar fórmulas, referencias, pies de página y títulos de tablas con etiquetas específicas de publicaciones científicas.
- Microservicios portables en Rust, Go, C# o Node.js: el modelo ONNX de 22,41 MB cabe en contenedores pequeños y permite embeber detección de layout en servicios backend ligeros.
- Enriquecimiento de archivos corporativos (pólizas, informes, contratos): separar encabezados, pies, sellos y texto auxiliar para indexar y clasificar documentos con menor contaminación de texto irrelevante.

## Benchmarks y rendimiento

| Prueba | Tamaño | Latencia media por página | Notas |
|---|---:|---:|---|
| 29 PDFs del conjunto Docling (`scale=2.0`) | 22,41 MB | 159,81 ms | 9,92x frente a Paddle CPU sin MKLDNN (1585,60 ms) |
| 40 páginas estratificadas (layout, table, chart, text, 150 DPI) | 22,41 MB | 345,9 ms | 376 cajas detectadas |
| Una página de póliza PDF | 22,41 MB | 210,2 ms | 6,6x más rápido que PP-DocLayout_plus-L FP32 |

Medidas en Intel Core i3-1215U (12.ª generación, Windows, onnxruntime 1.32.0, `intra_op_num_threads=4`, `batch_size=1`, `layout_nms=True`). Paridad frente a Paddle nativo sobre 29 PDFs Docling: coincidencia de conteo y etiquetas 29/29 (100%), IoU medio 0,9999996, diferencia máxima de puntuación 8,05e-7 y diferencia máxima de caja 0,0006 px. mAP(0.5) reportado por el modelo original: 75,2% (benchmark de 500 imágenes de PaddlePaddle).

## Requisitos de hardware

- VRAM estimada: 0 GB, inferencia exclusiva en CPU.
- GPU recomendadas: no aplica; no se reportan pruebas con GPU.
- Cabe en cualquier CPU consumer; la benchmark se realizó en un Intel Core i3-1215U con 4 hilos de inferencia.
- Despliegue: ONNX Runtime (Python, Rust, C#, Go, Node.js) y PaddleOCR/PaddleX con `engine="onnxruntime"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia: 159,81 ms/página en el conjunto Docling; 345,9 ms en 40 páginas estratificadas; 210,2 ms en una página de póliza.
- Throughput: no disponible de forma explícita; con `batch_size=1` obligatorio, la concurrencia se gestionaría mediante múltiples procesos.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Latencia/CPU reportada | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| m92/pp-doclayout-m-onnx | ONNX FP32 | 22,41 MB | 159,81 ms (i3-1215U) | Apache 2.0 | Hugging Face |
| PaddlePaddle/PP-DocLayout-M | Paddle | no disponible | 1585,60 ms (CPU sin MKLDNN) | Apache 2.0 | Hugging Face |
| m92/pp-doclayout-s-onnx | ONNX FP32 | 4,69 MB | ~48 ms | Apache 2.0 | Hugging Face |
| PP-DocLayout_plus-L FP32 | Paddle | no disponible | 210,2 ms (página de póliza) | no disponible | PaddlePaddle |

La variante S de m92 es la alternativa ultraligera para escenarios con presupuesto de latencia muy ajustado; el modelo original de PaddlePaddle mantiene las mismas pesas pero queda ligado a su framework de inferencia. La comparativa detallada de precisiones entre variantes S y M no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La model card indica que el cálculo de una clase distinta de `fetch_name_0` y `fetch_name_1` requiere usar `batch_size=1`; no se garantiza el comportamiento con lotes mayores.
- Es una conversión de terceros no oficial; la procedencia y la licencia corresponden al modelo original `PaddlePaddle/PP-DocLayout-M` (Apache 2.0), pero no han sido avaladas por PaddlePaddle.
- El generador emite un aviso sobre `pd_op.multiclass_nms3` que restringe la inferencia a `batch_size=1`.
- Los idiomas declarados son inglés y chino; el rendimiento con documentos en español no está validado.
- No hay información sobre sesgos ni sobre riesgos de alucinación, al tratarse de un detector y no de un modelo generativo; sin embargo, las puntuaciones de confianza bajas pueden producir detecciones espurias o cajas imprecisas si se rebaja el umbral por debajo de 0,5.
- La entrada está fijada a 640x640; documentos muy densos o con texto diminuto pueden sufrir pérdida de detalle tras el reescalado.
- El repositorio no incluye información sobre precisión con cuantización int8 ni sobre variantes cuantizadas.
- La licencia Apache 2.0 permite uso comercial, siempre que se mantengan los avisos de atribución del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/m92/pp-doclayout-m-onnx
- Modelo base (PaddlePaddle/PP-DocLayout-M): https://huggingface.co/PaddlePaddle/PP-DocLayout-M
- Variante ligera (m92/pp-doclayout-s-onnx): https://huggingface.co/m92/pp-doclayout-s-onnx (referenciada en la model card)
- Licencia original: https://huggingface.co/PaddlePaddle/PP-DocLayout-M (licencia Apache 2.0 enlazada por el autor)
