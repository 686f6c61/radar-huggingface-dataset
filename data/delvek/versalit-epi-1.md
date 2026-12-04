# delvek/versalit-epi-1

## Resumen

Versalit EPI-1 es un detector de objetos especializado en equipos de protección individual (EPI), desarrollado por Delvek de Sousa bajo el sello Versalit. El modelo identifica tres clases en imagenes y video: casco de seguridad, cabeza sin casco y chaleco reflectante, con documentacion integra en portugues de Brasil y orientado al entorno de fabrica, almacen y linea de produccion, a diferencia de la mayoria de detectores publicos de EPI, entrenados sobre obra de construccion estadounidense.

Tecnicamente se construye sobre la arquitectura RF-DETR (Apache-2.0) y se entrena con el dataset publico jhboyo/ppe-dataset, que contiene 15.500 imagenes y 60.991 objetos anotados. El resultado se distribuye como un unico fichero ONNX de 108 MB en FP32, con inferencia directa mediante un script de ejemplo incluido en el repositorio. El modelo reporta mAP50 de 0,938 y mAP50:95 de 0,677 sobre el split de validacion del propio dataset.

Su relevancia actual reside en dos factores: la licencia Apache-2.0, que evita las obligaciones copyleft de AGPL-3.0 que arrastran los detectores basados en Ultralytics YOLO, y la publicacion explicita de metricas y limitaciones. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un lanzamiento reciente y sin validacion independiente por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer, variante nano) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (distribucion en FP32; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | portugues (pt); las etiquetas de clase estan en portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (epi-1.onnx, 108 MB) |

## Arquitectura y entrenamiento

El modelo emplea RF-DETR en su variante nano, un detector basado en transformer con mecanismo de attention sobre caracteristicas extraidas por un backbone convolucional, dentro de la familia DETR (Detection Transformer). Frente a los detectores YOLO clasicos, los DETR eliminan la necesidad de anchors y de supresion no maxima (NMS) en el postprocesado, lo que simplifica el pipeline de despliegue. La eleccion de RF-DETR responde tambien a motivos de licencia: la arquitectura es Apache-2.0, a diferencia de Ultralytics YOLO, sujeta a AGPL-3.0.

El entrenamiento se realizo sobre el dataset jhboyo/ppe-dataset (15.500 imagenes, 60.991 objetos), convertido de formato YOLO a COCO mediante el script yolo_to_coco.py incluido en el repositorio. Se ejecutaron 20 epocas con el script train.py en tamano nano sobre una unica RTX 3060 de 12 GB, con un tiempo total aproximado de 3 horas y 30 minutos. No se documenta en la model card el uso de tecnicas de aumento de datos, refinamiento por RLHF/DPO (no aplicable a deteccion) ni estrategias de destilacion. La exportacion final se realiza a ONNX mediante export_onnx.py.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: `capacete` (casco presente), `sem_capacete` (cabeza sin casco) y `colete` (chaleco reflectante).
- Deteccion sobre fotogramas de video, segun la descripcion del autor ("imagens e vídeo").
- Salida de cajas delimitadoras con clase y confianza, en formato COCO/ONNX estandar, procesable por frameworks de inferencia convencionales.
- Inferencia en CPU o GPU a traves del runtime ONNX, sin dependencia de CUDA obligatoria.
- Generacion de imagenes anotadas de salida con codificacion por color (verde para EPI detectado, rojo para persona sin casco) mediante el script infer.py.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo de vision por computador.
- No soporta vision-lenguaje, audio ni generacion de texto.
- Capacidad multilingue no aplicable; las etiquetas de clase estan fijadas en portugues.

## Casos de uso

- Control de acceso a zona de riesgo en fabrica: el modelo se situa en la puerta de entrada a una linea de produccion y verifica, fotograma a fotograma, que cada persona lleva casco y chaleco antes de permitir el paso. La clase `sem_capacete` permite disparar la alerta directamente sin logica adicional.
- Monitorizacion de camaras CCTV existentes: al ejecutarse sobre ONNX, puede integrarse en un servicio de inferencia ligero que consuma el stream RTSP de camaras ya instaladas, con deteccion por intervalo de fotogramas para reducir carga.
- Auditoria de cumplimiento mediante imagenes historicas: procesado por lotes de fotografias de turno para generar informes de presencia de EPI por area y franja horaria, utiles en auditorias internas de seguridad laboral.
- Alerta en tiempo real en pantalla de supervisor: el script de inferencia ya genera imagenes anotadas con codigo de color, lo que permite montar un panel de vigilancia sin desarrollo adicional de postprocesado.
- Verificacion previa en el acceso a obra o almacen: captura de imagen en el torno de entrada y comprobacion automatica de casco y chaleco, con registro de la decision para trazabilidad.
- Prototipado rapido de sistemas de seguridad industrial: al ser Apache-2.0 y distribuirse como un unico ONNX, permite integrar deteccion de EPI en un producto comercial o en una prueba de concepto sin revisar obligaciones copyleft.
- Filtrado previo en pipelines de analitica de video: usar el modelo como primera etapa que descarta fotogramas sin personas, reduciendo el coste computacional de etapas posteriores mas pesadas.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el split de validacion del dataset jhboyo/ppe-dataset (imagenes no vistas en entrenamiento):

| Metrica | Valor |
|---|---|
| mAP50 | 0,938 |
| mAP50:95 | 0,677 |
| Precision | 0,912 |
| Recall | 0,888 |
| Tamano del modelo | 108 MB (ONNX, FP32) |
| Hardware de entrenamiento | RTX 3060 12 GB, ~3 h 30 min, 20 epocas |

Comparativa publicada por el autor frente a otros detectores de EPI de Hugging Face, con los numeros que cada model card declara:

| Modelo | mAP50 | Precision | Recall | Licencia |
|---|---|---|---|---|
| Hansung-Cho/yolov8-ppe-detection | 0,744 | 0,831 | 0,685 | AGPL-3.0 |
| killuminati1/construction-ppe-yolov8 | ~0,76 | ~0,81 | ~0,72 | AGPL-3.0 |
| Hexmon/vyra-yolo-ppe-detection | no publicado | no disponible | no disponible | AGPL-3.0 |
| melihuzunoglu/ppe-detection | no publicado | no disponible | no disponible | AGPL-3.0 |
| Versalit EPI-1 | 0,938 | 0,912 | 0,888 | Apache-2.0 |

El propio autor advierte que la comparacion no es homogenea: los modelos rivales se evaluan sobre datasets de 10 a 19 clases (incluyendo guantes, botas y mascarillas), mientras que EPI-1 cubre solo 3 clases, lo que constituye una tarea mas sencilla y produce cifras mas altas. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, ni validacion por terceros independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado el tamano del fichero ONNX (108 MB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060 12 GB (la usada en entrenamiento) y cualquier GPU con al menos 2 GB de memoria; tambien A100 o H100 si se despliega a gran escala con multiples streams.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte CUDA, e incluso en GPUs integradas o CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), TensorRT para optimizacion en NVIDIA, OpenVINO para Intel, y servidores de inferencia compatibles con ONNX como Triton Inference Server. No se distribuye en formato GGUF ni como modelo de Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor no publica tiempos de inferencia por imagen ni FPS.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP50 | Licencia | Formato |
|---|---|---|---|---|---|
| Versalit EPI-1 | RF-DETR nano | 3 (casco, sin casco, chaleco) | 0,938 | Apache-2.0 | ONNX |
| Hansung-Cho/yolov8-ppe-detection | YOLOv8 | EPI multiple (10+) | 0,744 | AGPL-3.0 | PyTorch/Ultralytics |
| killuminati1/construction-ppe-yolov8 | YOLOv8 | EPI multiple | ~0,76 | AGPL-3.0 | PyTorch/Ultralytics |
| Hexmon/vyra-yolo-ppe-detection | YOLO | EPI multiple | no publicado | AGPL-3.0 | PyTorch/Ultralytics |

La diferencia practica mas relevante no es la metrica sino la licencia: los tres alternativos son AGPL-3.0, lo que obliga a liberar el codigo fuente del producto que los integre en un servicio de red, mientras que EPI-1 es Apache-2.0 de extremo a extremo. En cobertura de clases, los modelos YOLO de EPI suelen abarcar mas categorias (guantes, botas, gafas), mientras que EPI-1 se limita a casco y chaleco en esta version. La comparacion de mAP no es directa por la diferencia de dificultad del dataset, tal como reconoce el propio autor.

## Limitaciones y advertencias

- Modelo de deteccion visual: detecta la presencia de EPI en la imagen, no certifica conformidad con la normativa NR (Norma Regulamentadora brasileira) ni con ninguna otra regulacion laboral.
- Entrenado con imagenes publicas de internet; el autor recomienda explicitamente validar sobre el video del cliente antes de confiar en el modelo en produccion. Toda implantacion real deberia incluir una ronda de validacion con imagenes propias.
- Distancia maxima confiable: las personas deben ocupar al menos aproximadamente el 3% de la altura del fotograma. Personas pequenas en el fondo o parcialmente ocluidas son la principal fuente de falsos negativos (el 11% de recall no alcanzado).
- Cobertura limitada: la version 1 solo detecta casco y chaleco. No detecta guantes, botas ni gafas; para esas clases el autor remite a Versalit EPI-2.
- Sesgo de dominio: el dataset de origen es generico de internet y el modelo se presenta como adaptado al contexto de fabrica brasilena, pero no se documenta la composicion demografica ni geografica de las imagenes de entrenamiento, por lo que el sesgo por tono de piel, genero o condiciones de iluminacion no esta caracterizado.
- Riesgo de alucinacion en sentido de falsos positivos: al ser un detector, puede producir cajas con clase incorrecta o confianza alta sobre objetos que se parecen a un casco o chaleco (por ejemplo, gorras, mochilas o prendas de color similar).
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion sin obligacion de liberar el codigo, pero no se ofrece garantia alguna por parte del autor.
- Sin validacion independiente: el repositorio tiene 0 descargas y 0 likes, y las metricas proceden exclusivamente del autor sobre el split de validacion del dataset de entrenamiento.
- Documentacion y etiquetas de clase en portugues, lo que exige mapear las salidas si se integra en un sistema en otro idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-epi-1
- Pagina del modelo con explicacion completa: https://versalit.ia.br/modelos/epi-1.html
- Pagina de modelos de Versalit: https://versalit.ia.br/modelos/
- Sitio de Versalit: https://versalit.ia.br
- Dataset de entrenamiento: https://huggingface.co/datasets/jhboyo/ppe-dataset
- Versalit EPI-2 (luvas, oculos, botas): https://huggingface.co/delvek/versalit-epi-2
- Versalit SAC-1 (SLM con MoE para atencion y ventas): https://huggingface.co/delvek/versalit-sac-1
