# dronefreak/brackish-yolov8n

## Resumen

`dronefreak/brackish-yolov8n` es un modelo de deteccion de objetos basado en YOLOv8n (la variante nano de Ultralytics) ajustado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un dataset de imagenes submarinas con visibilidad variable capturadas en un entorno de agua salobre. El modelo detecta seis clases de fauna marina: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.

Con 3.022.418 parametros, el modelo esta pensado para inferencia en tiempo real en entornos con recursos limitados, como vehiculos submarinos no tripulados o camaras fijas de monitorizacion. Su relevancia radica en que ofrece un punto de partida ligero y reproducible (receta de entrenamiento documentada en DetectionBench) para tareas de biologia marina y monitorizacion ambiental, con metricas declaradas de mAP@50 de 98,41 % y mAP@50-95 de 83,01 % en el split de test.

El modelo se distribuye bajo licencia AGPL-3.0 y esta disponible en Hugging Face con 124 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | 3.022.418 (3,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Resolucion de entrenamiento | 640 px |
| FLOPs | 8,7 B @ 640 px |
| Dataset | dronefreak/Brackish (CC BY-SA 4.0) |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

YOLOv8n es una red convolucional de deteccion de objetos en una sola etapa, con backbone CSPDarknet, cuello PAN-FPN y cabeza de deteccion desacoplada (anchor-free). La variante nano reduce la profundidad y el ancho de los bloques para minimizar el coste computacional, lo que la hace adecuada para dispositivos con recursos limitados.

El ajuste fino se realizo durante 500 epocas con paciencia de 100, tamano de lote 32, resolucion de 640 px con escalado automatico, tasa de aprendizaje de 0,001 y semilla 0. La evaluacion se llevo a cabo con la funcion `val` de Ultralytics a 640 px, con confianza 0,001 e IoU 0,7; las cifras de precision y recall corresponden al umbral de confianza con mejor F1. La receta y la evaluacion son compartidas con el resto de modelos del zoo Brackish Underwater descrito en la model card.

## Capacidades

- Deteccion de objetos en imagenes submarinas en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia en tiempo real gracias a su tamano reducido (3,2 M de parametros, 8,7 GFLOPs a 640 px).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...).predict(...)`.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de pensamiento ni capacidades de audio.

## Casos de uso

- Monitorizacion de fauna marina en camaras fijas subacuaticas: el modelo puede procesar flujos de video y contar detecciones de peces, cangrejos o medusas en tiempo real, aprovechando su bajo coste computacional para ejecutarse en hardware embebido junto a la camara.
- Vehiculos submarinos no tripulados (AUV/ROV): integracion en pipelines de vision a bordo para deteccion de organismos marinos durante inspecciones de infraestructura subacuatica, donde el reducido numero de parametros permite operar con GPUs de bajo consumo.
- Estudios de biodiversidad en aguas salobres: uso como herramienta de preetiquetado para acelerar la anotacion manual de nuevos conjuntos de imagenes en proyectos de biologia marina.
- Seguimiento de especies invasoras o de interes comercial (por ejemplo, medusas o camarones) en zonas costeras, con alertas automaticas cuando la confianza supera un umbral configurable.
- Educacion e investigacion: modelo ligero y reproducible para ensenar tecnicas de fine-tuning de detectores YOLO sobre datos cientificos, con receta y evaluacion documentadas.
- Prototipado rapido de sistemas de conteo de peces en piscifactorias o estuarios, usando el modelo como linea base antes de entrenar variantes mayores del zoo (YOLOv8s, YOLOv8m, YOLO11x).

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset Brackish Underwater (640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1). Los valores no estan verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 98,41 % |
| mAP@50-95 | 83,01 % |
| Precision | 99,51 % |
| Recall | 96,95 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 90,88 |
| fish | 99,48 | 88,06 |
| jellyfish | 94,6 | 69,79 |
| shrimp | 99,5 | 77,75 |
| small_fish | 97,88 | 72,42 |
| starfish | 99,5 | 99,16 |

Comparativa dentro del zoo Brackish Underwater (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n (este modelo) | 98,41 | 83,01 | 99,51 | 96,95 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32/FP16 para lotes pequenos a 640 px, dado el tamano de 3,2 M de parametros; no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en GPUs de gama baja y en hardware embebido (Jetson Nano, Raspberry Pi con acelerador).
- Cabe en GPU consumer sin problemas; es uno de los modelos mas ligeros de la familia YOLOv8.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el coste de 8,7 GFLOPs a 640 px sugiere decenas o centenares de FPS en GPUs consumer, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (Brackish) | mAP@50-95 (Brackish) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| YOLOv8n (este modelo) | 3,2 M | No aplica | 98,41 | 83,01 | AGPL-3.0 | Hugging Face |
| YOLOv8s | No disponible | No aplica | 99,3 | 85,65 | AGPL-3.0 | Zoo Brackish (misma receta) |
| YOLO11n | No disponible | No aplica | 98,87 | 83,27 | AGPL-3.0 | Zoo Brackish (misma receta) |
| YOLO26n | No disponible | No aplica | 98,95 | 83,66 | AGPL-3.0 | Zoo Brackish (misma receta) |

## Limitaciones y advertencias

- Desequilibrio severo de clases: `crab` (34,6 %) y `small_fish` (30,4 %) representan cerca de dos tercios de las cajas anotadas en entrenamiento, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras; la precision en clases minoritarias se mide sobre pocos ejemplos y es menos fiable.
- Aproximadamente el 15 % de las imagenes no contienen objetos anotados (fotogramas solo de fondo, por diseno del dataset).
- Captura en una unica ubicacion y con una unica camara: todo el material procede de una camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca); la generalizacion a otras camaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no esta probada.
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow), no directamente desde la publicacion original de video anotado; las imagenes fueron redimensionadas previamente a 1920x1080.
- Riesgo de alucinacion y falsos positivos en condiciones de visibilidad baja o clases poco representadas; se recomienda validar con datos propios antes de produccion.
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red; el dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike). Revisar ambos terminos antes de uso comercial.
- No se han publicado mediciones independientes de latencia, throughput ni verificacion externa de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8n
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (CVPR Workshops 2019): Pedersen et al., "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility"
