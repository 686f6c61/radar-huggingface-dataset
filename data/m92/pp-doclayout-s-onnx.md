# m92/pp-doclayout-s-onnx

## Resumen

m92/pp-doclayout-s-onnx es la conversión no oficial a ONNX en precisión FP32 de PP-DocLayout-S, un detector de maquetación de documentos desarrollado originalmente por PaddlePaddle (modelo base PaddlePaddle/PP-DocLayout-S). Resuelve la detección de bloques estructurales en páginas de documentos escaneados o digitales (títulos, párrafos, tablas, fórmulas, imágenes, pies de página, etc.) con 23 clases de maquetación, y lo hace en un grafo ONNX de 4,69 MB ejecutable con ONNX Runtime en CPU sin dependencia alguna de PaddlePaddle.

La relevancia de esta conversión reside en su eficiencia y portabilidad: el autor reporta una latencia media de 52,89 ms por página en un Intel Core i3-1215U (14,57 veces más rápido que Paddle CPU sin MKLDNN, que tarda 770,65 ms), con una paridad prácticamente exacta frente al modelo original (29/29 coincidencias de etiqueta y un IoU medio de 0,9999995 sobre 29 PDFs de Docling). Al estar en formato ONNX, se integra en Python, Rust, C#, Go y Node.js, y es compatible con el motor de LayoutDetection de PaddleOCR/PaddleX.

Se trata de un modelo ligerísimo pensado para pipelines de extracción y análisis documental (parse/extract), con soporte declarado para inglés y chino, y publicación bajo licencia Apache 2.0. Los pesos subyacentes pertenecen a PaddlePaddle; el repositorio solo distribuye el grafo convertido, los metadatos y sumas de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PicoDet-S / GFL (object detection), 23 clases de layout documental |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 480x480) |
| Tipos de cuantizacion | FP32 (ONNX opset 14, IR version 7) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inference.onnx, 4,69 MB) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos PicoDet-S con cabeza GFL (Generalized Focal Loss), orientado a la detección de regiones de maquetación documental. Recibe una imagen RGB redimensionada a 480x480 con normalización ImageNet (media [0,485, 0,456, 0,406], desviación [0,229, 0,224, 0,225]) en formato CHW y devuelve cajas delimitadoras con clase, puntuación y coordenadas en píxeles de la imagen original, junto con un factor de escala (`scale_factor`) que permite proyectar las detecciones. La salida incluye una operación `multiclass_nms3`, lo que restringe la inferencia a `batch_size=1`.

El entrenamiento y los datos originales corresponden al modelo de PaddlePaddle, y esta ficha no dispone de detalles sobre el volumen de tokens, la composición del dataset ni si se empleó RLHF o DPO (no aplicable en un detector de objetos). La conversión se realizó con `paddle2onnx==2.1.0`, `paddlepaddle==3.1.0` y `onnx==1.17.0`. El autor reporta una precisión upstream de mAP(0.5) de 70,9 % sobre el benchmark de 500 imágenes de PaddlePaddle, y una verificación de paridad frente al modelo nativo con 29/29 coincidencias de etiqueta y conteo, IoU medio de 0,9999995 y diferencia máxima de puntuación de 1,85e-6.

Clases detectadas (23): `paragraph_title`, `image`, `text`, `number`, `abstract`, `content`, `figure_title`, `formula`, `table`, `table_title`, `reference`, `doc_title`, `footnote`, `header`, `algorithm`, `footer`, `seal`, `chart_title`, `chart`, `formula_number`, `header_image`, `footer_image`, `aside_text`.

## Capacidades

- Detección de 23 clases de bloques de maquetación documental (texto, títulos, tablas, fórmulas, imágenes, cabeceras, pies, sellos, gráficos, etc.).
- Inferencia en CPU mediante ONNX Runtime, sin dependencias de PaddlePaddle.
- Integración con el motor `LayoutDetection` de PaddleOCR/PaddleX usando `engine="onnxruntime"`.
- Ejecutable en Python, Rust, C#, Go y Node.js gracias al formato ONNX estándar.
- Soporte declarado de inglés y chino.
- Pensado para pipelines de parseo y extracción documental (parse/extract).
- Salida con NMS integrado (`multiclass_nms3`) y coordenadas en píxeles de la imagen original.
- No soporta generación de texto, tool calling, agentes ni razonamiento multilingüe: es un modelo puramente de visión/detección.

## Casos de uso

- Digitalización de archivos administrativos: usar el modelo para segmentar cada página escaneada en bloques (encabezados, párrafos, tablas, sellos) antes de aplicar OCR selectivo; los 52,89 ms por página en CPU lo hacen viable en lotes masivos sin GPU.
- Extracción de tablas y formularios: localizar las regiones `table`, `formula` y `formula_number` para enrutar cada bloque a un extractor especializado (por ejemplo, un modelo de table structure recognition) y reducir costes de OCR.
- Análisis de literatura científica: identificar `abstract`, `reference`, `figure_title` y `chart` en PDFs de artículos para construir índices estructurados y resúmenes por sección.
- Procesamiento de contratos y documentos legales: detectar `doc_title`, `header`, `footer` y `seal` para clasificar y validar páginas en pipelines de compliance o gestión documental.
- Pipeline de OCR con PaddleOCR/PaddleX: sustituir el motor nativo de Paddle por ONNX Runtime para acelerar el layout detection 14,57 veces en CPU y desplegar en entornos sin PaddlePaddle instalado.
- Servicio de extracción en el borde (edge): el peso de 4,69 MB y la inferencia en CPU permiten ejecutar el modelo en dispositivos con poca memoria, como mini-PCs o portátiles, para digitalizar documentos localmente sin enviar datos a la nube.
- Preprocesado para búsqueda e indexado: combinar las detecciones con OCR para generar representaciones estructuradas por bloque y alimentar un motor de búsqueda o un RAG sobre documentación corporativa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no se dispone de comparativa con otros modelos de layout detection en la información proporcionada):

| Benchmark | Modelo | Resultado |
|---|---|---|
| mAP(0.5) benchmark 500 imágenes (reportado por PaddlePaddle) | PP-DocLayout-S | 70,9 % |
| Latencia media CPU por página, 29 PDFs Docling (i3-1215U, ORT 1.32, 4 hilos) | m92/pp-doclayout-s-onnx | 52,89 ms (14,57× vs Paddle sin MKLDNN: 770,65 ms) |
| Latencia CPU página individual de póliza | m92/pp-doclayout-s-onnx | 47,6 ms (16 cajas detectadas) |
| Paridad vs Paddle nativo (29 PDFs Docling) | m92/pp-doclayout-s-onnx | 29/29 coincidencias, IoU medio 0,9999995, diff máx. score 1,85e-6 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU (FP32, 4,69 MB de pesos, entrada 480x480).
- GPU recomendadas: no especificadas; al ser un grafo ONNX es ejecutable en CPU y, en principio, en GPU mediante proveedores de ONNX Runtime (no reportado por el autor).
- Cabe holgadamente en cualquier CPU consumer; el benchmark se realizó en un Intel Core i3-1215U de 12ª generación.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), PaddleOCR/PaddleX con `engine="onnxruntime"`, y bindings de ONNX Runtime en Python, Rust, C#, Go y Node.js.
- Latencia estimada: ~52,89 ms por página en CPU (i3-1215U, 4 hilos, batch_size=1); ~47,6 ms en página individual. Throughput no reportado explícitamente, aunque implicaría del orden de 18–19 páginas por segundo en ese hardware.
- Restricción: `batch_size=1` obligatorio por la operación `multiclass_nms3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m92/pp-doclayout-s-onnx | no disponible (4,69 MB ONNX) | 480x480 | 52,89 ms/página CPU; 29/29 paridad vs Paddle | Apache 2.0 | HF (ONNX) |
| m92/pp-doclayout-m-onnx | no disponible (22,41 MB ONNX) | no disponible | no disponible (el autor lo señala como opción de mayor precisión/equilibrada) | Apache 2.0 | HF (ONNX) |
| PaddlePaddle/PP-DocLayout-S (nativo) | no disponible | 480x480 | 770,65 ms/página CPU sin MKLDNN; mAP(0.5) 70,9 % | Apache 2.0 | HF / PaddlePaddle |

No se dispone de datos de benchmarks de otros detectores de layout (por ejemplo, Docling, YOLO-DocLayout o LayoutLMv3) en la información proporcionada, por lo que no se incluyen comparaciones con ellos.

## Limitaciones y advertencias

- Es una conversión de terceros: no son los pesos oficiales de PaddlePaddle, aunque derivan de un modelo Apache 2.0 y el repositorio incluye `checksums.sha256` para verificar integridad.
- Restricción de batch: `batch_size=1` obligatorio por `multiclass_nms3`; no permite lotes mayores sin rehacer el grafo.
- Solo inglés y chino declarados; el rendimiento en otros idiomas no está documentado.
- Solo detecta maquetación: no realiza OCR ni comprensión semántica del contenido; requiere un modelo adicional para texto.
- mAP(0.5) reportado de 70,9 % implica errores de detección en documentos atípicos; el umbral (`draw_threshold`, por defecto 0,5) debe ajustarse por caso de uso.
- La paridad reportada frente a Paddle se verificó sobre 29 PDFs de Docling, un conjunto pequeño; no hay garantía de paridad en dominios muy distintos.
- No se han publicado análisis de sesgos ni de robustez frente a documentos manuscritos, sellos degradados o escaneos de baja calidad.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se han documentado restricciones adicionales.
- La conversión se realizó con versiones concretas de `paddle2onnx`/`onnx`; conviene fijar las versiones de ONNX Runtime (probado con 1.32.0) para reproducir los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/pp-doclayout-s-onnx
- Modelo base en Hugging Face: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
- Licencia del modelo base: https://huggingface.co/PaddlePaddle/PP-DocLayout-S
- Alternativa de mayor tamaño: https://huggingface.co/m92/pp-doclayout-m-onnx
