# dronefreak/bdd100k-yolov8n

## Resumen

YOLOv8n finetuneado sobre BDD100K es un detector de objetos de la familia YOLOv8, publicado por el usuario dronefreak en Hugging Face como parte del proyecto DetectionBench, un marco para comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas sobre varios datasets del mundo real. El checkpoint parte de los pesos Ultralytics/YOLOv8 y se ha reentrenado especificamente para escenas de conduccion autonoma del benchmark BDD100K, cubriendo clases como coche, camion, autobus, persona, ciclista, moto, bicicleta y semaforo.

Se trata de la variante nano de YOLOv8, con 3.023.198 parametros y unos 8,7 GFLOPs a 640 px, lo que la situa en el rango de modelos pensados para inferencia en tiempo real sobre hardware modesto, incluidos dispositivos de borde. Su relevancia actual es doble: por un lado ofrece un punto de referencia reproducible y transparente para comparar detectores en BDD100K con resultados publicados de hasta trece variantes (YOLO26, YOLOv10, YOLO11, YOLOv9, RF-DETR), y por otro proporciona un detector ligero listo para prototipado rapido en tareas de vision para automocion.

El modelo se distribuye con licencia AGPL-3.0, en formato safetensors y pesos PyTorch (best.pt), y se carga mediante la libreria ultralytics. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que devuelve cajas delimitadoras y etiquetas de clase sobre imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de una etapa (YOLOv8 nano, Ultralytics) |
| Parametros totales | 3.023.198 (3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con exportacion a FP16/INT8 via Ultralytics) |
| Idiomas soportados | no disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch); libreria ultralytics |
| Coste computacional | 8,7 GFLOPs a 640 px |
| Tarea | object-detection |
| Dataset de entrenamiento y evaluacion | dronefreak/BDD100K |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv8 en su variante nano: una red convolucional de deteccion de una sola etapa con cabeza de prediccion desacoplada (clasificacion y regresion de caja separadas) y asignacion dinamica de etiquetas, tal como la implementa Ultralytics. El modelo parte de los pesos preentrenados de Ultralytics/YOLOv8 y se reentrena sobre BDD100K siguiendo la receta estandar de DetectionBench, cuyo objetivo explicito es aplicar recetas de entrenamiento y metricas de evaluacion identicas a todos los detectores comparados, de modo que las diferencias de rendimiento reflejen el modelo y no el pipeline.

No se detalla en la informacion disponible el numero exacto de tokens o imagenes de entrenamiento, la composicion del dataset mas alla de su identificacion como BDD100K, ni si se aplicaron tecnicas de aumento de datos especificas o ajuste fino con RLHF/DPO (no aplicable en deteccion de objetos). La evaluacion se realiza con el pipeline `detectionbench-evaluate` del proyecto DetectionBench sobre el split de test de BDD100K, con un coste de 8,7 GFLOPs por imagen a 640 px.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion, con cajas delimitadoras y etiquetas de clase.
- Clases cubiertas segun la evaluacion por clase: person, rider, car, truck, bus, train, motor, bike y traffic light.
- Inferencia en tiempo real gracias a su tamano reducido (3,2 M de parametros, 8,7 GFLOPs a 640 px).
- Integracion nativa con la libreria Ultralytics: carga de pesos, `predict`, visualizacion y exportacion a otros formatos.
- Capacidad de servir como linea base reproducible dentro de DetectionBench para comparaciones entre detectores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Prototipado rapido de deteccion en escenas de trafico: cargar `best.pt` con Ultralytics y ejecutar `predict` sobre imagenes o video para obtener cajas de coches, peatones, semaforos y senales, adecuado por su bajo coste computacional y su integracion directa.
- Linea base en investigacion comparativa: usar este checkpoint como referencia YOLOv8n dentro de DetectionBench para medir la mejora de variantes mas grandes o de otras familias (YOLO11, YOLOv10, RF-DETR) bajo la misma receta.
- Preetiquetado de datasets de conduccion: aplicar el detector para generar anotaciones iniciales sobre imagenes no etiquetadas y reducir el coste de anotacion manual, con revision humana posterior.
- Sistemas de alerta en vehiculo o infraestructura: deteccion de peatones, ciclistas y semaforos en flujos de camara, aprovechando los 8,7 GFLOPs para despliegue en GPUs de consumo o dispositivos de borde.
- Analisis de trafico a partir de grabaciones: conteo y localizacion de vehiculos y personas en secuencias de video para estudios de movilidad, dado el rendimiento aceptable en las clases car, truck y bus.
- Educacion y docencia en vision por computador: ejemplo completo y reproducible de finetuning de un detector sobre un benchmark publico, con metricas y evaluacion estandarizadas.
- Despliegue en pipelines de video en tiempo real con requisitos de latencia estrictos, donde las variantes medium o large no caben en el hardware disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de BDD100K, con el pipeline de evaluacion de DetectionBench:

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 51,67 |
| mAP@50-95 | 29,09 |
| Precision | 70,95 |
| Recall | 46,59 |
| F1 | 56,25 |
| Parametros | 3,2 M |
| FLOPs | 8,7 B (a 640 px) |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| person | 61,65 | 30,82 |
| rider | 41,33 | 20,69 |
| car | 79,67 | 49,26 |
| truck | 61,86 | 44,77 |
| bus | 60,43 | 46,63 |
| train | 0,0 | 0,0 |
| motor | 37,35 | 17,59 |
| bike | 42,38 | 20,71 |
| traffic light | 64,45 | 24,58 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en el orden de cientos de MB en FP32 y menos de 100 MB en FP16, dado que el modelo tiene 3,2 M de parametros; no se publican cifras oficiales en la informacion disponible.
- GPU recomendadas: cualquier GPU moderna con suficiente memoria, desde RTX 3060/4060 hasta A100/H100; el modelo no requiere aceleradores de gama alta.
- Cabe sobradamente en GPU de consumo e incluso en dispositivos de borde y CPU para inferencia a baja frecuencia de fotogramas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de vision.
- Latencia y throughput: no se publican cifras en la informacion disponible; los 8,7 GFLOPs a 640 px permiten esperar inferencia en tiempo real en GPU de consumo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

Comparativa con variantes de la misma familia y tamano nano evaluadas en BDD100K por DetectionBench (datos declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 |
| YOLOv8n (este modelo) | 51,67 | 29,09 | 70,95 | 46,59 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 |

Frente a variantes de mayor tamano, YOLOv8m alcanza 60,89 de mAP@50 y 35,47 de mAP@50-95, y RF-DETR Nano obtiene 56,9 y 31,58 con mayor precision (80,68) y recall (64,78), a costa de un modelo presumiblemente mas pesado. La licencia de este checkpoint es AGPL-3.0, mientras que las condiciones de las alternativas dependen de cada proyecto y no se detallan en la informacion disponible.

## Limitaciones y advertencias

- La clase train obtiene 0,0 de mAP en el test de BDD100K, por lo que el modelo no detecta trenes de forma fiable.
- El recall es moderado (46,59 %), lo que implica falsos negativos frecuentes; en aplicaciones de seguridad conviene ajustar el umbral de confianza y validar por clase.
- Rendimiento desigual entre clases: las clases minoritarias (motor, bike, rider) quedan muy por debajo de car o truck.
- Riesgo de sesgo hacia las condiciones de BDD100K (escenas urbanas y de carretera de determinadas regiones y condiciones meteorologicas); el comportamiento en otros dominios no esta documentado.
- Las metricas son declaradas por el autor y no estan verificadas de forma independiente (campo `verified: false` en el model-index).
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones antes de produccion.
- No se documentan tipos de cuantizacion soportados ni cifras de latencia, por lo que el rendimiento en despliegue real debe medirse en el hardware objetivo.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Demo en video del checkpoint: https://huggingface.co/dronefreak/bdd100k-yolov8n/resolve/main/assets/demo_banner.mp4
