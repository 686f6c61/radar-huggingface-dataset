# dronefreak/kitti-yolov8m

## Resumen

kitti-yolov8m es un detector de objetos YOLOv8m afinado sobre el conjunto de datos KITTI para deteccion en escenas de calle y conduccion autonoma. Lo desarrolla el usuario de Hugging Face dronefreak como parte de DetectionBench, un marco de trabajo orientado a comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, de modo que las cifras entre modelos sean directamente comparables. El checkpoint parte de Ultralytics/YOLOv8 y se distribuye bajo licencia AGPL-3.0.

El modelo resuelve la deteccion de ocho clases propias de KITTI (coche, ciclista, misc, peaton, persona sentada, tranvia, camion y furgoneta) en imagenes de trafico rodado. Con 25,9 millones de parametros y 78,9 GFLOPs a 640 px, es un detector de tamano medio que prioriza un equilibrio entre precision y coste computacional, adecuado para prototipos de sistemas de asistencia a la conduccion y para experimentacion academica.

Su relevancia actual es doble: por un lado, ofrece un punto de referencia reproducible dentro del zoo de modelos de DetectionBench sobre KITTI; por otro, su licencia AGPL-3.0 condiciona fuertemente su uso comercial, un aspecto que cualquier equipo de ingenieria debe evaluar antes de integrarlo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, CNN con cuello PAN-FPN y cabeza desacoplada) |
| Parametros totales | 25.894.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen, 640 px en evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato PyTorch nativo; admite exportacion a otros formatos via Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo; checkpoint `best.pt` para Ultralytics |
| Framework | Ultralytics YOLO |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/KITTI |
| Modelo base | Ultralytics/YOLOv8 |
| FLOPs | 78,9 B a 640 px |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 46 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv8m de Ultralytics: un backbone convolucional con bloques C2f, un cuello de tipo PAN-FPN para la fusion multiescala y una cabeza de deteccion desacoplada que predice clases y cajas por separado, sin anchors (anchor-free), con asignacion dinamica de etiquetas. El modelo se evalua a 640 px de resolucion de entrada y consume 78,9 GFLOPs por imagen en esa configuracion.

El entrenamiento consiste en un ajuste fino supervisado sobre KITTI, partiendo de los pesos preentrenados de Ultralytics/YOLOv8, dentro del pipeline de DetectionBench, que fija una receta comun de entrenamiento y evaluacion para todos los modelos del banco. La model card no detalla el numero de tokens o imagenes vistas, la composicion exacta del split, ni si se aplicaron tecnicas de refuerzo como RLHF o DPO (no aplicables a deteccion). Tampoco se documentan innovaciones adicionales como decodificacion especulativa; la unica particularidad metodologica destacable es la evaluacion estandarizada con `detectionbench-evaluate` sobre el split de validacion de KITTI.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con ocho clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase, con umbral de confianza configurable en inferencia (el ejemplo de la model card usa `conf=0.25`).
- Inferencia por lotes y sobre fuentes variadas (imagen, directorio, video, stream) a traves de la API de Ultralytics.
- Exportacion a formatos de despliegue alternativos mediante Ultralytics (ONNX, TensorRT, OpenVINO, entre otros), aunque la model card no lista los formatos validados para este checkpoint concreto.
- Integracion con el ecosistema DetectionBench para evaluacion reproducible.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, vision-lenguaje ni procesamiento de audio o texto.

## Casos de uso

- Prototipado de sistemas ADAS: el modelo detecta coches, peatones, ciclistas y camiones en imagenes de camara frontal, lo que permite construir rapidamente un pipeline de percepcion de referencia antes de invertir en modelos propietarios.
- Investigacion comparativa de detectores: al compartir receta y metricas con el resto del zoo de DetectionBench, sirve como linea base reproducible para medir el efecto de cambios en arquitectura, aumentos de datos o hiperparametros sobre KITTI.
- Analisis de trafico en video: con la API de Ultralytics se puede procesar un flujo de video y contar vehiculos por clase y fotograma, util para estudios de aforo o simulacion urbana.
- Docencia en vision por computador: su tamano moderado (25,9 M de parametros, repo de 0,1 GB) y su API de tres lineas lo hacen idoneo para practicas de deteccion, evaluacion con mAP y analisis de matriz de confusion.
- Etiquetado asistido (pre-anotacion): generar cajas candidatas sobre nuevos fotogramas de KITTI o datasets similares para que anotadores humanos solo revisen y corrijan, reduciendo coste de anotacion.
- Validacion de pipelines de evaluacion: su model-index con metricas declaradas (no verificadas) permite probar herramientas de evaluacion y comparar resultados propios contra las cifras publicadas por el autor.
- Deteccion de clases minoritarias en escenas urbanas: aunque con rendimiento bajo, el modelo cubre Tram y Person_sitting, lo que permite experimentar con desbalanceo de clases y estrategias de reentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI (no verificados):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 40,48 |
| mAP@50-95 | 25,37 |
| Precision | 50,81 |
| Recall | 39,86 |
| F1 | 44,67 |

Rendimiento por clase sobre KITTI val:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| Car | 90,65 | 68,25 |
| Pedestrian | 64,68 | 30,68 |
| Cyclist | 54,92 | 32,30 |
| Van | 40,72 | 27,71 |
| Truck | 32,15 | 22,48 |
| Tram | 25,97 | 14,78 |
| Misc | 9,34 | 5,13 |
| Person_sitting | 5,38 | 1,62 |

Comparativa dentro del zoo de KITTI de DetectionBench (mAP@50 / mAP@50-95, %):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m (este modelo) | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los 25,9 M de parametros ocupan aproximadamente 104 MB de pesos; en FP16, unos 52 MB. Con activaciones y buffers a 640 px, el consumo total se mantiene holgadamente por debajo de 1-2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. En GPU de gama alta el cuello de botella sera el preprocesado de imagen, no el modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU NVIDIA consumer de los ultimos anos, e incluso en CPU para inferencia no critica en tiempo real.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX Runtime, TensorRT, OpenVINO o TFLite mediante el propio framework; tambien es posible servirlo con TorchServe o como endpoint de Hugging Face. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, 78,9 GFLOPs por imagen a 640 px es un coste moderado para GPU modernas, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@50 KITTI (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitti-yolov8m (este) | 25,9 M | 640 px | 40,48 | AGPL-3.0 | Hugging Face |
| YOLOv8s (zoo DetectionBench) | no disponible | 640 px | 41,99 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO11s (zoo DetectionBench) | no disponible | 640 px | 42,00 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO26x (zoo DetectionBench) | no disponible | 640 px | 43,73 | no disponible | Hugging Face (via DetectionBench) |

Dentro del mismo banco de evaluacion, YOLOv8s y YOLO11s superan ligeramente a este checkpoint en mAP@50 con un coste computacional menor por ser variantes "small", lo que sugiere que el ajuste fino de la variante media no aporta ventaja en KITTI con esta receta. YOLO26x lidera la tabla con 43,73 % de mAP@50. No se dispone de datos de parametros ni licencia de los modelos comparables mas alla de lo indicado.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios de red exige liberar el codigo fuente derivado bajo la misma licencia, lo que supone una restriccion severa para integracion en producto propietario. Ademas, hereda las condiciones de Ultralytics YOLOv8.
- Metricas no verificadas: el model-index marca `verified: false` en todos los resultados; las cifras proceden del autor y no han sido auditadas de forma independiente.
- Rendimiento muy desigual por clase: Car alcanza 90,65 % de mAP@50, mientras que Person_sitting se queda en 5,38 % y Misc en 9,34 %. No es fiable para clases minoritarias.
- Recall bajo (39,86 %): con el umbral de evaluacion empleado se pierden mas de la mitad de los objetos reales, lo que es critico en aplicaciones de seguridad (peatones, ciclistas).
- Sesgos de dominio: entrenado exclusivamente con KITTI, cuyas imagenes provienen de un entorno geografico y de sensores concretos (camara del vehiculo de adquisicion); el rendimiento puede degradarse en otras ciudades, condiciones meteorologicas o camaras.
- Riesgo de falsos negativos y alucinacion de detecciones en escenas con oclusiones, poca luz o clases no representadas en el dataset.
- Sin capacidades de lenguaje ni multilingues: no admite prompts en texto ni razonamiento; cualquier descripcion semantica debe anadirse con un modulo externo.
- Ausencia de informacion sobre cuantizacion validada, latencia y formatos de exportacion probados para este checkpoint concreto; conviene medir en el hardware objetivo antes de desplegar.
- Fecha de creacion del repo poco habitual (2026-09-24) y muy pocas descargas (46): senal de un proyecto reciente o de baja adopcion, con escaso soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov8m
- Repositorio DetectionBench (codigo y evaluacion): https://github.com/dronefreak/DetectionBench
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Demo en video (poster): https://huggingface.co/dronefreak/kitti-yolov8m/resolve/main/assets/demo_banner_poster.jpg
- Demo en video (mp4): https://huggingface.co/dronefreak/kitti-yolov8m/resolve/main/assets/demo_banner.mp4
