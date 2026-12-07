# dronefreak/gc10det-yolo11n

## Resumen

gc10det-yolo11n es un detector de objetos YOLO11n afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de defectos superficiales en laminas metalicas. El modelo parte de los pesos preentrenados Ultralytics/YOLO11 y se entrena y evalua dentro de DetectionBench, un marco de trabajo que aplica recetas de entrenamiento y metricas de evaluacion identicas a distintos detectores para permitir comparaciones reproducibles. Su proposito es la inspeccion industrial automatizada: localizar y clasificar diez tipos de defectos en superficies metalicas (arrugas, inclusiones, poros, manchas de aceite, lineas de soldadura, etc.).

Se trata de una red neuronal convolucional de deteccion en una sola etapa, con 2.607.166 parametros totales y un coste de 6,6 GFLOPs a 640 px, lo que la situa en el segmento nano de la familia YOLO11. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que recibe imagenes y devuelve cajas delimitadoras con clase y confianza.

Su relevancia actual reside en dos factores. Primero, ofrece un punto de referencia publico y reproducible sobre GC10-DET con metricas declaradas (mAP@50 de 70,44 % y mAP@50-95 de 40,09 % en el split de test) y un zoo de modelos comparables. Segundo, su tamano reducido permite desplegarlo en hardware modesto, incluidos dispositivos de borde en linea de produccion, lo que lo hace atractivo para control de calidad en fabricacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector convolucional de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 2.607.166 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, 640 px en la configuracion reportada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repositorio; pesos de inferencia best.pt (PyTorch) |
| Tarea | object-detection |
| Libreria | ultralytics |
| Dataset de entrenamiento | dronefreak/GC10-DET |
| Modelo base | Ultralytics/YOLO11 |
| FLOPs | 6,6 B a 640 px |
| Descargas | 54 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de una sola etapa con backbone convolucional, cuello de agregacion de caracteristicas multiescala y cabecera de prediccion densa de cajas y clases. Con 2,6 millones de parametros y 6,6 GFLOPs a 640 px, esta disenado para inferencia de baja latencia y bajo consumo de memoria. El ajuste fino se realizo con el framework Ultralytics sobre el conjunto GC10-DET, que contiene diez clases de defectos superficiales en laminas metalicas: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.

El entrenamiento y la evaluacion se enmarcan en DetectionBench, un proyecto que estandariza la receta de entrenamiento y el pipeline de evaluacion (detectionbench-evaluate) para comparar detectores modernos sobre los mismos datos y metricas. La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de la referencia a la dataset card, ni especifica si se aplicaron tecnicas de aumento de datos, ponderacion de clases o ajuste de hiperparametros concretos; esa informacion no esta disponible. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal ni mecanismos equivalentes), ya que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes: localiza instancias de las diez clases de defectos de GC10-DET con cajas delimitadoras y puntuaciones de confianza.
- Clasificacion de defectos superficiales en superficies metalicas: arrugas, huecos crescentes, inclusiones, manchas de aceite, poros de punzonado, picaduras de laminacion, manchas de seda, pliegues de cintura, manchas de agua y lineas de soldadura.
- Inspeccion industrial y control de calidad: pensado para entornos de fabricacion con laminas metalicas.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`), con umbral de confianza configurable.
- Integracion con el ecosistema Ultralytics: exportacion a otros formatos de despliegue y utilidades de visualizacion (`results[0].show()`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.
- No dispone de modo thinking, vision multimodal generativa ni procesamiento de audio.

## Casos de uso

- Control de calidad en linea de produccion de laminas metalicas: el modelo se ejecuta sobre las imagenes capturadas por camaras industriales para detectar y clasificar defectos superficiales en tiempo real, aprovechando su reducido coste computacional (6,6 GFLOPs) para operar a alta cadencia.
- Inspeccion automatizada de bobinas y chapas de acero: deteccion de picaduras de laminacion (rolled_pit, con mAP@50 de 99,5 %) y huecos crescentes (crescent_gap, 98,61 %), dos clases con rendimiento muy alto que permiten automatizar la revision de defectos criticos.
- Clasificacion y triaje de defectos para trazabilidad: el modelo asigna clase y confianza a cada defecto, lo que permite registrar incidencias, agruparlas por tipo y alimentar sistemas de analisis de causa raiz en fabricacion.
- Precribado en inspeccion visual asistida: como primera etapa que descarta imagenes sin defectos y senala regiones sospechosas para revision humana, reduciendo la carga de los inspectores.
- Despliegue en dispositivos de borde: con 2,6 millones de parametros, el modelo puede ejecutarse en GPUs de consumo o hardware embebido junto a la linea de produccion, sin depender de la nube.
- Generacion de datasets etiquetados de forma semi-automatica: uso del detector para preanotar imagenes de superficies metalicas y acelerar el etiquetado humano en nuevos dominios o plantas.
- Benchmarking de detectores: sirve como referencia reproducible en DetectionBench para comparar YOLO11n con otras arquitecturas (RF-DETR, YOLO26, YOLOv8) bajo la misma receta de entrenamiento y evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET, evaluados con el pipeline estandar de DetectionBench. Ninguno de los valores esta verificado por un tercero (`verified: false`).

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 70,44 |
| mAP@50-95 | 40,09 |
| Precision | 78,93 |
| Recall | 62,64 |
| F1 | 69,85 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 21,51 | 7,38 |
| crescent_gap | 98,61 | 61,02 |
| inclusion | 23,34 | 6,56 |
| oil_spot | 50,87 | 20,04 |
| punching_hole | 85,94 | 42,31 |
| rolled_pit | 99,5 | 99,5 |
| silk_spot | 52,26 | 21,2 |
| waist_folding | 89,45 | 46,16 |
| water_spot | 93,27 | 55,56 |
| welding_line | 89,66 | 41,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,6 millones de parametros y pesos en precision completa el modelo ocupa del orden de decenas de MB, y la memoria dominante es la de las activaciones a la resolucion de entrada (640 px). No se dispone de cifras oficiales de consumo de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; para produccion a alta cadencia se recomiendan NVIDIA T4, L4, A10 o superiores (A100/H100 no son necesarias). Tambien es viable en GPUs integradas o aceleradores de borde.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, asi como en dispositivos embebidos tipo Jetson.
- Opciones de despliegue: Ultralytics (PyTorch, via `ultralytics`), exportacion a ONNX, TensorRT, OpenVINO u otros formatos soportados por Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de 6,6 GFLOPs a 640 px sugiere latencias de milisegundos en GPU moderna, pero no se aportan mediciones.

## Comparativa con modelos similares

Comparativa sobre GC10-DET con la misma receta de entrenamiento y evaluacion (datos del zoo de modelos de DetectionBench, declarados por el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLO11n (este modelo) | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

YOLO11n obtiene el mejor mAP@50-95 entre los modelos YOLO de la comparativa (40,09), por delante de YOLOv8n (38,74) y YOLO26n (38,31), aunque con menor recall que estos. Frente a RF-DETR Small, este ultimo es superior en mAP@50 y mAP@50-95, pero con mayor coste computacional. No se dispone de datos de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada mas alla de lo indicado en la tabla.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo solo detecta las diez clases de defectos de GC10-DET en superficies metalicas; no es un detector de proposito general ni un modelo de lenguaje.
- Rendimiento muy desigual por clase: crease (mAP@50 de 21,51) e inclusion (23,34) son practicamente inutilizables en produccion, mientras que rolled_pit (99,5) y crescent_gap (98,61) funcionan muy bien. El rendimiento global enmascara esta variabilidad.
- Recall moderado (62,64 %): se pierden defectos reales; en control de calidad esto implica falsos negativos con impacto potencial en la seguridad del producto.
- Metricas no verificadas: los resultados estan declarados por el autor (`verified: false`) y no han sido reproducidos de forma independiente.
- Riesgo de sobreajuste al dominio: el entrenamiento se limita a un unico dataset; el rendimiento puede degradarse con otras iluminaciones, materiales, camaras o tipos de defecto no representados.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos o servicios en red puede requerir la publicacion del codigo fuente derivado. Es imprescindible revisar la compatibilidad con el modelo de negocio antes de desplegarlo.
- Sin informacion sobre sesgos, robustez ante perturbaciones, calibracion de confianza ni comportamiento fuera de distribucion; no se documentan pruebas de estres.
- No se especifican requisitos de preprocesado, resolucion de entrada distinta de 640 px ni umbrales recomendados mas alla del ejemplo `conf=0.25`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de referencia (arxiv:2410.17725): https://arxiv.org/abs/2410.17725
