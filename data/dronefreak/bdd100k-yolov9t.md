# dronefreak/bdd100k-yolov9t

## Resumen

YOLOv9t finetuneado sobre BDD100K es un detector de objetos de la familia YOLOv9, en su variante "tiny" (t), especializado en escenas de conduccion. Lo desarrolla el usuario dronefreak en el marco del proyecto DetectionBench, un framework para reproducir benchmarks de detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas entre modelos y datasets. El checkpoint parte de Ultralytics/YOLOv9 y se ha reentrenado sobre el dataset BDD100K, orientado a conduccion autonoma.

El modelo resuelve la deteccion de clases tipicas de escenas de trafico: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta y semaforo. Con solo 2.023.134 parametros y 8,5 GFLOPs a 640 px, es un detector extremadamente ligero pensado para inferencia en tiempo real y despliegue en dispositivos con recursos limitados. Su relevancia actual radica en que forma parte de un zoo comparativo publico y reproducible, lo que permite situarlo frente a alternativas como YOLOv8n, YOLOv10n, YOLO11n o RF-DETR Nano bajo la misma receta.

La ficha se basa en la model card del autor y en los resultados declarados en su model-index, que no estan verificados de forma independiente. La licencia AGPL-3.0 condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (variante tiny, t), red convolucional de deteccion en una etapa |
| Parametros totales | 2.023.134 (2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato de pesos PyTorch .pt; cuantizacion INT8/FP16 no documentada por el autor) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, `best.pt`); el repo declara safetensors en tags, pero el uso documentado es .pt |
| Framework | Ultralytics YOLO |
| FLOPs | 8,5 B a 640 px |
| Dataset de entrenamiento | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLOv9 |

## Arquitectura y entrenamiento

Se trata de un detector de objetos en una etapa basado en la arquitectura YOLOv9, en su variante tiny. YOLOv9 introduce el concepto de Programmable Gradient Information (PGI) y de Generalized Efficient Layer Aggregation Network (GELAN) para mitigar la perdida de informacion en redes profundas, aunque la model card no detalla que componentes concretos se conservan en esta variante t. El modelo es puramente convolucional y opera sobre imagenes, con un coste de 8,5 GFLOPs a resolucion de 640 px.

El entrenamiento consiste en un finetune del checkpoint Ultralytics/YOLOv9 sobre el dataset BDD100K, dentro de la receta estandar de DetectionBench, que unifica preprocesado, aumentos y metricas de evaluacion entre detectores. La model card no especifica el numero de imagenes de entrenamiento, el numero de epocas, la composicion exacta del split ni si se aplicaron tecnicas de destilado o regularizacion adicionales. Tampoco se documenta el uso de RLHF ni de tecnicas de alineacion, logicamente ajenas a un detector. La innovacion principal del proyecto no es arquitectonica, sino metodologica: la comparabilidad reproducible entre modelos bajo una misma receta y un mismo pipeline de evaluacion (`detectionbench-evaluate`).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en una sola pasada.
- Clases detectadas segun la evaluacion por clase: person, rider, car, truck, bus, train, motor, bike y traffic light.
- Inferencia en tiempo real gracias a su tamano reducido (2,1 M de parametros, 8,5 GFLOPs a 640 px).
- Integracion nativa con la libreria Ultralytics (`YOLO(weights).predict(...)`), con salida de cajas, clases y confianzas.
- Carga directa desde Hugging Face mediante `hf_hub_download`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de vision, no un modelo de lenguaje.
- No dispone de capacidades multilingues, vision-lenguaje, audio ni modo thinking.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS embebidos: el modelo cabe en dispositivos de baja potencia y ofrece inferencia en tiempo real, adecuado para alertas de colision o deteccion de peatones en el carril.
- Analisis de video de trafico en camaras urbanas: permite contar vehiculos por clase (coche, camion, autobus, moto) en secuencias de videovigilancia con recursos de computo minimos.
- Preetiquetado de datasets de conduccion: sirve como generador de pseudoetiquetas para acelerar el etiquetado manual de nuevas imagenes de trafico, dado su bajo coste de inferencia.
- Deteccion de semaforos como modulo auxiliar: la clase traffic light alcanza 63,74 de mAP@50, suficiente para un primer filtrado en pipelines de percepcion que luego refinan con un modelo mayor.
- Prototipado rapido y educacion: al ser un checkpoint tiny con receta reproducible, es util para ensenar pipelines de deteccion y para comparar variantes de YOLO con criterios homogeneos.
- Baseline en investigacion comparativa: sirve como referencia ligera en estudios que evaluan detectores sobre BDD100K con la receta de DetectionBench, especialmente para medir el coste/beneficio de escalar a variantes s o m.
- Despliegue en edge para flotas o drones de bajo consumo: su tamano permite ejecucion en CPU o en GPUs integradas sin acelerador dedicado.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de BDD100K con el pipeline `detectionbench-evaluate` (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 52,04 |
| mAP@50-95 | 29,46 |
| Precision | 71,34 |
| Recall | 46,72 |
| F1 | 56,46 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 61,88 | 31,17 |
| rider | 43,07 | 21,55 |
| car | 79,57 | 49,36 |
| truck | 62,21 | 45,41 |
| bus | 60,59 | 46,77 |
| train | 0,0 | 0,0 |
| motor | 38,15 | 18,46 |
| bike | 43,89 | 21,69 |
| traffic light | 63,74 | 24,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (2,1 M de parametros); el consumo real depende del tamano de lote y de la resolucion de entrada (640 px por defecto).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; funciona bien en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin aprovechar su capacidad. Tambien es viable en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos (Jetson Nano, Raspberry Pi con aceleracion).
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics; llama.cpp, vLLM, Ollama y TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 8,5 GFLOPs a 640 px se espera inferencia en milisegundos en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

Comparativa dentro del mismo zoo de DetectionBench sobre BDD100K (resultados declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t (este) | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

En la categoria nano/tiny, el modelo queda practicamente empatado con YOLOv10n, YOLOv8n y YOLO11n: gana ligeramente en mAP@50-95 (29,46 frente a 29,31, 29,09 y 29,06) pero pierde en mAP@50 frente a YOLO26n. Las variantes s y m superan claramente al modelo tiny, a costa de mayor coste computacional. La licencia de todos los modelos Ultralytics del zoo es AGPL-3.0, mientras que RF-DETR Nano emplea otra licencia no detallada en la informacion disponible.

## Limitaciones y advertencias

- La clase train no se detecta (mAP@50 = 0,0), probablemente por escasez de ejemplos en el split evaluado; no es fiable para esa categoria.
- El recall es bajo (46,72 %), lo que implica que se pierden bastantes objetos; para aplicaciones de seguridad critica conviene subir el umbral de confianza y combinar con otro detector.
- Las clases minoritarias (motor, bike, rider) presentan mAP@50-95 por debajo de 22, con rendimiento claramente inferior al de coches o camiones.
- Riesgo de falsos negativos en condiciones adversas (noche, lluvia, oclusiones), no cuantificado en la model card pero habitual en BDD100K.
- No se documentan sesgos demograficos ni geograficos, aunque BDD100K esta sesgado hacia escenas de conduccion en EE. UU. y otras regiones concretas.
- Licencia AGPL-3.0: el uso comercial en servicios de red obliga a liberar el codigo fuente derivado; es una restriccion importante para productos propietarios. Ademas, la licencia de Ultralytics YOLOv9 puede imponer condiciones adicionales.
- Los resultados no estan verificados de forma independiente (`verified: false` en el model-index); deben tratarse como declaraciones del autor.
- El repo ocupa 0,0 GB segun Hugging Face, lo que sugiere que los pesos pueden no estar disponibles o que el tamano se redondea; conviene verificar la descarga de `best.pt` antes de integrarlo.
- No es un modelo de lenguaje: no admite prompts de texto, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov9t
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv9 (referencia arxiv:2402.13616): https://arxiv.org/abs/2402.13616
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Modelo base Ultralytics YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Documentacion de Ultralytics: https://docs.ultralytics.com
