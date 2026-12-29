# dronefreak/hituav-yolo11x

## Resumen
dronefreak/hituav-yolo11x es un modelo de deteccion de objetos basado en YOLO11x, la variante extra grande de la familia YOLO11 de Ultralytics, ajustado mediante fine-tuning sobre el conjunto de datos HIT-UAV (imagenes termicas infrarrojas capturadas desde drones a alta altitud). Lo publica el usuario dronefreak en Hugging Face como parte de un zoo de modelos de deteccion aereo evaluados con la receta DetectionBench.

El modelo resuelve la deteccion de personas y vehiculos en imagenes termicas infrarrojas tomadas por UAV a distancias de 60-130 metros, donde los objetos tienen un tamano mediano de unos 20 pixeles. Con 57 millones de parametros y una ventana de 640 pixeles, es relevante para aplicaciones de vigilancia aerea, busqueda y rescate, y analisis de trafico nocturno, donde la imagen visible (RGB) no es utilizable.

La ficha se completa con las metricas declaradas por el autor (mAP@50 de 86,85 % y mAP@50-95 de 58,34 % en el split de test), los datos de entrenamiento y las advertencias sobre el conjunto de datos y la licencia AGPL-3.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector de objetos de una etapa basado en CNN, libreria Ultralytics) |
| Parametros totales | 56.971.900 (57,0 M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada de 640 px |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors/`best.pt` sin cuantizar; se cita inferencia TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (el quick start carga `best.pt` con Ultralytics; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento
Se trata de un detector YOLO11x, la version de mayor capacidad de la familia YOLO11 de Ultralytics. La arquitectura es un detector de una etapa con backbone y cuello convolucionales y cabecera de deteccion; segun la model card, el modelo tiene 57,0 M de parametros y 196,0 GFLOPs a 640 px (el dato aparece como "196.0B @ 640 px" en la tabla, probablemente GFLOPs). El modelo base es `Ultralytics/YOLO11` y este checkpoA es un fine-tune sobre el dataset HIT-UAV.

El entrenamiento se realizo con la receta DetectionBench: 150 epocas con parada temprana en la 94, paciencia 30, batch 16, resolucion 640 px, optimizador SGD con learning rate 0,01 y semilla 0. El conjunto HIT-UAV contiene imagenes termicas infrarrojas tomadas por UAV a 60-130 m con cuatro clases (Person, Car, Bicycle, OtherVehicle). No se menciona el numero de tokens (no aplica), ni el uso de RLHF/DPO (no aplica a un detector). No se han documentado innovaciones tecnicas adicionales mas alla del propio fine-tuning y la receta de evaluacion.

## Capacidades
- Deteccion de objetos en imagenes termicas infrarrojas: personas, coches, bicicletas y otros vehiculos.
- Deteccion en imagenes aereas de alta altitud con objetos pequenos (mediana de ~20 px).
- Inferencia en tiempo real: 4,36 ms por imagen (229 FPS) con TensorRT bf16 en una RTX 4070 SUPER, sin NMS.
- Integracion sencilla con la libreria Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas (es un modelo de vision puro).
- No se ha probado en imagenes RGB ni en otras camaras termicas distintas a las de HIT-UAV.
- Capacidades multilingues: no aplica.

## Casos de uso
- Vigilancia perimetral nocturna: el modelo detecta personas y vehiculos en imagenes termicas donde las camaras RGB fallan por falta de luz, gracias a su entrenamiento especifico en el dominio infrarrojo.
- Busqueda y rescate con drones: la deteccion de personas a 60-130 m de altitud y con objetos de ~20 px permite localizar objetivos humanos en terreno abierto durante operaciones de emergencia.
- Monitorizacion de trafico aereo no tripulado: la clase Car con mAP@50 de 97,15 % lo hace adecuado para contar y seguir vehiculos en carreteras desde un UAV.
- Analisis de imagenes termicas en inspeccion industrial: puede emplearse para localizar vehiculos y personas en zonas industriales en condiciones de baja visibilidad.
- Integracion en pipelines de vision en tiempo real: sus 229 FPS en RTX 4070 SUPER permiten procesar video de drones en directo con baja latencia.
- Investigacion academica en deteccion aerea: sirve como baseline reproducible con receta DetectionBench y evaluacion en el split oficial de HIT-UAV.
- Sistemas de alerta temprana en fronteras o instalaciones criticas: combinado con otras fuentes, ayuda a detectar intrusiones nocturnas mediante termografia.

## Benchmarks y rendimiento
Resultados declarados por el autor en el split de test de HIT-UAV (640 px, Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 86,85 % |
| mAP@50-95 | 58,34 % |
| Precision | 90,76 % |
| Recall | 84,32 % |
| Parametros | 57,0 M |
| FLOPs | 196,0 (GFLOPs a 640 px) |
| Latencia | 4,36 ms (229 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Person | 93,27 | 51,83 |
| Car | 97,15 | 73,65 |
| Bicycle | 90,16 | 57,9 |
| OtherVehicle | 66,81 | 49,98 |

Comparativa dentro del zoo HIT-UAV del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,70 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,50 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| **YOLO11x** | **86,85** | **58,34** | **90,76** | **84,32** | **4,36** |
| YOLOv8m | 86,55 | 57,38 | 90,20 | 86,22 | 1,94 |
| YOLO11n | 86,40 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO y RF-DETR Nano/Small/Medium a 640 px y RF-DETR Large a 704 px. La NMS de los modelos YOLO no esta incluida.

## Requisitos de hardware
- Inferencia con pesos en PyTorch/FP32: no disponible el dato exacto; por el tamano de 57 M de parametros, se espera un uso de VRAM de unos 0,5-1 GB, pero no esta documentado.
- La latencia publicada se midio con TensorRT bf16 en una NVIDIA RTX 4070 SUPER, batch 1: 4,36 ms (229 FPS) solo para la red, sin NMS.
- Cabe en GPUs de consumo: la medicion se realizo en una RTX 4070 SUPER; no se indican otras GPUs probadas.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...).predict`) y exportacion a TensorRT bf16 (usada en la medicion de latencia). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Throughput estimado: 229 FPS sin NMS en las condiciones indicadas; con NMS y pre/postprocesado completo el rendimiento real sera menor, pero no se proporciona el dato.

## Comparativa con modelos similares
Segun la tabla del zoo HIT-UAV del autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLO11x (este) | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 | AGPL-3.0 |
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 | no disponible en la informacion proporcionada |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 | no disponible en la informacion proporcionada |
| YOLO11n | 86,40 | 56,95 | 87,92 | 81,66 | 0,46 | AGPL-3.0 (familia YOLO11) |

YOLO26m y RF-DETR Large superan a YOLO11x en mAP y son mas rapidos, mientras que YOLO11n, mucho mas ligero (0,46 ms), se queda a 0,45 puntos de mAP@50 pero es 9 veces mas rapido. YOLO11x no es el mejor modelo del zoo en ninguna metrica de precision ni de latencia, a pesar de ser el de mayor numero de parametros. Los datos de parametros y contexto no estan disponibles para los modelos competidores en la informacion proporcionada, salvo los datos de latencia y mAP de la tabla. La disponibilidad de los modelos competidores se limita a su mencion en el zoo del autor; no se facilita su identificador de Hugging Face.

## Limitaciones y advertencias
- Dominio restringido: solo imagenes termicas infrarrojas tomadas por UAV a 60-130 m; no se ha probado en imagenes RGB ni en otras camaras termicas.
- El split oficial de HIT-UAV mezcla fotogramas del mismo vuelo en entrenamiento y test, por lo que se esperan puntuaciones mas bajas en vuelos nuevos.
- La clase OtherVehicle es muy rara (102 de 17.518 cajas en entrenamiento y 34 de 4.780 en test) pero supone una cuarta parte del mAP; las diferencias entre modelos pueden deberse solo a esta clase.
- Las metricas de benchmarks declaradas no estan verificadas (`verified: false` en el model-index).
- El video de demostracion usa dos clips publicados por los autores de HIT-UAV y algunos de sus fotogramas estan en el conjunto de entrenamiento, lo que puede sobrestimar la calidad percibida.
- Licencia AGPL-3.0: restricciones importantes para uso comercial en productos propietarios; el dataset HIT-UAV es CC BY 4.0 y requiere atribucion a los autores del dataset.
- No hay datos sobre sesgos de genero, raza o tipo de vehiculo, ni sobre el riesgo de alucinacion (no aplica a un detector).
- El modelo no tiene capacidades linguisticas ni de razonamiento; cualquier descripcion o decision a partir de las detecciones debe implementarse por separado.
- La latencia publicada excluye NMS y corresponde a una GPU concreta (RTX 4070 SUPER), por lo que no es directamente extrapolable a otros entornos.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/hituav-yolo11x
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Receta DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics/YOLO11 (modelo base): https://huggingface.co/Ultralytics/YOLO11
- Paper HIT-UAV: https://doi.org/10.1038/s41597-023-02066-6
- Analisis arquitectonico de YOLOv11: https://arxiv.org/abs/2410.17725
