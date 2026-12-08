# dronefreak/uavdt-rfdetr-small

## Resumen

uavdt-rfdetr-small es un detector de objetos fine-tuneado por el usuario dronefreak a partir de Roboflow/rf-detr-small sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imagenes aereas capturadas por drones en entornos de trafico urbano. El modelo se publica como parte de DetectionBench, un marco de trabajo orientado a comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, de modo que las cifras sean reproducibles y directamente comparables entre arquitecturas.

La relevancia del checkpoint reside en su contexto de evaluacion: frente a la familia YOLO (v8, v9, v10, v11 y YOLO26), el modelo logra un mAP@50 de 32,62 % y un mAP@50-95 de 20,21 % en el split de test de UAVDT, con una precision del 73,83 % y un recall del 71,63 %. Su principal virtud no es el mAP bruto, sino la relacion precision/recall, muy superior a la de los YOLO comparados en el mismo banco de pruebas, lo que reduce falsos positivos en escenarios de vigilancia.

Arquitectura RF-DETR (Real-Time DEtection TRansformer) en variante Small, con 32.019.328 parametros y pesos en formato safetensors y PyTorch (.pth). El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache-2.0. Es un modelo especializado en deteccion de vehiculos en imagenes aereas, no un modelo de lenguaje: no procesa texto ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer de deteccion en tiempo real, derivado de DETR) |
| Parametros totales | 32.019.328 (32,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de tokens de texto) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo pequeno, FP16/INT8 son viables via PyTorch) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo) y checkpoint_best_total.pth (PyTorch, usado en la carga via rfdetr) |

## Arquitectura y entrenamiento

El modelo parte de Roboflow/rf-detr-small, un detector basado en la familia DETR (DEtection TRansformer) optimizada para inferencia en tiempo real. RF-DETR sustituye el mecanismo clasico de DETR por un diseno mas eficiente en coste computacional, manteniendo el paradigma de prediccion de conjuntos (set prediction) sin necesidad de anchor boxes ni de supresion no maxima (NMS) como post-proceso obligatorio. La variante Small cuenta con 32,1 M de parametros, un orden de magnitud propio de detectores de tiempo real en GPU de consumo.

El fine-tuning se realizo sobre el dataset UAVDT (dronefreak/UAVDT), compuesto por secuencias aereas de trafico urbano con anotaciones de vehiculos. El autor no detalla en la model card el numero de epochs, la resolucion de entrada, el esquema de aumentos ni si se aplico congelacion parcial del backbone; estos hiperparametros forman parte de la receta comun de DetectionBench, que busca que todos los modelos se entrenen con la misma configuracion. No se documenta RLHF, DPO ni tecnicas de alineacion, por tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes aereas: localizacion y clasificacion de vehiculos en escenas capturadas por drones.
- Deteccion de objetos pequenos: el modelo esta ajustado para el regimen de escala reducida tipico de UAVDT, donde los vehiculos ocupan pocos pixeles.
- Inferencia en tiempo real: la variante Small de RF-DETR esta disenada para latencias compatibles con video en directo.
- Salida con umbral configurable: la API `model.predict(..., threshold=0.25)` permite ajustar el compromiso precision/recall.
- Integracion con el ecosistema Hugging Face: descarga via `hf_hub_download` y carga con la libreria `rfdetr`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en secuencias de UAVDT con precision del 73,83 %, lo que permite contar y seguir flujos de trafico desde plataformas aereas con menos falsos positivos que los detectores YOLO comparados.
- Monitorizacion de aparcamiento en exteriores: al estar entrenado con imagenes aereas de trafico urbano, puede emplearse para estimar ocupacion de plazas en imagenes de dron, ajustando el umbral de confianza segun la densidad de vehiculos.
- Analisis de aforo y congestion: integrado en un pipeline de video, el detector genera cajas por fotograma que un modulo posterior puede asociar entre frames para calcular velocidades y densidades.
- Procesamiento por lotes de imagenes satelitales o de dron de baja altitud: la ventana de inferencia no depende de contexto textual, por lo que se puede ejecutar sobre carpetas completas con `model.predict` y agregar resultados.
- Sistemas de alerta temprana en infraestructuras: deteccion de vehiculos en zonas restringidas o carriles reservados, aprovechando el recall del 71,63 % para no perder eventos relevantes.
- Investigacion en deteccion de objetos pequenos: sirve como baseline reproducible dentro de DetectionBench para comparar nuevas arquitecturas con la misma receta de entrenamiento y las mismas metricas.
- Prototipado rapido en GPUs de consumo: con 32,1 M de parametros y pesos de 0,4 GB, cabe en tarjetas de gama media y permite iterar sobre umbrales y post-proceso sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, con la pipeline `detectionbench-evaluate`. Las cifras no estan verificadas de forma independiente (`verified: false`).

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 32,62 |
| mAP@50-95 | 20,21 |
| Precision | 73,83 |
| Recall | 71,63 |
| F1 | 72,71 |

Comparativa dentro del zoo de modelos UAVDT de DetectionBench (mismos datos, misma receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa aproximadamente 0,4 GB en el repositorio; en FP32 la inferencia requiere del orden de 1-2 GB de VRAM, y en FP16 menos de 1 GB, si bien el autor no publica mediciones oficiales de memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento o fine-tuning se recomienda una RTX 3090/4090 o superior (A100/H100 para lotes grandes).
- Cabe en GPU de consumo: si, en practicamente toda la gama actual (GTX 1650 en adelante), dado el reducido numero de parametros.
- Opciones de despliegue: la libreria oficial `rfdetr` con PyTorch es la via documentada; al ser un transformer de deteccion, puede exportarse a ONNX o TensorRT para produccion, aunque el autor no publica artefactos de exportacion.
- Latencia y throughput: no disponibles. El autor no publica FLOPs ni tiempos de inferencia, y la model card indica explicitamente "N/A (not published upstream)" para FLOPs.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | Precision | Recall | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Small (este) | 32,1 M | 32,62 | 73,83 | 71,63 | Apache-2.0 | Hugging Face |
| RF-DETR Nano | no disponible | 32,78 | 73,60 | 66,98 | Apache-2.0 (modelo base) | Hugging Face |
| RF-DETR Medium | no disponible | 33,28 | 73,03 | 70,03 | Apache-2.0 (modelo base) | Hugging Face |
| YOLO26s | no disponible | 32,98 | 43,86 | 40,38 | no disponible en la informacion | DetectionBench |
| YOLOv8m | no disponible | 31,42 | 40,27 | 37,79 | no disponible en la informacion | DetectionBench |

La comparativa muestra que RF-DETR Small iguala en mAP@50 a YOLO26s y supera a YOLOv8m, pero su ventaja diferencial es la precision (73,83 % frente a 38-44 % de los YOLO), a costa de un recall tambien muy superior. RF-DETR Nano obtiene un mAP@50 ligeramente mayor con menos parametros, mientras que RF-DETR Medium lidera en mAP@50-95.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente con UAVDT (trafico urbano visto desde dron); su rendimiento fuera de ese dominio (imagenes satelitales, interiores, otras altitudes) no esta documentado y probablemente se degrade.
- Metricas no verificadas: los resultados del model-index tienen `verified: false`; proceden del propio autor y no de una evaluacion independiente.
- Ausencia de datos de entrenamiento: no se publican epochs, resolucion de entrada, aumentos ni composicion exacta del split, lo que limita la reproducibilidad fuera de DetectionBench.
- Riesgo de falsos positivos y negativos: con precision del 73,83 % y recall del 71,63 %, en produccion conviene calibrar el umbral y anadir post-proceso (NMS o filtros por area) segun el caso.
- Sin soporte de texto ni de instrucciones: no es un modelo conversacional; cualquier uso que requiera razonamiento o lenguaje debe combinarse con otro modelo.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base Roboflow/rf-detr-small y de los pesos derivados.
- Sesgos potenciales: el dataset UAVDT esta sesgado hacia escenas urbanas diurnas de una region geografica concreta; el modelo puede fallar en condiciones nocturnas, climas adversos o tipos de vehiculo poco representados.
- Sin cuantizaciones oficiales ni artefactos ONNX/TensorRT publicados: el despliegue en produccion requiere trabajo adicional de exportacion y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-small
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper referenciado en los tags (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
