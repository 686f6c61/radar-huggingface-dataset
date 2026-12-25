# dronefreak/uavdt-yolov8n

## Resumen

`dronefreak/uavdt-yolov8n` es un detector de objetos YOLOv8n (variante nano de Ultralytics) ajustado con fine-tuning sobre el conjunto de datos UAVDT, compuesto por imagenes aereas capturadas desde drones (UAV) con anotaciones de vehiculos. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluacion, gestionada con la herramienta DetectionBench. El modelo resuelve la deteccion de vehiculos (car, truck, bus) en imagenes aereas de alta resolucion con objetos muy pequenos.

Con 3,02 millones de parametros, es el modelo mas ligero del zoo publicado por el autor y sirve como referencia de coste minimo: obtiene 27,8 % mAP@50 y 15,34 % mAP@50-95 en el split de test de UAVDT a 1024 px, con una latencia de red de 0,83 ms (1207 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Es relevante para desarrolladores que quieran evaluar el limite inferior de precision/velocidad en deteccion aerea de objetos pequenos antes de escalar a variantes mayores (YOLO26, RF-DETR, YOLOv8m/l/x, etc.).

La licencia es AGPL-3.0 (heredada de Ultralytics) y el conjunto de datos UAVDT se distribuye solo para fines de investigacion, lo que condiciona fuertemente su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de deteccion de una sola etapa, familia Ultralytics YOLOv8); parametros no disponibles mas alla de "nano" |
| Parametros totales | 3.021.833 (aproximadamente 3,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | bf16 (TensorRT) medido por el autor; no disponible informacion sobre INT8/FP16/otros formatos |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag de Hugging Face) y `best.pt` (PyTorch/Ultralytics, referenciado en el quick start) |
| Resolucion de entrada en evaluacion | 1024 px |
| FLOPs | 22,3 GFLOPs a 1024 px |
| Libreria | ultralytics |
| Dataset de entrenamiento | dronefreak/UAVDT (split de deteccion; aproximadamente 40,7k imagenes etiquetadas) |
| Clases | car, truck, bus |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `Ultralytics/YOLOv8` en su variante nano (`YOLOv8n`), una red convolucional de deteccion de objetos en una sola etapa que predice cajas y clases a partir de una imagen de entrada. La evaluacion se realizo con la funcion `val` de Ultralytics sobre el split de test a 1024 px con confianza 0,001 e IoU 0,7; la precision y el recall se reportan a la confianza de mejor F1.

El fine-tuning se realizo durante 30 epocas (con parada temprana en la epoca 15), paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. No se reportan el numero total de tokens (no aplica, modelo de vision) ni detalles sobre composicion del dataset, pero el autor advierte de que UAVDT presenta un fuerte desequilibrio de clases (car 94,6 %, truck 3,1 %, bus 2,3 %), de que los objetos anotados son muy pequenos (mediana de caja 0,14 % del area de imagen, media 0,26 %) y de que las imagenes provienen de 50 secuencias de video con fotogramas altamente correlacionados. La validacion se construye separando por secuencia (no por fotograma) para evitar fuga de informacion, pero la diversidad efectiva es inferior al numero de imagenes.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas por drones (UAV), en las clases car, truck y bus.
- Deteccion de objetos pequenos en imagenes de alta resolucion (entrenado y evaluado a 1024 px).
- Inferencia de una sola etapa, apta para flujos en tiempo real (hasta 1207 FPS de red en TensorRT bf16).
- Integracion directa con la API `YOLO` de Ultralytics (carga de `best.pt`, `predict`, `val`).
- Exportacion a formatos de despliegue soportados por Ultralytics (TensorRT observado en el autor; otros formatos no especificados).
- No dispone de capacidades de generacion de texto, razonamiento, tool calling, agentes, vision-lenguaje, audio ni multilingues: es estrictamente un detector de objetos.

## Casos de uso

- Analisis offline de videos de trafico aereo: procesar secuencias grabadas por drones y contar vehiculos por fotograma; el modelo cabe en GPUs de consumo y procesa a velocidad muy alta, adecuado para reprocesar archivos completos.
- Prototipado rapido de pipelines de deteccion aerea: como baseline ligero para validar la carga de datos, el formato de anotaciones y las metricas antes de escalar a modelos mayores del mismo zoo.
- Comparacion de arquitecturas en investigacion: el autor publica un zoo homogeneo (YOLO26, RF-DETR, YOLOv9/10/11, YOLOv8) evaluado con la misma receta; este modelo sirve como referencia de minima capacidad y maxima velocidad.
- Monitorizacion en tiempo real en hardware de borde: con 3,2 M de parametros y una latencia de red de 0,83 ms en una GPU de consumo, es candidato para despliegue en equipos embebidos con GPU o aceleradores, siempre que la precision resultante sea aceptable para la tarea.
- Extraccion de caracteristicas de densidad vehicular en escenas aereas: detecciones por fotograma para estimar ocupacion de vias o aparcamientos en entornos controlados, dado el dominio UAVDT.
- Generacion de lineas base y curvas precision-recall en nuevos datasets aereos: permite obtener rapidamente metricas comparativas antes de invertir en modelos mas pesados.
- Integracion en pipelines de datos con Ultralytics: el formato `best.pt` y la API `YOLO` facilitan incorporarlo a scripts de Python existentes sin cambios de infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT a 1024 px (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 | 27,8 % |
| mAP@50-95 | 15,34 % |
| Precision (mejor F1) | 35,42 % |
| Recall (mejor F1) | 33,61 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 67,21 | 35,68 |
| truck | 6,96 | 4,16 |
| bus | 9,23 | 6,17 |

Comparativa dentro del zoo UAVDT publicado por el autor (misma receta y evaluacion; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8n (este modelo) | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no disponible |

Segun la tabla del autor, YOLOv8n es el modelo con menor latencia de red (0,83 ms) del zoo y queda por debajo de las variantes nano mas recientes en mAP@50 (YOLO26n, YOLO11n) y por encima de YOLOv10n. No hay otros benchmarks (COCO, MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Parametros: 3,02 M, por lo que la huella en memoria es minima (del orden de decenas de MB segun precision; el tamano del repo indicado por el Hub es 0,0 GB).
- GPU recomendadas: cualquier GPU consumer moderna; el autor midio latencia en una RTX 4070 SUPER con TensorRT bf16.
- Cabe holgadamente en GPU consumer (RTX 40xx, RTX 30xx, incluso integradas con soporte CUDA).
- Opciones de despliegue: Ultralytics (PyTorch) para entrenamiento y evaluacion; TensorRT (bf16) para inferencia de baja latencia; exportacion a otros formatos soportados por Ultralytics (no documentados por el autor).
- Latencia y throughput: 0,83 ms de red a 1024 px en TensorRT bf16, batch 1, sin NMS, lo que corresponde a 1207 FPS reportados.
- Precision: la exactitud se midio en PyTorch, no sobre el motor bf16.
- FLOPs: 22,3 GFLOPs por imagen a 1024 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Latencia (ms) | Licencia |
|---|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | no aplica | 27,8 | 15,34 | 0,83 | AGPL-3.0 |
| YOLO11n | no disponible | no aplica | 28,56 | 16,3 | 0,89 | no disponible en la informacion |
| YOLO26n | no disponible | no aplica | 28,88 | 16,79 | 0,98 | no disponible en la informacion |
| YOLOv10n | no disponible | no aplica | 27,17 | 15,16 | no disponible | no disponible en la informacion |
| RF-DETR Nano | no disponible | no aplica | 32,78 | 20,31 | 2,31 | no disponible en la informacion |

Segun los datos del autor, el modelo es el mas rapido del zoo (0,83 ms) pero queda por debajo de YOLO11n y YOLO26n en precision, y muy por debajo de RF-DETR Nano (que usa 640 px en lugar de 1024 px en la medicion de latencia). No se dispone de datos de parametros, contexto ni licencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: con 27,8 % mAP@50 y 15,34 % mAP@50-95, el autor advierte explicitamente de que los numeros deben leerse como comparacion relativa entre modelos y no como un detector de calidad de produccion.
- Desequilibrio severo de clases: car concentra el 94,6 % de las cajas anotadas; truck (3,1 %) y bus (2,3 %) obtienen mAP@50 de 6,96 y 9,23 respectivamente, evaluados sobre muy pocos ejemplos.
- Objetos muy pequenos: la mediana de caja cubre el 0,14 % del area de imagen (media 0,26 %), un regimen dificil que explica los valores bajos de todas las arquitecturas.
- Frames correlacionados: el dataset proviene de 50 secuencias de video; la diversidad efectiva es mucho menor que el numero de imagenes sugiere.
- Densidad distinta por split (15,7 instancias/imagen en entrenamiento, 28,0 en validacion y 22,7 en test), por lo que las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de compartir codigo fuente en determinados casos de uso en red; puede no ser compatible con productos propietarios sin revision legal.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que no se replica en el Hub y condiciona el uso comercial del modelo entrenado sobre el.
- Sin verificacion independiente: las metricas del model-index figuran como `verified: false`.
- Metricas de latencia sin NMS y medidas sobre un motor bf16 distinto del que se uso para medir la exactitud (PyTorch).
- No es un modelo de lenguaje: no admite prompts, contexto largo, tool calling ni generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8n
- Dataset UAVDT (autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics YOLOv8 (referenciado como `base_model: Ultralytics/YOLOv8`; no se proporciona URL especifica en la informacion)
- Demo (poster/video referenciados en la model card): https://huggingface.co/dronefreak/uavdt-yolov8n/resolve/main/assets/demo_banner_poster.jpg y https://huggingface.co/dronefreak/uavdt-yolov8n/resolve/main/assets/demo_banner.mp4
