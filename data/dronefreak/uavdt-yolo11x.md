# dronefreak/uavdt-yolo11x

## Resumen

uavdt-yolo11x es un detector de objetos YOLO11x (Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas captadas desde drones. El modelo parte de los pesos preentrenados de Ultralytics/YOLO11 y se entrena con el framework DetectionBench, que tambien se emplea para evaluar todos los modelos del zoo UAVDT publicado por el autor.

El problema que aborda es la deteccion de objetos extremadamente pequenos en escenas aereas de trafico: la mediana de las cajas anotadas ocupa solo el 0,14 % del area de la imagen (media 0,26 %). Con 56,97 millones de parametros y 501,8 GFLOPs a 1024 px, el modelo obtiene un mAP@50 de 31,05 y un mAP@50-95 de 18,31 en el split de test, con una latencia de 10,01 ms por imagen (100 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque el autor publica una comparativa homogenea con mas de una veintena de detectores (familias YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo la misma receta y el mismo protocolo de evaluacion, lo que convierte este modelo en una referencia util para decidir arquitectura en tareas de vigilancia aerea, aunque las cifras absolutas son bajas y el propio autor advierte de que deben leerse como comparacion relativa y no como calidad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11 (Ultralytics), red de deteccion de una etapa, tipo transformer/CNN segun la formulacion estandar de YOLO11 |
| Parametros totales | 56.970.745 (57,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada de 1024 px en la evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y pesos Ultralytics (.pt); repo de 0,4 GB |

## Arquitectura y entrenamiento

Se trata de un YOLO11x, la variante grande de la familia YOLO11 de Ultralytics, ajustada por transferencia de aprendizaje desde los pesos base de Ultralytics/YOLO11 sobre el subconjunto UAVDT. El modelo resuelve tres clases: `car`, `truck` y `bus`, con 501,8 GFLOPs por inferencia a 1024 px y 57,0 M de parametros.

El entrenamiento se realizo con la receta de DetectionBench: 30 epocas con parada temprana en la 10, paciencia 8, batch de 8, imagenes de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La evaluacion usa el `val` de Ultralytics con confianza 0,001 e IoU 0,7, y las cifras de precision y recall se toman en el mejor F1. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con salida de cajas delimitadoras y etiquetas de clase.
- Deteccion de tres categorias de vehiculo: coche, camion y autobus.
- Deteccion de objetos pequenos en regimen de alta resolucion (entrada evaluada a 1024 px).
- Inferencia de una sola etapa, adecuada para procesamiento en tiempo real (100 FPS medidos en red sin NMS).
- Integracion nativa con la libreria Ultralytics para prediccion, validacion y entrenamiento.
- Exportacion a TensorRT bf16 para despliegue de baja latencia.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Vigilancia de trafico desde drones: el modelo detecta vehiculos en fotogramas aereos a 1024 px y permite contabilizar flujos o densidades en carreteras; su latencia de 10,01 ms en red (TensorRT bf16) facilita el procesamiento en tiempo real sobre video.
- Analisis de grabaciones archivadas de UAVDT: al estar afinado sobre el conjunto UAVDT y evaluado en su split de test, sirve como linea base reproducible para experimentos academicos sobre deteccion de vehiculos aereos.
- Comparacion de arquitecturas en investigacion: el zoo del autor incluye YOLO26, RF-DETR, YOLOv8/9/10 y YOLO11 bajo la misma receta, por lo que este modelo permite contrastar decisiones de arquitectura con un protocolo comun.
- Busqueda y rescate asistida por dron: la capacidad de detectar objetos muy pequenos (mediana de 0,14 % del area) es aplicable a la localizacion de vehiculos en imagenes amplias, siempre que se acepte la tasa de falsos positivos actual.
- Monitorizacion de aparcamientos y zonas industriales: la clase `car` alcanza un mAP@50 de 72,37, lo que la hace util para conteo de turismos en escenas controladas.
- Prototipado de pipelines de vision con Ultralytics: la carga en una linea con `YOLO(hf_hub_download(...))` permite integrarlo en cuadernos de experimentacion y en servicios de inferencia basados en la libreria Ultralytics.
- Filtrado previo en sistemas de analitica vial: puede emplearse como primera etapa para descartar fotogramas sin vehiculos antes de modelos mas costosos, aprovechando su velocidad de red.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px (validacion de Ultralytics, confianza 0,001, IoU 0,7; precision y recall en el mejor F1). No estan verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 31,05 |
| mAP@50-95 | 18,31 |
| Precision | 37,4 |
| Recall | 36,38 |
| Parametros | 57,0 M |
| FLOPs | 501,8 B a 1024 px |
| Latencia | 10,01 ms (100 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,37 | 40,74 |
| truck | 9,93 | 6,36 |
| bus | 10,84 | 7,85 |

Comparativa del zoo UAVDT del autor (misma receta DetectionBench, split de test):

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
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px. No se incluye el NMS de YOLOv8, YOLOv9 y YOLO11. Las metricas de precision se miden en PyTorch, no en el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 57 M de parametros en punto flotante de 32 bits los pesos ocupan unos 0,23 GB, a lo que se suma la memoria de activaciones a 1024 px, que no se cuantifica en la model card.
- GPU de referencia del autor: RTX 4070 SUPER, con 10,01 ms por imagen (100 FPS) en TensorRT bf16, midiendo solo la red.
- GPU de datacenter: no se publican mediciones en A100 ni H100; por la latencia reportada en una GPU de consumo, cabe esperar holgura en tarjetas de gama alta, aunque no hay cifras confirmadas.
- Encaje en GPU de consumo: el autor ejecuta la red en una RTX 4070 SUPER a 100 FPS, lo que confirma viabilidad en GPU de consumo de gama alta; no se detalla el encaje en tarjetas de gama baja.
- Opciones de despliegue: libreria Ultralytics (carga de `best.pt` via `hf_hub_download`), exportacion a TensorRT (formato usado en las mediciones de latencia); no se menciona soporte especifico de vLLM, llama.cpp, Ollama ni TGI, que no son el marco natural de esta familia.
- Latencia y throughput: 10,01 ms por imagen y 100 FPS en red a 1024 px, batch 1, TensorRT bf16 en RTX 4070 SUPER; no se reporta throughput agregado con NMS incluido.

## Comparativa con modelos similares

Comparacion con alternativas del mismo zoo UAVDT, misma receta DetectionBench y mismo split de test:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| uavdt-yolo11x | 57,0 M | 31,05 | 18,31 | 10,01 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolo11x) |
| YOLO26x | no disponible | 32,65 | 19,22 | 10,00 | no disponible | zoo UAVDT del autor |
| YOLOv8x | no disponible | 30,47 | 17,66 | 11,71 | no disponible | zoo UAVDT del autor |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 2,43 | no disponible | zoo UAVDT del autor |
| YOLO11m | no disponible | 30,47 | 17,71 | 3,95 | no disponible | zoo UAVDT del autor |

En mAP@50, YOLO26m (33,43) y RF-DETR Medium (33,28) superan a este modelo con menor latencia; YOLOv8x queda ligeramente por debajo (30,47) y tambien es mas lento. Las precisiones de RF-DETR (73,03 en Medium) son muy superiores a las de todas las variantes YOLO del zoo, un hecho que el autor atribuye a la convencion best-F1 de cada framework.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras; las puntuaciones de las clases minoritarias son muy bajas (mAP@50 de 9,93 y 10,84).
- Objetos muy pequenos: la mediana de caja ocupa el 0,14 % del area (media 0,26 %), por lo que todos los modelos del zoo obtienen mAP absolutos bajos; el autor recomienda leer las cifras como comparacion relativa y no como detector de calidad de produccion.
- Fotogramas altamente correlacionados: las aproximadamente 40,7k imagenes etiquetadas provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados; las 50 secuencias solo de seguimiento no tienen etiquetas de deteccion y se excluyen.
- Reparto por secuencia: la validacion se separa por secuencia y no por fotograma para evitar fuga de datos, pero la diversidad efectiva es muy inferior al numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas; las metricas de validacion no predicen directamente las de test.
- Riesgo de alucinacion o falsos positivos inherente a un detector con precision del 37,4 % y recall del 36,38 %; no debe usarse sin umbral de confianza calibrado ni sin supervision humana en aplicaciones criticas.
- Datos solo para investigacion: UAVDT se distribuye unicamente con fines de investigacion y sin permiso de redistribucion, por lo que el conjunto no se replica en el repositorio; debe obtenerse de la fuente oficial y revisar sus condiciones antes de reentrenar o comercializar.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de puesta a disposicion del codigo fuente en determinados escenarios de uso en red; evaluar implicaciones antes de integrarlo en productos propietarios.
- Las metricas no estan verificadas por terceros (`verified: false` en el model-index) y la precision se midio en PyTorch, no sobre el motor TensorRT bf16 usado para latencia.
- La latencia reportada excluye el NMS, por lo que el rendimiento extremo a extremo con postprocesado sera mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11x
- Conjunto de datos UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Articulo arXiv referenciado en los tags (2410.17725): https://arxiv.org/abs/2410.17725
- Demos del autor (banner y poster): https://huggingface.co/dronefreak/uavdt-yolo11x/resolve/main/assets/demo_banner.mp4 y https://huggingface.co/dronefreak/uavdt-yolo11x/resolve/main/assets/demo_banner_poster.jpg
