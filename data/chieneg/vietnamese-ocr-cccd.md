# chieneg/vietnamese-ocr-cccd

## Resumen

Vietnamese CCCD 4-Corner Detector es un modelo ONNX ligero desarrollado por el usuario chieneg que detecta las cuatro esquinas de una tarjeta de identidad ciudadana vietnamita (CCCD) y clasifica si la imagen corresponde al anverso (`cccd_front`) o al reverso (`cccd_back`). Su función es servir como paso previo a un pipeline de OCR: localiza la tarjeta en la fotografia, devuelve las coordenadas de las cuatro esquinas en orden horario y permite aplicar una transformacion de perspectiva para rectificar la imagen antes de extraer el texto.

El modelo se basa en la arquitectura `YOLO11n-pose` de Ultralytics, exportada a ONNX con opset 17 y entrada fija de 640x640. El fichero `model.onnx` ocupa aproximadamente 10,5 MB, lo que lo hace apto para despliegue en CPU, dispositivos de borde o entornos con recursos limitados. Se publica bajo licencia Apache 2.0, aunque la arquitectura subyacente de Ultralytics tiene sus propias condiciones (AGPL-3.0 o licencia Enterprise) que deben revisarse para uso comercial.

Su relevancia radica en que resuelve un problema concreto y acotado del procesamiento documental: la deteccion de esquinas y la rectificacion de tarjetas ID-1 antes del OCR, tarea donde los detectores genericos suelen fallar por la proporcion especifica de la tarjeta y la variabilidad de fondos y angulos de captura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-pose exportado a ONNX (opset 17, dynamic=False) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se distribuye el ONNX en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (con advertencia sobre los terminos de Ultralytics para la arquitectura base) |
| Formato de pesos | ONNX (`model.onnx`, ~10,5 MB) |

Especificaciones adicionales de entrada y salida:

| Parametro | Valor |
|---|---|
| Entrada | Tensor `(1, 3, 640, 640)`, RGB, layout NCHW, normalizado a [0, 1], letterbox con relleno 114 |
| Salida | Tensor `output0` de forma `(1, 18, 8400)` |
| Contenido de salida | 0..3: bbox (cx, cy, w, h); 4..5: puntuaciones de clase (0 = cccd_front, 1 = cccd_back); 6..17: 4 keypoints (x, y, confianza) en orden TL, TR, BR, BL |
| Umbrales sugeridos | confianza 0.60, NMS IoU 0.45 |
| Proporcion objetivo de rectificacion | ID-1 (85,60 x 53,98 mm), por ejemplo 1280 x 807 px |

## Arquitectura y entrenamiento

El modelo emplea `YOLO11n-pose`, la variante nano de la familia YOLO11 en configuracion de estimacion de pose, reutilizada aqui para la deteccion de cuatro keypoints (las esquinas de la tarjeta) junto con una cabeza de clasificacion binaria de dos clases. La exportacion a ONNX con `dynamic=False` fija la resolucion de entrada en 640x640, lo que simplifica el despliegue y reduce la sobrecarga en tiempo de inferencia.

Segun la model card, el entrenamiento se realizo sobre datos simulados y recopilados internamente, especificamente orientados a tarjetas CCCD vietnamitas con proporcion estandar ID-1. No se detallan el numero de imagenes, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. Tampoco se indica si hubo entrenamiento con refuerzo o preferencias, algo que no aplica a un detector de keypoints.

## Capacidades

- Deteccion de las cuatro esquinas de una tarjeta CCCD vietnamita con coordenadas (x, y) y puntuacion de confianza por esquina.
- Clasificacion binaria del lado de la tarjeta: `cccd_front` (anverso) y `cccd_back` (reverso).
- Salida de bounding box de la tarjeta ademas de los keypoints, util para filtrado y NMS.
- Integracion directa con OpenCV para transformacion de perspectiva (`cv2.warpPerspective`) y rectificacion a proporcion ID-1.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.

## Casos de uso

- Digitalizacion de tarjetas CCCD en aplicaciones de banca o fintech: el modelo localiza y rectifica la tarjeta antes de pasar la imagen a un motor de OCR, reduciendo errores de lectura por perspectiva o rotacion.
- Verificacion de identidad en procesos KYC (know your customer): permite clasificar automaticamente si el usuario ha enviado el anverso o el reverso y recortar la region de interes para el analisis posterior.
- Escaneo documental en aplicaciones moviles: integrado en un pipeline de camara, el modelo detecta la tarjeta en tiempo real y guia al usuario para capturarla con la proporcion correcta.
- Automatizacion de formularios en administracion publica: extraccion de datos de tarjetas CCCD en procesos de registro o alta de expedientes, con rectificacion previa para mejorar la precision del OCR.
- Procesamiento por lotes en servidores sin GPU: al ser un ONNX de ~10,5 MB ejecutable en CPU, es adecuado para digitalizar grandes volumenes de imagenes en entornos con recursos limitados.
- Preprocesado en dispositivos de borde: su tamano reducido permite desplegarlo en Raspberry Pi, moviles o sistemas embebidos que capturan imagenes de tarjetas y necesitan normalizarlas antes de enviarlas a un servicio remoto de OCR.
- Control de calidad en pipelines de OCR: usar la confianza de los keypoints para descartar imagenes mal capturadas (esquinas ocultas, fondos confundibles) antes de gastar recursos en el reconocimiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo ONNX de ~10,5 MB con entrada 640x640, el consumo de memoria es muy bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU con `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU moderna (por ejemplo RTX 3060 o superior), aunque no es necesario.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion con OpenCV para preprocesado y rectificacion; el repositorio incluye un script `inference.py` para ejecucion directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chieneg/vietnamese-ocr-cccd | Detector de esquinas + clasificador (YOLO11n-pose ONNX) | no disponible | no aplica | no disponible | Apache 2.0 (con caveat Ultralytics) | Hugging Face |
| Detectores de documentos genericos (por ejemplo, modelos de document scanner basados en YOLO o SSD) | Deteccion de bordes de documento | no disponible | no aplica | no disponible | variable | variable |
| Modelos de keypoint detection de proposito general (por ejemplo, YOLO-pose estandar) | Estimacion de pose/keypoints | no disponible | no aplica | no disponible | AGPL-3.0 / Enterprise (Ultralytics) | variable |

No se dispone de datos comparativos de rendimiento ni de parametros de los modelos alternativos en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- La precision puede degradarse si alguna de las cuatro esquinas esta completamente oculta (por un dedo o un objeto) o si el fondo tiene un color similar al borde de la tarjeta.
- El modelo esta entrenado especificamente para tarjetas CCCD vietnamitas con proporcion ID-1 (85,60 x 53,98 mm); no se garantiza su funcionamiento en otros documentos como facturas, CMND antiguos o paginas A4.
- El entrenamiento se realizo sobre datos simulados y recopilados internamente, sin detalle publico sobre su composicion, lo que dificulta evaluar su robustez ante dominios no vistos.
- La arquitectura base es Ultralytics `YOLO11n-pose`; aunque el modelo se publica con licencia Apache 2.0, deben revisarse los terminos de Ultralytics (AGPL-3.0 o licencia Enterprise) antes de un despliegue comercial.
- No se proporcionan metricas de evaluacion (mAP, precision, recall) ni benchmarks, por lo que no es posible cuantificar su rendimiento frente a alternativas.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos en la deteccion de esquinas cuando la tarjeta no esta presente o esta parcialmente visible.
- El modelo no realiza OCR; solo prepara la imagen para un motor de reconocimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/chieneg/vietnamese-ocr-cccd
- Repositorio de Ultralytics (arquitectura base YOLO11): https://github.com/ultralytics/ultralytics
- Documentacion de ONNX Runtime: https://onnxruntime.ai/
