# metrika-labs/FaceDetector-tiny

## Resumen

FaceDetector-tiny es un detector facial de código abierto desarrollado por metrika-labs, publicado en Hugging Face bajo licencia Apache 2.0. Se trata del miembro más pequeño de una familia de cuatro modelos de detección de rostros (Large, Medium, Small y Tiny) construida sobre la arquitectura YuNet, una red neuronal convolucional ligera diseñada específicamente para detección de caras en tiempo real. En concreto, FaceDetector-tiny emplea la variante YuNet-S, orientada a inferencia exclusiva en CPU y dispositivos edge de baja potencia.

El modelo resuelve el problema de localizar rostros en imágenes con un coste computacional mínimo: según la model card, alcanza una latencia de 1,11 ms con un mAP50-95 del 56,4 % y un AP50 del 87,6 %. Estos valores lo sitúan por debajo de sus hermanos mayores en precisión, pero lo convierten en una opción viable para escenarios donde el presupuesto de cómputo es muy restrictivo y las caras aparecen a distancia cercana.

Su relevancia actual radica en la disponibilidad de pesos en dos formatos de despliegue ampliamente soportados (ONNX para OpenCV y TFLite con cuantización int8), además de una integración con la librería C++ libfacedetection. Esto permite incorporar detección facial en pipelines de visión por computador sin dependencias de frameworks de deep learning pesados, algo útil para aplicaciones móviles, sistemas embebidos y procesamiento de vídeo en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet-S (red convolucional ligera para detección facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float32 (ONNX) e int8 (TFLite, `model_int8.tflite`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model_int8.tflite`), C++ (`cpp/` para libfacedetection) |

## Arquitectura y entrenamiento

FaceDetector-tiny se basa en YuNet-S, una arquitectura convolucional de detección de rostros de una sola etapa con múltiples escalas de salida. El modelo procesa imágenes redimensionadas a 640×640 píxeles y genera predicciones en tres niveles de resolución (strides 8, 16 y 32), tal como se desprende del código de ejemplo de la model card, que construye los priors correspondientes a esas tres escalas. Cada nivel produce salidas de clasificación, objectness y regresión de cajas, que se combinan mediante la raíz cuadrada del producto de clasificación y objectness para obtener la puntuación final, seguida de supresión no máxima (NMS).

La información disponible no detalla el número de tokens de entrenamiento ni la composición del dataset, dado que se trata de un modelo de visión. Tampoco se especifican en la model card si hubo técnicas de aumento de datos, destilación o ajuste fino específico. La familia se presenta como una implementación abierta de referencia frente a modelos cerrados, e incluye un `config.json` con parámetros de inferencia como `score_threshold` y `nms_threshold`, lo que sugiere que el autor expone la configuración de post-procesado junto con los pesos.

## Capacidades

- Detección de rostros en imágenes estáticas con salida de cajas delimitadoras y puntuación de confianza.
- Inferencia en CPU sin necesidad de GPU, gracias al diseño ligero de YuNet-S.
- Despliegue en dispositivos edge y de baja potencia mediante el formato TFLite int8.
- Integración con OpenCV a través de `cv2.FaceDetectorYN`, lo que facilita su uso en pipelines de visión existentes.
- Integración en C++ mediante la librería libfacedetection, sustituyendo los ficheros de datos y modelo del repositorio original.
- Procesamiento de imágenes a resolución fija de 640×640 con reescalado posterior de las coordenadas al tamaño original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades multimodales más allá de la detección facial.

## Casos de uso

- **Detección facial en aplicaciones móviles**: el modelo puede embeberse como TFLite int8 en apps Android o iOS para localizar caras antes de un recorte o un reconocimiento posterior, gracias a su latencia de 1,11 ms y a su tamaño reducido.
- **Procesamiento de vídeo en tiempo real en CPU**: al no requerir GPU, puede ejecutarse en servidores sin acelerador para analizar flujos de vigilancia o videollamadas, detectando rostros fotograma a fotograma con OpenCV.
- **Preprocesado para pipelines de reconocimiento facial**: las cajas generadas sirven para recortar la región facial antes de pasarla a un modelo de embeddings; su AP50 del 87,6 % es suficiente para tareas de recorte en primeros planos.
- **Sistemas embebidos y dispositivos IoT**: en placas de baja potencia o cámaras inteligentes, la variante int8 permite ejecutar detección local sin enviar vídeo a la nube, reduciendo latencia y coste de ancho de banda.
- **Anonimización automática de imágenes**: el detector localiza caras para aplicar desenfoque o pixelado en fotos y vídeos antes de su publicación, un uso habitual en medios y datasets.
- **Control de presencia en primer plano**: en aplicaciones de videoconferencia o kioscos, el modelo puede determinar si hay una cara cerca de la cámara y activar funciones de encuadre o iluminación.
- **Prototipado rápido en C++**: mediante libfacedetection, equipos que trabajan en C++ pueden integrar detección facial en aplicaciones de escritorio sin añadir dependencias de Python.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan los cuatro modelos de la familia. No se dispone de resultados frente a modelos externos.

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia |
|---|---|---|---|---|
| FaceDetector Large (cerrado) | SCRFD-10G | 78,2 % | 92,7 % | 3,64 ms |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 2,45 ms |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 1,35 ms |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 1,11 ms |

No se especifica en la información disponible el hardware ni las condiciones exactas de medición de la latencia, por lo que estos valores deben tomarse como referencia orientativa del autor.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU; la latencia de 1,11 ms publicada sugiere un entorno de CPU de escritorio, aunque no se detalla el procesador empleado.
- VRAM estimada: no aplica en el caso de CPU; para despliegue en GPU no se proporcionan datos, y el tamaño del repositorio (0,0 GB según Hugging Face) indica un modelo de muy pocos megabytes.
- GPU recomendadas: no disponibles; el modelo no está pensado para aceleración GPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada, dado su reducido tamaño.
- Opciones de despliegue: OpenCV (`cv2.FaceDetectorYN`) con ONNX, TFLite Runtime (`ai-edge-litert`) con int8, y libfacedetection en C++.
- Throughput y latencia: 1,11 ms por inferencia según el autor; no se especifica el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 1,11 ms | Apache 2.0 | Hugging Face |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 1,35 ms | Apache 2.0 | Hugging Face |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 2,45 ms | Apache 2.0 | Hugging Face |
| FaceDetector Large | SCRFD-10G | 78,2 % | 92,7 % | 3,64 ms | no disponible (cerrado) | no disponible |

La comparativa se limita a la propia familia del autor, ya que la información proporcionada no incluye datos de modelos externos como RetinaFace, MTCNN o BlazeFace.

## Limitaciones y advertencias

- Menor precisión que sus hermanos mayores: un mAP50-95 del 56,4 % implica que en escenas complejas, caras pequeñas, oclusiones o ángulos extremos puede fallar más que FaceDetector Medium o Large.
- Orientado a tareas de corta distancia: la model card indica explícitamente que su caso de uso es "close-range tasks", por lo que no es adecuado para detección de caras lejanas o de muy pequeño tamaño.
- Sin información sobre sesgos: no se documenta la composición del dataset de entrenamiento ni posibles sesgos de género, edad o etnia.
- Riesgo de falsos positivos y negativos: no se publican curvas precisión-recall ni umbrales recomendados más allá de los valores por defecto de `score_threshold` y `nms_threshold` en el `config.json`.
- Dependencia de la resolución de entrada: el pipeline de ejemplo asume 640×640; desviarse de esa resolución requiere adaptar el preprocesado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y no ofrece garantías.
- Sin soporte de GPU documentado: no se proporcionan pesos optimizados para CUDA, TensorRT u otros aceleradores.
- El repositorio aparece con tamaño de 0,0 GB en Hugging Face, lo que puede indicar que los pesos se sirven mediante LFS o que la métrica no está actualizada; conviene verificar la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/FaceDetector-tiny
- Repositorio GitHub: https://github.com/metrika-labs/FaceDetector
- Colección Face Detector: https://huggingface.co/collections/metrika-labs/face-detector
- FaceDetector Medium: https://huggingface.co/metrika-labs/FaceDetector-medium
- FaceDetector Small: https://huggingface.co/metrika-labs/FaceDetector-small
- Librería libfacedetection: https://github.com/ShiqiYu/libfacedetection
