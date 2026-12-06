# divinetribe/yolov8n-oiv7-coreml

## Resumen

YOLOv8n OIV7 CoreML es una conversión a formato CoreML del modelo YOLOv8 nano de Ultralytics, reentrenado sobre el conjunto de datos Open Images V7 (OIV7) y empaquetado para inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon. Lo desarrolla el usuario divinetribe y se distribuye como el `.mlpackage` exacto que se embarca en la aplicación RealTime AI Camera de la App Store. Su relevancia radica en que cubre 601 clases de detección, aproximadamente ocho veces las 80 clases del baseline COCO que suele acompañar a las demos de detección de objetos en iOS.

El modelo es una red convolucional de detección de objetos de una sola etapa, en su variante nano (la más pequeña de la familia YOLOv8), con aproximadamente 3,2 millones de parámetros en la versión original de PyTorch. El paquete CoreML ocupa 6,8 MB y los pesos fuente en PyTorch 7,2 MB. Alcanza entre 7 y 15 FPS según el chip del dispositivo, con aceleración mediante Apple Neural Engine, Metal Performance Shaders y CPU.

La aportación principal no es arquitectónica sino de empaquetado y despliegue: no existía una build oficial CoreML de YOLOv8 sobre OIV7 en Hugging Face, y el autor documenta el proceso de conversión correcto (uso de `nms=True`, gestión de la salida `[1, 605, 8400]`, decodificación de cajas) para que los desarrolladores iOS puedan integrar un detector de 601 clases en minutos en lugar de reimplementar el decodificador en Swift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos de una etapa (YOLOv8 nano, familia Ultralytics) |
| Parametros totales | no disponible (la variante YOLOv8n original ronda los 3,2 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el `.mlpackage` de 6,8 MB sugiere pesos en precisión reducida, pero no se especifica el esquema) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0, con opción de licencia comercial dual según el autor |
| Formato de pesos | CoreML `.mlpackage` (6,8 MB) y PyTorch `.pt` (7,2 MB) |
| Tarea | Detección de objetos (pipeline `object-detection`) |
| Numero de clases | 601 (Open Images V7) |
| Entrada / salida | Imagen; tensor de salida `[1, 605, 8400]` (4 coordenadas + 601 clases × 8400 anclas) con NMS integrado |
| Tamano del repositorio | 0,0 GB (según Hugging Face) |
| Descargas / likes | 101 descargas, 1 like (en el momento de la consulta) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8 en su variante nano, una red convolucional de detección de una sola etapa con cabeza desacoplada (decoupled head) y asignación dinámica de etiquetas, tal como la implementa Ultralytics. El modelo parte de los pesos oficiales `yolov8n-oiv7.pt` de Ultralytics, entrenados sobre el conjunto Open Images V7, que aporta 601 categorías de objeto. La model card no detalla el número de tokens de imagen, la composición exacta del dataset ni si hubo fases de ajuste fino adicionales por parte de divinetribe; la conversión parece ser una exportación directa sin reentrenamiento.

La innovación técnica destacable está en el proceso de conversión a CoreML, no en el entrenamiento. El autor documenta que la ruta ingenua (`YOLO(...).export(format="coreml")`) produce un `.mlpackage` que carga y ejecuta sin errores pero devuelve un `MLMultiArray` crudo de forma `[1, 605, 8400]`, obligando a decodificar cajas y ejecutar supresión de no máximos (NMS) en Swift. La build publicada utiliza `nms=True` para que Vision entregue directamente `VNRecognizedObjectObservation`, lo que simplifica la integración y reduce la latencia en el dispositivo. La inferencia emplea CoreML con Metal Performance Shaders y Apple Neural Engine, con limitación térmica automática de la tasa de fotogramas.

## Capacidades

- Detección de objetos en 601 clases de Open Images V7, desde `Accordion` y `Alpaca` hasta `Woodpecker`, `Wrench` y `Zucchini`.
- Inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon, sin conexión a red.
- Aceleración por Apple Neural Engine, GPU (Metal) y CPU mediante `MLModelConfiguration.computeUnits = .all`.
- Integración nativa con el framework Vision de Apple (`VNCoreMLRequest`, `VNRecognizedObjectObservation`).
- NMS integrado en el grafo del modelo, lo que evita implementar el decodificador en Swift.
- Exportación a otros formatos desde los pesos `.pt`: ONNX, TensorFlow Lite y CoreML.
- Gestión térmica y limitación automática de FPS en la aplicación de referencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de texto, audio o lenguaje; es exclusivamente un detector visual.

## Casos de uso

- Aplicaciones de cámara en tiempo real en iOS: el modelo se integra como `.mlpackage` en Xcode y procesa fotogramas de vídeo con Vision, ofreciendo detección de 601 clases a 10-15 FPS en iPhone 12 o superior, adecuado para apps de realidad aumentada o etiquetado en vivo.
- Asistencia a personas con discapacidad visual: un pipeline que capture vídeo, ejecute el detector en el Neural Engine y sintetice por voz las clases detectadas aprovecha la baja latencia y el funcionamiento sin conexión para describir el entorno.
- Inventario y catalogación visual en comercio: la cobertura de 601 clases permite reconocer productos, herramientas y objetos cotidianos en fotografías tomadas con el móvil, con un modelo de 6,8 MB que cabe en la app sin inflar el binario.
- Moderación de contenido en el dispositivo: la detección local de categorías sensibles (por ejemplo, armas o determinados objetos) evita enviar imágenes a servidores, lo que reduce costes y preserva la privacidad del usuario.
- Automatización de procesos en Mac con Apple Silicon: scripts o apps de escritorio que clasifiquen y recorten imágenes por clase usando el mismo `.mlpackage` con CoreML, sin depender de GPUs dedicadas.
- Prototipado rápido de visión por computador: los desarrolladores pueden partir del `.pt` y reexportar a ONNX o TFLite para validar el detector de 601 clases en otros entornos antes de comprometerse con el despliegue iOS.
- Robótica educativa y domótica: un dispositivo con cámara y chip Apple puede ejecutar el detector de forma local para activar rutinas según los objetos reconocidos, con la ventaja de no requerir conectividad.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP, recall) sobre Open Images V7. Sí ofrece medidas de rendimiento de inferencia en dispositivos reales dentro de la app RealTime AI Camera:

| Dispositivo | FPS medio | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimización del Neural Engine para operadores recientes |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta totalmente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

No se han publicado resultados de benchmarks de precisión (mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo corre en el Neural Engine y la GPU integrada del dispositivo Apple. El `.mlpackage` ocupa 6,8 MB en disco y su huella en memoria es reducida, aunque no se especifica.
- GPU recomendadas: Apple Neural Engine y GPU integrada de los chips A11 Bionic en adelante (iPhone X o posterior), así como chips M-series en Macs con Apple Silicon.
- Cabe en cualquier iPhone, iPad o Mac con Apple Silicon; no requiere GPU dedicada ni servidor.
- Opciones de despliegue: CoreML y el framework Vision en iOS/macOS; los pesos `.pt` permiten exportar a ONNX, TensorFlow Lite o el propio CoreML mediante Ultralytics.
- Latencia y throughput: entre 7 y 15 FPS según el chip, con limitación térmica automática para proteger la batería.

## Comparativa con modelos similares

| Modelo | Clases | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n OIV7 CoreML (este) | 601 | ~3,2 M (no confirmado) | CoreML, PyTorch | GPL-3.0 / comercial | Hugging Face, App Store vía app |
| YOLOv8n COCO (Ultralytics) | 80 | ~3,2 M | PyTorch, ONNX, CoreML, TFLite | AGPL-3.0 | Ultralytics, Hugging Face |
| YOLOv8s OIV7 (Ultralytics) | 601 | ~11 M (no confirmado) | PyTorch | AGPL-3.0 | Ultralytics |
| Detectores COCO en CoreML de terceros | 80 | variable | CoreML | variable | Hugging Face |

La comparativa se limita a datos de la model card y del conocimiento general de la familia YOLOv8; no se dispone de métricas de precisión comparables publicadas para este paquete CoreML concreto.

## Limitaciones y advertencias

- No se publican métricas de precisión (mAP) sobre Open Images V7, por lo que el rendimiento real de detección no está cuantificado en la información disponible.
- El modelo es la variante nano, la de menor capacidad de la familia YOLOv8; en escenas con objetos pequeños, oclusiones o clases poco representadas la precisión será inferior a la de variantes s, m, l o x.
- Las 601 clases provienen de Open Images V7 y su vocabulario está en inglés; no hay soporte multilingüe ni de texto.
- Riesgo de falsos positivos y confusiones entre clases visualmente similares, inherente a los detectores de una etapa de tamaño reducido.
- La licencia es GPL-3.0, lo que impone obligaciones de copyleft para uso comercial; el autor menciona una licencia comercial dual, pero los términos no se detallan en la model card.
- El modelo está pensado para inferencia en dispositivo Apple; su uso fuera de CoreML requiere reexportación desde los pesos `.pt` y validación propia.
- La integración ingenua con CoreML produce una salida cruda que exige decodificación manual; solo la build con `nms=True` simplifica el uso con Vision.
- No se especifican sesgos por clase ni el desbalance del dataset Open Images V7, que puede afectar a clases minoritarias.
- El rendimiento térmico decae en sesiones prolongadas por la limitación automática de FPS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Repositorio GitHub del autor (RealTimeAICam): https://github.com/nicedreamzapp/RealTimeAICam
- Código de integración de referencia: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/YOLOv8Processor.swift
- App en la App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Dataset Open Images V7 en Ultralytics: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
