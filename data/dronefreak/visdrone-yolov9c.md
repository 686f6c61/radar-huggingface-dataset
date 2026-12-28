# dronefreak/visdrone-yolov9c

## Resumen

`dronefreak/visdrone-yolov9c` es un detector de objetos YOLOv9c afinado por el autor `dronefreak` sobre el dataset VisDrone2019-DET, una coleccion de imagenes aereas capturadas desde drones con 10 clases de objetos (peaton, personas, bicicleta, coche, furgoneta, camion, triciclo, triciclo con toldo, autobus y moto). El modelo parte del checkpoint base Ultralytics/YOLOv9 (variante c) y se entrena durante 300 epocas con el toolkit propio del autor, VisDrone Dataset Python Toolkit.

Con 25,6 millones de parametros y 104,0 GFLOPs, el modelo obtiene un mAP@50 de 37,22 % y un mAP@50-95 de 21,73 % en el split de test, con precision del 51,99 % y recall del 39,77 %. Es un modelo especializado en deteccion aerea de objetos pequenos y densos, no un modelo de proposito general. Su relevancia radica en ofrecer un punto de partida afinado y reproducible para pipelines de vision en drones, vigilancia aerea o analitica de trafico, aunque con limitaciones de licencia importantes (AGPL-3.0 y dataset CC BY-NC-SA 3.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9c (CNN de una etapa, backbone con modulos programmatic gradient information) |
| Parametros totales | 25.589.937 (25,6 M) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada configurable, evaluado a 1280 px en la comparativa del autor) |
| Tipos de cuantizacion | No disponible (solo se distribuye en safetensors / PyTorch) |
| Idiomas soportados | No disponible (modelo de vision sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (codigo y pesos); dataset VisDrone bajo CC BY-NC-SA 3.0 |
| Formato de pesos | Safetensors (`best.pt` consumible por Ultralytics), tamano del repo 0,1 GB |
| Libreria | Ultralytics |
| Pipeline | Object detection |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Modelo base | Ultralytics/YOLOv9 |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLOv9c, la variante "compact" de la familia YOLOv9 de Ultralytics. Se trata de una red convolucional de deteccion en una etapa con cuello tipo PAN/FPN y cabeza de prediccion ancorless, disenada para equilibrar precision y coste computacional. El autor parte del checkpoint base y lo afina sobre VisDrone2019-DET durante 300 epocas mediante el VisDrone Dataset Python Toolkit, una implementacion propia de PyTorch, en lugar de la receta estandar DetectionBench.

No se dispone de informacion sobre el presupuesto de tokens (no aplica, es vision), la composicion exacta del particionado ni tecnicas de aumento o regularizacion aplicadas. El autor advierte explicitamente de que, al usar su propio toolkit y no la receta DetectionBench, los resultados no son directamente comparables con el zoo de modelos que presenta en la model card (que si emplean DetectionBench). El modelo no incorpora decodificacion especulativa ni mecanismos de atencion lineal: es una CNN de deteccion clasica, y el uso de NMS varia segun la version de la familia.

## Capacidades

- Deteccion de objetos aereos en imagenes de drone en 10 clases: peaton, personas, bicicleta, coche, furgoneta, camion, triciclo, triciclo con toldo, autobus y moto.
- Inferencia en una sola etapa con salida de cajas delimitadoras y puntuaciones de confianza por clase.
- Integracion directa con la API de Ultralytics (`model.predict`, `results[0].show()`), lo que permite procesamiento por lotes, streaming y exportacion a otros formatos.
- Umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card) para ajustar precision y recall segun la aplicacion.
- Capacidad de procesar resoluciones altas (la comparativa del autor usa 1280 px), adecuada para objetos pequenos.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modos de "thinking"; no es un modelo generativo.

## Casos de uso

- Vigilancia aerea de trafico urbano: el modelo clasifica y localiza coches, autobuses, camiones y motos desde imagen de drone; su especializacion en VisDrone permite estimar flujos de trafico y ocupacion con la precision por clase reportada (por ejemplo, coche con mAP@50 de 75,59 %).
- Deteccion de personas en operaciones de busqueda y rescate: las clases peaton y personas permiten localizar individuos dispersos en escenas aereas; conviene complementarlo con umbrales bajos de confianza por el mAP moderado en estas clases (32,83 % y 17,86 %).
- Analisis de movilidad micromovil: las clases bicicleta, triciclo, triciclo con toldo y moto permiten cuantificar uso de vehiculos ligeros en zonas urbanas, con precisiones por clase reportadas en la model card.
- Auditoria de infraestructura y conteo de flota: con 25,6 M de parametros y 104 GFLOPs el modelo cabe en hardware de borde, por lo que puede embarcarse en estaciones de procesamiento junto a drones o en servidores de un solo nodo para conteo de vehiculos.
- Prototipado rapido de pipelines de monitorizacion: la integracion con Hugging Face Hub y la API Ultralytics permite cargar `best.pt` en unas lineas y validar deteccion sobre videos de drone en horas.
- Benchmarking de nuevos modelos aereos: cualquiera que desarrolle detectores para imagenes aereas puede usar este checkpoint como linea base afinada y comparar mAP en el split de test con el toolkit del autor.
- Investigacion academica sobre deteccion de objetos pequenos: el desglose por clase y la matriz de confusion publicada facilitan el analisis de errores en escenas densas.

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor en el split de test de VisDrone-DET (no verificados en el model-index):

| Metrica | Valor |
|---|---:|
| mAP@50 | 37,22 % |
| mAP@50-95 | 21,73 % |
| Precision | 51,99 % |
| Recall | 39,77 % |

Desglose por clase declarado por el autor:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| peatonal | 32,83 % | 13,19 % |
| personas | 17,86 % | 6,15 % |
| bicicleta | 14,65 % | 6,23 % |
| coche | 75,59 % | 48,51 % |
| furgoneta | 40,93 % | 27,65 % |
| camion | 48,38 % | 32,16 % |
| triciclo | 25,69 % | 13,77 % |
| triciclo con toldo | 20,42 % | 12,05 % |
| autobus | 58,92 % | 42,30 % |
| moto | 36,94 % | 15,34 % |

El autor advierte de que estos resultados no son directamente comparables con el zoo de modelos de su model card porque este checkpoint se entreno con su propio toolkit, no con la receta DetectionBench. A modo de referencia, el zoo del autor reporta para YOLOv9m (receta DetectionBench) un mAP@50 de 47,62 % y 28,52 % en mAP@50-95, y para YOLOv8m 45,47 % y 26,94 %. No se han publicado benchmarks comparativos adicionales del checkpoint frente a otros modelos.

## Requisitos de hardware

- Inferencia en GPU: con 25,6 M de parametros y repo de 0,1 GB, el modelo cabe holgadamente en cualquier GPU moderna; el propio autor mide latencias en una RTX 4070 SUPER con TensorRT bf16 y batch 1 (network only, sin NMS) en el rango de aproximadamente 1-8 ms segun variante de la familia YOLO (por ejemplo, YOLOv9m 7,75 ms, YOLOv8n 1,18 ms). No se ha publicado la latencia especifica de este checkpoint.
- GPU recomendadas: RTX 4070 SUPER o superior para tiempo real en resolucion 1280 px; A100/H100 si se procesan lotes grandes o multiples flujos simultaneos; RTX 4090 como opcion de escritorio de alto rendimiento.
- Cabe en GPU de consumo: si. Practicamente cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para inferencia a 1280 px con batch 1; no se indica cuantizacion oficial, por lo que en CPU tambien es viable pero con mayor latencia.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportacion a ONNX y TensorRT (usada en la comparativa del autor), y despliegue con servidores de inferencia que acepten ONNX/TensorRT; no se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector CNN).
- Latencia y throughput estimados: no disponible para este checkpoint; el autor solo publica latencias de otros modelos del zoo bajo su setup (TensorRT bf16, batch 1, RTX 4070 SUPER, 1280 px, sin NMS).

## Comparativa con modelos similares

El autor proporciona un zoo de modelos entrenados con la receta DetectionBench, no directamente comparable, pero util como referencia de familia:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 % | 29,24 % | 60,21 % | 49,76 % | 6,31 |
| YOLOv9m | 47,62 % | 28,52 % | 59,26 % | 48,40 % | 7,75 |
| YOLOv10m | 46,73 % | 27,72 % | 59,23 % | 47,35 % | – |
| YOLOv8m | 45,47 % | 26,94 % | 57,86 % | 46,39 % | 6,49 |
| YOLOv9s | 45,38 % | 26,95 % | 56,95 % | 46,19 % | 3,31 |
| RF-DETR Medium | 39,62 % | 21,99 % | 70,62 % | 46,76 % | 2,42 |
| **dronefreak/visdrone-yolov9c** | **37,22 %** | **21,73 %** | **51,99 %** | **39,77 %** | **no disponible** |

Diferencias cualitativas:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| visdrone-yolov9c | 25,6 M | 1280 px, 10 clases | AGPL-3.0 (pesos) + CC BY-NC-SA 3.0 (dataset) | Hub publico, 306 descargas |
| YOLOv9m (zoo) | no disponible | 1280 px, 10 clases | depende del autor del zoo | no disponible |
| RF-DETR Medium (zoo) | no disponible | 640 px, 10 clases | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso, modificacion o distribucion derivada debe cumplir las obligaciones de copyleft de la AGPL, lo que complica su integracion en productos propietarios.
- Restriccion del dataset: el autor advierte de que VisDrone esta bajo CC BY-NC-SA 3.0 (uso no comercial solo para investigacion), y que esta restriccion se aplica a cualquier modelo entrenado sobre el dataset, no solo a las imagenes originales. Uso comercial en produccion requiere revision legal.
- Riesgo de alucinacion en deteccion: los mAP moderados (37,22 % / 21,73 %) implican falsos positivos y falsos negativos, especialmente en clases de objetos pequenos como peatonal, personas, bicicleta y triciclo, con mAP@50 por debajo del 33 %.
- Degradacion documentada en escenas densas, oclusiones severas, desenfoque de movimiento, objetos de pocos pixeles y condiciones nocturnas o de baja luminosidad.
- No es comparable directamente con el zoo del autor porque el entrenamiento uso el VisDrone Dataset Python Toolkit, no la receta DetectionBench.
- No dispone de cuantizacion oficial publicada ni de soporte multilingue, tool calling o modos conversacionales.
- Resultados de benchmarks no verificados (campo `verified: false` en el model-index); deben tratarse como declaraciones del autor.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov9c
- VisDrone Dataset Python Toolkit (repo del autor): https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base Ultralytics/YOLOv9: (referenciado en la model card como `Ultralytics/YOLOv9`)
- Paper de VisDrone (Vision Meets Drones: A Challenge, IJCV 2021): https://arxiv.org/abs/1804.07437
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
