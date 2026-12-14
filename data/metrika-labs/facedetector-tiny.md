# metrika-labs/FaceDetector-tiny

## Resumen

FaceDetector-tiny es un detector de rostros de código abierto desarrollado por metrika-labs, orientado a inferencia en CPU y dispositivos edge de baja potencia. Utiliza la arquitectura YuNet-S (una variante reducida de YuNet, la familia de detectores ligeros de rostros basada en anchor-free y multi-escala con rejillas de 8, 16 y 32 píxeles), y se distribuye en formatos ONNX y TFLite para su uso con OpenCV, ai-edge-litert y libfacedetection.

El modelo forma parte de una familia de cuatro variantes (Large, Medium, Small y Tiny) que cubren distintos compromisos entre precisión y latencia. Tiny es la variante más ligera: alcanza 56,4 % de mAP50-95 y 87,6 % de AP50 con una latencia de 0,46 ms, lo que lo hace adecuado para tareas de detección en primer plano, flujos de vídeo de baja carga y despliegues sin GPU.

Su relevancia actual radica en que ofrece una alternativa permisiva (Apache 2.0) y ligera frente a detectores más pesados, con artefactos listos para producción en ONNX y TFLite y ejemplos de integración con OpenCV y C++.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet-S (detector de rostros anchor-free multi-escala) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | int8 (TFLite `model_int8.tflite`); ONNX en precisión original no especificada |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model_int8.tflite`), C++ (`cpp/` para libfacedetection) |

## Arquitectura y entrenamiento

FaceDetector-tiny emplea la arquitectura YuNet-S, un detector de rostros de una sola etapa y anchor-free. La salida se organiza en tres escalas (strides 8, 16 y 32) con mapas de clasificación, objetividad y regresión de cajas, combinados mediante NMS. El modelo produce cajas delimitadoras y cinco puntos clave faciales (los índices 0-3 y 14 de la salida de OpenCV FaceDetectorYN corresponden a la caja y la confianza).

No se han publicado en la información disponible detalles sobre el conjunto de datos de entrenamiento, el número de imágenes, la composición del dataset ni si se aplicaron técnicas de aumento de datos o destilación. Tampoco se especifica el número exacto de parámetros ni el coste computacional en FLOPs. La variante TFLite se distribuye cuantizada a int8, lo que sugiere un proceso de cuantización post-entrenamiento o QAT, pero no se detalla en la model card.

## Capacidades

- Detección de rostros en imágenes y fotogramas de vídeo, con cajas delimitadoras y cinco puntos clave faciales.
- Inferencia en CPU sin GPU, gracias a su tamaño reducido y a la cuantización int8 en TFLite.
- Integración con OpenCV mediante `cv2.FaceDetectorYN`.
- Integración con TFLite mediante `ai-edge-litert` y el intérprete de TensorFlow Lite.
- Integración en C++ con la librería `libfacedetection` de ShiqiYu.
- Ejecución en dispositivos edge de baja potencia (móviles, SBC, sistemas embebidos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje; es exclusivamente un modelo de visión para detección de rostros.

## Casos de uso

- **Detección de rostros en tiempo real en aplicaciones móviles**: el modelo cabe en un móvil de gama media y se ejecuta en CPU con TFLite int8, lo que permite procesar fotogramas de cámara a 0,46 ms por inferencia sin depender de la GPU.
- **Procesamiento de flujos de vídeo en dispositivos edge**: en cámaras IP, Raspberry Pi o Jetson Nano, el modelo puede detectar rostros en cada fotograma con un coste mínimo de cómputo, adecuado para tareas de conteo de personas o activación de pipelines posteriores.
- **Preprocesado para reconocimiento facial**: las cajas y los cinco puntos clave permiten recortar y alinear rostros antes de pasarlos a un modelo de reconocimiento (por ejemplo, ArcFace), lo que reduce el coste del pipeline completo.
- **Aplicaciones de privacidad y anonimización**: detección de rostros en imágenes antes de aplicar desenfoque o pixelado, en herramientas de edición o en pipelines de publicación de contenido.
- **Control de acceso y presencia en entornos de bajo recursos**: en kioscos o terminales con CPU integrada, el modelo puede detectar si hay un rostro en primer plano y activar el flujo de captura, sin necesidad de GPU.
- **Prototipado rápido con OpenCV**: al cargarse directamente con `cv2.FaceDetectorYN`, permite integrar detección de rostros en scripts de Python en pocas líneas, útil para investigación y pruebas de concepto.
- **Integración en sistemas C++ embebidos**: mediante `libfacedetection`, el modelo puede compilarse dentro de aplicaciones nativas sin dependencias de Python, adecuado para productos con requisitos de despliegue estrictos.

## Benchmarks y rendimiento

La model card incluye una comparativa dentro de la familia FaceDetector:

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia |
|---|---|---|---|---|
| FaceDetector Large (cerrado) | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 0,57 ms |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms |

No se han publicado en la información disponible resultados de benchmarks frente a modelos de otras familias (por ejemplo, RetinaFace, MTCNN o BlazeFace), ni se especifica el hardware ni el conjunto de evaluación empleado para medir la latencia.

## Requisitos de hardware

- **VRAM estimada**: no aplica; el modelo está diseñado para inferencia en CPU. En GPU, el consumo de memoria es mínimo (el repositorio ocupa 0,0 GB según Hugging Face).
- **GPU recomendadas**: no se requieren. Cualquier GPU es suficiente si se desea acelerar la inferencia, pero no es el caso de uso previsto.
- **Consumer GPU**: cabe en cualquier GPU consumer, aunque su objetivo es CPU.
- **Dispositivos edge**: móviles, Raspberry Pi, Jetson Nano y sistemas embebidos con CPU.
- **Opciones de despliegue**: OpenCV (`cv2.FaceDetectorYN` con ONNX), `ai-edge-litert` / TensorFlow Lite (int8), y `libfacedetection` en C++.
- **Latencia y throughput**: 0,46 ms por inferencia según la model card; no se especifica el hardware de referencia ni el throughput en fotogramas por segundo.

## Comparativa con modelos similares

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms | Apache 2.0 | Hugging Face, ONNX, TFLite, C++ |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 0,57 ms | Apache 2.0 | Hugging Face |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms | Apache 2.0 | Hugging Face |
| FaceDetector Large | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms | no disponible (cerrado) | no disponible |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (RetinaFace, BlazeFace, MTCNN, etc.).

## Limitaciones y advertencias

- **Precisión limitada**: con 56,4 % de mAP50-95, es la variante menos precisa de la familia; no es adecuada para escenarios con rostros pequeños, ángulos extremos u oclusiones severas, donde la model card recomienda las variantes Medium o Large.
- **Sesgos**: no se documentan sesgos demográficos ni de otro tipo en la información disponible; se recomienda evaluar el modelo en el dominio objetivo antes de producción.
- **Riesgo de falsos positivos y negativos**: al ser un modelo ligero entrenado para primer plano, puede fallar en rostros lejanos o de baja resolución.
- **Contexto de uso**: el modelo está pensado para tareas de primer plano y dispositivos de baja potencia; no se recomienda para aplicaciones de alta precisión sin validación previa.
- **Licencia**: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de copyright y la licencia.
- **Datos de entrenamiento no documentados**: no se especifica la composición del dataset, lo que dificulta evaluar la cobertura demográfica y la generalización.
- **Sin soporte de lenguaje**: no es un modelo de lenguaje; no debe usarse para tareas de texto, razonamiento o generación.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/FaceDetector-tiny
- Colección FaceDetector: https://huggingface.co/collections/metrika-labs/face-detector
- Repositorio GitHub: https://github.com/metrika-labs/FaceDetector
- FaceDetector Medium: https://huggingface.co/metrika-labs/FaceDetector-medium
- FaceDetector Small: https://huggingface.co/metrika-labs/FaceDetector-small
- libfacedetection (ShiqiYu): https://github.com/ShiqiYu/libfacedetection
