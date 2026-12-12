# divinetribe/yolov8n-oiv7-coreml

## Resumen

YOLOv8n OIV7 CoreML es una conversión a formato CoreML del modelo de detección de objetos YOLOv8 nano de Ultralytics, reentrenado sobre el conjunto de datos Open Images V7 (OIV7) y empaquetado para inferencia en dispositivo en iPhone, iPad y Macs con Apple Silicon. Lo publica el desarrollador divinetribe (github.com/nicedreamzapp) y es el mismo artefacto que se distribuye dentro de la aplicación RealTime AI Camera de la App Store.

El modelo resuelve un hueco práctico: Ultralytics distribuye los pesos originales en PyTorch (.pt) pero no existe una build oficial en CoreML para la variante OIV7 en Hugging Face. Esta conversión permite a los desarrolladores de iOS saltarse el proceso de exportación y disponer de un detector de 601 clases listo para arrastrar a Xcode.

La relevancia está en la cobertura de clases: 601 categorías de OIV7 frente a las 80 de COCO, lo que lo hace más adecuado para aplicaciones de cámara de propósito general. Es un modelo pequeño (6,8 MB en mlpackage, 7,2 MB en .pt) orientado a tiempo real, con aproximadamente 10 FPS en iPhone 12 y superiores. No es un modelo de lenguaje: es un detector de objetos puramente visual, de ahí que esta ficha adapte las secciones de la plantilla a su naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 nano (CNN de detección de objetos de una etapa, Ultralytics) |
| Parametros totales | no disponible (variante "nano" de YOLOv8; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | pesos cuantizados en la conversión CoreML (el tag indica `base_model:quantized`); niveles concretos no disponibles |
| Idiomas soportados | en (etiquetas de clase en inglés) |
| Licencia | GPL-3.0, con opción de licencia comercial dual según el autor |
| Formato de pesos | CoreML `.mlpackage` (6,8 MB) y PyTorch `.pt` (7,2 MB) |
| Clases detectables | 601 (Open Images V7) |
| Resolución de entrada | no disponible |
| Framework de inferencia | CoreML + Metal Performance Shaders + Apple Neural Engine |

## Arquitectura y entrenamiento

Se trata de YOLOv8 nano, la variante más pequeña de la familia YOLOv8 de Ultralytics: una red convolucional de detección de objetos en una sola etapa, con cabeza de detección anclada y salida en forma de tensor `[1, 605, 8400]` (4 coordenadas de caja + 601 probabilidades de clase sobre 8400 posiciones de ancla). El entrenamiento se realizó sobre Open Images V7, el conjunto de Google con 601 categorías, y los pesos provienen del modelo base `Ultralytics/YOLOv8`.

La contribución del autor no es el entrenamiento sino la conversión a CoreML. La model card documenta explícitamente que la ruta ingenua (`YOLO(...).export(format="coreml")`) produce un paquete que carga en Xcode pero no entrega `VNRecognizedObjectObservation` directamente, obligando a decodificar cajas y ejecutar NMS en Swift. La conversión correcta usa `nms=True` para que Vision devuelva observaciones ya decodificadas, lo que reduce latencia y errores. El paquete incluye además `class_names.txt` con las 601 etiquetas en el orden de salida del modelo.

## Capacidades

- Detección de objetos en imágenes y vídeo en tiempo real con 601 clases de Open Images V7 (desde Accordion y Alpaca hasta Woodpecker, Wrench y Zucchini).
- Inferencia en dispositivo en iPhone, iPad y Macs Apple Silicon mediante CoreML, con aceleración por Neural Engine y Metal Performance Shaders.
- Integración directa con el framework Vision de Apple (`VNCoreMLRequest`), devolviendo observaciones con etiqueta, confianza y caja delimitadora.
- Exportación a otros formatos desde los pesos `.pt`: ONNX, TensorFlow Lite y CoreML.
- Gestión térmica y limitación automática de FPS en la app de referencia para proteger batería.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto: es exclusivamente un detector visual.
- Capacidad multilingüe: no aplica; las etiquetas de clase están en inglés.

## Casos de uso

- Aplicaciones de cámara en iOS con detección en tiempo real: el modelo se arrastra a Xcode y se integra con Vision para etiquetar objetos en el flujo de la cámara a 7-15 FPS según el dispositivo, sin depender de la nube.
- Asistentes de accesibilidad: describir objetos del entorno a usuarios con discapacidad visual usando las 601 clases de OIV7, muy superiores a las 80 de COCO en vocabulario cotidiano.
- Inventario y catalogación visual: reconocer productos, herramientas o alimentos en fotografías tomadas con el móvil, aprovechando categorías específicas como Wrench o Zucchini.
- Procesamiento de vídeo en el borde (edge): análisis de grabaciones en Macs Apple Silicon sin enviar datos a servidores, útil por privacidad y coste.
- Prototipado rápido de apps de visión: el `.mlpackage` elimina el paso de conversión y permite validar una idea en minutos en lugar de días.
- Filtrado y moderación de imágenes en pipelines locales: detección de categorías sensibles o de interés antes de subir contenido.
- Docencia y experimentación: punto de partida para comparar variantes (yolov8s, m, l, x) reexportando desde los pesos `.pt` incluidos.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP) sobre OIV7. El único dato de rendimiento disponible es la tasa de fotogramas medida en la app de referencia:

| Dispositivo | FPS medios | Notas |
|---|---|---|
| iPhone X | ~7-8 | A11 Bionic, sin optimización de Neural Engine para operaciones nuevas |
| iPhone 12 | ~10 | A14, acelerado por Neural Engine |
| iPhone 14 Pro | ~12-15 | A16, ruta totalmente optimizada |
| iPhone 15 Pro / 16 | ~15+ | A17 Pro / A18 |

No se han publicado resultados de benchmarks de precisión (mAP, recall) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU dedicada; el modelo corre en el Neural Engine y GPU integrada de los chips Apple. El paquete ocupa 6,8 MB en disco.
- Dispositivos recomendados: iPhone 12 o superior para ~10 FPS; iPhone 14 Pro y posteriores para 12-15 FPS; iPhone X funciona pero a 7-8 FPS.
- Macs con Apple Silicon: soportados mediante CoreML; no se especifican cifras de rendimiento.
- Cabe en cualquier dispositivo Apple moderno: es un modelo nano de pocos megabytes.
- Despliegue: CoreML nativo en Xcode/Vision; los pesos `.pt` permiten exportar a ONNX, TFLite o CoreML con Ultralytics.
- Latencia y throughput: aproximadamente 66-143 ms por fotograma según dispositivo (derivado de los FPS reportados); no se publican cifras de latencia aislada.

## Comparativa con modelos similares

| Modelo | Clases | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n OIV7 CoreML (este) | 601 | CoreML + .pt | 6,8 MB / 7,2 MB | GPL-3.0 (comercial dual) | Hugging Face |
| YOLOv8n COCO (Ultralytics) | 80 | .pt, exportable | ~6 MB | AGPL-3.0 | Ultralytics / Hub |
| YOLOv8s/m/l/x OIV7 | 601 | .pt | mayor | AGPL-3.0 | Ultralytics (sin build CoreML oficial) |

La ventaja diferencial frente a las alternativas es la combinación de 601 clases y un `.mlpackage` listo para iOS; el coste es la licencia GPL-3.0, más restrictiva que la AGPL de Ultralytics para ciertos usos. No se dispone de datos de precisión comparada en la información proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: su uso en productos propietarios exige la licencia comercial dual que ofrece el autor; no se detallan sus condiciones.
- No se publican métricas de precisión (mAP) sobre OIV7, por lo que el rendimiento real en producción debe validarse por el usuario.
- Es un modelo nano: menor precisión que las variantes s, m, l o x de YOLOv8, especialmente en objetos pequeños o escenas densas.
- Etiquetas únicamente en inglés; no hay soporte multilingüe en la salida.
- Dependencia del ecosistema Apple: el `.mlpackage` solo es útil en iOS/iPadOS/macOS; para otras plataformas hay que reexportar desde el `.pt`.
- Riesgo de falsos positivos y negativos inherente a la detección de una etapa con 601 clases; la model card no documenta sesgos por categoría.
- El rendimiento cae en dispositivos antiguos (iPhone X a 7-8 FPS) y puede degradarse por estado térmico.
- La conversión correcta requiere `nms=True`; usar la exportación ingenua produce un paquete que no entrega observaciones listas y obliga a decodificar en Swift.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/yolov8n-oiv7-coreml
- Repositorio del autor: https://github.com/nicedreamzapp
- App de referencia (RealTime AI Camera): https://apps.apple.com/us/app/realtime-ai-cam/id6751230739
- Código de integración (YOLOv8Processor.swift): https://github.com/nicedreamzapp/RealTimeAICam/blob/main/YOLOv8Processor.swift
- Repositorio RealTimeAICam: https://github.com/nicedreamzapp/RealTimeAICam
- Documentación de Ultralytics sobre Open Images V7: https://docs.ultralytics.com/datasets/detect/open-images-v7/
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
