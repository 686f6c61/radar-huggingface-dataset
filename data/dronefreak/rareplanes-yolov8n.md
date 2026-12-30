# dronefreak/rareplanes-yolov8n

## Resumen

`dronefreak/rareplanes-yolov8n` es un detalle fino de YOLOv8n, el detector de objetos de la familia Ultralytics en su variante "nano", entrenado para localizar aeronaves en imagenes de satelite. Lo publica el usuario `dronefreak` dentro de su receta reproducible DetectionBench, un zoo de modelos de deteccion aplicados al dataset RarePlanes (WorldView-3, RGB, 0,31-0,40 m por pixel). El problema que resuelve es concreto: detectar y clasificar aeronaves civiles y militares sobre teselas de 512x512 px en imagenes de teledeteccion.

El modelo tiene 3,02 millones de parametros, 8,7 GFLOPs a 640 px y una latencia de red de 0,44 ms en TensorRT bf16 sobre una RTX 4070 SUPER (sin NMS), lo que lo situa como referencia de coste minimo para barridos masivos de imagenes aereas. En el split de test de RarePlanes obtiene 65,56 mAP@50, 52,92 mAP@50-95, 81,76 % de precision y 59,17 % de recall. Es relevante ahora porque sirve como linea base ligera y abierta frente a los RF-DETR del mismo zoo, que alcanzan 85 mAP@50 a cambio de 2,3-3,0 ms de latencia.

La ficha corresponde a un repositorio recien creado (descargas y likes a cero) publicado bajo AGPL-3.0, con el peso `best.pt` almacenado en el repo y los resultados declarados por el autor, no verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector CNN one-stage, familia Ultralytics YOLOv8) |
| Parametros totales | 3.022.613 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px en evaluacion, entrenamiento sobre teselas de 512x512 px) |
| Tipos de cuantizacion | no disponible (la latencia publicada usa un motor TensorRT bf16, sin detalle de cuantizacion del checkpoint) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (el dataset RarePlanes es CC BY-SA 4.0) |
| Formato de pesos | PyTorch `best.pt` (Ultralytics); el repo declara la etiqueta `safetensors` en metadatos del Hub |

## Arquitectura y entrenamiento

YOLOv8n es el modelo mas pequeno de la familia YOLOv8: un detector one-stage de convoluciones con backbone y neck tipo PAN-FPN y cabeza de deteccion desacoplada (clasificacion y caja por separado) sin anclas. El checkpoint parte de `Ultralytics/YOLOv8` y se fine-tunea con la receta de DetectionBench: 150 epocas, batch 16, imagenes de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. Sobre el modelo de 3,2 M de parametros se declaran 8,7 GFLOPs a 640 px.

El dataset de entrenamiento es RarePlanes (`dronefreak/RarePlanes`), con teselas de satelite WorldView-3 en RGB a 0,31-0,40 m por pixel, y las particiones de train y test proceden de escenas distintas. El autor advierte de que `best.pt` contiene los pesos de la ultima epoca y no de una epoca seleccionada por validacion, porque el split de validacion solo tiene 5 cajas para tres clases militares juntas, lo que impide elegir un mejor epoch de forma fiable. No se documentan tecnicas de aumentado, decodificacion especulativa ni ajustes posteriores.

## Capacidades

- Deteccion de objetos y cajas delimitadoras de aeronaves en imagenes de teledeteccion optica.
- Clasificacion en siete categorias: Small, Medium y Large Civil Transport/Utility; Military Transport/Utility/AWAC; Military Bomber; Military Fighter/Interceptor/Attack; y Military Trainer.
- Rendimiento muy alto en aeronaves civiles: 95,65, 95,59 y 94,38 mAP@50 en las tres clases civiles.
- Inferencia en tiempo real sobre GPU: 0,44 ms a batch 1 en TensorRT bf16, equivalente a 2271 FPS de red (sin NMS).
- Compatibilidad directa con el ecosistema Ultralytics: `YOLO(...).predict()` y utilidades de validacion (`val`).
- No soporta tool calling, agentes, razonamiento multi-paso, lenguaje natural, audio ni vision general fuera del dominio aereo.
- No hay modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Barrido masivo de imagenes satelite en busca de aeronaves: el coste de 0,44 ms por imagen permite procesar millones de teselas en pocas horas, y es el caso de uso natural del modelo.
- Monitorizacion de aeropuertos y bases aereas en series temporales de WorldView-3: el modelo localiza aeronaves y distingue civiles de militares, por lo que sirve para detectar cambios en el recuento entre pasadas.
- Primera etapa de un pipeline en cascada: filtrado rapido de teselas candidatas que luego se vuelven a evaluar con RF-DETR Nano (84,96 mAP@50 en el mismo zoo) para reducir el coste total computacional.
- Investigacion en teledeteccion sobre RarePlanes: la receta DetectionBench y el split de test reproducibles permiten usarlo como linea base YOLOv8n en comparativas academicas (creditando el dataset con CC BY-SA 4.0).
- Analisis de flota en imagenes aereas para seguros o auditoria de activos: el high precision (81,76 %) reduce falsos positivos cuando el objetivo es contar aeronaves civiles estacionadas.
- Deteccion de objetivos raros en produccion: aunque el recall global es 59,17 %, la precision alta hace que, combinado con un umbral de confianza conservador, sea util en alertas human-in-the-loop.
- Prototipado en entornos con GPU de bajo presupuesto: al ocupar una fraccion minima de memoria, permite desplegar deteccion aerea junto a otros modelos en la misma tarjeta.

## Benchmarks y rendimiento

Resultados declarados por el autor (`model-index`, no verificados por terceros), split de test de RarePlanes a 640 px con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall en el mejor F1; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red sin NMS:

| Metrica | Valor |
|---|---:|
| mAP@50 | 65,56 % |
| mAP@50-95 | 52,92 % |
| Precision (best F1) | 81,76 % |
| Recall (best F1) | 59,17 % |
| Parametros | 3,2 M |
| FLOPs | 8,7 GFLOPs a 640 px |
| Latencia | 0,44 ms (2271 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 95,65 | 76,02 |
| Medium Civil Transport/Utility | 95,59 | 82,78 |
| Large Civil Transport/Utility | 94,38 | 82,44 |
| Military Transport/Utility/AWAC | 81,56 | 67,06 |
| Military Bomber | 0,82 | 0,29 |
| Military Fighter/Interceptor/Attack | 59,2 | 36,8 |
| Military Trainer | 31,74 | 25,03 |

## Requisitos de hardware

- VRAM de inferencia: no disponible en la model card; por tamano de checkpoint (3,02 M de parametros, repo de 0,0 GB) cabe de sobra en cualquier GPU consumer.
- GPU consumer: si; la medicaion de referencia se hizo con una RTX 4070 SUPER con TensorRT bf16, lo que deja margen de sobra en tarjetas como RTX 3060 en adelante. El entrenamiento a 640 px con batch 16 es tambien asequible en GPU de gama media.
- GPU de datacenter: no es necesaria; si se usa A100 o H100, el cuello de botella sera la lectura de imagenes y las operaciones de NMS, no la red.
- Opciones de despliegue: la libreria oficial es Ultralytics (PyTorch), con soporte de exportacion a TensorRT (bf16 en la medicion), ONNX y otros formatos de despliegue. La model card no documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia: 0,44 ms por imagen a 640 px, batch 1, en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS. Throughput de 2271 FPS de red. La precision fue medida en PyTorch, no sobre el motor bf16, por lo que puede haber diferencias numericicas al exportar.

## Comparativa con modelos similares

Todos los modelos de la fila pertenecen al zoo RarePlanes del mismo autor, con la misma receta y evaluacion; la latencia es TensorRT bf16, batch 1, RTX 4070 SUPER, y no incluye NMS en YOLO. "Common" es el mAP@50-95 sobre las 5 clases con mas de 100 cajas de test.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| **YOLOv8n (este modelo)** | **65,56** | **52,92** | **81,76** | **59,17** | **69,0** | **0,44** |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Lectura practica: YOLOv8n supera a YOLO11n en mAP@50 y mAP@50-95 con latencia practicamente identica, queda por debajo de YOLOv8s y de YOLO26n, y esta muy lejos de los RF-DETR en exactitud. En cambio, es el modelo mas rapido del zoo y el que menos precision pierde frente a los RF-DETR. Los RF-DETR Nano/Small/Medium se evaluaron a 640 px y RF-DETR Large a 704 px.

## Limitaciones y advertencias

- Clases militares raras: Bomber (4 cajas de test) y Trainer (10) obtienen 0,82 y 31,74 mAP@50. Cada una pesa un septimo del mAP global, de modo que la media queda muy sesgada por clases infrarepresentadas. En las cinco clases comunes el modelo obtiene 69,0 mAP@50-95.
- `best.pt` son los pesos de la ultima epoca, no de un mejor epoch seleccionado por validacion, porque el split de validacion solo contiene 5 cajas para tres clases militares combinadas.
- Dominio muy restringido: entrenado con teselas de satelite WorldView-3 de 512x512 px a 0,31-0,40 m/px. No se ha probado con fotos de dron ni con otras resoluciones; el uso fuera de ese regimen no esta respaldado por datos.
- Aeronaves cortadas en los bordes de la tesela no se detectan, por lo que el recuento de flotas puede subestimar el numero real y depende del particionado de la imagen.
- Recall moderado (59,17 %): se pierden detecciones. Precision relativamente alta (81,76 %) hace que el modelo tienda a ser conservador.
- Sesgo de dataset y de las clases: el dominio es RGB optico diurno de WorldView-3; las clases civiles dominan las cajas de test y las militares son minoritarias.
- Riesgo de alucinacion en el sentido de falsas detecciones: presente, y no cuantificado aparte de la precision reportada. La confusion entre clases militares (Bomber, Fighter, Trainer) es alta, como refleja la matriz de confusion publicada.
- Licencia AGPL-3.0 para el modelo, que obliga a liberar el codigo fuente de los servicios de red que lo utilicen. Ademas, el dataset RarePlanes es CC BY-SA 4.0, lo que exige creditar a los autores y compartir datos derivados bajo la misma licencia.
- La precision se midio en PyTorch y la latencia sobre un motor TensorRT bf16; no hay garantia de que la precision del motor bf16 coincida.
- Repositorio sin descargas ni likes (0 y 0) y creado el mismo dia de la consulta: sin evidencia externa de uso, mantenimiento ni de resultados verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-yolov8n
- Dataset RarePlanes: https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Codigo de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper RarePlanes (WACV 2021): doi 10.1109/WACV48630.2021.00025
- Demo banner (video y poster): https://huggingface.co/dronefreak/rareplanes-yolov8n/resolve/main/assets/demo_banner.mp4 y `assets/demo_banner_poster.jpg`
