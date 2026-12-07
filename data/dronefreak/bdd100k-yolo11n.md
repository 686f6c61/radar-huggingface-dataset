# dronefreak/bdd100k-yolo11n

## Resumen

dronefreak/bdd100k-yolo11n es un detector de objetos YOLO11n afinado sobre el conjunto de datos BDD100K (Berkeley DeepDrive), orientado a escenas de conduccion autonoma. Lo desarrolla el autor independiente dronefreak como parte de DetectionBench, un marco de trabajo para comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas sobre multiples conjuntos de datos del mundo real. El modelo parte de los pesos Ultralytics/YOLO11 y se especializa en las clases tipicas de trafico: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta y semaforo.

Se trata de un modelo de vision por computador puramente convolucional (familia YOLO11), no de un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido de los LLM. Su interes actual radica en que ofrece un punto de referencia reproducible y ligero (2,6 millones de parametros, 6,6 GFLOPs a 640 px) para tareas de deteccion en tiempo real sobre hardware modesto, dentro de un ecosistema de benchmarking transparente que publica resultados de toda una familia de detectores bajo las mismas condiciones.

La relevancia practica del checkpoint esta en su tamano minimo y su integracion directa con la libreria Ultralytics, lo que permite desplegarlo en dispositivos de borde y vehiculos embebidos. Ahora bien, sus metricas absolutas son modestas (mAP@50 de 51,63 % en el split de test de BDD100K) y su licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (red convolucional de deteccion en una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2.607.166 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo publica best.pt; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, best.pt); repo con safetensors como tag de libreria |

## Arquitectura y entrenamiento

YOLO11n es un detector de objetos de una sola etapa con arquitectura convolucional, backbone con bloques C3k2 y cuello de agregacion de caracteristicas, que predice cajas y clases directamente en una pasada. El modelo base es Ultralytics/YOLO11 y este checkpoint es un ajuste fino (finetune) sobre el conjunto BDD100K, con 2,6 M de parametros y 6,6 GFLOPs a resolucion de 640 px. La tarea es deteccion de objetos con las clases del benchmark de conduccion.

El entrenamiento y la evaluacion se enmarcan en DetectionBench, que impone una receta de entrenamiento y un pipeline de evaluacion estandarizados (herramienta detectionbench-evaluate) para que los resultados sean comparables entre detectores. No se detalla en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si hubo aumento de datos o tecnicas de destilacion. No se documentan innovaciones tecnicas adicionales mas alla de las propias de la familia YOLO11.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: persona, rider, coche, camion, autobus, tren, moto, bicicleta y semaforo.
- Inferencia en una sola pasada, adecuada para tiempo real en hardware de gama baja.
- Integracion nativa con la libreria Ultralytics (carga via YOLO(), predict, show).
- Salida de cajas delimitadoras con clase y puntuacion de confianza.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues ni modo de razonamiento (thinking mode); no procesa texto.
- No incluye vision-lenguaje, audio ni otras modalidades mas alla de la deteccion visual.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas de asistencia a la conduccion: el modelo identifica coches, camiones, autobuses y personas en imagenes de camara frontal, con un coste computacional de 6,6 GFLOPs que permite ejecucion en tiempo real en unidades de a bordo.
- Monitorizacion de trafico en camaras urbanas: al estar afinado sobre BDD100K, reconoce las clases tipicas de escenas viales y puede desplegarse en servidores de borde para contar flujos de vehiculos y peatones.
- Deteccion de semaforos para planificacion de trayectorias: la clase traffic light alcanza un mAP@50 de 64,21 %, util para modulos que necesitan localizar semaforos antes de clasificar su estado.
- Prototipado rapido y docencia: su tamano de 2,6 M de parametros y su integracion con Ultralytics lo hacen idoneo para experimentos de vision en entornos con recursos limitados.
- Benchmarking reproducible: sirve como linea base ligera dentro de DetectionBench para comparar recetas de entrenamiento y evaluacion entre detectores bajo condiciones identicas.
- Sistemas de alerta en flotas: deteccion de peatones y ciclistas en imagenes grabadas para analisis posterior de seguridad vial, con la ventaja de un modelo pequeno facil de empaquetar.
- Pruebas de concepto en dispositivos de borde: al caber en GPUs de consumo e incluso en aceleradores embebidos, permite validar pipelines de deteccion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K, usando el pipeline de evaluacion de DetectionBench. No verificados de forma independiente.

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 51,63 |
| mAP@50-95 | 29,06 |
| Precision | 71,68 |
| Recall | 46,34 |
| F1 | 56,29 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 60,53 | 30,32 |
| rider | 40,86 | 20,37 |
| car | 79,28 | 49,08 |
| truck | 61,50 | 44,39 |
| bus | 59,73 | 46,07 |
| train | 0,00 | 0,00 |
| motor | 41,01 | 19,35 |
| bike | 42,01 | 20,75 |
| traffic light | 64,21 | 24,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,6 M de parametros el modelo ocupa pocos megabytes en memoria y puede ejecutarse en GPUs con 2-4 GB de VRAM o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; para maxima latencia, RTX 4090, A100 o H100, aunque el modelo esta pensado para hardware modesto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y en muchas integradas.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT o formatos embebidos segun la libreria Ultralytics; no se documentan integraciones con vLLM, llama.cpp ni Ollama (no aplican a vision).
- Latencia y throughput: no disponibles en la informacion proporcionada; los 6,6 GFLOPs a 640 px sugieren inferencia en tiempo real en GPU de gama media, pero no se aportan cifras medidas.

## Comparativa con modelos similares

Comparativa con otros detectores evaluados en BDD100K dentro del mismo zoo de DetectionBench (mAP@50 / mAP@50-95, %):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n (este modelo) | 51,63 | 29,06 | 71,68 | 46,34 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |

Frente a YOLOv8n, el rendimiento es practicamente identico (51,63 frente a 51,67 en mAP@50). Los modelos de mayor tamano (YOLO11s, YOLO11m) superan claramente al nano a cambio de mas parametros y computo. RF-DETR Nano ofrece mejor mAP@50 y recall con una arquitectura distinta. La licencia AGPL-3.0 es comun a la familia Ultralytics; no se dispone de datos de licencia de los comparadores en la informacion proporcionada.

## Limitaciones y advertencias

- La clase train obtiene 0,0 de mAP en el split de test, por lo que el modelo no detecta trenes de forma fiable.
- Recall bajo (46,34 %): se pierden aproximadamente la mitad de los objetos reales, lo que limita su uso en aplicaciones de seguridad critica.
- mAP@50-95 de 29,06 %: la localizacion precisa de cajas es debil, especialmente en clases pequenas como rider, motor y bike.
- Riesgo de falsos negativos y positivos en condiciones de iluminacion, clima o angulos no representados en BDD100K; no se documentan analisis de robustez.
- Sesgos potenciales derivados de la composicion del dataset BDD100K (escenas de conduccion de determinadas regiones y condiciones), no cuantificados en la informacion disponible.
- Licencia AGPL-3.0: el uso comercial requiere cumplir obligaciones copyleft, incluida la publicacion del codigo fuente de obras derivadas que se distribuyan o se ofrezcan como servicio en red; conviene revisar con asesoria legal antes de produccion.
- Resultados declarados por el autor y marcados como no verificados; no hay validacion independiente.
- No apto para tareas de lenguaje, razonamiento o agentes: es exclusivamente un detector de objetos.
- El repo no documenta variantes cuantizadas ni pesos en formato GGUF/ONNX listos para usar; habria que exportarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia (arxiv:2410.17725): https://arxiv.org/abs/2410.17725
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
