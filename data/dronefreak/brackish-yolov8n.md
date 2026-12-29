# dronefreak/brackish-yolov8n

## Resumen

brackish-yolov8n es un detector de objetos YOLOv8n (la variante nano de Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos Brackish Underwater, un corpus de video submarino con visibilidad variable grabado en aguas salobres del Limfjord (Dinamarca). El modelo resuelve la tarea de deteccion de fauna marina en imagenes subacuaticas, identificando seis clases: crab, fish, jellyfish, shrimp, small_fish y starfish.

Se trata de una red de deteccion de una sola etapa con unos 3,2 millones de parametros (3.022.418 en los metadatos del Hub) y un coste computacional de 8,7 GFLOPs a 640 px. Su relevancia practica radica en la combi­nacion de precision muy alta en el dominio de prueba (mAP@50 del 98,41 % y mAP@50-95 del 83,01 %) con una latencia de red de 0,44 ms en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo hace apto para inferencia en tiempo real en sistemas embebidos o flotas de camaras submarinas. Es un ejemplo de modelo especializado y pequeno, distribuido en safetensors/checkpoint de Ultralytics, con licencia AGPL-3.0.

El proyecto forma parte del zoo de modelos Brackish de DetectionBench, donde se comparan distintas familias de YOLO bajo una misma receta de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de una etapa, backbone y cabeza de Ultralytics YOLOv8) |
| Parametros totales | 3.022.418 (~3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje; entrada de 640 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch; exportable a TensorRT bf16 segun la model card) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidad de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y checkpoint de Ultralytics (`best.pt`); PyTorch |

## Arquitectura y entrenamiento

El modelo es un YOLOv8 nano, una red neuronal convolucional de deteccion en una etapa con backbone CSP y cabeza de deteccion sin ancla (anchor-free) segun el diseno de Ultralytics YOLOv8. No incorpora modulos de atencion ni componentes multimodales; trabaja sobre imagenes redimensionadas a 640 px y devuelve cajas y clases tras aplicar NMS.

El ajuste fino se realizo con la receta de DetectionBench durante 500 epocas, con paciencia de 100, tamano de lote 32, resolucion de 640 px, tasa de aprendizaje de 0,001 y semilla 0. El conjunto de datos Brackish Underwater contiene seis clases con fuerte desbalance: `crab` (34,6 %) y `small_fish` (30,4 %) suman cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son minoritarias. Aproximadamente el 15 % de las imagenes no tienen objetos anotados (marcos solo de fondo, parte del diseno de visibilidad variable del dataset). Las metricas se evaluaron con el comando `val` de Ultralytics a 640 px (conf 0,001, IoU 0,7), con precision y recall tomadas en el umbral de mejor F1. La latencia se midio en un motor TensorRT bf16 sobre RTX 4070 SUPER, lote 1, solo red (sin NMS), y la exactitud se midio en PyTorch, no sobre el motor bf16.

No se documenta en la informacion disponible el numero de tokens ni el uso de tecnicas como RLHF o DPO, ya que se trata de un modelo de vision supervisado clasico.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas de aguas salobres.
- Clasificacion en seis categorias: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Salida de cajas delimitadoras con puntuacion de confianza y clase, lista para post-procesado con NMS.
- Inferencia en tiempo real (0,44 ms de red en TensorRT bf16 a 640 px).
- Integracion directa con el ecosistema Ultralytics (API `YOLO`, `predict`, `val`, exportacion a TensorRT/ONNX y otros formatos segun la libreria).
- Capacidad de trabajar con imagenes 1920x1080 redimensionadas a 640 px (las imagenes del dataset ya vienen a 1920x1080 tras la exportacion de Roboflow).
- Soporte de processamiento por lotes y despliegue en pipelines de vision por computador.
- No dispone de capacidades de lenguaje, tool calling, agentes, vision multimodal generativa ni audio.

## Casos de uso

- Monitorizacion de fauna marina en tiempo real: el modelo puede procesar el flujo de una camara submarina fija y contar detecciones de peces, cangrejos o medusas a decenas de FPS, gracias a su baja latencia y a su precision del 99,51 % en el dominio de prueba.
- Sistemas de alerta temprana para acuicultura: deteccion de presencia de depredadores o de especies no deseadas en estanques y jaulas de aguas salobres, integrando el modelo con un sistema de alarma cuando la confianza supera un umbral configurable.
- Seguimiento de biodiversidad en estudios ecologicos: extraccion automatica de recuentos y distribucion de especies a partir de grabaciones de camaras fijas, con la ventaja de disponer de metricas por clase (por ejemplo, mAP@50-95 del 99,16 % en `starfish`).
- Procesamiento por lotes de archivos de video: pipeline offline que recorre horas de grabacion y genera un inventario de detecciones por fotograma para informes de investigacion.
- Despliegue en dispositivos de borde: al tratarse de un modelo de 3,2 M de parametros, es viable ejecutarlo en Jetson u otras GPU de bajo consumo embarcadas en vehiculos submarinos no tripulados.
- Prototipado rapido de pipelines de vision: como base del zoo DetectionBench, sirve para comparar contra YOLO11n, YOLO26n y variantes, y para validar la cadena de exportacion TensorRT/ONNX antes de escalar a modelos mayores.
- Deteccion de especies de tamano pequeno bajo visibilidad variable: el modelo mantiene un mAP@50 del 97,88 % en `small_fish`, util en escenarios con particulas en suspension y baja visibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el test split de Brackish Underwater, a 640 px con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall en el umbral de mejor F1. Exactitud medida en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 98,41 % |
| mAP@50-95 | 83,01 % |
| Precision | 99,51 % |
| Recall | 96,95 % |
| Parametros | 3,2 M |
| FLOPs | 8,7 GFLOPs @ 640 px |
| Latencia | 0,44 ms (2271 FPS), TensorRT bf16, lote 1, RTX 4070 SUPER, sin NMS |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crab | 99,5 | 90,88 |
| fish | 99,48 | 88,06 |
| jellyfish | 94,6 | 69,79 |
| shrimp | 99,5 | 77,75 |
| small_fish | 97,88 | 72,42 |
| starfish | 99,5 | 99,16 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3,2 M de parametros y 8,7 GFLOPs por imagen a 640 px, el consumo de memoria es muy bajo; cabe holgadamente en cualquier GPU con 4 GB o mas (no se ofrece una cifra oficial de VRAM).
- GPU recomendadas: RTX 4070 SUPER para la latencia declarada (0,44 ms en TensorRT bf16); funciona bien en cualquier GPU NVIDIA moderna desde una GTX 1650 o superior en practicas habituales del ecosistema YOLO, aunque el autor no documenta estas configuraciones.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 4 GB de VRAM; el punto de referencia del autor es una RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a TensorRT (bf16 es la configuracion medida por el autor) y, por tanto, a otros formatos que soporte Ultralytics (ONNX, etc.). No hay datos sobre despliegue en llama.cpp, Ollama o TGI, que no aplican a un detector YOLO.
- Latencia y throughput estimados: 0,44 ms por imagen (2271 FPS) en TensorRT bf16, lote 1, RTX 4070 SUPER, solo red, sin NMS. No se publican mediciones en otras GPU ni con NMS incluido.

## Comparativa con modelos similares

El propio autor publica un zoo bajo la misma receta (test split de Brackish Underwater). Los datos de latencia son TensorRT bf16, lote 1, RTX 4070 SUPER, 640 px, solo red, sin NMS.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |

Respecto a modelos del mismo tamano (YOLO11n y YOLO26n), YOLOv8n presenta la mejor precision (99,51 %) y la menor latencia (0,44 ms), pero menor mAP@50 y mAP@50-95. Respecto a modelos mayores, YOLOv8s y YOLOv8m lo superan en mAP a costa de mayor latencia y numero de parametros. Licencias: no se documentan en la informacion proporcionada las licencias concretas de las otras variantes del zoo; este modelo se distribuye bajo AGPL-3.0. En terminos de disponibilidad, todas las filas corresponden a modelos compartidos por el autor en el zoo Brackish.

## Limitaciones y advertencias

- El modelo se entrenó en un unico emplazamiento con una sola camara fija, situada a 9 metros de profundidad bajo el puente del Limfjord (Dinamarca); la generalizacion a otras camaras, ubicaciones o tipos de agua (marina o dulce) no se ha probado.
- Fuerte desequilibrio de clases: `crab` (34,6 %) y `small_fish` (30,4 %) dominan las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son minoritarias; la exactitud en las clases minoritarias se mide sobre pocos ejemplos.
- Alrededor del 15 % de las imagenes no contienen objetos anotados (marcos solo de fondo por diseno del dataset), lo que puede afectar a la calibracion de falsos positivos.
- Los resultados de exactitud se midieron en PyTorch y no en el motor TensorRT bf16 sobre el que se reporta la latencia.
- Precision y recall se reportan en el umbral de mejor F1, por lo que no corresponden a una configuracion de umbral fija de produccion.
- El dataset original es CC BY-SA 4.0; el modelo derivado se publica con licencia AGPL-3.0, que exige compartir modificaciones y puede no ser compatible con ciertos usos comerciales cerrados.
- La procedencia del dataset es en dos saltos (exportacion de terceros via Roboflow), no tomada directamente de la publicacion original anotada.
- La latencia reportada no incluye el coste de NMS, que hay que anadir en despliegue real.
- No hay resultados publicados de benchmarks fuera del dominio Brackish, por lo que el rendimiento en otros escenarios de vision subacuatica es desconocido.
- Riesgo de alucinacion no aplicable en el sentido habitual: se trata de un detector de objetos, cuyos errores se manifiestan como detecciones falsas o perdidas, especialmente en clases minoritarias y con baja visibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8n
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Codigo de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Modelo base Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics (Ultralytics/YOLOv8)
- Publicacion original del dataset Brackish (CVPR Workshops 2019): Pedersen et al., "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility"
- No se han encontrado otros enlaces (papers, demos o blogs) en la informacion proporcionada.
