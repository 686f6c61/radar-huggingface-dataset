# metrika-labs/FaceDetector-tiny

## Resumen

FaceDetector-tiny es un detector facial de tipo YuNet-S desarrollado por metrika-labs, concebido para inferencia exclusiva en CPU y dispositivos de borde de baja potencia. Forma parte de una familia de cuatro detectores (Large, Medium, Small y Tiny) que cubren distintos compromisos entre precision y latencia, y se distribuye en formatos ONNX (compatible con OpenCV) y TFLite (con variante int8), ademas de una integracion C++ mediante la libreria libfacedetection.

El modelo resuelve la deteccion de rostros en imagenes y flujos de video con un coste computacional minimo: la model card declara una latencia de 0,46 ms y un mAP50-95 del 56,4 % con un AP50 del 87,6 %. No es un modelo de lenguaje ni un transformer generativo, sino una red convolucional especializada en localizacion de cajas faciales y cinco puntos clave (ojos, nariz y comisuras de la boca), lo que lo hace relevante para pipelines de vision en tiempo real que no disponen de GPU.

Su interes actual radica en la combinacion de licencia Apache 2.0, pesos ligeros (el repositorio ocupa 0,0 GB segun Hugging Face, es decir, pocos megabytes) y soporte para tres runtimes distintos (OpenCV DNN, LiteRT/TFLite y C++ nativo), lo que simplifica el despliegue en movil, Raspberry Pi o navegadores mediante ONNX Runtime Web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YuNet-S (red convolucional ligera para deteccion facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | TFLite int8 (fichero `tflite/model_int8.tflite`); ONNX en precision original |
| Idiomas soportados | no aplica (deteccion facial independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), TFLite (`tflite/model_int8.tflite`), C++ fuente (`cpp/`) |
| Entrada | Imagen RGB, redimensionada a 640x640 en la ruta TFLite; OpenCV gestiona el escalado en la ruta ONNX |
| Salidas | Cajas faciales, puntuacion de confianza y 5 landmarks faciales |
| Umbrales por defecto | `score_threshold` y `nms_threshold` configurables via `config.json` |
| Resolucion de trabajo | 640x640 en TFLite; tamaño nativo de la imagen en OpenCV FaceDetectorYN |

## Arquitectura y entrenamiento

La arquitectura corresponde a YuNet en su variante S, una red convolucional de una sola etapa disenada especificamente para deteccion facial. La implementacion de referencia es la de ShiqiYu/libfacedetection, que emplea un backbone ligero con conexiones multi-escala y cabeceras de clasificacion, regresion de cajas y landmarks. En la ruta TFLite se observan nueve salidas (tres escalas con tres tensores cada una: clasificacion, objectness y regresion), con priors generados a partir de rejillas de stride 8, 16 y 32 sobre la entrada de 640x640. La puntuacion final se calcula como la raiz cuadrada del producto de clasificacion y objectness, seguida de NMS.

No se dispone de informacion publica sobre el dataset de entrenamiento, el numero de imagenes, la composicion demografica ni si se aplicaron tecnicas de aumento de datos o destilacion desde los modelos mayores de la familia. La model card no detalla el proceso de entrenamiento ni menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La innovacion principal es la optimizacion para CPU: la variante int8 de TFLite y la integracion con OpenCV permiten ejecutar la deteccion sin dependencias de GPU.

## Capacidades

- Deteccion de rostros en imagenes estaticas y fotogramas de video con cajas delimitadoras y puntuacion de confianza.
- Localizacion de cinco puntos clave faciales (ojos, nariz y comisuras de la boca), utiles para alineacion previa a reconocimiento facial.
- Inferencia en CPU pura, sin requisito de GPU ni aceleradores especializados.
- Ejecucion en dispositivos de borde de baja potencia (Raspberry Pi, moviles, sistemas embebidos).
- Soporte de tres runtimes: OpenCV DNN (`cv2.FaceDetectorYN`), LiteRT/TFLite (`ai_edge_litert`) y C++ nativo via libfacedetection.
- Cuantizacion int8 incluida de serie para reducir latencia y huella de memoria.
- No soporta tool calling, agentes, generacion de texto ni razonamiento multi-paso: es exclusivamente un detector visual.

## Casos de uso

- Control de acceso y presencia en dispositivos empotrados: el modelo puede ejecutarse en una Raspberry Pi o en un SoC ARM para detectar rostros en tiempo real antes de pasar la imagen a un reconocedor, gracias a su latencia de 0,46 ms y a la variante int8 de TFLite.
- Preprocesado para pipelines de reconocimiento facial: los cinco landmarks permiten alinear el rostro antes de extraer embeddings con modelos como ArcFace o FaceNet, reduciendo la tasa de error del reconocedor.
- Videovigilancia multi-stream en CPU: al no requerir GPU, un unico servidor puede procesar decenas de flujos simultaneos con OpenCV, aplicando NMS por fotograma y filtrando falsos positivos con el umbral de confianza.
- Aplicaciones moviles de fotografia: deteccion de caras para enfocar, recortar o aplicar filtros en tiempo real dentro de apps Android/iOS mediante TFLite, sin enviar imagenes a la nube.
- Analitica de audiencia en retail: conteo de personas y deteccion de rostros en camaras de tienda para medir afluencia, ejecutando el modelo en el propio dispositivo para preservar la privacidad.
- Automatizacion de documentos de identidad: localizacion y recorte de la fotografia del titular en escaneos de DNI o pasaporte antes de pasarlos a un OCR, usando la ruta ONNX con OpenCV.
- Sistemas de videoconferencia y seguimiento de camara: deteccion por fotograma para encuadrar automaticamente al hablante en herramientas de reuniones, aprovechando la baja latencia para mantener 30-60 fps en CPU.

## Benchmarks y rendimiento

Datos declarados en la model card para la familia FaceDetector:

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia |
|---|---|---|---|---|
| FaceDetector Large | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 0,57 ms |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms |

No se especifica el hardware empleado para medir la latencia ni el dataset de evaluacion. No se han publicado resultados comparativos con otros detectores externos (RetinaFace, MTCNN, BlazeFace) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo esta disenado para CPU. La huella en memoria es de pocos megabytes (repositorio de 0,0 GB).
- GPU recomendadas: no necesarias; puede ejecutarse en cualquier CPU x86-64 o ARM. En GPU funcionaria via ONNX Runtime o TFLite GPU delegate, pero no es el objetivo del modelo.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en GPUs integradas, aunque el uso previsto es CPU.
- Despliegue: OpenCV DNN (`cv2.FaceDetectorYN`), LiteRT/TFLite (`ai_edge_litert`), ONNX Runtime, libfacedetection en C++ con CMake.
- Latencia declarada: 0,46 ms por inferencia (hardware no especificado). En CPU de gama baja es razonable esperar entre 1 y 5 ms por fotograma a 640x640, lo que permite decenas de fps en un solo hilo.
- Throughput: no disponible de forma oficial; dependera del numero de hilos y del runtime.

## Comparativa con modelos similares

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms | Apache 2.0 | Hugging Face, GitHub |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 0,57 ms | Apache 2.0 | Hugging Face |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms | Apache 2.0 | Hugging Face |
| FaceDetector Large | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms | Apache 2.0 (pesos cerrados) | Solo referencia, pesos no publicos |

Frente a alternativas externas como RetinaFace (ResNet-50, ~1,7 GFLOPs, mAP superior pero latencia de decenas de ms en CPU) o BlazeFace (MediaPipe, licencia Apache 2.0, muy ligero pero con menor precision en rostros pequenos), FaceDetector-tiny se posiciona como una opcion intermedia orientada a precision aceptable con latencia minima en CPU. No se dispone de comparaciones oficiales con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada en rostros pequenos, lejanos, con oclusiones o angulos extremos: la propia model card recomienda los modelos Large o Medium para esos casos.
- Sin informacion sobre la composicion demografica del dataset de entrenamiento, por lo que no puede descartarse sesgo de genero, edad o tono de piel.
- Riesgo de falsos positivos en escenas con patrones similares a rostros; el umbral de confianza debe ajustarse por aplicacion.
- No incluye reconocimiento facial ni identificacion de personas: solo localiza rostros.
- No hay datos publicos sobre el dataset de evaluacion ni sobre el hardware usado en los benchmarks, lo que dificulta reproducir las cifras.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento del RGPD y otras normativas de proteccion de datos es responsabilidad del integrador.
- La variante Large aparece marcada como `closed` en la model card; solo Tiny, Small y Medium tienen pesos publicos.
- La model card esta mayoritariamente en ingles y no documenta el proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/FaceDetector-tiny
- Coleccion FaceDetector en Hugging Face: https://huggingface.co/collections/metrika-labs/face-detector
- Repositorio GitHub: https://github.com/metrika-labs/FaceDetector
- FaceDetector Medium: https://huggingface.co/metrika-labs/FaceDetector-medium
- FaceDetector Small: https://huggingface.co/metrika-labs/FaceDetector-small
- Libreria C++ libfacedetection: https://github.com/ShiqiYu/libfacedetection
