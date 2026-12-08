# dronefreak/kitti-yolov9t

## Resumen

YOLOv9t fine-tuneado sobre KITTI es un detector de objetos de la familia YOLOv9 en su variante "tiny", ajustado por el usuario dronefreak sobre el conjunto de datos KITTI (escenas de conduccion urbana y de carretera). Forma parte de DetectionBench, un marco de trabajo orientado a comparar detectores modernos bajo recetas de entrenamiento y metricas de evaluacion identicas, de modo que las cifras entre modelos sean directamente comparables. El checkpoint se distribuye a traves de la libreria Ultralytics y esta pensado para tareas de deteccion en escenas de trafico y sistemas de asistencia a la conduccion.

El modelo es extremadamente compacto: 2.022.744 parametros totales (2,1 M), con un coste computacional de 8,5 GFLOPs a 640 px de resolucion de entrada. Esa huella tan reducida lo hace apto para inferencia en tiempo real sobre hardware modesto, incluidos dispositivos de borde y GPUs de consumo. La contrapartida es un techo de precision limitado: en el split de validacion de KITTI alcanza 41,6 % de mAP@50 y 25,73 % de mAP@50-95, con precision de 48,3 % y recall de 44,2 %.

Su relevancia actual es doble. Por un lado, sirve como referencia de linea base "tiny" dentro del zoo de modelos KITTI de DetectionBench, donde convive con variantes de YOLOv8, YOLO11 y YOLO26. Por otro, su licencia AGPL-3.0 condiciona fuertemente el uso comercial, un aspecto que cualquier equipo de ingenieria debe evaluar antes de integrarlo en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (variante tiny, "t"), red convolucional de una etapa con deteccion anclada |
| Parametros totales | 2.022.744 (2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la model card (formato nativo PyTorch `.pt`; cuantizacion a INT8/FP16 posible via Ultralytics, no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `best.pt`); repositorio con safetensors segun metadatos de Hugging Face |
| Resolucion de entrada de referencia | 640 px |
| Coste computacional | 8,5 GFLOPs a 640 px |
| Tarea | Deteccion de objetos (object-detection) |
| Modelo base | Ultralytics/YOLOv9 |
| Dataset de entrenamiento | KITTI (repo `dronefreak/KITTI`) |
| Framework | Ultralytics |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv9 en su variante tiny: un detector de una sola etapa, puramente convolucional, que hereda de la familia YOLO el esquema de prediccion densa sobre rejillas multi-escala con asignacion de objetivos y cabeceras desacopladas. El modelo base incorpora las innovaciones propias de YOLOv9, en particular el uso de informacion programable (PGI) y el bloque GELAN para mejorar la eficiencia de representacion sin disparar el numero de parametros. Con 2,1 M de parametros y 8,5 GFLOPs a 640 px, el modelo se situa en el extremo mas ligero del espectro de detectores.

El ajuste fino se realizo sobre el conjunto KITTI, un benchmark clasico de vision para conduccion autonoma con ocho clases anotadas: Car, Van, Truck, Pedestrian, Person_sitting, Cyclist, Tram y Misc. El autor no documenta en la model card el numero de epochs, la resolucion de entrenamiento, el esquema de aumentado ni si hubo congelacion de capas o reentrenamiento completo. Tampoco se especifica si se aplicaron tecnicas de destilacion o regularizacion adicionales. La evaluacion se realizo con el pipeline estandar de DetectionBench (`detectionbench-evaluate`) sobre el split de validacion, lo que garantiza que las metricas son comparables con el resto de modelos del zoo.

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico: coches, furgonetas, camiones, peatones, ciclistas, tranvias y clase miscelanea.
- Inferencia en tiempo real gracias a su reducido coste computacional (8,5 GFLOPs a 640 px) y a su huella de 2,1 M de parametros.
- Integracion nativa con la libreria Ultralytics: carga via `YOLO()`, prediccion con `model.predict()`, visualizacion con `results[0].show()`.
- Soporte de entrenamiento y validacion adicionales con el mismo framework Ultralytics, lo que permite reajustar el checkpoint sobre otros dominios.
- Capacidad de procesar lotes de imagenes y flujos de video mediante la API de Ultralytics.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un modelo de vision por computador.
- No soporta texto, audio ni modalidades distintas a la imagen.

## Casos de uso

- Deteccion de vehiculos y peatones en sistemas ADAS embebidos: el modelo cabe en hardware de borde y puede ejecutarse a alta frecuencia de fotogramas, lo que permite alertas de colision o de presencia de peatones en tiempo real con un coste energetico bajo.
- Linea base de comparacion en investigacion: DetectionBench lo emplea como referencia "tiny" frente a YOLOv8, YOLO11 y YOLO26; util para publicaciones que necesiten un punto de partida ligero y reproducible sobre KITTI.
- Prototipado rapido de pipelines de deteccion: al cargarse con dos lineas de codigo via Ultralytics, sirve para validar la integracion de un detector en una aplicacion antes de invertir en modelos mayores.
- Analisis de video de trafico offline: procesamiento por lotes de grabaciones de camaras de vigilancia o de trafico para extraer conteos de vehiculos y peatones por fotograma.
- Educacion y docencia: ejemplo compacto y bien documentado de fine-tuning de un detector de una etapa sobre un benchmark clasico, adecuado para cursos de vision por computador.
- Fine-tuning sobre dominios especificos: al ser un checkpoint Ultralytics, puede reentrenarse sobre datasets propios (drones, industria, retail) partiendo de pesos ya ajustados a escenas reales, lo que acelera la convergencia frente a entrenar desde cero.
- Robotica de bajo coste: percepcion basica en robots moviles o vehiculos a escala con GPUs integradas, donde el presupuesto de computo es la restriccion principal.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de KITTI, evaluados con el pipeline de DetectionBench. La columna "verificado" indica que el autor no ha marcado las metricas como verificadas externamente.

| Metrica | Valor (%) | Verificado |
|---|---|---|
| mAP@50 | 41,6 | No |
| mAP@50-95 | 25,73 | No |
| Precision | 48,3 | No |
| Recall | 44,2 | No |
| F1 Score | 46,16 | No |

Rendimiento por clase sobre KITTI (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Car | 89,61 | 67,58 |
| Pedestrian | 62,26 | 29,65 |
| Cyclist | 50,36 | 29,31 |
| Van | 39,50 | 26,49 |
| Truck | 36,82 | 25,12 |
| Tram | 30,13 | 16,36 |
| Misc | 14,43 | 7,68 |
| Person_sitting | 9,69 | 3,62 |

Comparativa dentro del zoo KITTI de DetectionBench (mAP@50 / mAP@50-95 / Precision / Recall):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 |
| YOLO11s | 42,00 | 25,10 | 47,27 | 43,71 |
| YOLOv8s | 41,99 | 25,20 | 49,02 | 43,66 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 |
| YOLOv9t (este modelo) | 41,60 | 25,73 | 48,30 | 44,20 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 |
| YOLO11x | 39,18 | 23,60 | 46,28 | 41,69 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo en si (2,1 M de parametros, unos 8 MB de pesos); el consumo real depende del tamano del lote y de la resolucion de entrada, pero en la practica cualquier GPU con 2 GB o mas es suficiente.
- GPU recomendadas: funciona en cualquier GPU NVIDIA desde una GTX 1050 en adelante; para produccion con lotes grandes se recomienda RTX 3060/4060 o superiores. No requiere A100 ni H100, que estarian sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: si, en practicamente todas las GPUs consumer modernas, e incluso en iGPU y aceleradores de borde (Jetson Nano, Raspberry Pi con aceleracion, Coral USB).
- Opciones de despliegue: Ultralytics (nativo), exportacion a ONNX, TensorRT, OpenVINO, CoreML y TFLite mediante las utilidades de Ultralytics; tambien es posible servirlo con TorchServe o FastAPI envolviendo la API de Ultralytics. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no se han publicado mediciones de latencia o FPS en la informacion disponible. Dado el coste de 8,5 GFLOPs a 640 px, es esperable una latencia de pocos milisegundos por imagen en GPU moderna, pero esta cifra no esta verificada por el autor.

## Comparativa con modelos similares

Comparacion con alternativas del mismo zoo KITTI y de la misma categoria (detectores ligeros de una etapa):

| Modelo | Parametros | mAP@50 (KITTI) | mAP@50-95 (KITTI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv9t (este modelo) | 2,1 M | 41,60 | 25,73 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv8n | no disponible en la ficha | 40,11 | 24,75 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO11n | no disponible en la ficha | 38,77 | 23,97 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLO26n | no disponible en la ficha | 42,54 | 25,43 | no disponible | Hugging Face / DetectionBench |

En mAP@50, YOLOv9t supera a YOLOv8n y YOLO11n pero queda por debajo de YOLO26n. En mAP@50-95 la ventaja sobre YOLOv8n y YOLO11n se mantiene, mientras que YOLO26n queda ligeramente por debajo. Los recuentos de parametros de los modelos comparables no se detallan en la informacion proporcionada; solo se conoce el de este checkpoint.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en un servicio en red obliga a liberar el codigo fuente derivado bajo la misma licencia. Para uso comercial propietario es necesario adquirir una licencia alternativa de Ultralytics o sustituir el modelo.
- Metricas no verificadas: el autor marca explicitamente `verified: false` en el model-index; los resultados no han sido validados por un tercero independiente.
- Precision modesta en clases minoritarias: Person_sitting (9,69 % mAP@50) y Misc (14,43 %) presentan un rendimiento muy bajo, lo que desaconseja su uso en aplicaciones que dependan de estas categorias.
- Riesgo de falsos negativos: con un recall del 44,2 %, el modelo omite mas de la mitad de los objetos reales en el split de validacion; inaceptable para sistemas de seguridad critica sin un umbral de confianza ajustado y validacion adicional.
- Dominio limitado: entrenado exclusivamente sobre KITTI; el rendimiento puede degradarse en escenas nocturnas, condiciones meteorologicas adversas, camaras aereas o dominios distintos al de conduccion urbana alemana.
- Sin capacidades multimodales ni de lenguaje: no puede combinarse directamente con instrucciones en lenguaje natural ni realizar razonamiento simbolico.
- Documentacion incompleta: la model card no detalla hiperparametros de entrenamiento, composicion exacta del dataset ni proceso de cuantizacion; la reproducibilidad completa no esta garantizada.
- Fecha de creacion inusual: los metadatos indican creacion en septiembre de 2026 y actualizacion en noviembre de 2026, fechas posteriores a la mayoria de referencias del ecosistema; conviene verificar la procedencia del checkpoint antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolov9t
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Paper de YOLOv9 (referencia arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Demo banner (video): https://huggingface.co/dronefreak/kitti-yolov9t/resolve/main/assets/demo_banner.mp4
- Poster del demo: https://huggingface.co/dronefreak/kitti-yolov9t/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion normalizada: https://huggingface.co/dronefreak/kitti-yolov9t/resolve/main/confusion_matrix_normalized.png
