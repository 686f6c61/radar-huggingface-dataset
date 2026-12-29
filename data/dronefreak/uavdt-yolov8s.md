# dronefreak/uavdt-yolov8s

## Resumen

`dronefreak/uavdt-yolov8s` es un modelo de deteccion de objetos YOLOv8s (familia Ultralytics) ajustado con fine-tuning sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` dentro de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion denominada DetectionBench.

El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se reentrena sobre aproximadamente 40,7k imagenes etiquetadas derivadas de 50 secuencias de video de UAVDT. Con 11,16 millones de parametros y un coste de 73,2 GFLOPs a 1024 px, es un detector de tamano pequeno pensado para inferencia de baja latencia (1,75 ms por imagen, unas 572 FPS, en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS).

Su relevancia es fundamentalmente metodologica: forma parte de un benchmark reproducible que compara decenas de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo el mismo protocolo en un regimen de objetos muy pequenos y fuerte desequilibrio de clases. Los resultados absolutos son bajos (mAP@50 de 27,12 %), por lo que debe interpretarse como referencia comparativa y no como detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, CNN, familia Ultralytics) |
| Parametros totales | 11.156.793 (~11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), libreria `ultralytics` |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una sola etapa con backbone y cuello convolucionales y cabeza de prediccion anclaje-libre (anchor-free). El modelo se ha obtenido por fine-tuning de los pesos de `Ultralytics/YOLOv8` sobre el conjunto UAVDT, con la receta de DetectionBench: 30 epocas configuradas, parada temprana en la epoca 13 con paciencia 8, batch automatico, resolucion de entrada de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0.

El conjunto de entrenamiento procede de imagenes etiquetadas de 50 secuencias de video de UAVDT (las 50 secuencias solo de tracking se excluyen por no tener etiquetas de deteccion). La validacion se separa por secuencia, no por fotograma, para evitar fuga de informacion entre fotogramas casi duplicados. El autor no reporta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con tres clases: `car`, `truck` y `bus`.
- Localizacion mediante cajas delimitadoras con puntuacion de confianza por clase.
- Deteccion de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media del 0,26 %).
- Inferencia de alta velocidad: 1,75 ms por imagen (572 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`) y descarga desde Hugging Face con `hf_hub_download`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision multimodal generativa ni procesamiento de audio.

## Casos de uso

- Monitorizacion de trafico desde dron: el modelo puede procesar fotogramas de video aereo a mas de 500 FPS en GPU de gama media-alta, lo que permite analizar secuencias completas en tiempo real para conteo aproximado de vehiculos en carreteras.
- Prototipado de sistemas de vigilancia aerea: sirve como linea base para validar pipelines de deteccion en UAV antes de invertir en modelos mayores, gracias a su baja huella de parametros (11,2 M) y a su integracion directa con Ultralytics.
- Benchmarking comparativo de detectores: al compartir receta y evaluacion con el resto del zoo de DetectionBench, permite reproducir comparaciones entre familias (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26, RF-DETR) en un regimen de objetos pequenos.
- Investigacion academica sobre deteccion de objetos pequenos: el modelo cubre un caso extremo de cajas diminutas (mediana del 0,14 % del area) y desequilibrio de clases (94,6 % de cajas de coche), util para estudiar tecnicas de reequilibrado o aumentacion.
- Despliegue en plataformas con recursos limitados: con 11,2 M de parametros y un repositorio de 0,1 GB, cabe en GPUs de consumo y en hardware embarcado compatible con TensorRT, aunque la precision resultante limita su uso a tareas exploratorias.
- Generacion de conjuntos de datos sinteticos o preetiquetado asistido: el modelo puede proponer cajas sobre imagenes aereas nuevas para revision humana, acelerando el etiquetado en dominios de trafico y vigilancia.
- Analisis post-proceso de grabaciones de dron: al ser un detector puramente convolucional sin dependencia de contexto textual, puede ejecutarse por lotes sobre archivos de video almacenados para extraer estadisticas de trafico.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px con `val` de Ultralytics (conf 0,001, IoU 0,7); la precision y el recall se miden en la confianza de mejor F1. Los datos no estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 27,12 |
| mAP@50-95 (%) | 15,33 |
| Precision (%) | 34,65 |
| Recall (%) | 31,87 |
| Parametros | 11,2 M |
| FLOPs | 73,2 G a 1024 px |
| Latencia | 1,75 ms (572 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Resultados por clase en el mismo split:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| car | 69,0 | 37,15 |
| truck | 3,87 | 2,50 |
| bus | 8,48 | 6,33 |

Comparativa con otros modelos del mismo zoo de DetectionBench (receta y evaluacion identicas, test split de UAVDT, latencia en TensorRT bf16 sobre RTX 4070 SUPER, batch 1; YOLO a 1024 px y RF-DETR a 640 px; NMS no incluido en YOLOv8, YOLOv9, YOLO11 y YOLO26):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| **YOLOv8s (este modelo)** | **27,12** | **15,33** | **34,65** | **31,87** | **1,75** |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona un dato explicito. Con 11,2 M de parametros en precision completa el modelo ocupa decenas de MB, por lo que cabe holgadamente en cualquier GPU con 4 GB o mas, incluso con batch alto.
- GPU de referencia reportada por el autor: RTX 4070 SUPER con TensorRT bf16, batch 1, a 1024 px, sin NMS, con 1,75 ms por imagen (572 FPS).
- GPUs de centro de datos: no se reportan mediciones en A100, H100 ni L40S; por tamano del modelo, cabe sin problemas en cualquiera de ellas.
- Cabe sin problema en GPU de consumo (RTX 3060, 4060, 4070, 4080, 4090) en `best.pt` o en motor TensorRT; no se han publicado tablas de VRAM por cuantizacion.
- Opciones de despliegue: libreria `ultralytics` sobre PyTorch, exportacion a TensorRT bf16 (configuracion medida por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,75 ms y 572 FPS en la configuracion indicada; el autor advierte que la precision se midio en PyTorch y no sobre el motor bf16, por lo que puede haber diferencias numericas entre ambos.
- El coste de los FLOPs es de 73,2 G a 1024 px; bajando la resolucion se reduce proporcionalmente, aunque el autor no reporta latencias a otras resoluciones.

## Comparativa con modelos similares

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Parametros | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| YOLOv8s UAVDT (este modelo) | 27,12 | 15,33 | 1,75 | 11,2 M | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolov8s`) |
| YOLOv8n UAVDT | 27,80 | 15,34 | 0,83 | no disponible en la informacion | AGPL-3.0 (familia Ultralytics) | Zoo de DetectionBench |
| YOLOv8m UAVDT | 31,42 | 18,80 | 4,16 | no disponible en la informacion | AGPL-3.0 (familia Ultralytics) | Zoo de DetectionBench |
| YOLO26s UAVDT | 32,98 | 19,61 | 1,79 | no disponible en la informacion | no disponible en la informacion | Zoo de DetectionBench |
| RF-DETR Nano UAVDT | 32,78 | 20,31 | 2,31 | no disponible en la informacion | no disponible en la informacion | Zoo de DetectionBench |

En el propio zoo del autor, YOLOv8s queda por detras de todas las variantes mas grandes de la familia YOLOv8 (n, m, l y x) y muy lejos de YOLO26s y RF-DETR Nano, que a una latencia parecida logran mas de 5 puntos de mAP@50. La ventaja de este checkpoint es su licencia conocida, su integracion con Ultralytics y su inclusion en una evaluacion reproducible.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras `truck` (3,1 %) y `bus` (2,3 %) son minoritarias; los resultados por clase lo reflejan (mAP@50 de 3,87 % y 8,48 % frente a 69,0 % en `car`).
- Objetos muy pequenos: la caja mediana cubre el 0,14 % del area de la imagen, lo que produce valores absolutos de mAP bajos para todas las arquitecturas; el autor recomienda leer las cifras como comparativa relativa y no como calidad de produccion.
- Fotogramas altamente correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con duplicados casi exactos entre fotogramas consecutivos; la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque cada split contiene secuencias diferentes; las metricas de validacion no predicen directamente las de test.
- Conjunto de datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin cesion de redistribucion, por lo que no se replica en el Hub y debe obtenerse de la fuente oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo y sobre obras derivadas que se distribuyan o se ofrezcan como servicio en red; conviene revisar el impacto antes de un uso comercial cerrado.
- Resultados no verificados por un tercero (`verified: false` en el model-index) y medicion de latencia sin NMS, por lo que el rendimiento real del pipeline completo sera algo inferior.
- Precision medida en PyTorch frente a latencia medida en TensorRT bf16: puede haber discrepancias numericas al desplegar el motor convertido.
- No se proporcionan datos sobre cuantizacion, sesgos demograficos ni dominio geografico de las secuencias de UAVDT; comun en modelos de vision que no documentan estos extremos.
- El modelo solo detecta tres clases; cualquier otro tipo de objeto en la escena (peaton, bicicleta, senal) no se reconocera correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8s
- Conjunto de datos UAVDT (Hub): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Documentacion de Ultralytics YOLOv8: https://docs.ultralytics.com/models/yolov8/
- Demo banner del autor: https://huggingface.co/dronefreak/uavdt-yolov8s/resolve/main/assets/demo_banner.mp4
