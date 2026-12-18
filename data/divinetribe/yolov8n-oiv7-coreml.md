# divinetribe/yolov8n-oiv7-coreml

## Resumen

YOLOv8n OIV7 — CoreML es una conversión a formato CoreML del modelo de detección de objetos YOLOv8 nano de Ultralytics, entrenado sobre el conjunto de datos Open Images V7. Lo publica el usuario divinetribe y está empaquetado específicamente para inferencia en dispositivo (on-device) en iPhone, iPad y Macs con Apple Silicon, aprovechando CoreML, Metal Performance Shaders y la Apple Neural Engine.

El modelo detecta 601 clases de objetos, aproximadamente ocho veces más que la línea base de 80 clases de COCO que suele acompañar a las demos de detección en iOS. Es el mismo paquete `.mlpackage` que se distribuye en la aplicación RealTime AI Camera de la App Store, por lo que se trata de un artefacto de producción ya validado en dispositivos reales.

Su relevancia radica en cubrir un hueco: Ultralytics distribuye los pesos originales en PyTorch (`.pt`), pero no existía una build oficial de CoreML para OIV7 en Hugging Face. Este repositorio permite a desarrolladores iOS saltarse el proceso de conversión y desplegar un detector de 601 clases en minutos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (detector de objetos de una etapa, CNN) |
| Parámetros totales | no disponible (variante nano de YOLOv8) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos CoreML en precisión estándar; el `.mlpackage` ocupa 6,8 MB) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0 (con opción de licencia comercial dual según el autor) |
| Formato de pesos | CoreML (`.mlpackage`, 6,8 MB) y PyTorch (`.pt`, 7,2 MB) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLOv8 en su variante nano, una red convolucional de una sola etapa que predice cajas delimitadoras y probabilidades de clase directamente sobre una rejilla de anclas. El modelo base es Ultralytics/YOLOv8 y fue entrenado sobre Open Images V7, un conjunto de datos de Google con anotaciones a gran escala que aporta 601 categorías de objetos.

La salida cruda del modelo tiene forma `[1, 605, 8400]` para OIV7: 4 coordenadas de caja más 601 probabilidades de clase, distribuidas sobre 8400 posiciones de ancla. El autor advierte que una exportación ingenua a CoreML sin `nms=True` entrega ese tensor en bruto y obliga a decodificar cajas, ejecutar supresión de no máximos y mapear índices a etiquetas en Swift, lo que resulta lento y propenso a errores. La versión publicada integra la supresión de no máximos para que Vision entregue directamente objetos `VNRecognizedObjectObservation`.

No se dispone de información sobre el número de tokens, composición exacta del dataset de entrenamiento ni si hubo ajuste fino adicional o técnicas de aumento de datos más allá de lo que documenta Ultralytics para el modelo base.

## Capacidades

- Detección de objetos en imágenes y vídeo en tiempo real con 601 clases de Open Images V7 (desde Accordion y Alpaca hasta Woodpecker, Wrench y Zucchini).
- Inferencia on-device en iPhone, iPad y Apple Silicon Macs mediante CoreML, con aceleración por Metal Performance Shaders y Apple Neural Engine.
- Integración directa con el framework Vision de Apple (`VNCoreMLRequest`), que devuelve observaciones con etiqueta, confianza y caja delimitadora.
- Salida con supresión de no máximos integrada, lo que evita decodificación manual en Swift.
- Re-exportación a otros formatos (ONNX, TensorFlow Lite, CoreML) a partir de los pesos PyTorch incluidos.
- Gestión térmica en la aplicación de referencia: la tasa de fotogramas se autorregula según el estado térmico del dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es exclusivamente un modelo de visión por computador.

## Casos de uso

- Aplicaciones de cámara en tiempo real en iOS: el modelo detecta 601 clases a ~10 FPS en iPhone 12 y ~15+ FPS en iPhone 15 Pro / 16, lo que permite superponer etiquetas y cajas sobre el vídeo de la cámara sin enviar fotogramas a la nube.
- Escaneo de inventario o reconocimiento de productos en tienda: al cubrir categorías como Banana, Bottle, Book, Box o Wrench, el modelo puede clasificar objetos cotidianos en una app de inventario o de punto de venta directamente en el dispositivo.
- Accesibilidad para personas con discapacidad visual: la detección de 601 clases con etiquetas en inglés permite describir el entorno capturado por la cámara del iPhone en tiempo real, con la ventaja de que la inferencia es local y no requiere conectividad.
- Automatización de procesos de campo en iPad: inspección de equipos, herramientas o materiales en obra o almacén mediante una app que procese fotogramas con el `.mlpackage` embebido en Xcode.
- Prototipado rápido de pipelines de visión en Mac con Apple Silicon: los desarrolladores pueden validar el detector en un Mac antes de trasladarlo a iOS, usando el mismo paquete CoreML.
- Base para modelos derivados: los pesos `.pt` incluidos permiten re-exportar a ONNX o TFLite para desplegar en Android o en servidores, o bien ajustar el modelo con Ultralytics para clases específicas de un dominio concreto.
- Aplicaciones de seguridad y vigilancia local: la detección de personas, vehículos y animales (Bear, Zebra, Antelope, etc.) puede integrarse en una app que procese vídeo sin salir del dispositivo, reduciendo costes de ancho de banda y mejorando la privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí proporciona mediciones de velocidad de inferencia en dispositivos reales dentro de la aplicación RealTime AI Camera:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimización de Neural Engine para operadores más recientes |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta completamente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

No hay datos de precisión (mAP, precisión, recall) sobre Open Images V7 en la información proporcionada.

## Requisitos de hardware

- Inferencia pensada para iPhone, iPad y Apple Silicon Macs mediante CoreML; no se documentan requisitos de VRAM al ser un modelo de 6,8 MB.
- El paquete `.mlpackage` ocupa 6,8 MB, por lo que cabe holgadamente en cualquier dispositivo Apple moderno, incluidos modelos con poca memoria.
- GPU recomendadas: Apple Neural Engine en chips A11 Bionic o superiores (iPhone X en adelante) y chips de la serie M en Mac; el rendimiento escala con la generación del chip (de ~7-8 FPS en A11 a ~15+ FPS en A17 Pro / A18).
- Despliegue: Xcode con CoreML y Vision para iOS/macOS; los pesos `.pt` permiten exportar a ONNX, TFLite o CoreML mediante Ultralytics para otros entornos.
- Latencia y throughput: aproximadamente 10 FPS en iPhone 12 y 15+ FPS en iPhone 15 Pro / 16 según las mediciones del autor; la tasa se autorregula según el estado térmico.

## Comparativa con modelos similares

| Modelo | Clases | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n OIV7 — CoreML (este modelo) | 601 | CoreML, PyTorch | 6,8 MB (.mlpackage) / 7,2 MB (.pt) | GPL-3.0 (dual comercial) | Hugging Face |
| YOLOv8n COCO | 80 | PyTorch, exportable a CoreML/ONNX | ~6 MB | GPL-3.0 / AGPL-3.0 según versión | Ultralytics |
| YOLOv8s OIV7 | 601 | PyTorch | mayor que nano | GPL-3.0 / AGPL-3.0 | Ultralytics (sin build CoreML oficial) |
| Detección nativa de Vision de Apple | variable (genérica) | CoreML integrado en el sistema | no disponible | propietaria de Apple | SDK de iOS |

La ventaja diferencial de este modelo frente a YOLOv8n COCO es la cobertura de 601 clases frente a 80, y frente a otras variantes de YOLOv8 OIV7, la disponibilidad de un `.mlpackage` listo para Xcode sin necesidad de conversión.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial en productos distribuidos puede exigir cumplir obligaciones de la GPL; el autor menciona una licencia comercial dual, pero no se detallan sus condiciones en la información disponible.
- Las etiquetas de clase están únicamente en inglés; no hay soporte multilingüe en la salida.
- El modelo es un detector de objetos, no un modelo de lenguaje: no razona, no genera texto ni mantiene conversaciones.
- Riesgo de falsos positivos y negativos inherente a un modelo nano con 601 clases; la precisión por clase no está documentada.
- La conversión a CoreML sin `nms=True` produce un tensor crudo `[1, 605, 8400]` que no se integra directamente con Vision; la versión publicada corrige esto, pero quien re-exporte debe tenerlo en cuenta.
- El rendimiento en dispositivos antiguos (iPhone X, ~7-8 FPS) puede ser insuficiente para aplicaciones de tiempo real exigentes.
- La tasa de fotogramas se autorregula por temperatura, por lo que el rendimiento efectivo puede caer en sesiones prolongadas.
- No se han publicado métricas de precisión (mAP) en la información disponible, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Proyecto RealTimeAICam: https://github.com/nicedreamzapp/RealTimeAICam
- Procesador YOLOv8 para iOS: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/ios/YOLOv8Processor.swift
- Aplicación RealTime AI Camera en la App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentación de Ultralytics sobre Open Images V7: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
