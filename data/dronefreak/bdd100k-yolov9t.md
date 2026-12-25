# dronefreak/bdd100k-yolov9t

## Resumen

bdd100k-yolov9t es un detector de objetos YOLOv9t afinado sobre el conjunto de datos BDD100K para escenas de conduccion, publicado por el usuario dronefreak bajo el proyecto DetectionBench. Parte del modelo base Ultralytics/YOLOv9 y se distribuye como pesos Ultralytics en formato safetensors/best.pt, con 2.023.134 parametros (2,1 M). Su proposito es la deteccion 2D de 10 clases relevantes para conduccion autonoma: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.

El modelo resulta relevante porque ofrece un punto de referencia reproducible y de muy bajo coste computacional: segun el autor, alcanza 52,04 % de mAP@50 y 29,46 % de mAP@50-95 en el split de test a 960 px, con 19,1 GFLOPs y 1,38 ms por imagen (unos 727 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Su utilidad practica no es competir con detectores medianos (YOLO26s o YOLOv8s superan los 57 % de mAP@50), sino servir como linea base ligera para validar recetas de entrenamiento, pipelines de evaluacion y prototipos de deteccion en escenarios de trafico.

El proyecto publica ademas un zoo de modelos bajo la misma receta (YOLO26, YOLOv8, YOLOv9, YOLO10, YOLO11 y RF-DETR) para comparar familias con criterios homogeneos. La licencia del repositorio es AGPL-3.0 y el uso de los datos BDD100K impone restricciones adicionales de redistribucion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9t (detector de un solo tramo, familia YOLO, libreria Ultralytics) |
| Parametros totales | 2.023.134 (2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | TensorRT bf16 (medido por el autor); no disponible para otras precisiones |
| Idiomas soportados | no aplica (no es un modelo de lenguaje); el conjunto de datos contiene imagenes de carretera de EE. UU. |
| Licencia | AGPL-3.0 (repositorio); datos BDD100K con licencia propia de redistribucion no comercial |
| Formato de pesos | safetensors (tag del Hub) y best.pt (Ultralytics); 0,0 GB de tamano de repositorio |
| Modelo base | Ultralytics/YOLOv9 |
| Libreria | ultralytics |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Resolucion de entrenamiento y evaluacion | 960 px |
| GFLOPs | 19,1 @ 960 px |

## Arquitectura y entrenamiento

El modelo es un YOLOv9t, la variante mas pequena (t = tiny) de la familia YOLOv9 de Ultralytics, en la que YOLOv9 introduce el bloque PGI/GELAN descrito en el articulo arXiv:2402.13616. La red es un detector de un solo tramo que integra extraccion de caracteristicas y prediccion de cajas por cabeza, aunque la model card no detalla la configuracion de capas ni la implementacion exacta de la cabeza. Con 2,1 M de parametros y 19,1 GFLOPs a 960 px, esta pensado para inferencia de baja latencia.

El ajuste se realizo sobre BDD100K durante 50 epocas con paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. Segun el autor, todos los modelos del zoo comparten exactamente esta receta y el mismo procedimiento de evaluacion (Ultralytics `val` con conf 0,001 e IoU 0,7). No se menciona uso de RLHF, DPO ni tecnicas de alineacion, por tratarse de un modelo de vision. La evaluacion de precision y recall se toma en el umbral de confianza del mejor F1.

## Capacidades

- Deteccion de objetos 2D en escenas de carretera para 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Deteccion de senales y semaforos de trafico, con mayor dependencia de la resolucion de entrada por el tamano reducido de estos objetos.
- Generacion de cajas delimitadoras con clase e inferencia sobre imagenes individuales mediante la API de Ultralytics (`YOLO.predict`).
- Modelo pequeno y rapido: 1,38 ms por imagen (727 FPS) en TensorRT bf16, batch 1, sobre RTX 4070 SUPER (solo red, sin NMS).
- Soporte implicitamente puntual para imagenes RGB de resolucion variable; se evalua de forma estandar a 960 px.
- No tiene capacidades de generacion de texto, razonamiento ni tool calling, por su naturaleza de modelo de vision.
- No cubre segmentacion de carriles ni de area transitable: BDD100K se usa solo con etiquetas de deteccion 2D.

## Casos de uso

- Linea base de investigacion en deteccion de trafico: sirve para reproducir resultados en BDD100K con una receta documentada y comparar futuros ajustes o arquitecturas contra un punto de referencia de 2,1 M de parametros.
- Prototipado rapido de ADAS en CPU/GPU embebidas: su tamano de 2,1 M de parametros y latencia de milisegundos permiten desplegarlo en placas con capacidad limitada para validar ideas antes de pasar a variantes m o s.
- Validacion de pipelines de entrenamiento y evaluacion: el proyecto DetectionBench lo emplea como modelo del zoo para probar scripts de evaluacion con Ultralytics `val`, umbrales de confianza y calculo de mAP por clase.
- Deteccion de vehiculos y personas en imagenes de carretera de EE. UU.: con 79,57 % de mAP@50 en `car` y 61,88 % en `person`, es viable en analisis de escenas con trafico denso de coches.
- Reconocimiento de senales y semaforos en pipeline previo a clasificacion: con 67,34 % y 63,74 % de mAP@50 respectivamente, puede generar recortes candidatos que alimenten un clasificador o un OCR.
- Filtrado y anotacion asistida de conjuntos de datos: el modelo puede proponer cajas sobre imagenes nuevas y un revisor humano corregir las etiquetas, acelerando la construccion de datasets propios.
- Evaluacion comparativa entre familias de detectores: el zoo proporcionado (YOLOv8, YOLOv9, YOLO10, YOLO11, YOLO26 y RF-DETR) permite elegir un compromiso entre precision y latencia segun la aplicacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de BDD100K a 960 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall en el mejor F1; no verificados por terceros):

| Metrica | Valor |
|---|---|
| mAP@50 | 52,04 % |
| mAP@50-95 | 29,46 % |
| Precision | 71,34 % |
| Recall | 46,72 % |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 1,38 ms (727 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,88 | 31,17 |
| rider | 43,07 | 21,55 |
| car | 79,57 | 49,36 |
| truck | 62,21 | 45,41 |
| bus | 60,59 | 46,77 |
| train | 0,00 | 0,00 |
| motor | 38,15 | 18,46 |
| bike | 43,89 | 21,69 |
| traffic light | 63,74 | 24,45 |
| traffic sign | 67,34 | 35,77 |

Comparativa dentro del zoo BDD100K del autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | no medido |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t (este modelo) | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Nota del autor: la latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS para YOLOv8, YOLOv9 y YOLO11); YOLO se mide a 960 px y RF-DETR a 576 px. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: pocos cientos de MB para un modelo de 2,1 M de parametros en bf16/fp16; el valor exacto no esta publicado. La resolucion de entrada (960 px) y el tamano de batch son los factores dominantes en el consumo de memoria.
- GPU recomendadas: para el rendimiento publicado, una RTX 4070 SUPER (1,38 ms por imagen en TensorRT bf16). Por su reducido tamano, funciona en practicamente cualquier GPU NVIDIA moderna, incluidas RTX 30/40 de gama media y GPUs de portatil.
- Cabe en GPU de consumo: si, con margen amplio. Tambien es candidato a ejecucion en CPU o en dispositivos embebidos (Jetson) con latencias mayores no medidas por el autor.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (formato usado en las mediciones); Onnx, OpenVINO o CoreML serian vias tecnicas habituales de Ultralytics, pero no estan documentadas en la informacion disponible. No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: 1,38 ms por imagen y 727 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, sin contar NMS.
- FLOPs: 19,1 GFLOPs a 960 px.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (BDD100K) | mAP@50-95 | Latencia (ms) | Licencia / disponibilidad |
|---|---|---:|---:|---:|---|
| YOLOv9t (este modelo) | 2,1 M | 52,04 | 29,46 | 1,38 | AGPL-3.0; pesos en Hugging Face |
| YOLO26n (mismo zoo) | no disponible | 52,25 | 29,23 | 0,91 | Licencia de Ultralytics; pesos no disponibles en este repositorio |
| YOLOv8n (mismo zoo) | no disponible | 51,67 | 29,09 | 0,77 | AGPL-3.0 (familia Ultralytics); pesos no disponibles en este repositorio |
| YOLO11n (mismo zoo) | no disponible | 51,63 | 29,06 | 0,84 | AGPL-3.0 (familia Ultralytics); pesos no disponibles en este repositorio |
| RF-DETR Nano (mismo zoo) | no disponible | 56,90 | 31,58 | 2,10 | no disponible |

En precision bruta de deteccion, YOLOv9t queda practicamente empatado con YOLO26n, YOLOv8n y YOLO11n (rango 51,63-52,25 % de mAP@50), pero es mas lento que ellos en inference: 1,38 ms frente a 0,77-0,91 ms. RF-DETR Nano obtiene mejor mAP y mejor recall (64,78 %) pero con una latencia mayor (2,10 ms), aunque medida a 576 px en lugar de 960 px.

## Limitaciones y advertencias

- No es comparable con la clasificacion oficial del test-server de BDD100K: el test oficial no tiene etiquetas publicadas, por lo que el split de test usado aqui es la validacion oficial (10.000 imagenes) y el 15 % con semilla del train oficial se reserva para validacion.
- Fuerte desequilibrio de clases: car (55,4 % de las cajas), traffic sign (18,6 %) y traffic light (14,5 %) dominan, mientras rider (0,4 %), motor (0,2 %) y train (unas 150 cajas en todo el conjunto) son muy raras. La precision en train es 0,0 % y debe tratarse como ruido.
- Objetos pequenos: la caja mediana ocupa solo el 0,09 % del cuadro de 1280x720; los semaforos y senales tienen medianas de unos 16 px y 21 px a resolucion nativa, por lo que las metricas dependen mucho de la resolucion de entrada (se entrena y evalua a 960 px).
- Solo etiquetas de deteccion: se descartan las anotaciones de marcas viales y area transitable de BDD100K; no sirve para esas tareas.
- Condiciones no desglosadas: lluvia, noche, distintas condiciones de escena y climatologia estan agregadas en las metricas; no se evalua la generalizacion fuera de las carreteras de EE. UU. que cubre BDD100K.
- Riesgo de alucinacion: como detector, puede producir falsos positivos (precision 71,34 %) y falsos negativos (recall 46,72 %); el umbral de confianza por defecto debe calibrarse para la aplicacion.
- Licencia AGPL-3.0 del repositorio, que impone obligaciones copyleft en productos derivados. Ademas, la licencia propia de BDD100K solo permite redistribucion para fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso separado de la Oficina de Tecnologia de UC Berkeley.
- Los datos y etiquetas proceden de un espejo intermedio en Kaggle y corresponden a la version de anotaciones de 2018, no a la publicacion de 2020; el autor declara no haber podido localizar ni verificar una version posterior de las etiquetas.
- Metrica de precision/recall calculada al mejor F1 y en PyTorch, no sobre el motor bf16 usado para medir la latencia; el NMS no se incluye en los tiempos de YOLOv8, YOLOv9 y YOLO11.
- Sin datos de etiquetas de evaluacion verificadas ni revisado por pares: los resultados del model-index aparecen como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov9t
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Demo en video del modelo: https://huggingface.co/dronefreak/bdd100k-yolov9t/resolve/main/assets/demo_banner.mp4
- Imagen de portada de la demo: https://huggingface.co/dronefreak/bdd100k-yolov9t/resolve/main/assets/demo_banner_poster.jpg
