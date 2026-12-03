# metrika-labs/FaceDetector-tiny

## Resumen

FaceDetector-tiny es un detector facial de tipo objeto único desarrollado por Metrika Labs, pensado para inferencia en CPU y dispositivos de borde de baja potencia. Se basa en la arquitectura YuNet-S (una variante de la familia YuNet, popularizada por OpenCV y libfacedetection) y se distribuye como parte de una familia de cuatro modelos que escalan desde este Tiny hasta un Large basado en SCRFD-10G. El modelo resuelve la detección de rostros en imágenes con una latencia reportada de 1,11 ms, lo que lo sitúa como la opción más ligera de la familia.

A diferencia de los modelos de lenguaje, aquí no hay parámetros en miles de millones ni contexto textual: es una red convolucional de detección anclada (anchor-based) con tres niveles de pirámide (strides 8, 16 y 32) y una entrada fija de 640x640 píxeles. Su relevancia actual radica en que ofrece una alternativa open source (Apache 2.0) a detectores propietarios para pipelines de visión en tiempo real, con exportaciones listas para ONNX (OpenCV), TFLite (int8) y C++ (libfacedetection).

El modelo se entrenó con 160.000 imágenes del dataset Google Open Images, con anotaciones propias de Metrika Labs. Está pensado para tareas de corto alcance y recursos limitados, no para escenas complejas con oclusiones extremas o rostros diminutos, donde la familia recomienda escalar a Medium o Large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet-S (CNN de detección facial anchor-based, pirámide de 3 niveles: strides 8/16/32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 640x640 px) |
| Tipos de cuantizacion | TFLite int8 (model_int8.tflite); ONNX en precisión original |
| Idiomas soportados | no aplica (detección facial, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, TFLite (int8), C++ (libfacedetection) |

## Arquitectura y entrenamiento

FaceDetector-tiny emplea la arquitectura YuNet-S, una red convolucional de detección de rostros con estructura tipo anchor-based y salidas multi-escala. La cabeza de detección produce, para cada celda de la pirámide, una puntuación de clasificación, una puntuación de objectness y cuatro valores de regresión de caja (centro, ancho y alto en espacio logarítmico). Los priors se generan con mallas de stride 8, 16 y 32 sobre una entrada de 640x640 píxeles, y el post-procesado combina clasificación y objectness mediante la raíz del producto, aplicando después NMS con umbral 0,45 y umbral de score 0,5 por defecto.

El entrenamiento se realizó sobre 160.000 imágenes del dataset Google Open Images con anotaciones propias preparadas por Metrika Labs. La model card no detalla el número de tokens (no aplica), la composición exacta del dataset, ni si hubo etapas de destilación o ajuste fino específico. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, ya que no es un modelo generativo. La familia incluye tres arquitecturas (SCRFD-10G, SCRFD-1G y YuNet-N/S) y este Tiny corresponde a la variante más pequeña de YuNet.

## Capacidades

- Detección de rostros en imágenes estáticas y fotogramas de vídeo, con salida de cajas delimitadoras y puntuaciones de confianza.
- Inferencia en CPU sin GPU, gracias a la exportación TFLite int8 y al backend OpenCV.
- Ejecución en dispositivos de borde de baja potencia (Raspberry Pi, móviles, cámaras IP con SoC ARM).
- Integración nativa con OpenCV mediante `cv2.FaceDetectorYN.create`.
- Integración con `libfacedetection` en C++ para pipelines embebidos.
- Post-procesado reproducible en Python puro (generación de priors, decodificación de cajas y NMS) para entornos sin OpenCV.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un detector visual puro.
- No incluye modo thinking, visión generativa, audio ni reconocimiento facial (solo detección de cajas).

## Casos de uso

- **Desbloqueo y autenticación en aplicaciones móviles**: el modelo detecta la cara en el fotograma de la cámara frontal antes de pasarlo a un módulo de reconocimiento; su latencia de 1,11 ms y su formato TFLite int8 lo hacen viable en Android/iOS sin GPU dedicada.
- **Videovigilancia en dispositivos de borde**: cámaras IP con SoC ARM pueden ejecutar el detector en local para contar personas o activar grabaciones, reduciendo el ancho de banda al no enviar vídeo bruto al servidor.
- **Preprocesado para pipelines de reconocimiento facial**: se usa como etapa de detección y recorte (cropping) antes de un modelo de embeddings; la familia Medium está recomendada para localización de caja de alta precisión, pero Tiny cubre escenarios de corto alcance.
- **Análisis de audiencia en retail**: conteo y seguimiento de transeúntes en pantallas o cámaras de tienda, con inferencia en CPU sobre streams de vídeo en tiempo real.
- **Fotografía computacional en aplicaciones de escritorio**: detección automática de caras para aplicar enfoque selectivo, desenfoque de fondo o etiquetado en herramientas de edición que ya usan OpenCV.
- **Sistemas de videoconferencia y seguimiento de cámara**: encuadre automático del hablante en herramientas de reunión, ejecutando el detector por fotograma en el cliente sin depender de la nube.
- **Robótica educativa y prototipos con Raspberry Pi**: detección de personas para interacción básica en robots de bajo coste, con el backend `libfacedetection` compilado en C++.

## Benchmarks y rendimiento

Datos publicados en la model card para la familia FaceDetector (medidos por el autor; no se especifica el hardware ni el conjunto de evaluación exacto):

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia |
|---|---|---|---|---|
| FaceDetector Large (closed) | SCRFD-10G | 78,2 % | 92,7 % | 3,64 ms |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 2,45 ms |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 1,35 ms |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 1,11 ms |

No se detalla el conjunto de validación (posiblemente WIDER Face u otro interno), ni la GPU/CPU empleada para medir la latencia. Los resultados de mAP no deben compararse directamente con los de detectores genéricos de objetos sin verificar el protocolo de evaluación.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de uso principal (CPU); en GPU, el modelo es tan pequeño que ocupa pocos cientos de MB, aunque no se publica la cifra exacta.
- GPU recomendadas: cualquier GPU moderna sirve; para producción en tiempo real se suele usar T4, L4 o RTX 4090, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU Intel/AMD.
- Despliegue: OpenCV (`cv2.FaceDetectorYN`), TFLite (`ai-edge-litert`), `libfacedetection` en C++, y potencialmente ONNX Runtime o TensorRT para aceleración.
- Latencia reportada: 1,11 ms (hardware no especificado). En CPU de escritorio moderna se espera un orden de magnitud similar; en Raspberry Pi 4/5 la latencia será mayor pero sigue siendo apta para tiempo real a 30 fps.
- Throughput: no disponible de forma oficial; con 1,11 ms por fotograma el techo teórico es de ~900 fps en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceDetector-tiny (este) | YuNet-S | 56,4 % | 87,6 % | 1,11 ms | Apache 2.0 | HF + GitHub |
| FaceDetector-small | YuNet-N | 62,2 % | 90,1 % | 1,35 ms | Apache 2.0 | HF + GitHub |
| FaceDetector-medium | SCRFD-1G | 72,6 % | 91,5 % | 2,45 ms | Apache 2.0 | HF + GitHub |
| OpenCV YuNet (referencia upstream) | YuNet | no disponible en la información | no disponible | no disponible | Apache 2.0 | OpenCV Zoo |

La comparación con detectores genéricos (RetinaFace, MTCNN, BlazeFace) no está disponible en la información proporcionada. La familia FaceDetector de Metrika Labs se posiciona como una alternativa con anotaciones propias y exportaciones multi-formato frente al YuNet original de OpenCV.

## Limitaciones y advertencias

- **Sesgos del dataset**: entrenado sobre Google Open Images, que no es un dataset específico de rostros; puede presentar sesgos demográficos, de iluminación y de pose no documentados.
- **Alucinación / falsos positivos**: como todo detector, puede generar cajas sobre regiones con textura similar a un rostro (manos, patrones); el umbral de score por defecto (0,5) es ajustable.
- **Rendimiento limitado en escenas difíciles**: la propia model card indica que Tiny está pensado para "close-range tasks"; para ángulos extremos, oclusiones o rostros lejanos conviene usar Medium o Large.
- **Entrada fija de 640x640**: requiere redimensionar la imagen, lo que puede degradar la detección de rostros muy pequeños en imágenes de alta resolución.
- **Sin reconocimiento facial**: solo devuelve cajas y confianza; no identifica personas. Su uso para identificación biométrica requeriría un modelo adicional y consideraciones legales (RGPD).
- **Licencia Apache 2.0**: permite uso comercial y modificación, pero exige mantener el aviso de copyright y la cláusula de patentes; no hay restricciones adicionales documentadas.
- **Documentación incompleta**: no se publican parámetros totales, hardware de benchmark, composición exacta del dataset ni métricas por subgrupo demográfico.
- **Formato TFLite int8**: la cuantización puede reducir ligeramente la precisión respecto al ONNX en punto flotante; no se documenta la pérdida exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/metrika-labs/FaceDetector-tiny
- Colección FaceDetector: https://huggingface.co/collections/metrika-labs/face-detector
- Repositorio GitHub: https://github.com/metrika-labs/FaceDetector
- FaceDetector Medium: https://huggingface.co/metrika-labs/FaceDetector-medium
- FaceDetector Small: https://huggingface.co/metrika-labs/FaceDetector-small
- libfacedetection (ShiqiYu): https://github.com/ShiqiYu/libfacedetection
- Contacto del autor: contact@metrika.cc
