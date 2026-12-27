# divinetribe/yolov8n-oiv7-coreml

## Resumen

`divinetribe/yolov8n-oiv7-coreml` es una conversión a CoreML del modelo YOLOv8 nano de Ultralytics entrenado sobre Open Images V7, empaquetada en formato `.mlpackage` para inferencia en dispositivo en iPhone, iPad y Mac con Apple Silicon. Lo publica el usuario `divinetribe`, autor de la aplicación RealTime AI Camera, y resuelve un hueco concreto: Ultralytics distribuye los pesos originales en PyTorch (`.pt`), pero no existe una build oficial de CoreML en el Hub para la variante OIV7.

El aspecto diferencial es el número de clases: 601 categorías de detección frente a las 80 de COCO que suelen acompañar a las demos de visión en iOS, lo que lo hace más adecuado para aplicaciones de cámara de propósito general. El modelo pesa 6,8 MB en CoreML y rinde en torno a 10 FPS de media en un iPhone 12 según las mediciones del autor.

La arquitectura subyacente es YOLOv8 nano, un detector de una sola etapa de la familia Ultralytics, en una variante cuantizada para CoreML y exportada con soporte de NMS integrado. En este repositorio no se documentan detalles de entrenamiento propios: la contribución es la conversión y el empaquetado, no el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (detector de una sola etapa, familia Ultralytics) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | variante cuantizada de CoreML (etiqueta `base_model:quantized`); nivel exacto no disponible |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0, con opción de licencia comercial dual según el README |
| Formato de pesos | CoreML (`yolov8n_oiv7.mlpackage`, 6,8 MB); pesos PyTorch de origen (`yolov8n-oiv7.pt`, 7,2 MB); exportable a ONNX y TFLite |

## Arquitectura y entrenamiento

Se trata de una conversión de `Ultralytics/YOLOv8`, en su tamaño nano, entrenado por Ultralytics sobre el conjunto Open Images V7 de Google (`google/open-images-v7`). No se proporcionan en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de refinamiento posteriores; esos datos corresponden al upstream de Ultralytics y no se detallan aquí.

La innovación técnica destacada por el autor está en el proceso de conversión, no en el modelo. La exportación ingenua con `YOLO("yolov8n-oiv7.pt").export(format="coreml")` produce un `.mlpackage` que carga en Xcode pero que devuelve un tensor crudo de forma `[1, 605, 8400]` (4 coordenadas de caja más 601 probabilidades de clase sobre 8400 posiciones de anclaje), sin decodificación de cajas ni NMS automática en `VNCoreMLRequest`. La receta que el autor documenta consiste en exportar con `nms=True` para que la supresión de no máximos y la decodificación queden integradas en el grafo, y en emparejar el índice de salida con `class_names.txt`. La inferencia usa CoreML junto con Metal Performance Shaders y Apple Neural Engine en todos los chips soportados.

## Capacidades

- Detección de objetos en imágenes y vídeo con 601 clases de Open Images V7 (desde `Accordion` y `Alpaca` hasta `Woodpecker`, `Wrench` y `Zucchini`).
- Inferencia en dispositivo sobre iPhone, iPad y Mac con Apple Silicon, sin conexión a red.
- Aceleración por Apple Neural Engine, GPU (Metal Performance Shaders) y CPU mediante `MLModelConfiguration.computeUnits`.
- Integración directa con el framework Vision de Apple (`VNCoreMLRequest`, `VNRecognizedObjectObservation`).
- Salida con coordenadas de caja, etiqueta de clase y confianza, con NMS integrada cuando se exporta con `nms=True`.
- Gestión térmica: el ritmo de fotogramas se autolimita según el estado térmico del dispositivo.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Aplicaciones de cámara en tiempo real en iOS: el `.mlpackage` se arrastra a Xcode y el modelo detecta 601 clases con inferencia en dispositivo a unos 10 FPS en iPhone 12, lo que permite superponer cajas sobre el directo sin enviar fotogramas a un servidor.
- Escaneo de inventario o identificación de productos: las 601 categorías de Open Images V7 cubren objetos cotidianos (utensilios, alimentos, herramientas) mucho mejor que el conjunto de 80 clases de COCO, por lo que resulta adecuado para catalogar artículos con la cámara del móvil.
- Asistentes de accesibilidad: descripción de escena y localización de objetos para usuarios con discapacidad visual, aprovechando la baja latencia y la ausencia de dependencia de red.
- Vídeo vigilancia o análisis de escena en el borde: el modelo corre enteramente en el dispositivo, lo que evita trasladar imágenes a la nube y simplifica el cumplimiento de requisitos de privacidad.
- Filtrado automático de fotos en aplicaciones de galería: etiquetado por lotes de imágenes locales con 601 clases para búsqueda y organización.
- Prototipado rápido en Mac con Apple Silicon: el mismo `.mlpackage` permite validar la detección en un Mac antes de portarla al binario de iOS, y el `.pt` de origen permite reexportar a ONNX o TFLite para otras plataformas.
- Reentrenamiento o ajuste fino de variantes mayores: los pesos `.pt` de origen y las notas de conversión permiten exportar versiones yolov8s, m, l o x con la misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (mAP, precisión o recall) en la información disponible. El autor solo aporta mediciones de velocidad de inferencia en dispositivo dentro de su aplicación:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimización de Neural Engine para operadores nuevos |
| iPhone 12 | ~10 | A14, aceleración por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta completamente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 6,8 MB en CoreML y el `.pt` 7,2 MB, por lo que cabe holgadamente en la memoria unificada de cualquier dispositivo Apple soportado.
- GPU recomendadas: no requiere GPU dedicada; usa Apple Neural Engine, GPU vía Metal Performance Shaders o CPU según `computeUnits`.
- Cabe en hardware de consumo: sí, en iPhone X y posteriores, iPad y Mac con Apple Silicon. El README indica que las optimizaciones de Neural Engine son plenas desde A14 en adelante.
- Opciones de despliegue: CoreML nativo en Xcode con Vision; PyTorch vía Ultralytics para el `.pt`; exportación a ONNX y TFLite mediante `model.export(format=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput: entre 7 y 15 FPS según el dispositivo, con autolimitación térmica del ritmo de fotogramas para proteger la batería.

## Comparativa con modelos similares

| Modelo | Clases | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/yolov8n-oiv7-coreml | 601 (OIV7) | CoreML `.mlpackage` + `.pt` | 6,8 MB / 7,2 MB | GPL-3.0 (con opción comercial) | Hub de Hugging Face, 127 descargas |
| YOLOv8n oficial de Ultralytics (COCO) | 80 | PyTorch `.pt` | no disponible en la información | GPL-3.0 / Enterprise | Hub de Ultralytics, build CoreML no oficial para OIV7 |
| Exportación CoreML ingenua del `.pt` OIV7 | 601 | CoreML | similar | GPL-3.0 | Generada por el usuario; sin NMS integrada, requiere decodificación manual |

No se dispone de datos de otros detectores comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (mAP) ni curvas de evaluación; el rendimiento cualitativo del detector OIV7 no está verificado en esta ficha.
- Es un modelo nano: la precisión por clase en un conjunto de 601 categorías es previsiblemente inferior a la de variantes mayores (yolov8s, m, l, x) y a modelos especializados.
- Solo se declara soporte de inglés para las etiquetas de clase; no hay capacidades multilingües ni de texto.
- La licencia GPL-3.0 impone obligaciones de copyleft en la distribución; el README menciona una licencia comercial dual, pero no se detallan sus condiciones.
- La exportación sin `nms=True` devuelve un tensor crudo `[1, 605, 8400]` que obliga a implementar decodificación de cajas, NMS y mapeo de índices a etiquetas en Swift; es una fuente habitual de errores.
- El índice de salida debe corresponderse con la línea (base 0) de `class_names.txt`; cualquier desajuste produce etiquetas incorrectas silenciosamente.
- El rendimiento térmico decae en sesiones largas: el propio autor aplica autolimitación de FPS para evitar picos de estrangulamiento.
- El repositorio ocupa 0,0 GB según el Hub, lo que sugiere metadatos incompletos sobre los artefactos; conviene verificar los ficheros antes de integrarlo.
- Uso en producción: el modelo se distribuye tal cual dentro de una aplicación de la App Store, pero no se documentan pruebas de robustez ante condiciones de iluminación adversas, oclusiones o dominios distintos de los de Open Images V7.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/RealTimeAICam
- Integración de producción en Swift: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/ios/YOLOv8Processor.swift
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Aplicación RealTime AI Camera: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentación de Ultralytics sobre Open Images V7: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Dataset Open Images V7: https://huggingface.co/datasets/google/open-images-v7
