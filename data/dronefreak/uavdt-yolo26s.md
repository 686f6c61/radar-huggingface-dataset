# dronefreak/uavdt-yolo26s

## Resumen

`dronefreak/uavdt-yolo26s` es un detector de objetos YOLO26s afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking) para deteccion de vehiculos —coche, camion y autobus— en imagenes aereas captadas por drones. Lo publica el usuario `dronefreak` como parte de su banco de pruebas DetectionBench, un zoo de modelos que comparten receta de entrenamiento y protocolo de evaluacion sobre el mismo split de test.

El modelo parte de los pesos Ultralytics/YOLO26 y se ajusta con 30 epocas planificadas (detenido en la 13 por paciencia) a 1024 px. Con 9.988.170 parametros pesados y 58,4 GFLOPs a 1024 px, ocupa el primer puesto en mAP@50 del zoo (32,98 %) entre 28 detectores evaluados, aunque sus valores absolutos son bajos: los objetos son muy pequenos (la caja mediana cubre el 0,14 % del area de la imagen) y hay un desequilibrio de clases severo.

Es relevante para quien necesite un punto de partida ligero y rapido (1,79 ms por fotograma en TensorRT bf16 sobre una RTX 4070 SUPER) para deteccion de trafico desde UAV, siempre que asuma que los numeros son una comparativa relativa entre arquitecturas y no un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 9.988.170 (~10,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 1024 px durante la evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; se reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); tamano del repo 0,1 GB |
| Tarea (pipeline) | Object detection |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de afinado | dronefreak/UAVDT |
| Coste computacional | 58,4 GFLOPs a 1024 px |
| Carga por frame | ~557 FPS (1,79 ms) en TensorRT bf16, batch 1, RTX 4070 SUPER |
| Descargas / likes | 166 descargas, 0 likes |
| Fechas | creado 2026-09-18, actualizado 2026-12-24 |

## Arquitectura y entrenamiento

YOLO26s es un detector dense de una etapa sin NMS en la red (la model card indica explicitamente "no NMS needed" para el tiempo medido), con backbone y cabezal propios de la familia YOLO26 de Ultralytics. El modelo se carga con la libreria `ultralytics` y se exporta/sirve como TensorRT bf16. Se dispone de 9.988.170 parametros totales y 58,4 GFLOPs cuando la entrada se escala a 1024 px.

El ajuste fino se hizo con la receta de DetectionBench sobre UAVDT: 30 epocas planificadas con early stopping en la 13 por paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 5e-4 y semilla 0. Los pesos resultantes se evaluan sobre el split de test de UAVDT con la utilidad `val` de Ultralytics a confianza 0,001 e IoU 0,7; la precision y el recall que se reportan corresponden a la mejor confianza F1. La evaluacion publicada se hizo en PyTorch, no sobre el motor bf16.

El conjunto UAVDT etiquetado contiene aproximadamente 40,7 k imagenes extraidas de 50 secuencias de video; las 50 secuencias solo de tracking quedan excluidas. La validacion se separa por secuencia (no por fotograma) para evitar fuga de datos. Es importante tener en cuenta que los fotogramas consecutivos son casi duplicados, de modo que la diversidad efectiva es menor que el numero de imagenes sugiere. No se proporcionan datos sobre composicion completa del dataset ni sobre tecnicas de aumento o regularizacion mas alla de lo indicado.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos pequenos en regimen dificil: la caja mediana ocupa el 0,14 % del area de la imagen y la media el 0,26 %.
- Inferencia de red sin NMS (segun la model card), lo que reduce latencia en despliegue en TensorRT bf16.
- Ejecucion rapida a resolucion de 1024 px: 1,79 ms por imagen en RTX 4070 SUPER.
- Carga estandar con la libreria Ultralytics y `huggingface_hub`, con salida via `results[0].show()`.
- Soporte nativo para el formato `best.pt` de Ultralytics y para el repositorio safetensors.
- No tiene capacidades de generacion de texto, razonamiento, tool calling ni atencion a instrucciones: es un modelo estrictamente de vision.

## Casos de uso

- **Vigilancia de trafico desde dron**: el modelo devuelve cajas de coche, camion y autobus directamente desde una accion de `model.predict` a 1024 px, lo que se integra en un pipeline de streaming de video de UAV para conteo de vehiculos. A 557 FPS en RTX 4070 SUPER sobra presupuesto para procesar varios flujos.
- **Analisis retroactivo de grabaciones**: con un coste de 1,79 ms por fotograma, se pueden recorrer grabaciones largas de UAVDT o grabaciones propias en minutos, extrayendo estadisticas por clase y por fotograma antes de aplicar reglas de negocio.
- **Linea base para nuevas investigaciones**: es un punto de partida reproducible (receta y seed documentados) para comparar arquitecturas de deteccion de objetos pequenos en UAVDT antes de invertir en entrenamientos costosos; el zoo completo incluye 28 detectores comparados bajo el mismo protocolo.
- **Prototipado de seguimiento multiobjeto**: al detectar a 10-16 fps o mas en cualquier GPU consumer, se puede alimentar un tracker tipo ByteTrack/SORT encima y validar pipelines de seguimiento vehicular antes de optimizar.
- **Estudio del sesgo de clase en datasets reales**: con 94,6 % de cajas `car`, 3,1 % `truck` y 2,3 % `bus`, el modelo sirve como caso de estudio de como el desequilibrio se traslada a una caida de precision en clases minoritarias (mAP@50 de 9,52 en `truck` frente a 70,62 en `car`).
- **Integracion en pipeline de deteccion urbana con drones de bajo coste**: el modelo cabe en GPUs consumer y se exporta a TensorRT bf16, por lo que una estacion portatil puede realizar inferencia en tiempo real en escenarios donde no se dispone de servidores H100/A100.
- **Benchmark de modelos para el entorno UAVDT**: al ser el detector con mejor mAP@50 del zoo evaluado, es la referencia natural para comparar nuevas propuestas de deteccion de objetos pequenos sobre UAVDT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (evaluacion Ultralytics a 1024 px, confianza 0,001 e IoU 0,7; precision y recall en la mejor F1; no verificados):

| Metrica | Valor | Condicion |
|---|---|---|
| mAP@50 | 32,98 | Test, 1024 px |
| mAP@50-95 | 19,61 | Test, 1024 px |
| Precision | 43,86 | Mejor confianza F1 |
| Recall | 40,38 | Mejor confianza F1 |
| Parametros | 10,0 M | — |
| FLOPs | 58,4 B | 1024 px |
| Latencia | 1,79 ms (557 FPS) | TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Por clase en el test de UAVDT:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 70,62 | 39,21 |
| truck | 9,52 | 6,47 |
| bus | 18,78 | 13,16 |

Comparativa dentro del zoo UAVDT del autor (mAP@50 y latencia en TensorRT bf16 sobre RTX 4070 SUPER; YOLO a 1024 px, RF-DETR a 640 px; el NMS de YOLOv8/v9/v11 no se incluye en los tiempos):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| **YOLO26s (este modelo)** | **32,98** | **19,61** | **43,86** | **40,38** | **1,79** |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | — |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | — |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | — |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | — |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | — |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- **VRAM**: no se publica una medicion directa. Por tamano de pesos (10 M parametros; ~20 MB en fp16 y ~10 MB en int8 para los pesos) y por la resolucion de entrada a 1024 px, el grueso del consumo es de activaciones provisionales; el modelo cabe holgadamente en una GPU consumer de 8 GB o menos.
- **GPU recomendadas**: la medicion de latencia oficial usa una RTX 4070 SUPER (TensorRT bf16, batch 1, 1,79 ms). Para despliegue en servidor no hay datos de A100/H100; el modelo no es demandante.
- **GPU consumer**: si, cabe en RTX 3050, RTX 3060, RTX 4060, RTX 4070, RTX 4090 o equivalentes, y probablemente en GPUs integradas modernas con mas margen si se reduce resolucion de entrada, aunque esto ultimo no esta medido.
- **Opciones de despliegue**: `ultralytics` en PyTorch (carga directa con `hf_hub_download` de `best.pt`); TensorRT bf16 (formato usado en la medicion oficial); exportacion estandar de Ultralytics a ONNX, OpenVINO o CoreML segun la documentacion de la libreria, aunque el autor solo publica la latencia de TensorRT.
- **Latencia y throughput**: 1,79 ms por imagen (557 FPS) en red sin NMS, a 1024 px, batch 1, RTX 4070 SUPER, TensorRT bf16. No se publican latencias para otras GPUs ni para PyTorch.
- **Memoria de repo**: 0,1 GB, descarga trivial.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **YOLO26s (este modelo)** | 10,0 M | 32,98 | 19,61 | 1,79 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolo26s) |
| YOLO26m | no disponible | 33,43 | 19,56 | 4,03 | AGPL-3.0 (Ultralytics) | Hugging Face (mismo zoo) |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | 2,31 | no disponible | Hugging Face (mismo zoo) |
| YOLOv8m | no disponible | 31,42 | 18,8 | 4,16 | AGPL-3.0 | Hugging Face (mismo zoo) |

Notas: YOLO26s gana en mAP@50 al resto de la familia YOLO y al YOLO26m mas grande del zoo, empatando con el RF-DETR Medium (33,28) en mAP@50-95 (19,61 frente a 20,54) pero con una latencia menor. No dispone de los datos de parametros para los modelos externos comparados.

## Limitaciones y advertencias

- **Rendimiento absoluto bajo**: mAP@50 de 32,98 y mAP@50-95 de 19,61 no son aptos para produccion; el autor lo advierte explicitamente: los numeros deben leerse como comparativa relativa entre arquitecturas, no como calidad de detector.
- **Desequilibrio de clases severo**: `car` representa el 94,6 % de las cajas anotadas; `truck` (3,1 %) y `bus` (2,3 %) son raras. El resultado por clase lo confirma: `truck` obtiene mAP@50 de 9,52, `bus` 18,78 y `car` 70,62.
- **Objetos muy pequenos**: la caja mediana ocupa el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil que hunde la metrica de todos los modelos del zoo.
- **Frames correlacionados**: las ~40,7 k imagenes etiquetadas provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados. La diversidad efectiva es mucho menor que el numero de imagenes.
- **Densidades distintas por split**: las instancias por imagen son 15,7 en train, 28,0 en valid y 22,7 en test, porque cada split contiene secuencias distintas; las metricas de validacion no predicen directamente las de test.
- **Datos solo para investigacion**: UAVDT se distribuye "for research purpose only" y sin permiso de redistribucion; el dataset no esta replicado en el Hub y debe obtenerse de su fuente oficial. El uso comercial del modelo afinado sobre ese dataset debe revisarse.
- **Licencia AGPL-3.0**: obliga a liberar el codigo derivado de la distribucion si se ofrece como servicio en red; no es apta para productos cerrados sin revisar la implicaciones o negociar licencia.
- **Evaluacion en PyTorch, latencia en TensorRT bf16**: la precision se midio en el framework de PyTorch, no sobre el motor bf16 que se uso para medir tiempos, por lo que no hay garantia de que las metricas de precision se mantengan exactamente en produccion con el motor bf16.
- **Solo tres clases**: el modelo no detecta personas, motocicletas ni otros vehiculos aereos o terrestres; extenderlo a nuevas clases exige reentreinar o adaptar.
- **Sin idiomas ni capacidades de texto**: no se puede usar en escenarios con salida textual, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26s
- Dataset UAVDT usado: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Recursos de demo del autor: https://huggingface.co/dronefreak/uavdt-yolo26s/resolve/main/assets/demo_banner_poster.jpg y https://huggingface.co/dronefreak/uavdt-yolo26s/resolve/main/assets/demo_banner.mp4
- Articulo referenciado en tags (`arxiv:2606.03748`): no se ha verificado su contenido en la informacion proporcionada
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo26s/resolve/main/confusion_matrix_normalized.png
