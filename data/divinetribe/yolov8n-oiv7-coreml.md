# divinetribe/yolov8n-oiv7-coreml

## Resumen

`divinetribe/yolov8n-oiv7-coreml` es una conversión a CoreML del modelo de detección de objetos YOLOv8 nano de Ultralytics, reentrenado sobre el conjunto de datos Open Images V7 (OIV7) de Google. Lo publica el usuario `divinetribe` y su interés principal es que cubre 601 clases de objeto, unas 7,5 veces más que las 80 clases del baseline COCO que suele acompañar a las demos de detección en iOS. El paquete está pensado para inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon, aprovechando CoreML, Metal Performance Shaders y la Apple Neural Engine.

No es un modelo de lenguaje: es un detector de una sola etapa de la familia YOLO (arquitectura CNN tipo anchor-free con cabeza desacoplada) en su variante más pequeña, "nano". El autor declara entre 7 y 8 FPS en un iPhone X y 15 o más en iPhone 15 Pro/16, con un modelo de 6,8 MB en formato `.mlpackage`. Su relevancia práctica es de nicho pero muy concreta: evita a los desarrolladores de iOS el trabajo de conversión y decodificación de salidas que, según la propia model card, llevó meses de depuración.

La ficha se basa únicamente en la información de la model card y los metadatos del repositorio; buena parte de las especificaciones típicas de un modelo (número exacto de parámetros, contexto, cuantización) no están publicadas y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (CNN de deteccion de una etapa, anchor-free, cabeza desacoplada); el autor no detalla capas ni bloques |
| Parametros totales | No disponible de forma explicita (la variante nano de YOLOv8 ronda los 3,2 M, dato no confirmado en la ficha del autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en CoreML (`mlpackage`) y pesos PyTorch (`.pt`). El tag del repositorio incluye `base_model:quantized:Ultralytics/YOLOv8`, sin detalle del esquema |
| Idiomas soportados | Ingles (`en`); las etiquetas de clase estan en ingles |
| Licencia | GPL-3.0, con opcion de licencia comercial dual segun el archivo `LICENSE` del repositorio |
| Formato de pesos | CoreML (`.mlpackage`, 6,8 MB) y PyTorch (`.pt`, 7,2 MB); reexportable a ONNX, TFLite y CoreML con Ultralytics |
| Tarea (pipeline) | `object-detection` |
| Clases detectadas | 601 clases de Open Images V7, en `class_names.txt` (indice 0 alineado con la linea) |
| Tamano del repositorio | 0,0 GB (metadatos de Hugging Face); los archivos suman unos 14 MB |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento propio: parte de los pesos de Ultralytics YOLOv8 nano entrenados sobre Open Images V7 y los empaqueta en CoreML para ejecución en dispositivo. La arquitectura es la de YOLOv8 nano, un detector de una etapa con asignación de etiquetas sin anclas y cabeza desacoplada de clasificación y regresión; la model card no aporta detalle sobre número de capas, canales ni función de pérdida. La salida cruda del export sin NMS tiene forma `[1, 605, 8400]` para OIV7: 4 coordenadas de caja más 601 probabilidades de clase sobre 8400 posiciones de ancla.

No se publica información sobre el proceso de entrenamiento de Ultralytics (número de tokens o imágenes, composición del dataset, épocas, aumentos de datos, ni si hubo fases de ajuste fino o destilación). El único dato de datos es el origen: Google Open Images V7. La innovación técnica destacable no está en el modelo sino en el trabajo de conversión documentado por el autor: recomienda exportar con `nms=True` para obtener `VNRecognizedObjectObservation` directamente desde `VNCoreMLRequest`, en lugar de recibir un `MLMultiArray` y tener que decodificar cajas, ejecutar NMS y mapear índices de clase en Swift. El autor advierte que la ruta ingenua (`YOLO(...).export(format="coreml")`) produce un paquete que carga y ejecuta sin errores pero que rara vez es lo que se necesita en producción.

## Capacidades

- Detección de objetos en imagen con cajas delimitadoras, etiqueta de clase y puntuación de confianza.
- 601 clases de Open Images V7, desde `Accordion`, `Alpaca` o `Aircraft` hasta `Woodpecker`, `Wrench` y `Zucchini`.
- Inferencia en dispositivo en iPhone, iPad y Mac con Apple Silicon, usando CoreML con CPU, GPU y Neural Engine.
- Integración directa con el framework Vision de Apple mediante `VNCoreMLRequest` cuando se exporta con NMS incluido.
- Ejecución en tiempo real: la model card reporta entre 7 y 8 FPS en iPhone X y 15 o más en iPhone 15 Pro/16.
- Gestión térmica en la aplicación de referencia: el ritmo de fotogramas se autorregula según el estado térmico del dispositivo.
- No soporta generación de texto, razonamiento, código, tool calling, agentes, visión-lenguaje ni audio.
- No tiene capacidades multilingües: las etiquetas de clase están en inglés.

## Casos de uso

- Cámara de reconocimiento en tiempo real en iOS: la propia app del autor, RealTime AI Camera, usa este `.mlpackage` byte a byte en su binario de App Store; sirve para cualquier app que necesite etiquetar lo que ve la cámara con más de 600 categorías sin salir del dispositivo.
- Clasificación y catalogación de fotos en el dispositivo: al ejecutarse en local con CoreML, permite etiquetar la biblioteca fotográfica del usuario sin enviar imágenes a la nube, lo que simplifica el cumplimiento de privacidad.
- Asistencia a personas con discapacidad visual: detección de obstáculos y objetos cotidianos (muebles, vehículos, animales, utensilios) con latencia de decenas de milisegundos en iPhone 12 o posterior.
- Inventario y control de stock en comercio minorista: la ventana de 601 clases cubre categorías de productos, herramientas y alimentos que el baseline de 80 clases COCO no contempla, y el modelo cabe en un iPhone o iPad de mostrador.
- Automatización de tareas de campo: reconocimiento de animales, plantas, herramientas o vehículos en aplicaciones agrícolas o de inspección, donde no hay conectividad y la inferencia debe ser local.
- Filtrado previo en pipelines de visión: usar el detector como primera etapa para recortar regiones de interés antes de pasar un modelo más pesado (clasificador fino, OCR o VLM) en un servidor.
- Prototipado rápido en Python: los pesos `.pt` permiten validar el detector con la API de Ultralytics antes de portarlo a iOS, y reexportarlo a ONNX o TFLite si el destino no es Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye mediciones de rendimiento en dispositivo, no métricas de precisión (mAP) sobre Open Images V7:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimizacion de Neural Engine para operadores mas recientes |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta totalmente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

## Requisitos de hardware

- Inferencia diseñada para Apple Neural Engine, GPU y CPU vía CoreML; el autor configura `computeUnits = .all`.
- Dispositivos medidos: iPhone X (A11) en adelante; el autor indica que el objetivo son iPhone 12 y posteriores para unos 10 FPS.
- Tamaño del artefacto: 6,8 MB el `.mlpackage`, 7,2 MB el `.pt`. No se publica el pico de memoria en ejecución.
- No hay datos de VRAM ni de ejecución en GPU NVIDIA; el modelo no está pensado para ese entorno en su formato CoreML.
- Opciones de despliegue: CoreML y Vision en Xcode (ruta principal); Ultralytics en Python con el `.pt`; reexportación a ONNX, TFLite o CoreML desde Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: los FPS de la tabla anterior, con autorregulación según el estado térmico del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Formato / despliegue | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| divinetribe/yolov8n-oiv7-coreml | No disponible (variante nano) | 601 (OIV7) | CoreML, PyTorch | GPL-3.0 (con opcion comercial) | 7-15+ FPS en iPhone X a iPhone 16 |
| Ultralytics YOLOv8n (COCO) | No disponible en la informacion | 80 | PyTorch, exportable a CoreML/ONNX/TFLite | GPL-3.0 / comercial | No disponible en la informacion |
| Ultralytics YOLOv8n OIV7 (original) | No disponible en la informacion | 601 | PyTorch (`.pt`) | GPL-3.0 / comercial | No disponible en la informacion |
| Otros detectores CoreML de 80 clases (demos iOS) | No disponible en la informacion | 80 | CoreML | Variable | No disponible en la informacion |

La diferencia relevante frente al resto es la combinación de 601 clases y paquete CoreML listo para usar: Ultralytics distribuye los pesos OIV7 en PyTorch, pero, según el autor, no existe una build oficial de CoreML para OIV7 en el Hub.

## Limitaciones y advertencias

- Es un modelo de detección, no de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Licencia GPL-3.0: usarlo en una app distribuida en la App Store obliga a cumplir la GPL o a adquirir la licencia comercial dual que menciona el archivo `LICENSE`.
- No se publican métricas de precisión (mAP, recall) sobre Open Images V7, por lo que el rendimiento real de detección no se puede verificar con los datos de la ficha.
- El conjunto Open Images V7 tiene un desbalance notable entre clases; las categorías poco frecuentes tendrán una calidad de detección sensiblemente inferior a las habituales. El autor no aporta datos por clase.
- La detección está limitada a las 601 clases del dataset: cualquier objeto fuera de esa lista no se detectará ni se etiquetará como "desconocido".
- Las etiquetas están en inglés; no hay soporte multilingüe.
- La ruta de exportación sin NMS devuelve un tensor crudo `[1, 605, 8400]` que obliga a implementar decodificación de cajas y NMS en Swift, con el coste de rendimiento y de errores que ello implica.
- El rendimiento depende del estado térmico: la propia app de referencia reduce los FPS para evitar picos de temperatura y consumo de batería.
- El modelo está creado y actualizado en 2026 según los metadatos; el autor reporta 113 descargas y 1 like en el repositorio, por lo que la validación comunitaria es escasa.
- No hay información sobre sesgos del dataset ni sobre el impacto de la conversión CoreML en la precisión respecto a los pesos PyTorch originales.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Codigo fuente de la app de referencia: https://github.com/nicedreamzapp/RealTimeAICam
- Integracion de produccion en iOS: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/ios/YOLOv8Processor.swift
- App RealTime AI Camera en la App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentacion de Ultralytics sobre Open Images V7: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Dataset Google Open Images V7: https://huggingface.co/datasets/google/open-images-v7
