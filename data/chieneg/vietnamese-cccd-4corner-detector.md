# chieneg/vietnamese-cccd-4corner-detector

## Resumen

El Vietnamese CCCD 4-Corner Detector es un modelo de visión por computador desarrollado por el usuario chieneg que detecta los cuatro vértices de una tarjeta de identidad ciudadana vietnamita (CCCD, Căn cước công dân) y clasifica si se trata de la cara frontal (`cccd_front`) o trasera (`cccd_back`). Su propósito es alimentar un pipeline de OCR documental: localizar la tarjeta en la imagen, corregir la perspectiva mediante una transformación homográfica y entregar una imagen rectificada con la proporción estándar ID-1 (85,60 x 53,98 mm) antes de ejecutar el reconocimiento de texto.

El modelo se basa en la arquitectura YOLO11n-pose de Ultralytics, exportada a ONNX (opset 17, entrada estática de 640 x 640), con un tamaño de fichero de aproximadamente 10,5 MB. La salida es un tensor `(1, 18, 8400)` que combina caja delimitadora, puntuaciones de clase y cuatro keypoints con confianza individual, ordenados en sentido horario desde la esquina superior izquierda. Está publicado bajo licencia Apache 2.0 y orientado a despliegues ligeros en CPU o entornos con recursos limitados.

Su relevancia radica en que resuelve un paso crítico y habitualmente frágil de los pipelines de digitalización de documentos de identidad: la detección robusta de esquinas bajo rotaciones, fondos variables y encuadres arbitrarios, con un modelo de apenas 10 MB que puede ejecutarse con ONNX Runtime sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-pose (Ultralytics), exportado a ONNX (opset 17, `dynamic=False`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible (el repositorio solo distribuye `model.onnx` en precisión no especificada) |
| Idiomas soportados | no disponible (modelo de visión; el dominio de aplicación es la tarjeta CCCD vietnamita) |
| Licencia | Apache 2.0 (con advertencia sobre la licencia AGPL-3.0 / Enterprise de Ultralytics para la arquitectura base) |
| Formato de pesos | ONNX (`model.onnx`, ~10,5 MB) |

## Arquitectura y entrenamiento

El modelo emplea YOLO11n-pose, una variante de la familia YOLO11 de Ultralytics diseñada para estimación de pose y detección de keypoints. La red procesa una imagen RGB de 640 x 640 en formato letterbox (padding de color 114, normalización a [0, 1], layout NCHW) y produce un único tensor de salida `output0` de forma `(1, 18, 8400)`. Las primeras cuatro componentes corresponden a la caja delimitadora (`cx, cy, w, h`), las dos siguientes a las puntuaciones de clase (`cccd_front`, `cccd_back`) y las doce restantes a los cuatro keypoints de esquina, cada uno con coordenadas `(x, y)` y un valor de confianza, ordenados en sentido horario como `[top-left, top-right, bottom-right, bottom-left]`.

No se han publicado detalles sobre el número de tokens, la composición del dataset ni si se aplicó algún tipo de ajuste fino por refuerzo. La model card indica que el entrenamiento se realizó sobre datos simulados y recopilados internamente, específicamente para tarjetas CCCD vietnamitas con proporción estándar ID-1. La exportación a ONNX con `dynamic=False` implica una entrada fija de 640 x 640, lo que simplifica el despliegue y reduce la sobrecarga de inferencia.

## Capacidades

- Detección de los cuatro vértices de una tarjeta CCCD vietnamita en imágenes RGB.
- Clasificación binaria de la cara de la tarjeta: `cccd_front` o `cccd_back`.
- Salida de keypoints con confianza individual por esquina, lo que permite filtrar detecciones de baja calidad.
- Integración directa con transformaciones de perspectiva (`cv2.getPerspectiveTransform` + `cv2.warpPerspective`) para rectificar la tarjeta a la proporción ID-1.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes; es un modelo puramente perceptivo de keypoint detection.

## Casos de uso

- Digitalización de tarjetas CCCD en aplicaciones de verificación de identidad (KYC): el modelo localiza las cuatro esquinas y clasifica la cara, permitiendo rectificar la imagen antes de pasarla a un motor de OCR que extraiga número, nombre y fecha de nacimiento.
- Escaneo móvil de documentos: en una app de cámara, se ejecuta el detector sobre cada fotograma o sobre la captura final para corregir la perspectiva y recortar la tarjeta con la proporción ID-1, mejorando la tasa de acierto del OCR posterior.
- Procesamiento por lotes de archivos de identidad en back office: un pipeline en Python con ONNX Runtime puede procesar miles de imágenes en CPU, detectar esquinas, rectificar y almacenar la versión normalizada para auditoría.
- Integración en flujos de onboarding bancario o de telecomunicaciones: el modelo actúa como paso previo al OCR y reduce los rechazos por imágenes inclinadas o con encuadres deficientes.
- Herramientas de escaneo documental de código abierto: al ser un ONNX ligero de ~10,5 MB, puede incrustarse en aplicaciones de escritorio o servidores sin GPU para añadir soporte específico de CCCD vietnamita.
- Validación de calidad de captura en tiempo real: la confianza por esquina y la puntuación de clase permiten descartar imágenes en las que algún vértice esté ocluido o la tarjeta no sea reconocible, solicitando al usuario una nueva captura.
- Preprocesado para modelos de OCR multilingües: la imagen rectificada a 1280 x 807 (proporción ID-1) sirve como entrada canónica para motores de OCR como PaddleOCR o Tesseract, reduciendo la variabilidad geométrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del fichero (~10,5 MB) y la arquitectura YOLO11n-pose, el modelo es apto para ejecución en CPU y en GPU de gama baja.
- GPU recomendadas: no disponible; el modelo está exportado a ONNX y la model card utiliza `CPUExecutionProvider` en el ejemplo de inferencia, lo que sugiere que el despliegue previsto es en CPU.
- Compatibilidad con GPU de consumo: no se especifica, pero por tamaño y arquitectura es razonable esperar que quepa en cualquier GPU de consumo moderna; no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con la posibilidad de usar proveedores como `CUDAExecutionProvider` o `TensorrtExecutionProvider` si se dispone de GPU; también es compatible con cualquier runtime que soporte ONNX (por ejemplo, OpenVINO o DirectML).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chieneg/vietnamese-cccd-4corner-detector | YOLO11n-pose ONNX, detector de esquinas + clasificador frontal/trasero | Imagen 640 x 640 | Tensor (1, 18, 8400) | Apache 2.0 (con caveat Ultralytics) | Hugging Face |
| Detectores de documentos genéricos (por ejemplo, basados en YOLO o segmentación) | Detección de bordes de documento | Variable | Máscara o caja | Variable | No disponible en la información proporcionada |
| Motores de OCR con detección de esquinas integrada | Pipeline completo | Imagen | Texto + geometría | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- La precisión puede degradarse si una de las cuatro esquinas está completamente ocluida (por un dedo u otro objeto) o si el fondo tiene un color similar al borde de la tarjeta.
- El modelo está entrenado específicamente para tarjetas CCCD vietnamitas con proporción ID-1 (85,60 x 53,98 mm) sobre datos simulados y recopilados internamente; no se garantiza su funcionamiento en otros documentos como facturas, CMND antiguos o páginas A4.
- La arquitectura base es Ultralytics YOLO11n-pose, por lo que conviene revisar los términos de licencia de Ultralytics (AGPL-3.0 / Enterprise) antes de un despliegue comercial, más allá de la licencia Apache 2.0 del repositorio.
- No se han publicado métricas de precisión, recall, mAP ni curvas de error en la información disponible, lo que impide evaluar su rendimiento cuantitativo.
- El modelo no realiza OCR ni extracción de texto: solo localiza esquinas y clasifica la cara de la tarjeta.
- No se especifica el tipo de cuantización ni la precisión numérica del fichero ONNX, lo que puede afectar a la reproducibilidad de resultados entre entornos.
- No se han documentado sesgos ni comportamientos diferenciales por condiciones de iluminación, etnia o tipo de fondo más allá de las limitaciones generales indicadas.

## Enlaces

- Hugging Face: https://huggingface.co/chieneg/vietnamese-cccd-4corner-detector
- Repositorio del modelo (incluye `config.json`, `inference.py` y `assets/demo_result.jpg`): https://huggingface.co/chieneg/vietnamese-cccd-4corner-detector/tree/main
- Documentación de Ultralytics YOLO11: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
