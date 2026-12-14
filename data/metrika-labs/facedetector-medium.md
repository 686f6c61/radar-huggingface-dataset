# metrika-labs/FaceDetector-medium

## Resumen

FaceDetector-medium es un modelo de deteccion de rostros desarrollado por Metrika Labs, basado en la arquitectura SCRFD-1G (Sample and Computation Redistribution for Face Detection). Se distribuye en formato ONNX y esta pensado para su uso con el ecosistema InsightFace y ONNX Runtime, lo que permite integrarlo en pipelines de vision por computador en Python, C++ o entornos moviles. El modelo resuelve el problema de localizar caras en imagenes con alta precision de cajas delimitadoras, siendo adecuado para tareas de recorte previo a reconocimiento facial y escenas cotidianas complejas.

El modelo forma parte de una familia de cuatro variantes (Large, Medium, Small y Tiny) que cubren distintos compromisos entre precision y latencia. FaceDetector-medium se situa en el punto intermedio: ofrece un mAP50-95 del 72,6 % y un AP50 del 91,5 % con una latencia de 1,03 ms, lo que lo convierte en una opcion equilibrada para aplicaciones que requieren buena localizacion sin renunciar a velocidad casi en tiempo real.

La relevancia actual del modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su entrenamiento sobre 160K imagenes del dataset Google Open Images con anotaciones propias de Metrika Labs. Frente a detectores genericos, esta especializado exclusivamente en rostros, lo que reduce falsos positivos en ese dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCRFD-1G (Sample and Computation Redistribution for Face Detection) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizacion INT8 posible via ONNX Runtime, no confirmada por el autor) |
| Idiomas soportados | no aplica (modelo de deteccion visual, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tambien disponible en TFLite y libfacedetection C++ para la familia) |

## Arquitectura y entrenamiento

FaceDetector-medium emplea la arquitectura SCRFD-1G, un detector de rostros de una sola etapa disenado especificamente para el dominio facial. SCRFD introduce la redistribucion de muestras y computo (Sample and Computation Redistribution), una tecnica que reasigna recursos de entrenamiento hacia las escalas de rostro mas dificiles de detectar, mejorando la precision en caras pequenas y ocluidas sin incrementar el coste computacional en inferencia. El modelo produce cajas delimitadoras y cinco puntos clave faciales (landmarks) por rostro, lo que facilita el alineamiento previo a tareas de reconocimiento.

El entrenamiento se realizo sobre 160K imagenes procedentes del dataset Google Open Images, con anotaciones propias preparadas por Metrika Labs. No se especifica en la model card el numero exacto de epocas, la composicion detallada del dataset ni si se aplicaron tecnicas de aumento de datos o destilacion. Tampoco se documenta el uso de RLHF ni de optimizacion por preferencias, algo esperable en un modelo de vision y no de lenguaje. El modelo se distribuye con un fichero `config.json` que expone parametros de inferencia como `default_input_size`, `score_threshold` y `nms_threshold`.

## Capacidades

- Deteccion de rostros en imagenes estaticas y fotogramas de video, devolviendo cajas delimitadoras con puntuaciones de confianza.
- Localizacion de cinco puntos clave faciales (ojos, nariz y comisuras de la boca) por rostro detectado, utiles para alineamiento.
- Alta precision de localizacion de cajas (AP50 del 91,5 %), orientada a tareas de recorte para reconocimiento facial.
- Funcionamiento en escenas cotidianas complejas con rostros de tamano medio y multiples instancias.
- Inferencia en CPU mediante ONNX Runtime y en GPU si se configura el proveedor adecuado.
- Integracion con InsightFace mediante `get_model` y `detect`, lo que permite encadenar deteccion y reconocimiento en un mismo pipeline.
- Compatibilidad con OpenCV para lectura de imagenes y preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Recorte previo a reconocimiento facial: el modelo localiza y alinea rostros antes de pasarlos a un modelo de embeddings (por ejemplo, ArcFace), aprovechando su AP50 del 91,5 % para reducir recortes erroneos que degradarian la verificacion de identidad.
- Analitica de aforo y conteo de personas: en aplicaciones de retail o espacios publicos, el detector cuenta rostros por fotograma con latencia de 1,03 ms, lo que permite procesar multiples flujos de video en una sola GPU.
- Moderacion de contenido en plataformas de imagen: se usa para detectar y anonimizar caras (desenfoque o pixelado) antes de publicar imagenes, cumpliendo requisitos de privacidad como el RGPD.
- Videovigilancia con deteccion en tiempo real: su latencia sub-2 ms permite integrarlo en pipelines de streaming que procesan 25-30 fps por camara sin cuello de botella.
- Preprocesado en sistemas de control de acceso: deteccion y alineamiento de la cara del usuario antes de la comparacion biometrica, con umbrales de confianza configurables via `score_threshold`.
- Automatizacion de catalogos fotograficos: deteccion de rostros en lotes de imagenes para etiquetado, recorte de retratos o generacion de miniaturas centradas en la cara.
- Investigacion en vision por computador: como baseline reproducible y con licencia permisiva para experimentos de deteccion facial, al estar disponible en ONNX, TFLite y C++.
- Integracion en aplicaciones moviles y edge: la familia incluye variantes Tiny y Small para dispositivos de baja potencia; Medium sirve como referencia de precision cuando el hardware lo permite.

## Benchmarks y rendimiento

Resultados publicados en la model card para la familia FaceDetector (la latencia corresponde a la inferencia del detector, sin especificar el hardware exacto):

| Modelo | Arquitectura | mAP50-95 | AP50 | Latencia |
|---|---|---|---|---|
| FaceDetector Large (closed) | SCRFD-10G | 78,2 % | 92,7 % | 2,50 ms |
| FaceDetector Medium | SCRFD-1G | 72,6 % | 91,5 % | 1,03 ms |
| FaceDetector Small | YuNet-N | 62,2 % | 90,1 % | 0,57 ms |
| FaceDetector Tiny | YuNet-S | 56,4 % | 87,6 % | 0,46 ms |

No se han publicado en la informacion disponible resultados comparativos con detectores de terceros (RetinaFace, MTCNN, YOLO-face) ni el hardware empleado para medir la latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0,0 GB reportado) y la arquitectura SCRFD-1G, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y ONNX Runtime (RTX 3060, RTX 4090, A100, H100); el modelo no requiere VRAM significativa.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en iGPU.
- Inferencia en CPU: soportada via `CPUExecutionProvider` de ONNX Runtime, tal como muestra el ejemplo de uso de la model card.
- Opciones de despliegue: ONNX Runtime (Python y C++), OpenCV DNN, InsightFace, TFLite y libfacedetection (C++) para las variantes de la familia.
- Latencia y throughput estimados: 1,03 ms por inferencia segun el autor; el throughput depende del hardware y del tamano de lote, no documentado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FaceDetector-medium | SCRFD-1G | no disponible | no aplica | 72,6 % | Apache 2.0 | ONNX, TFLite, C++ |
| FaceDetector-small | YuNet-N | no disponible | no aplica | 62,2 % | Apache 2.0 | ONNX, TFLite, C++ |
| FaceDetector-tiny | YuNet-S | no disponible | no aplica | 56,4 % | Apache 2.0 | ONNX, TFLite, C++ |
| RetinaFace (referencia externa) | RetinaFace | no disponible | no aplica | no disponible | MIT (segun implementacion) | disponible en multiples repos |

No se dispone en la informacion proporcionada de resultados de benchmarks de detectores de terceros medidos sobre el mismo conjunto de evaluacion, por lo que la comparacion cuantitativa con RetinaFace, MTCNN u otras alternativas no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre Google Open Images, puede heredar sesgos de representacion demografica del dataset (iluminacion, etnia, edad, genero).
- Riesgo de falsos positivos y negativos: el mAP50-95 del 72,6 % implica margen de error en rostros muy pequenos, ocluidos o en angulos extremos; para esos casos el autor recomienda la variante Large.
- Limitaciones de contexto o idioma: no aplica al ser un modelo de vision; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se han documentado restricciones adicionales.
- Caveats para produccion: la model card no especifica el hardware usado para medir la latencia de 1,03 ms, por lo que ese dato no debe tomarse como garantia en todos los entornos; conviene validar el rendimiento en el hardware objetivo.
- Dependencia de umbrales: el resultado depende de `score_threshold` y `nms_threshold` del `config.json`; un ajuste inadecuado puede aumentar falsos positivos o eliminar detecciones validas.
- Uso etico y legal: la deteccion facial esta sujeta a regulacion en varias jurisdicciones (RGPD, AI Act); el usuario debe evaluar la base legal antes de desplegarlo en espacios publicos.
- El modelo Large aparece marcado como `closed` en la tabla del autor, por lo que no esta disponible publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/metrika-labs/FaceDetector-medium
- Coleccion FaceDetector en Hugging Face: https://huggingface.co/collections/metrika-labs/face-detector
- Repositorio GitHub: https://github.com/metrika-labs/FaceDetector
- Variante Small: https://huggingface.co/metrika-labs/FaceDetector-small
- Variante Tiny: https://huggingface.co/metrika-labs/FaceDetector-tiny
- Contacto del autor: contact@metrika.cc
