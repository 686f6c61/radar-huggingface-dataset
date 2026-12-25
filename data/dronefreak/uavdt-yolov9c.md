# dronefreak/uavdt-yolov9c

## Resumen

uavdt-yolov9c es un detector de objetos YOLOv9c afinado por el usuario dronefreak sobre el dataset UAVDT (Unmanned Aerial Vehicle Detection and Tracking), orientado a la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. El modelo parte de los pesos Ultralytics/YOLOv9 y se ha entrenado con el framework DetectionBench, que unifica receta y evaluacion para toda una familia de detectores comparados bajo las mismas condiciones.

Se trata de un modelo de vision por computador de 25,6 millones de parametros, sin capacidades de lenguaje ni de generacion de texto: su unica tarea es la deteccion de objetos (pipeline `object-detection`). Resulta relevante para desarrolladores e investigadores que trabajan en vigilancia de trafico, analisis de imagenes aereas y deteccion de objetos pequenos, y que necesitan una referencia reproducible y comparable frente a otros modelos de la misma familia (YOLOv8, YOLO11, YOLO26, RF-DETR) evaluados con el mismo protocolo sobre el split de test de UAVDT.

El rendimiento absoluto es bajo (mAP@50 de 29,16 %), algo que el propio autor atribuye a la extrema dificultad del regimen: objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) y un fuerte desequilibrio de clases (el 94,6 % de las anotaciones son coches). Por ello, los numeros deben interpretarse como comparativa relativa entre arquitecturas, no como un detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9c (familia YOLOv9, red convolucional de una etapa para deteccion de objetos) |
| Parametros totales | 25.583.769 (~25,6 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, evaluado a 1024 px) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT en bf16; no se documentan cuantizaciones INT8/FP16 en la informacion proporcionada) |
| Idiomas soportados | no disponible (modelo de vision, sin componentes de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (el quick start carga `best.pt`, pesos PyTorch/Ultralytics) |

Datos adicionales: 266,2 GFLOPs a 1024 px, tamaño del repositorio 0,1 GB, 185 descargas, 0 likes, creado el 2026-10-03 y actualizado el 2026-12-24. Modelo base: Ultralytics/YOLOv9. Libreria: ultralytics. Pipeline: object-detection.

## Arquitectura y entrenamiento

El modelo es un YOLOv9c, variante "compact" de la familia YOLOv9 de Ultralytics, una arquitectura de deteccion de objetos de una sola etapa basada en redes convolucionales. El autor no documenta innovaciones adicionales sobre la arquitectura base; el modelo se obtiene por ajuste fino (fine-tuning) de los pesos preentrenados Ultralytics/YOLOv9 sobre el dataset UAVDT con la receta unificada de DetectionBench.

Los hiperparametros de entrenamiento reportados son: 30 epocas planificadas (detenido en la epoca 15), paciencia 8, batch 16, resolucion 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El dataset UAVDT contiene aproximadamente 40,7k imagenes etiquetadas derivadas de 50 secuencias de video; el split de validacion se separa por secuencia (no por fotograma) para evitar fuga de datos, aunque la correlacion entre fotogramas consecutivos reduce la diversidad efectiva. El desequilibrio de clases es severo: `car` supone el 94,6 % de las cajas anotadas, `truck` el 3,1 % y `bus` el 2,3 %. No se menciona uso de RLHF, DPO ni tecnicas de razonamiento, por tratarse de un modelo de vision puro.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV), con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen (media 0,26 %), regimen para el que el modelo esta ajustado.
- Inferencia a alta resolucion (1024 px) para preservar detalle de objetos pequenos.
- Uso directo mediante la libreria `ultralytics` (`YOLO().predict(...)`), con soporte de umbral de confianza (`conf`) y visualizacion de resultados.
- Exportacion a TensorRT en bf16 (el autor reporta latencia con este backend), aunque no se detallan otras exportaciones (ONNX, OpenVINO, etc.).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, modo "thinking" ni procesamiento de audio o lenguaje. No es un modelo multimodal en el sentido de entrada texto+imagen: solo procesa imagenes.

## Casos de uso

- Vigilancia de trafico aereo: el modelo detecta coches, camiones y autobuses en fotogramas de video de drones, adecuado para conteo y seguimiento de vehiculos en infraestructuras viarias cuando se combina con un tracker externo.
- Analisis de imagenes aereas para investigacion: sirve como linea base reproducible en estudios comparativos de detectores (YOLOv8, YOLO11, YOLO26, RF-DETR) bajo la misma receta de DetectionBench.
- Monitorizacion de aparcamientos y zonas urbanas: con entrada a 1024 px puede localizar vehiculos pequenos en planos cenitales o de gran altura, aunque el bajo recall sobre camiones y autobuses limita su uso a clases mayoritarias.
- Prototipado rapido en pipelines de vision: al cargarse con `ultralytics` en pocas lineas (`YOLO(hf_hub_download(...))`), permite validar ideas de deteccion aerea antes de invertir en modelos mayores.
- Evaluacion comparativa de arquitecturas: util para equipos que quieran medir el impacto de distintos backbones sobre UAVDT usando el mismo protocolo (conf 0,001, IoU 0,7) y comparar cifras con la tabla del zoo del autor.
- Deteccion en dispositivos con GPU de consumo: su tamano (25,6 M de parametros) y latencia reportada (6,73 ms, 149 FPS en RTX 4070 SUPER con TensorRT bf16, red sin NMS) lo hacen viable en estaciones de trabajo con GPU de gama media.
- Generacion de conjuntos de datos etiquetados (pseudoetiquetado): en escenarios de investigacion puede usarse para preanotar imagenes aereas y acelerar el etiquetado manual, con revision humana obligatoria dado el bajo mAP absoluto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1). El campo `verified` es `false` en todas las metricas.

| Metrica | Valor |
|---|---:|
| mAP@50 | 29,16 % |
| mAP@50-95 | 16,46 % |
| Precision | 35,38 % |
| Recall | 34,35 % |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,47 | 39,27 |
| truck | 7,27 | 4,75 |
| bus | 7,74 | 5,36 |

Posicion dentro del zoo UAVDT del autor (receta unificada, split de test). Se incluyen los modelos mas cercanos y los mejores de la tabla para contextualizar:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m (mejor mAP@50) | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium (mejor mAP@50-95) | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| **YOLOv9c (este modelo)** | **29,16** | **16,46** | **35,38** | **34,35** | **6,73** |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |

Notas del autor sobre la medicion: latencia con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red (NMS no incluido); los modelos YOLO se evaluan a 1024 px y RF-DETR a 640 px. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 25,6 M de parametros, los pesos en precision completa ocupan del orden de 100 MB (aproximadamente 51 MB en FP16, 26 MB en INT8), a lo que hay que sumar activaciones a 1024 px; la memoria total depende del backend y del tamanio de batch, datos que el autor no detalla.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA RTX 4070 SUPER (TensorRT bf16, batch 1). No se mencionan A100, H100 ni otras GPU en la documentacion disponible.
- GPU de consumo: si, segun la medicion del autor el modelo cabe y funciona en una RTX 4070 SUPER con TensorRT; no hay datos para otras tarjetas de consumo.
- Opciones de despliegue: inferencia via `ultralytics` en PyTorch; exportacion a TensorRT bf16 documentada (usada para la latencia); no se describen despliegues con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a este detector).
- Latencia y throughput: 6,73 ms por imagen (aproximadamente 149 FPS) en RTX 4070 SUPER con TensorRT bf16, batch 1, solo red neuronal excluyendo NMS, a 1024 px.

## Comparativa con modelos similares

Todos los modelos siguientes pertenecen al zoo UAVDT del mismo autor, evaluados con la misma receta y el mismo split de test:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv9c (este modelo) | 25,6 M | 29,16 | 16,46 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov9c) |
| YOLOv9s | no disponible | 31,82 | 18,71 | AGPL-3.0 (heredada de Ultralytics/YOLOv9) | Zoo UAVDT del autor (referenciado en la model card) |
| YOLOv8m | no disponible | 31,42 | 18,8 | AGPL-3.0 (Ultralytics) | Zoo UAVDT del autor |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | Zoo UAVDT del autor |
| YOLO26m | no disponible | 33,43 | 19,56 | no disponible | Zoo UAVDT del autor |

Observaciones: YOLOv9c ocupa una posicion intermedia-baja en mAP@50 (29,16) dentro del zoo, por detras de YOLO26m, RF-DETR Medium, YOLOv9s y YOLOv8m, y por delante de YOLOv8n y YOLOv10n. Su mAP@50-95 (16,46) tambien es inferior al de las alternativas mencionadas. No se dispone de comparativas con modelos externos al zoo bajo el mismo protocolo. Los parametros, licencias y disponibilidad de los modelos comparables solo estan confirmados para este modelo; para el resto no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: mAP@50 de 29,16 % y recall de 34,35 % indican que no es un detector de calidad de produccion; el propio autor lo recomienda como comparativa relativa entre arquitecturas.
- Desequilibrio extremo de clases: `car` copa el 94,6 % de las cajas; `truck` (3,1 %) y `bus` (2,3 %) presentan mAP@50 en torno a 7 %, por lo que la deteccion de estas clases minoritarias no es fiable.
- Objetos muy pequenos: la caja mediana cubre el 0,14 % del area de la imagen; el regimen es intrinsecamente dificil y los errores de localizacion sobre objetos diminutos son frecuentes.
- Datos derivados de video: las ~40,7k imagenes proceden de 50 secuencias, con fotogramas casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el conteo de imagenes.
- Densidad variable por split: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones copyleft para uso comercial y distribución; conviene revisar implicaciones antes de integrar en productos cerrados.
- Datos de investigacion: UAVDT se distribuye solo con fines de investigacion y sin concesion de redistribucion; no esta replicado en el repositorio y debe obtenerse de la fuente oficial.
- Metricas no verificadas: el model-index marca `verified: false` en todas las cifras; la exactitud se midio en PyTorch y no sobre el motor TensorRT bf16 usado para la latencia.
- Sesgos conocidos: no se documentan analisis de sesgos geograficos, de iluminacion o de condiciones meteorologicas en la model card; el dominio se limita a escenas aereas de tipo UAVDT.
- Limitaciones de idioma/contexto: no aplica (modelo de vision sin entrada de texto), pero tampoco soporta otras modalidades como texto, audio o video sin extraccion previa de fotogramas.
- No hay datos sobre cuantizacion, latencia en otros backends ni comportamiento fuera del dominio UAVDT; cualquier uso en entornos reales requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9c
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Paper YOLOv9 (arxiv:2402.13616): https://arxiv.org/abs/2402.13616
- Demo (video y poster en el repositorio del modelo): https://huggingface.co/dronefreak/uavdt-yolov9c/resolve/main/assets/demo_banner.mp4
