# divinetribe/yolov8n-oiv7-coreml

## Resumen

YOLOv8n OIV7 CoreML es una conversión a CoreML del modelo YOLOv8 nano de Ultralytics entrenado sobre el conjunto de datos Open Images V7, empaquetada para inferencia en dispositivo en iPhone, iPad y Mac con Apple Silicon. El modelo detecta 601 clases de objetos, aproximadamente ocho veces más que las 80 clases de COCO que suelen incluir las demos de detección de objetos en iOS, lo que lo hace más adecuado para aplicaciones de cámara de propósito general.

El repositorio lo publica el usuario divinetribe y contiene el mismo archivo `.mlpackage` que se distribuye en la aplicación RealTime AI Camera de la App Store. El modelo base es Ultralytics YOLOv8 nano, con 601 clases derivadas de Open Images V7, y se distribuye bajo licencia GPL-3.0 con una opción comercial dual. Su relevancia actual radica en que Ultralytics no publica una build oficial de CoreML para la variante OIV7, por lo que este repositorio cubre ese hueco y permite a desarrolladores de iOS desplegar un detector de 601 clases sin tener que resolver la conversión desde PyTorch.

La arquitectura es una red de detección de objetos de una sola etapa (YOLOv8 nano), con salida de tensor crudo más supresión de no máximos (NMS) integrada en el grafo CoreML. El tamaño del paquete es de 6,8 MB y el rendimiento medido en la app es de aproximadamente 10 FPS de media en iPhone 12 y superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (deteccion de objetos de una etapa, red convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el paquete CoreML se distribuye ya convertido; no se detalla el esquema de cuantizacion) |
| Idiomas soportados | en (etiquetas de clases en ingles) |
| Licencia | GPL-3.0 (con licencia comercial dual segun el autor) |
| Formato de pesos | CoreML (`.mlpackage`, 6,8 MB) y PyTorch (`.pt`, 7,2 MB) |

## Arquitectura y entrenamiento

El modelo es una red YOLOv8 en su variante nano, una arquitectura de detección de objetos de una sola etapa basada en convoluciones. La salida del modelo es un tensor de forma `[1, 605, 8400]` para OIV7, que corresponde a 4 coordenadas de caja más 601 probabilidades de clase sobre 8400 posiciones de ancla. La conversión a CoreML integra la supresión de no máximos (`nms=True`) en el grafo para que Vision pueda entregar directamente observaciones `VNRecognizedObjectObservation` en lugar de obligar al desarrollador a decodificar cajas y ejecutar NMS en Swift.

El entrenamiento se realizó sobre el conjunto de datos Open Images V7 de Google, con 601 clases de objetos. No se dispone en la información proporcionada del número de tokens, composición exacta del dataset, ni de si hubo técnicas de ajuste adicionales como RLHF o DPO (no aplicables a un modelo de detección). La innovación técnica destacable es la conversión correcta a CoreML con NMS integrado y el uso de CoreML, Metal Performance Shaders y Apple Neural Engine en todos los chips compatibles, con autoajuste de la tasa de fotogramas según el estado térmico.

## Capacidades

- Detección de objetos en imágenes con 601 clases de Open Images V7 (desde `Accordion` y `Alpaca` hasta `Woodpecker`, `Wrench` y `Zucchini`).
- Inferencia en dispositivo en iPhone, iPad y Mac con Apple Silicon.
- Aceleración por Apple Neural Engine, GPU (Metal Performance Shaders) y CPU mediante `MLModelConfiguration.computeUnits = .all`.
- Integración con el framework Vision de Apple (`VNCoreMLRequest`) para obtener observaciones con etiqueta, confianza y caja delimitadora.
- Salida con supresión de no máximos integrada en el grafo CoreML (cuando se exporta con `nms=True`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; es exclusivamente un modelo de visión por computador.

## Casos de uso

- Aplicaciones de cámara en tiempo real en iOS: el modelo puede ejecutarse a 10-15 FPS en iPhone 12 y superiores, detectando 601 clases de objetos en el flujo de vídeo de la cámara, lo que permite etiquetar escenas de forma genérica sin depender de las 80 clases de COCO.
- Reconocimiento de objetos en apps de accesibilidad: la ventana de 601 clases cubre categorías como `Accordion`, `Alpaca` o `Woodpecker` que COCO no incluye, útil para describir el entorno a usuarios con discapacidad visual.
- Inventario y clasificación visual en comercio: el modelo puede detectar productos y objetos cotidianos en fotografías tomadas con el móvil, aprovechando la inferencia local sin enviar imágenes a la nube.
- Procesamiento de imágenes en el borde (edge computing) en Mac con Apple Silicon: el `.mlpackage` se puede integrar en apps de escritorio para clasificar lotes de imágenes sin conexión.
- Filtrado y moderación de contenido visual en aplicaciones móviles: la detección de categorías como `Weapon`, `Knife` o `Handgun` (si están presentes en OIV7) permite activar avisos locales antes de subir contenido.
- Prototipado rápido de pipelines de visión en iOS: al incluir el `.pt` original, el desarrollador puede reexportar a ONNX o TFLite y comparar el rendimiento de CoreML frente a otros runtimes en el mismo dispositivo.
- Automatización de tareas de conteo y seguimiento: combinado con un tracker en Swift (como el que referencia el autor en `YOLOv8Processor.swift`), el modelo sirve para contar objetos en escenas de vídeo con gestión térmica y saltos de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta tasas de fotogramas medidas dentro de su aplicación RealTime AI Camera:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimizacion de Neural Engine para operadores nuevos |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta totalmente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

No se proporcionan métricas de precisión (mAP, recall) sobre Open Images V7 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 6,8 MB en CoreML y 7,2 MB en PyTorch, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: Apple Neural Engine en iPhone (A11 Bionic o superior), iPad y Mac con Apple Silicon; también funciona en CPU y GPU mediante Metal Performance Shaders.
- Cabe en GPU de consumo: sí, en cualquier iPhone X o posterior y en Mac con Apple Silicon; en hardware no Apple requeriría reexportar el `.pt` a otro formato (ONNX, TFLite) y ejecutarlo con un runtime compatible.
- Opciones de despliegue: CoreML en Xcode (`.mlpackage`), Vision framework en iOS/macOS, y PyTorch con Ultralytics para el `.pt`; el autor documenta reexportación a ONNX, TFLite y CoreML mediante `model.export(...)`.
- Latencia y throughput estimados: 7-15 FPS según dispositivo (ver tabla de rendimiento); la tasa se autoajusta según el estado térmico para proteger la batería.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n OIV7 CoreML (este) | no disponible | no aplica | 601 | GPL-3.0 (comercial dual) | Hugging Face, CoreML |
| YOLOv8n COCO (Ultralytics) | no disponible | no aplica | 80 | GPL-3.0 / AGPL-3.0 | Ultralytics, PyTorch |
| YOLOv8s/m/l OIV7 (Ultralytics) | no disponible | no aplica | 601 | GPL-3.0 / AGPL-3.0 | Ultralytics, PyTorch (sin build CoreML oficial) |

La ventaja diferencial de este modelo frente a las variantes oficiales de Ultralytics es la disponibilidad de una build CoreML lista para Xcode con NMS integrado y 601 clases. Frente a YOLOv8n COCO, ofrece aproximadamente 8 veces más clases a costa de un tamaño ligeramente mayor (6,8 MB frente a los pesos nano estándar) y de un rendimiento en FPS que el autor cifra en 10-15 FPS en iPhone 12 y superiores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al estar entrenado sobre Open Images V7, hereda los sesgos de anotación y cobertura de ese conjunto de datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección, especialmente en clases poco representadas de las 601.
- Limitaciones de contexto o idioma: las etiquetas de clase están en inglés; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: GPL-3.0 con opción comercial dual según el autor; el uso en productos propietarios requiere revisar los términos de la licencia comercial de Ultralytics y del autor.
- Caveat importante para producción: la exportación ingenua con `YOLO(...).export(format="coreml")` produce un `.mlpackage` que carga en Xcode pero no entrega `VNRecognizedObjectObservation` directamente; es necesario exportar con `nms=True` o implementar el decodificador y NMS en Swift. El autor documenta que la conversión correcta llevó meses de depuración.
- El rendimiento en FPS se midió dentro de una app concreta y con autoajuste térmico; los valores pueden variar según la carga del dispositivo y la resolución de entrada.
- El repositorio indica un tamaño de 0,0 GB en Hugging Face, aunque los archivos listados suman varios MB; conviene verificar los archivos reales antes de integrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Repositorio GitHub del autor (RealTimeAICam): https://github.com/nicedreamzapp/RealTimeAICam
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Perfil de Hugging Face del autor: https://huggingface.co/divinetribe
- App RealTime AI Camera en la App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentación de Ultralytics sobre Open Images V7: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Procesador de referencia en Swift: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/ios/YOLOv8Processor.swift
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
