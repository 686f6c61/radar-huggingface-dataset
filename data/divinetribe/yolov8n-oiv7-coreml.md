# divinetribe/yolov8n-oiv7-coreml

## Resumen

`divinetribe/yolov8n-oiv7-coreml` es una conversión a CoreML del modelo YOLOv8 nano de Ultralytics entrenado sobre el conjunto de datos Open Images V7. Lo publica el usuario divinetribe y su propósito es ofrecer un detector de objetos de 601 clases listo para ejecutarse en dispositivo (iPhone, iPad y Macs con Apple Silicon) sin necesidad de realizar la conversión desde PyTorch.

El modelo resuelve un problema práctico para desarrolladores iOS: Ultralytics distribuye los pesos originales en formato `.pt`, pero no existe una build oficial de CoreML para la variante OIV7 en el Hub. Este repositorio empaqueta el `.mlpackage` de 6,8 MB que se usa en producción en la aplicación RealTime AI Camera, junto con los pesos PyTorch originales (7,2 MB) y la lista de 601 etiquetas.

Es relevante porque multiplica por unas ocho veces el número de clases del baseline COCO (80 clases) que suele acompañar a las demos de detección en iOS, y porque ofrece una ruta de integración directa en Xcode con aceleración por Apple Neural Engine, Metal Performance Shaders y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible (variante "n", la más pequeña de la familia YOLOv8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos CoreML en precisión por defecto; el repositorio no detalla cuantización) |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0 (el autor menciona licencia dual GPL-3.0 / comercial) |
| Formato de pesos | CoreML (`.mlpackage`) y PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLOv8 en su variante nano, la de menor tamaño de la familia, convertido a CoreML. La salida del modelo cubre 601 clases de Open Images V7; según las notas de conversión del autor, la exportación ingenua produce un tensor de forma `[1, 605, 8400]` (4 coordenadas de caja más 601 probabilidades de clase sobre 8400 posiciones de ancla), y se recomienda exportar con `nms=True` para obtener directamente observaciones compatibles con Vision en lugar de decodificar manualmente las cajas y aplicar supresión de no máximos en Swift.

El entrenamiento corresponde al modelo original de Ultralytics sobre el conjunto `google/open-images-v7`; el repositorio no documenta detalles propios de entrenamiento (número de tokens, épocas, aumentos de datos, RLHF/DPO no aplican). La innovación destacable es la propia cadena de conversión a CoreML documentada por el autor, que permite ejecutar inferencia con CoreML, Metal Performance Shaders y Apple Neural Engine en todos los chips soportados, con limitación térmica automática de la tasa de fotogramas.

## Capacidades

- Detección de objetos en imágenes con 601 clases de Open Images V7 (desde `Accordion` y `Alpaca` hasta `Woodpecker`, `Wrench` y `Zucchini`).
- Inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon.
- Aceleración por Apple Neural Engine, GPU (Metal Performance Shaders) y CPU mediante `MLModelConfiguration.computeUnits = .all`.
- Integración con el framework Vision de Apple mediante `VNCoreMLRequest`, que devuelve `VNRecognizedObjectObservation` con etiqueta, confianza y caja delimitadora.
- Exportación de los pesos PyTorch originales a otros formatos (ONNX, TFLite, CoreML) mediante la API de Ultralytics.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Aplicaciones de cámara en tiempo real en iOS: el `.mlpackage` se arrastra a Xcode y se integra con `VNCoreMLRequest` para etiquetar objetos en el flujo de vídeo a unas 10 FPS en iPhone 12 y 15+ FPS en iPhone 15 Pro o 16.
- Reconocimiento de objetos genérico en apps de accesibilidad: las 601 clases de OIV7 permiten describir escenas con vocabulario mucho más amplio que las 80 clases de COCO, útil para lectores de pantalla o asistentes visuales.
- Inventario y catalogación visual en dispositivos móviles: la variedad de categorías (herramientas, animales, alimentos, objetos cotidianos) encaja en apps de conteo o clasificación de existencias sin conexión.
- Procesamiento de imágenes sin conexión y con privacidad: al ejecutarse en el Neural Engine local, las imágenes no salen del dispositivo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rápido de pipelines de detección: los pesos `.pt` incluidos permiten reexportar a ONNX o TFLite para desplegar el mismo modelo en Android, servidores o edge devices no Apple.
- Investigación y evaluación de modelos ligeros: la variante nano con 601 clases sirve como baseline para comparar precisión y latencia en dispositivos móviles frente a variantes s, m, l o x.
- Integración en apps de realidad aumentada: la detección en tiempo real con cajas delimitadoras permite anclar elementos AR sobre objetos reconocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (mAP, precisión, recall) en la información disponible. El autor sí proporciona mediciones de velocidad de inferencia en dispositivo:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimización de Neural Engine para operadores nuevos |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta totalmente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo CoreML de 6,8 MB está pensado para memoria unificada de Apple Silicon y dispositivos iOS.
- GPU recomendadas: Apple Neural Engine de iPhone 12 y posteriores, y chips Apple Silicon en Mac; también funciona en CPU y GPU mediante Metal.
- Compatibilidad con GPU de consumo: no está diseñado para GPU NVIDIA/AMD; para esas plataformas habría que usar los pesos `.pt` y reexportar a ONNX u otro formato.
- Opciones de despliegue: CoreML y Vision en iOS/macOS (vía Xcode), PyTorch con Ultralytics para los pesos `.pt`, y exportación a ONNX o TFLite mediante `model.export(...)`.
- Latencia y throughput: aproximadamente 7-8 FPS en iPhone X, 10 FPS en iPhone 12, 12-15 FPS en iPhone 14 Pro y 15+ FPS en iPhone 15 Pro/16, con limitación térmica automática para proteger la batería.

## Comparativa con modelos similares

| Modelo | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| divinetribe/yolov8n-oiv7-coreml | 601 (OIV7) | CoreML + PyTorch | GPL-3.0 (dual comercial según autor) | Hugging Face, 101 descargas |
| YOLOv8n COCO (Ultralytics) | 80 (COCO) | PyTorch, exportable a CoreML | GPL-3.0 / Enterprise | Ultralytics, ampliamente disponible |
| YOLOv8s/m/l/x OIV7 (Ultralytics) | 601 (OIV7) | PyTorch | GPL-3.0 / Enterprise | Ultralytics, sin build CoreML oficial |

El modelo se diferencia de las alternativas por ofrecer una build CoreML ya convertida y optimizada para Neural Engine con 601 clases, algo que no existe oficialmente en el Hub para OIV7. Frente a los modelos COCO, gana en cobertura de categorías (601 frente a 80) a costa de un vocabulario más específico y de una licencia GPL-3.0 que condiciona el uso comercial.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft en la distribución de obras derivadas; el autor menciona una licencia dual comercial, pero los términos concretos no están detallados en la información disponible.
- Solo se soportan etiquetas en inglés; no hay soporte multilingüe.
- Al ser un modelo de detección de objetos, no genera texto ni razona; no debe evaluarse con benchmarks de lenguaje.
- El rendimiento en iPhone X es notablemente inferior (7-8 FPS) por falta de optimización del Neural Engine para operadores nuevos.
- La tasa de fotogramas se limita automáticamente según el estado térmico, lo que puede reducir el rendimiento en sesiones prolongadas.
- El autor advierte de que la exportación ingenua a CoreML produce un `.mlpackage` que carga y ejecuta sin errores pero requiere decodificación manual de cajas y NMS en Swift; es necesario exportar con `nms=True` o usar el `.mlpackage` ya preparado.
- No se han publicado métricas de precisión (mAP) en la información disponible, por lo que la calidad de detección no puede verificarse con datos del repositorio.
- El tamaño del repositorio figura como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los archivos se almacenan mediante LFS o que los metadatos no reflejan el tamaño real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Proyecto RealTimeAICam: https://github.com/nicedreamzapp/RealTimeAICam
- Procesador de referencia en Swift: https://github.com/nicedreamzapp/RealTimeAICam/blob/main/ios/YOLOv8Processor.swift
- Aplicación RealTime AI Camera en App Store: https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Documentación de Ultralytics sobre Open Images V7: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Conjunto de datos Open Images V7: https://huggingface.co/datasets/google/open-images-v7
