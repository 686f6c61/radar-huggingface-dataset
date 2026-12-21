# dronefreak/uavdt-yolo11n

## Resumen

`dronefreak/uavdt-yolo11n` es un detector de objetos YOLO11n (variante nano) afinado sobre el conjunto de datos UAVDT, un benchmark de deteccion de vehiculos en imagenes aereas captadas por drones. Lo publica el usuario `dronefreak` como parte de una comparativa denominada DetectionBench, en la que se evalua una misma receta de entrenamiento sobre multiples familias de detectores (YOLO11, YOLO26, YOLOv8, YOLOv9, YOLOv10 y RF-DETR).

El modelo parte de los pesos preentrenados de `Ultralytics/YOLO11` y se ajusta con 30 epocas planificadas (detenidas en la 21 por paciencia 8), imagenes de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El resultado es un detector muy ligero, de 2,6 millones de parametros, pensado para el regimen dificil de objetos pequenos en tomas aereas, donde la mediana de las cajas anotadas ocupa solo el 0,14 % del area de la imagen.

Su relevancia es doble: por un lado, ofrece una linea base reproducible y de bajo coste computacional para deteccion de vehiculos desde dron; por otro, sirve como referencia comparativa dentro del zoo de UAVDT publicado por el mismo autor, donde se puede contrastar su mAP@50 de 28,56 % frente a arquitecturas mas grandes. No es un modelo de lenguaje ni multimodal generativo: es exclusivamente un detector de objetos con tres clases (coche, camion y autobus).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics, familia YOLO de una etapa, CNN) |
| Parametros totales | 2.605.801 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), libreria `ultralytics`; el repo declara `safetensors` en los tags |

Datos adicionales: 16,9 GFLOPs a 1024 px, tarea `object-detection`, pipeline `object-detection`, 104 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 0,0 GB segun los metadatos del Hub.

## Arquitectura y entrenamiento

El modelo es un YOLO11 en su variante nano, una red convolucional de deteccion en una sola etapa con cabeza de prediccion densa y asignacion de etiquetas tipo anchor-free. Se parte de los pesos oficiales de Ultralytics y se realiza un ajuste fino supervisado sobre el conjunto UAVDT, con imagenes redimensionadas a 1024 px. El entrenamiento se configuro con 30 epocas, paciencia de 8, batch automatico, AdamW con lr 0,0005 y semilla 0; se detuvo de forma temprana en la epoca 21.

No se documenta en la informacion disponible el numero exacto de tokens o imagenes vistas, ni si hubo tecnicas de aumento de datos especificas, destilacion o entrenamiento con perdidas adicionales. La evaluacion se realiza con el comando `val` de Ultralytics a 1024 px, con umbral de confianza 0,001 e IoU 0,7; la precision y el recall se reportan en el punto de mejor F1. El conjunto UAVDT contiene aproximadamente 40,7k imagenes etiquetadas procedentes de 50 secuencias de video, con fuerte correlacion entre fotogramas consecutivos, y las 50 secuencias solo de tracking se excluyen por no tener etiquetas de deteccion.

## Capacidades

- Deteccion de objetos en imagenes aereas con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos pequenos en regimen de alta densidad (media de 22,7 instancias por imagen en el split de test).
- Inferencia sobre imagenes unicas y sobre flujos de video, al ser un detector de una etapa apto para tiempo real.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(...)`, con control de umbral de confianza (`conf`) y de IoU no maxima.
- Exportacion a formatos de despliegue propios de Ultralytics (ONNX, TensorRT, OpenVINO, entre otros) segun la documentacion de la libreria; no se detalla en la model card que exportaciones se han probado.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente perceptivo.

## Casos de uso

- Vigilancia de trafico desde dron: el modelo puede procesar fotogramas de video aereo y localizar vehiculos en carreteras y aparcamientos; su tamano de 2,6 M de parametros permite ejecutarlo a bordo de plataformas con recursos limitados, aunque la precision en `truck` y `bus` es baja.
- Conteo y estimacion de densidad de vehiculos: con 22,7 instancias por imagen en test y deteccion de objetos pequenos, sirve para estimar ocupacion de vias o aparcamientos en estudios de movilidad, siempre que se acepte el error en clases minoritarias.
- Linea base de investigacion en deteccion aerea: al compartir receta y evaluacion con el resto del zoo de UAVDT, es util como referencia rapida para comparar nuevas arquitecturas o tecnicas de aumento de datos en el mismo regimen de objetos pequenos.
- Prototipado rapido en pipelines de vision: la integracion con `ultralytics` y la descarga via `huggingface_hub` permiten montar una demo funcional en pocas lineas de codigo para validar una idea antes de invertir en modelos mayores.
- Analisis offline de grabaciones: al ser un detector ligero, puede ejecutarse en CPU o GPU de gama baja para procesar archivos de video ya grabados y extraer trayectorias o conteos agregados.
- Filtrado previo en sistemas de alerta: puede actuar como primera etapa que descarta fotogramas sin vehiculos y deja el analisis fino a un modelo mayor, reduciendo el coste computacional total.
- Docencia y experimentacion: por su bajo coste de entrenamiento (21 epocas efectivas) y su licencia AGPL, es adecuado para practicas de ajuste fino de detectores en entornos academicos, siempre respetando las condiciones de uso del dataset UAVDT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, a 1024 px, con `val` de Ultralytics (conf 0,001, IoU 0,7; precision y recall en el mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 28,56 % |
| mAP@50-95 | 16,30 % |
| Precision | 38,04 % |
| Recall | 32,26 % |

Desglose por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 72,03 % | 39,23 % |
| truck | 5,89 % | 3,86 % |
| bus | 7,78 % | 5,81 % |

Comparativa dentro del zoo UAVDT del mismo autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n (este modelo) | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por tamano (2,6 M de parametros, 16,9 GFLOPs a 1024 px), es un modelo que cabe holgadamente en cualquier GPU consumer; la memoria dominante sera la de las activaciones a 1024 px, no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA consumer (por ejemplo, RTX 3060 o superior) o incluso CPU para procesamiento offline; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con margen amplio, aunque no se publican mediciones concretas de memoria.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) es la via documentada; exportaciones a ONNX, TensorRT u OpenVINO son posibles segun la propia libreria, pero no se confirman en la model card.
- Latencia y throughput estimados: no disponibles. No se publican mediciones de FPS ni de tiempo de inferencia.

## Comparativa con modelos similares

Dentro del mismo zoo UAVDT y con la misma receta de entrenamiento, los modelos mas cercanos por tamano y categoria son:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YOLO11n (este modelo) | 2,6 M | 28,56 | 16,30 | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolo11n`) |
| YOLOv8n | no disponible | 27,80 | 15,34 | AGPL-3.0 (Ultralytics) | Zoo UAVDT del autor |
| YOLOv10n | no disponible | 27,17 | 15,16 | AGPL-3.0 | Zoo UAVDT del autor |
| YOLO26n | no disponible | 28,88 | 16,79 | no disponible | Zoo UAVDT del autor |
| YOLO11s | no disponible | 29,10 | 17,16 | AGPL-3.0 | Zoo UAVDT del autor |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | no disponible | Zoo UAVDT del autor |

Frente a las variantes nano de YOLOv8 y YOLOv10, YOLO11n obtiene la mejor mAP@50 (28,56 frente a 27,80 y 27,17) y la mejor mAP@50-95 (16,30 frente a 15,34 y 15,16). Frente a YOLO26n, queda ligeramente por debajo (28,88 y 16,79). Los modelos RF-DETR destacan en precision y recall (por encima del 70 %), pero se evaluan con una convencion de mejor F1 distinta y no se dispone de sus parametros en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias. El rendimiento en estas dos clases es muy bajo (mAP@50 de 5,89 % y 7,78 % respectivamente), por lo que no es fiable para detectar camiones o autobuses.
- Objetos muy pequenos: la mediana de las cajas cubre solo el 0,14 % del area de la imagen (media 0,26 %). Los valores absolutos de mAP son bajos para todas las arquitecturas; el autor advierte que las cifras deben leerse como comparativa relativa, no como calidad de produccion.
- Correlacion entre fotogramas: las aproximadamente 40,7k imagenes etiquetadas provienen de 50 secuencias de video, de modo que fotogramas consecutivos son casi duplicados. La diversidad efectiva es mucho menor que el numero de imagenes sugiere.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas. Las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar a su uso en productos propietarios o servicios en red; conviene revisar las condiciones antes de un despliegue comercial.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" y sin permiso de redistribucion, por lo que no se replica en el Hub y su uso mas alla de la investigacion requiere verificar los terminos oficiales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente en objetos pequenos y clases minoritarias.
- No se documentan sesgos demograficos ni geograficos, pero el dataset esta limitado a escenarios aereos de trafico rodado y a las condiciones de captura de las 50 secuencias de UAVDT, por lo que la generalizacion a otros dominios no esta garantizada.
- No se han verificado los resultados de forma independiente: el propio model-index marca las metricas como `verified: false`.
- No se dispone de informacion sobre cuantizacion, latencia, throughput ni compatibilidad con aceleradores especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11n
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Articulo arXiv referenciado en los tags: https://arxiv.org/abs/2410.17725
- Paper del dataset UAVDT (ECCV 2018): Du, D. et al., "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking" (referencia bibliografica incluida en la model card; no se proporciona URL directa)
- Demo en video: https://huggingface.co/dronefreak/uavdt-yolo11n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo11n/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo11n/blob/main/confusion_matrix_normalized.png
