# dronefreak/gwhd-rfdetr-nano

## Resumen
gwhd-rfdetr-nano es un modelo de deteccion de objetos afinado por el usuario dronefreak sobre la arquitectura RF-DETR Nano de Roboflow, especializado en la localizacion de espigas de trigo (clase unica `wheat_head`) en imagenes de campo del Global Wheat Head Dataset (GWHD). Resuelve un problema de deteccion densa en agricultura de precision: identificar y contar espigas en fotografias RGB de alta resolucion tomadas en condiciones de campo muy heterogeneas.

El modelo parte de los pesos preentrenados de `Roboflow/rf-detr-nano` (familia DETR con emparejamiento bipartito, sin NMS) y se ha entrenado con el recipe de DetectionBench. Tiene 30,5 M de parametros, funciona a 384 px de entrada y reporta 1,21 ms de latencia por imagen (829 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo hace apto para inferencia en tiempo real o procesado masivo de vuelos de dron.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, peso reducido (repositorio de 0,2 GB) y receta reproducible mediante el proyecto DetectionBench, que compara de forma homogenea varias familias de detectores (YOLO y RF-DETR) sobre el mismo split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (transformer DETR, emparejamiento bipartito, sin NMS) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 384 px) |
| Tipos de cuantizacion | no disponible como lista oficial; se reporta inferencia en bf16 con TensorRT |
| Idiomas soportados | no disponibles (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo) y `checkpoint_best_total.pth` (PyTorch) para la libreria rfdetr |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de RF-DETR Nano, un detector basado en transformer con emparejamiento bipartito entre predicciones y anotaciones reales, lo que elimina la necesidad de NMS en posproceso. La entrada se procesa a 384 px y la salida es una unica clase, `wheat_head`. El checkpoint distribuido para inference es `checkpoint_best_total.pth` y se carga a traves de `rfdetr.RFDETRNano`.

El entrenamiento se realizo con la receta de DetectionBench: 500 epocas planificadas, detenidas en la 110 con paciencia 100, batch de 7, resolucion de 384 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset es GWHD (`dronefreak/GWHD`), una coleccion de imagenes de campo de varios paises e instituciones con genotipos, estadios de crecimiento y condiciones de captura diversos. La anotacion es extremadamente densa: una media de unas 45 espigas por imagen, con hasta 129 en una sola imagen, y cerca del 54 % de las cajas ocupan menos del 0,5 % del area de la imagen. Aproximadamente el 1,4 % del split de entrenamiento contiene imagenes sin espigas con ground truth vacio. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, dado que no aplican a un detector de objetos.

## Capacidades
- Deteccion de objetos de clase unica: localiza y delimita espigas de trigo (`wheat_head`) con cajas delimitadoras.
- Deteccion densa: maneja escenas con decenas de objetos muy pequenos, solapados y ocluidos.
- Inferencia muy rapida: 1,21 ms por imagen (829 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS.
- Salida compatible con la API de la libreria `rfdetr` (`model.predict("image.jpg", threshold=0.25)`).
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision generativa, audio ni modo de pensamiento.
- Capacidades multilingues no disponibles: el modelo no procesa lenguaje.

## Casos de uso
- Recuento de espigas en vuelos de dron: procesar lotes de imagenes RGB capturadas por UAV para estimar densidad de espigas por parcela, aprovechando los 829 FPS reportados para cubrir miles de fotogramas en minutos.
- Fenotipado de alto rendimiento en mejora vegetal: cuantificar el numero de espigas por imagen como proxy de rendimiento en ensayos con cientos de lineas y genotipos distintos.
- Monitorizacion de parcelas comerciales: integrar el modelo en un pipeline de captura periodica con camara o dron para seguir la evolucion de la densidad de espigas a lo largo de la campana.
- Preprocesado para segmentacion y conteo fino: servir las detecciones como regiones de interes para un segundo modelo que estime tamano, color o estado de maduracion de cada espiga.
- Experimentacion academica reproducible: usar el checkpoint y la receta de DetectionBench como linea base sobre GWHD para comparar nuevas arquitecturas o estrategias de aumento de datos.
- Evaluacion comparativa de detectores en produccion: emplear la tabla del zoo de GWHD (YOLO11x, YOLO26, YOLOv8, RF-DETR Small/Medium) para decidir el equilibrio latencia/precision antes de desplegar un detector de trigo.
- Prototipado en dispositivos con recursos limitados: con 30,5 M de parametros y 0,2 GB de repositorio, el modelo cabe en GPUs de gama media o en Jetson para pruebas de campo.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados, `verified: false`) sobre el split de test de `dronefreak/GWHD`, a 384 px y con la implementacion de mAP de Supervision:

| Metrica | Valor |
|---|---:|
| mAP@50 (test split) | 53,82 |
| mAP@50-95 (test split) | 19,65 |
| Precision (test split) | 72,52 |
| Recall (test split) | 53,64 |
| Parametros | 30,5 M |
| FLOPs | no disponible |
| Latencia | 1,21 ms (829 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo GWHD del autor (misma receta y mismo split; la precision y el recall siguen la convencion de mejor F1 de cada framework; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | 4,32 |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | 1,73 |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | 0,86 |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | 1,94 |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | 0,80 |
| RF-DETR Medium | 67,1 | 27,11 | 78,6 | 65,66 | 2,22 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,3 | 0,44 |
| RF-DETR Small | 64,51 | 26,12 | 77,6 | 63,61 | 1,63 |
| **RF-DETR Nano (este modelo)** | **53,82** | **19,65** | **72,52** | **53,64** | **1,21** |

Notas de la tabla: la latencia de los YOLO se mide a 640 px y la de RF-DETR Nano/Small/Medium a 384/512/576 px; no se incluye el NMS de YOLOv8 y YOLO11. La exactitud se midio en PyTorch y no sobre el motor bf16. Precision y recall se reportan en la confianza que maximiza F1 (IoU 0,5).

Resultados por pais (mismo modelo y split, segun `domain_metadata.json`):

| Pais | mAP@50 | mAP@50-95 | Imagenes de test |
|---|---:|---:|---:|
| Australia | 35,4 | 10,86 | 281 |
| China | 79,78 | 33,58 | 200 |
| Japon | 61,07 | 30,42 | 60 |
| Mexico | 54,51 | 19,27 | 205 |
| Sudan | 61,42 | 24,15 | 30 |
| EE. UU. | 58,7 | 20,9 | 605 |

## Requisitos de hardware
- VRAM: no disponible de forma explicita en la informacion proporcionada. Con 30,5 M de parametros y entradas de 384 px, la huella de inferencia es pequena y cabe con holgura en cualquier GPU de consumo actual; el autor no publica medidas de VRAM.
- GPU recomendadas: el dato de latencia publicado corresponde a una RTX 4070 SUPER con TensorRT bf16, batch 1. Por tamano, cualquier GPU NVIDIA consumer de gama media (RTX 3060 en adelante) o una Jetson Orin es candidata razonable, aunque no hay cifras oficiales para esas plataformas.
- Cabe en GPU de consumo: si; el repositorio completo ocupa 0,2 GB y el modelo tiene 30,5 M de parametros.
- Opciones de despliegue: libreria `rfdetr` con pesos `checkpoint_best_total.pth` en PyTorch o exportados a TensorRT (la latencia reportada es sobre TensorRT bf16). No hay datos en la informacion disponible sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no son frameworks aplicables a un detector de objetos.
- Latencia y throughput: 1,21 ms por imagen, 829 FPS, TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS). Para comparar, YOLO26s reporta 0,86 ms y RF-DETR Small 1,63 ms en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@50 (GWHD) | mAP@50-95 (GWHD) | Licencia | Libreria |
|---|---|---|---:|---:|---|---|
| RF-DETR Nano (este modelo) | 30,5 M | 384 px | 53,82 | 19,65 | Apache 2.0 | rfdetr |
| RF-DETR Small | no disponible | 512 px | 64,51 | 26,12 | no disponible | rfdetr |
| RF-DETR Medium | no disponible | 576 px | 67,1 | 27,11 | no disponible | rfdetr |
| YOLOv8n | no disponible | 640 px | 66,19 | 28,21 | no disponible | ultralytics |
| YOLO26s | no disponible | 640 px | 70,49 | 31,39 | no disponible | ultralytics |
| YOLO11x | no disponible | 640 px | 74,25 | 34,92 | no disponible | ultralytics |

Lectura: RF-DETR Nano es la opcion mas ligera del zoo en mAP, pero tambien la mas rapida de la familia RF-DETR y con la latencia mas baja de las variantes de esa familia. Frente a YOLOv8n, pierde unos 12 puntos de mAP@50 a cambio de no necesitar NMS y de una latencia de 1,21 ms frente a 0,44 ms. Los YOLO dominan en precision bruta, mientras que los RF-DETR ofrecen un pipeline de posproceso mas simple.

## Limitaciones y advertencias
- Clase unica: solo detecta `wheat_head`; no discrimina variedades, estados fenologicos ni otras especies.
- Rendimiento muy desigual por pais: Australia cae a 35,4 de mAP@50 y 10,86 de mAP@50-95, frente a los 79,78 de mAP@50 de China. La generalizacion a condiciones, genotipos o camaras no representadas en el mix de entrenamiento no esta probada.
- Precision y recall moderados: 72,52 y 53,64, con recall bajo en escenas muy densas; puede perder espigas pequenas o solapadas.
- Salida a 384 px: las espigas ocupan menos del 0,5 % del area en el 54 % de las cajas, por lo que la informacion disponible a esta resolucion puede ser insuficiente en parcelas con cabezas muy pequenas.
- Ground truth con imagenes vacias: el 1,4 % del entrenamiento contiene imagenes sin espigas con cajas vacias, lo que puede favorecer falsos negativos en escenas con muy poca presencia.
- Metrica no verificada: los resultados del model-index tienen `verified: false` y se midieron en PyTorch, no sobre el motor bf16 usado en la latencia.
- Licencia Apache 2.0 para los pesos, sin restriccion comercial conocida. El dataset GWHD se distribuye bajo CC BY 4.0, que tambien permite uso comercial con atribucion.
- No hay datos de sesgo etnico, linguistico o sociotecnico porque el modelo no procesa texto ni personas.
- Alucinacion: no aplica en el sentido generativo, pero si existe riesgo de detecciones espurias en texturas de campo similares al trigo; ajustar el umbral (`threshold=0.25` en el ejemplo) segun el escenario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-nano
- Dataset GWHD en Hugging Face: https://huggingface.co/datasets/dronefreak/GWHD
- Repositorio DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper GWHD 2021 (Plant Phenomics): https://doi.org/10.34133/2021/9846158
- Paper GWHD 2020 (referencia bibliografica citada en el modelo): no disponible como enlace directo en la informacion proporcionada
- arXiv 2511.09554: https://arxiv.org/abs/2511.09554
- arXiv 2304.07193: https://arxiv.org/abs/2304.07193
