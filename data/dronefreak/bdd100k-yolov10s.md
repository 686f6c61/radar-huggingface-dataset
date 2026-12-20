# dronefreak/bdd100k-yolov10s

## Resumen

`dronefreak/bdd100k-yolov10s` es un modelo de deteccion de objetos en imagenes de conduccion, obtenido al afinar el backbone YOLOv10s de Ultralytics sobre el conjunto de datos BDD100K. Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, una receta reproducible de entrenamiento y evaluacion que aplica el mismo pipeline a varias familias de detectores para permitir comparaciones homogeneas.

El modelo resuelve la deteccion 2D de diez clases propias de escenas de trafico (persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) con un tamano muy reducido de 8,1 millones de parametros y 56,5 GFLOPs a 960 px. Su relevancia practica radica en que ofrece un punto de partida listo para usar en tareas de percepcion para conduccion autonoma o analisis de video de trafico, con metricas declaradas sobre el split de validacion oficial de BDD100K.

No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector puro, con licencia AGPL-3.0 y restricciones adicionales derivadas de la licencia del propio dataset BDD100K. Su utilidad esta en el ambito de la vision por computador aplicada y en la evaluacion comparativa de detectores ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector de una etapa, sin NMS, familia Ultralytics YOLOv10) |
| Parametros totales | 8.116.396 (8,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen a 960 px en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | agpl-3.0 (con restricciones adicionales de la licencia de BDD100K para uso comercial) |
| Formato de pesos | safetensors en el Hub; el ejemplo de uso descarga `best.pt` (PyTorch/Ultralytics) |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Pipeline | object-detection |
| FLOPs | 56,5 B a 960 px |
| Descargas / likes | 145 / 0 |

## Arquitectura y entrenamiento

YOLOv10s es un detector de una etapa de la familia YOLOv10, caracterizada por eliminar la necesidad de supresion de no maximos (NMS) en la inferencia mediante una asignacion consistente de dual etiquetado durante el entrenamiento. El modelo tiene 8,1 millones de parametros y 56,5 GFLOPs a una resolucion de entrada de 960 px, lo que lo situa en el escalon pequeno de la familia.

El ajuste fino se realizo con la receta de DetectionBench sobre BDD100K: 50 epocas, paciencia de 10, batch automatico, resolucion de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. La evaluacion se hace con la funcion `val` de Ultralytics a 960 px, con confianza 0,001 e IoU 0,7; la precision y la exhaustividad se reportan en el punto de mejor F1. El split denominado `test` en la model card corresponde en realidad al conjunto de validacion oficial de BDD100K (10.000 imagenes), ya que el split de test oficial no tiene etiquetas publicas; ademas se reservo un 15% del split de entrenamiento oficial como validacion.

Un detalle importante del dataset es su desequilibrio severo: `car` concentra el 55,4% de las cajas, `traffic sign` el 18,6% y `traffic light` el 14,5%, mientras que `rider` (0,4%), `motor` (0,2%) y `train` (unas 150 cajas en todo el dataset) son clases raras. Las etiquetas de deteccion corresponden a la publicacion de 2018 de BDD100K, no a la de 2020 del articulo, y se omiten las anotaciones de marcas de carril y area transitable, por lo que el modelo cubre solo deteccion 2D de objetos.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion con diez clases: persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Inferencia sin NMS, lo que simplifica el postprocesado y reduce la latencia en pipelines de tiempo real.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...)` y `model.predict(...)`.
- Carga desde el Hub de Hugging Face con `hf_hub_download` del archivo `best.pt`.
- Capacidad de procesar imagenes a resolucion variable; la evaluacion declarada es a 960 px.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision generativa, audio ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Percepcion en vehiculos autonomos o sistemas ADAS de prototipado: el modelo detecta coches, peatones, ciclistas y senales de trafico en imagenes de camara frontal, con un coste computacional bajo (56,5 GFLOPs a 960 px) que permite ejecutarlo en tiempo real sobre GPUs de gama media.
- Analisis de video de trafico urbano: se puede procesar un flujo de camaras de vigilancia para contar vehiculos, peatones y ciclistas por fotograma y estimar ocupacion de carriles, aprovechando la inferencia sin NMS.
- Deteccion de senales y semaforos para sistemas de asistencia: las clases `traffic sign` (mAP@50 de 73,45) y `traffic light` (69,46) permiten construir avisos de limite de velocidad o estado de semaforo, aunque su tamano pequeno exige mantener resoluciones altas.
- Etiquetado asistido y preanotacion de datasets: el modelo puede generar cajas candidatas sobre imagenes nuevas de conduccion para acelerar el etiquetado manual en proyectos de vision.
- Benchmarking de detectores ligeros: al formar parte del zoo de DetectionBench, sirve como linea base reproducible para comparar YOLOv8s, YOLO11s, YOLO26s o RF-DETR Nano bajo la misma receta.
- Investigacion academica en vision para conduccion: util para experimentos de ablacion sobre resolucion, aumentos de datos o tecnicas de reequilibrado de clases, dado que la receta de entrenamiento esta documentada.
- Prototipos de analisis de escenas con condiciones variadas: BDD100K incluye imagenes de dia, noche y diferentes meteorologias, lo que permite evaluar la robustez del detector en condiciones diversas (aunque las metricas declaradas estan agregadas).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el split de test (validacion oficial de BDD100K, 10.000 imagenes) a 960 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 57,64 |
| mAP@50-95 | 33,34 |
| Precision (mejor F1) | 75,02 |
| Recall (mejor F1) | 52,12 |

Resultados por clase declarados por el autor:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,54 | 35,76 |
| rider | 50,32 | 26,53 |
| car | 82,49 | 51,66 |
| truck | 67,45 | 49,63 |
| bus | 66,24 | 51,65 |
| train | 0,0 | 0,0 |
| motor | 47,39 | 24,12 |
| bike | 51,03 | 26,61 |
| traffic light | 69,46 | 27,47 |
| traffic sign | 73,45 | 40,02 |

Comparativa dentro del zoo de BDD100K publicado por el autor (misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Nota: estas cifras no son comparables con el leaderboard oficial del test de BDD100K, porque el split de test oficial no tiene etiquetas publicas y aqui se usa el split de validacion oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 8,1 millones de parametros y 56,5 GFLOPs a 960 px, la huella de pesos es del orden de decenas de MB en precision completa, pero no se declara un valor concreto de VRAM.
- GPU recomendadas: no disponible. Por la escala del modelo (familia YOLOv10s), es razonable esperar que funcione en GPUs de consumo, pero no se aportan mediciones especificas.
- Cabe en GPU de consumo: no confirmado explicitamente en la documentacion; el tamano de pesos y FLOPs sugiere que si, pero no hay datos oficiales.
- Opciones de despliegue: la model card muestra uso con `ultralytics` y `huggingface_hub` descargando `best.pt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Alternativas de la misma categoria (detectores ligeros afinados sobre BDD100K con la misma receta), segun los datos del propio autor:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YOLOv10s (este modelo) | 8,1 M | 57,64 | 33,34 | AGPL-3.0 | Hugging Face (`dronefreak/bdd100k-yolov10s`) |
| YOLOv8s | no disponible | 57,93 | 33,25 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO11s | no disponible | 57,63 | 33,10 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO26s | no disponible | 58,76 | 33,86 | no disponible | Zoo DetectionBench |
| RF-DETR Nano | no disponible | 56,90 | 31,58 | no disponible | Zoo DetectionBench |
| YOLOv10m | no disponible | 61,13 | 35,63 | AGPL-3.0 | Zoo DetectionBench |

El modelo se situa en la zona media de los detectores pequenos: practicamente empatado con YOLOv8s y YOLO11s en mAP@50, por debajo de YOLO26s, y con una precision/recall en la misma banda que el resto de la familia YOLO. RF-DETR Nano ofrece mayor precision y recall pero menor mAP. Los modelos de escala media (YOLOv10m, YOLO11m, YOLOv8m, YOLO26m) superan al modelo en todas las metricas a cambio de mayor coste computacional.

## Limitaciones y advertencias

- Clase `train` con mAP 0,0: apenas hay unas 150 cajas en todo el dataset, por lo que su evaluacion es practicamente ruido.
- Desequilibrio severo de clases: `car`, `traffic sign` y `traffic light` dominan las anotaciones, mientras que `rider`, `motor` y `train` son muy raras; el rendimiento en clases minoritarias es poco fiable.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma de 1280x720, y semaforos y senales tienen medianas de unos 16 px y 21 px respectivamente, por lo que su deteccion depende mucho de la resolucion de entrada.
- Solo deteccion 2D de objetos: se descartan las anotaciones de marcas de carril y area transitable de BDD100K.
- Metricas agregadas: no se desglosan por meteorologia, hora del dia ni tipo de escena, y la generalizacion fuera de las escenas de carretera de EE. UU. que cubre BDD100K no esta probada.
- Licencia AGPL-3.0: impone obligaciones de copyleft en caso de distribucion o servicio en red; ademas, la licencia del dataset BDD100K restringe la redistribucion a fines educativos, de investigacion y sin animo de lucro, y el uso comercial requiere permiso separado de la Oficina de Licencias Tecnologicas de UC Berkeley.
- Etiquetas de 2018: las anotaciones de deteccion corresponden a la publicacion original de 2018 de BDD100K, no a la de 2020 del articulo, y provienen de un espejo intermedio en Kaggle.
- Riesgo de falsos positivos y negativos en condiciones adversas: no hay datos de evaluacion especificos para noche, lluvia o niebla, aunque BDD100K las incluye.
- No apto para tareas fuera de la deteccion de objetos: no genera texto, no razona y no soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10s
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Articulo BDD100K (Yu et al., 2020): https://arxiv.org/abs/1805.04687
- Modelo base Ultralytics/YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Demo en video referenciada en la model card: https://huggingface.co/dronefreak/bdd100k-yolov10s/resolve/main/assets/demo_banner.mp4
