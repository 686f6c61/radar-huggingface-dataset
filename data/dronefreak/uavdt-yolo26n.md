# dronefreak/uavdt-yolo26n

## Resumen

`dronefreak/uavdt-yolo26n` es un detector de objetos YOLO26n afinado sobre el conjunto de datos UAVDT (imágenes aéreas capturadas desde drones) para detectar vehiculos —`car`, `truck` y `bus`— en escenas de trafico vistas desde el aire. Lo publica el usuario de Hugging Face `dronefreak` como parte de un zoo comparativo de modelos entrenados con la misma receta y evaluados con el mismo protocolo dentro del proyecto DetectionBench.

El modelo parte de `Ultralytics/YOLO26` en su variante nano y pesa 2.523.962 parametros, con 15,6 GFLOPs a 1024 px. Su interes practico no esta tanto en la precision absoluta (mAP@50 de 28,88 % en el split de test) como en servir de referencia reproducible y de linea base ligera: la model card lo situa como el punto de partida mas rapido del zoo (0,98 ms por imagen, 1026 FPS en TensorRT bf16 sobre RTX 4070 SUPER) frente a variantes mas grandes de YOLO26, YOLO11, YOLOv9, YOLOv8, YOLOv10 y RF-DETR.

El caso de uso natural es la deteccion de vehiculos en video aereo para vigilancia de trafico o analisis de infraestructura, pero las cifras publicadas por el autor dejan claro que se trata de un modelo de investigacion sobre un regimen de objetos muy pequenos y con fuerte desbalance de clases, no de un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Familia YOLO de Ultralytics; sin NMS en inferencia) |
| Parametros totales | 2.523.962 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible explicitamente; la latencia publicada se mide con TensorRT en bf16 |
| Idiomas soportados | no disponible (no aplica: deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch) distribuido en el repo; el modelo subyacente emplea safetensors |

Datos adicionales: 15,6 GFLOPs a 1024 px; pipeline `object-detection`; libreria `ultralytics`; dataset de entrenamiento `dronefreak/UAVDT`; modelo base `Ultralytics/YOLO26`.

## Arquitectura y entrenamiento

Arquitectura YOLO26 en su variante nano. Es un detector one-stage con backbone y cabeza de deteccion convolutional, disenado para prescindir de NMS en la fase de inferencia (el autor indica "no NMS needed" en la medicion de latencia). El cuerpo del modelo tiene 2,6 millones de parametros y consume 15,6 GFLOPs por imagen de 1024 px.

El ajuste fino se realizo con la receta de DetectionBench sobre UAVDT: 30 epocas configuradas, detenidas en la 14 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. Segun la model card, el reparto de validacion se separa de las secuencias de entrenamiento por secuencia y no por fotograma, para evitar fuga de informacion entre fotogramas casi identicos extraidos del mismo video. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo ajeno a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes aereas en tres clases: `car`, `truck` y `bus`.
- Optimizado para regimen de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %).
- Inferencia a 1024 px de resolucion de entrada, adecuada para imagenes de drone recortadas o tiles.
- API de Ultralytics: carga con `YOLO(...)` y prediccion con `model.predict(image, conf=0.25)`.
- Sin paso de NMS en el modelo de referencia publicado, segun las notas del autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No tiene modo thinking ni capacidades de audio o vision-lenguaje.

## Casos de uso

- Deteccion de trafico en video aereo: procesar fotogramas de drones sobre autopistas para contar vehiculos por clase. Encaja porque el modelo esta afinado justamente sobre UAVDT y trabaja bien a 1024 px con objetos pequenos, aunque la precision en `truck` y `bus` es baja.
- Analisis de ocupacion de parkings vistos desde el aire: la clase `car` alcanza mAP@50 de 70,95 %, de modo que la deteccion de automoviles es el unico caso con cifras razonables del modelo.
- Linea base de investigacion en detectionbench: continuar el zoo comparativo con nuevas arquitecturas o recetas, reutilizando el split y la evaluacion del autor para comparar de forma homogenea.
- Prototipado rapido en entornos con GPU de consumo: el modelo corre a 0,98 ms por imagen en RTX 4070 SUPER con TensorRT bf16, lo que permite iterar sobre datasets aereos sin clúster.
- Deteccion en dispositivos embarcados de drone: con 2,6 M de parametros y 15,6 GFLOPs es lo bastante ligero para plataformas con presupuesto computacional reducido, siempre que se reentrene o calibre en el dominio de la camara concreta.
- Filtro de primera etapa en pipelines de vigilancia: por su alta tasa de fotogramas es apto para prefiltrar secuencias de video y enviar solo candidatos a un revisor humano o a un modelo mas grande.
- Comparacion entre familias (YOLO vs RF-DETR): el zoo publicado incluye RF-DETR Nano/Medium/Small con la misma receta y permite contrastar precision frente a latencia para decidir arquitectura.

## Benchmarks y rendimiento

Resultados declarados por el autor (verificados: no, marca `verified: false` en el model-index), split de test de UAVDT a 1024 px, evaluacion con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en el umbral de mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 28,88 % |
| mAP@50-95 | 16,79 % |
| Precision | 33,14 % |
| Recall | 35,66 % |
| Parametros | 2,6 M |
| FLOPs | 15,6 GFLOPs a 1024 px |
| Latencia | 0,98 ms (1026 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red solamente |

Por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 70,95 | 39,58 |
| truck | 4,58 | 2,85 |
| bus | 11,11 | 7,96 |

Comparativa del zoo UAVDT del autor (misma receta; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 1024 px, RF-DETR a 640 px; sin NMS para YOLOv8/9/11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no medido |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | no medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n (este modelo) | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Nota del autor: la precision se midio en PyTorch, no sobre el motor bf16 de TensorRT.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 2,6 M de parametros y 15,6 GFLOPs a 1024 px, la huella de memoria es muy pequena; incluso en un lote pequeno deberia caber con holgura en cualquier GPU consumer moderna, aunque el dato exacto no se publica.
- GPU de referencia en las mediciones: RTX 4070 SUPER con TensorRT bf16, batch 1, reloj de 0,98 ms por imagen (1026 FPS), sin NMS.
- GPUs recomendadas: no se listan de forma explicita. Por tamano, cualquier GPU consumer (RTX 3070 o superior, RTX 40/50) y, sobre todo, plataformas integradas o Jetson Nano/Orin en despliegue embarcado, dado el peso reducido del modelo.
- Cabe en GPU consumer: si, con margen amplio; el benchmark del autor usa una RTX 4070 SUPER.
- Opciones de despliegue: libreria `ultralytics` (carga desde `hf_hub_download`), export a TensorRT (formato usado en las mediciones), export a ONNX disponible de forma habitual en Ultralytics. No se menciona integracion con vLLM, Ollama o TGI, que no aplican a modelos de vision.
- Latencia y throughput: 0,98 ms y 1026 FPS en RTX 4070 SUPER con TensorRT bf16, batch 1, midiendo solo la red (sin NMS).

## Comparativa con modelos similares

| Modelo | mAP@50 (UAVDT) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26n (este modelo) | 28,88 | 16,79 | 0,98 | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolo26n`) |
| YOLO11n (misma receta) | 28,56 | 16,3 | 0,89 | AGPL-3.0 | Zoo DetectionBench del autor |
| YOLO26s (misma receta) | 32,98 | 19,61 | 1,79 | AGPL-3.0 | Zoo DetectionBench del autor |
| RF-DETR Nano (misma receta) | 32,78 | 20,31 | 2,31 | no disponible en la informacion | Zoo DetectionBench del autor |
| YOLOv8n (misma receta) | 27,8 | 15,34 | 0,83 | AGPL-3.0 | Zoo DetectionBench del autor |

El salto hacia arriba es evidente: YOLO26s gana mas de cuatro puntos de mAP@50 frente a YOLO26n con apenas 0,8 ms adicional de latencia, y RF-DETR Nano mejora tres puntos con un modelo de precision/recall mucho mas alto (73,6 / 66,98). YOLO26n es la opcion mas economica en tiempo de inferencia, no la mas precisa.

## Limitaciones y advertencias

- Desbalance severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son muy raras. El rendimiento en esas dos clases es practicamente inutil (mAP@50 de 4,58 y 11,11), y las metricas por clase se miden sobre muy pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %). El autor advierte que los mAP absolutos son bajos para todas las arquitecturas y que las cifras deben leerse como comparativa relativa entre modelos, no como calidad de produccion.
- Frames altamente correlacionados: las ~40.700 imagenes anotadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados. El split de validacion se separa por secuencia, pero la diversidad efectiva es mucho menor que el numero de imagenes.
- Densidad dispar entre splits: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas. Las metricas de validacion no predicen directamente las de test.
- Entrenamiento corto: se detuvo en la epoca 14 de 30 por paciencia, lo que sugiere margen de mejora con una receta mas larga o con reequilibrio de clases.
- Licencia AGPL-3.0: cualquier uso, incluido el comercial, obliga a cumplir las condiciones de copyleft de la AGPL (publicar el codigo fuente derivado y ofrecer acceso en red a los usuarios). Si se necesita uso comercial cerrado, conviene revisar la licencia de Ultralytics y de los pesos derivados.
- Dato de investigacion: UAVDT se distribuye solo "for research purpose only" y sin permiso de redistribucion; el autor no replica el dataset y remite a la fuente oficial. Cualquier uso comercial del modelo afinado sobre esos datos debe revisarse legalmente.
- Metricas no verificadas: el `model-index` marca las cuatro metricas como `verified: false`; no hay evaluacion independiente.
- Riesgo de alucinacion: no aplica como tal, pero si un riesgo de falsos positivos y negativos alto (precision 33,14 %, recall 35,66 %), lo que exige umbrales de confianza cuidadosos o revision humana.
- Ambito limitado: el modelo solo detecta vehiculos aereos en el dominio UAVDT; fuera de ese tipo de camara, altura y angulo el rendimiento cae de forma significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26n
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLO26 (referenciado como `base_model` en los metadatos del Hub)
- Demo: https://huggingface.co/dronefreak/uavdt-yolo26n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo26n/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo26n/resolve/main/confusion_matrix_normalized.png
- Paper referenciado: arXiv 2606.03748 (identificador `arxiv:2606.03748` en los tags)
