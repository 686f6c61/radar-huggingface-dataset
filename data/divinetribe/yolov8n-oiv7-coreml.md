# divinetribe/yolov8n-oiv7-coreml

## Resumen

YOLOv8n OIV7 CoreML es una conversión a CoreML del modelo YOLOv8 nano de Ultralytics entrenado sobre el conjunto de datos Open Images V7. Lo publica el usuario divinetribe y está empaquetado para inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon, con detección de 601 clases de objetos a unos 10 FPS de media en iPhone 12 y posteriores.

El modelo resuelve un problema práctico para desarrolladores de iOS: Ultralytics distribuye los pesos originales en PyTorch (`.pt`), pero no existe una build oficial de CoreML para la variante OIV7 en Hugging Face. Este repositorio cubre ese hueco con un `.mlpackage` de 6,8 MB listo para arrastrar a un proyecto de Xcode, junto con los pesos fuente `.pt` y la lista de etiquetas de clase.

Su relevancia radica en que amplía el conjunto de clases de las 80 de COCO —el estándar en la mayoría de demos de detección de objetos en iOS— a 601 categorías de Open Images V7, lo que encaja mejor con aplicaciones de cámara de propósito general. Es además el modelo de producción que se distribuye dentro de la app RealTime AI Camera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (detector de objetos de una etapa basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos CoreML en mlpackage; no se documenta cuantizacion) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0 (con opción de licencia comercial dual segun el autor) |
| Formato de pesos | CoreML (.mlpackage, 6,8 MB) y PyTorch (.pt, 7,2 MB) |

## Arquitectura y entrenamiento

Se trata de un modelo YOLOv8 en su variante nano, un detector de objetos de una etapa. El repositorio no aporta detalles de la arquitectura interna ni del proceso de entrenamiento más allá de que parte de los pesos de Ultralytics YOLOv8 y del conjunto de datos google/open-images-v7. Los pesos originales que se incluyen son los estándar de Ultralytics en formato PyTorch.

La aportación técnica del repositorio está en la conversión a CoreML, no en el entrenamiento. La model card documenta que la exportación ingenua de Ultralytics produce un tensor crudo de forma `[1, 605, 8400]` (4 coordenadas de caja más 601 probabilidades de clase sobre 8400 posiciones de ancla) que no se traduce automáticamente en observaciones de Vision; recomienda usar `nms=True` o implementar el decodificador (cajas, supresión de no máximos y mapeo de índices a etiquetas) en Swift. La inferencia en dispositivo emplea CoreML, Metal Performance Shaders y Apple Neural Engine según el chip.

## Capacidades

- Detección de objetos en imagen con 601 clases de Open Images V7 (el índice de salida coincide con el número de línea, indexado desde 0, de `class_names.txt`).
- Inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon.
- Ejecución acelerada por Apple Neural Engine, GPU (Metal Performance Shaders) y CPU.
- Uso con CoreML y Vision (`VNCoreMLRequest`, `VNRecognizedObjectObservation`) mediante Swift.
- Uso en Python con la librería Ultralytics a partir del `.pt`.
- Reexportación a otros formatos (ONNX, TensorFlow Lite, CoreML) desde el `.pt`.
- Autoajuste de la tasa de fotogramas según el estado térmico dentro de la app de referencia.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, tool calling ni capacidades de agente.

## Casos de uso

- Aplicaciones de cámara en iOS con detección de objetos generalista: el detector cubre 601 clases frente a las 80 de COCO, por lo que es adecuado para apps de cámara que necesitan reconocer categorías variadas (`Accordion`, `Alpaca`, `Woodpecker`, `Zucchini`, etc.). El `.mlpackage` se arrastra a Xcode y se usa con `VNCoreMLRequest`.
- Escaneo de productos y objetos en tiempo real: detectar `Bottle`, `Box`, `Book`, `Bowl` u otros objetos en el flujo de vídeo del dispositivo con las APIs de Vision, sin conexión a red.
- App de referencia RealTime AI Camera: el `.mlpackage` de este repositorio es, según el autor, el mismo que se distribuye en la app, por lo que sirve como modelo de producción de partida.
- Pipelines de visión en Python: cargar `yolov8n-oiv7.pt` con Ultralytics para procesamiento por lotes fuera del dispositivo, por ejemplo para etiquetado o análisis de imágenes en un servidor.
- Reexportación multiplataforma: partir del `.pt` y exportar a ONNX o TensorFlow Lite para desplegar el mismo detector en Android o en infraestructura web.
- Prototipado rápido en Xcode sin pasar por la conversión: el autor destaca que el repositorio evita semanas o meses de depuración de la conversión PyTorch a CoreML.
- Detección en Macs de Apple Silicon: ejecución en dispositivo con CoreML y Neural Engine para aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (mAP u similares) en la información disponible. La model card sí incluye cifras de rendimiento medidas dentro de la app RealTime AI Camera:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimización de Neural Engine para operadores nuevos |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta totalmente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

## Requisitos de hardware

- Sin requisitos de VRAM de GPU dedicada: el modelo está pensado para ejecución en dispositivo con CoreML.
- Dispositivos objetivo: iPhone X y posteriores, iPad y Macs con Apple Silicon.
- No se documenta compatibilidad con GPUs de escritorio (NVIDIA, AMD) ni requisitos de VRAM correspondientes.
- Despliegue: CoreML y Vision en Xcode (Swift), Ultralytics en Python, y reexportación a ONNX o TensorFlow Lite mediante `model.export()`.
- Rendimiento: entre ~7-8 FPS en iPhone X y ~15+ FPS en iPhone 15 Pro / 16, según la tabla anterior. La app de referencia limita automáticamente la tasa de fotogramas según el estado térmico.

## Comparativa con modelos similares

| Modelo | Clases | Formato | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| YOLOv8n OIV7 CoreML (este modelo) | 601 | CoreML (.mlpackage) y PyTorch (.pt) | GPL-3.0 | Hugging Face, repo propio | ~7-15+ FPS según iPhone |
| YOLOv8n COCO (Ultralytics estándar) | 80 | PyTorch (.pt) y exportables | no disponible en la información | Hub de Ultralytics | no disponible |
| Otros modelos CoreML de detección para iOS | no disponible | CoreML | no disponible | no disponible | no disponible |

El principal diferencial frente al baseline de 80 clases de COCO es la cobertura de 601 categorías de Open Images V7. No se dispone de datos de benchmarks que permitan comparar precisión frente a alternativas.

## Limitaciones y advertencias

- Licencia GPL-3.0: su uso en productos comercializados puede quedar sujeto a obligaciones de la GPL; el autor menciona una opción de licencia comercial dual, pero no se detallan sus condiciones en la información disponible.
- El modelo de la conversión debe gestionar correctamente la salida: una exportación ingenua a CoreML emite un tensor crudo `[1, 605, 8400]` que requiere decodificación propia o `nms=True`.
- Modelo de detección basado únicamente en imagen; no procesa texto ni dispone de ventana de contexto.
- Idiomas: las etiquetas de clase están solo en inglés.
- Uso intensivo sostenido en dispositivo puede provocar limitación térmica; la app de referencia recurre a autorregulación de la tasa de fotogramas.
- No hay datos de precisión (mAP) publicados, por lo que la calidad de detección por clase no está cuantificada.
- Variante nano: se espera menor precisión que variantes mayores (s, m, l, x), aunque no hay mediciones en la información disponible.
- El tamaño del repositorio se indica como 0.0 GB, en línea con el tamaño de los ficheros (6,8 MB y 7,2 MB).

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Repositorio GitHub de la app: https://github.com/nicedreamzapp/RealTimeAICam
- Integración Swift de referencia: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/ios/YOLOv8Processor.swift
- Perfil GitHub del autor: https://github.com/nicedreamzapp
- Perfil Hugging Face del autor: https://huggingface.co/divinetribe
- App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentación del dataset Open Images V7 en Ultralytics: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Dataset: google/open-images-v7 (referenciado en la model card)
