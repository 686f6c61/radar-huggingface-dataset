# dronefreak/uavdt-yolo11s

## Resumen

uavdt-yolo11s es un detector de objetos YOLO11s afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imagenes aereas capturadas con drones en escenarios de trafico urbano. El modelo parte de los pesos oficiales Ultralytics/YOLO11 y se entrena y evalua dentro de DetectionBench, un marco de trabajo creado por el mismo autor para comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas.

La relevancia de esta ficha es doble. Por un lado, ofrece un checkpoint ligero (9,46 millones de parametros, 21,7 GFLOPs a 640 px) especializado en deteccion de vehiculos y objetos pequenos en imagenes aereas, un dominio donde los detectores genericos rinden peor por la escala reducida de los objetivos y los angulos de vision cenitales. Por otro, su publicacion forma parte de un zoo de modelos UAVDT que incluye YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR, lo que permite comparar arquitecturas bajo condiciones controladas.

Conviene subir el liston de expectativas: los resultados declarados son modestos (mAP@50 de 29,1 % y mAP@50-95 de 17,16 % en el split de test) y no estan verificados por un tercero. El modelo es util como linea base reproducible y como punto de partida para afinado adicional, no como solucion de produccion lista para usar sin mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (CNN, deteccion de objetos en una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 9.458.937 (9,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos PyTorch `best.pt`; no se documentan variantes INT8/FP16/GGUF) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), compatible con Ultralytics; no se publican safetensors de inferencia pese a la etiqueta del repo |
| Entrada | imagenes RGB, resolucion de evaluacion 640 px |
| Coste computacional | 21,7 GFLOPs a 640 px |
| Tarea | object-detection (deteccion de vehiculos en imagenes aereas) |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLO11 (YOLO11s) |

## Arquitectura y entrenamiento

El modelo es un YOLO11s, la variante pequena de la familia YOLO11 de Ultralytics. Se trata de un detector en una etapa con backbone CNN y cuello de agregacion multi-escala, disenado para equilibrar precision y coste computacional. Con 9,5 M de parametros y 21,7 GFLOPs a 640 px, se situa en el rango bajo de la familia, lo que lo hace apto para inferencia en tiempo casi real sobre GPU de gama media o incluso hardware embebido.

El entrenamiento consiste en un afinado (fine-tuning) supervisado sobre UAVDT a partir de los pesos preentrenados de YOLO11, dentro del pipeline de DetectionBench. La model card no detalla el numero de epocas, el tamano del dataset, la composicion exacta de clases ni si se aplicaron tecnicas de aumento de datos especificas mas alla del pipeline estandar de Ultralytics. Tampoco se documenta el uso de destilacion, poda o metodos de decodificacion especulativa. La innovacion principal no esta en la arquitectura, sino en el marco de evaluacion reproducible: todos los modelos del zoo UAVDT se entrenan y evaluan con la misma receta y las mismas metricas, lo que permite comparaciones honestas entre familias.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas por drones, con enfasis en vehiculos y objetos pequenos.
- Salida de cajas delimitadoras con clase y puntuacion de confianza por deteccion.
- Inferencia sobre imagenes individuales, lotes y flujos de video mediante la API de Ultralytics.
- Integracion directa con el ecosistema Ultralytics: `model.predict()`, exportacion a ONNX, TensorRT, OpenVINO y otros formatos soportados por la libreria.
- Capacidad de reentrenamiento y afinado adicional sobre dominios propios partiendo de este checkpoint.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision-lenguaje ni audio.

## Casos de uso

- Vigilancia de trafico urbano con drones: el modelo detecta vehiculos en tomas cenitales y puede alimentar contadores de flujo o sistemas de analisis de congestion, aprovechando su bajo coste computacional para procesar video en tiempo casi real.
- Monitorizacion de aparcamiento: al detectar vehiculos en imagenes aereas, permite estimar ocupacion de plazas en parkings descubiertos o vias de estacionamiento, con la ventaja de no requerir sensores por plaza.
- Linea base para investigacion en deteccion aerea: sirve como punto de partida reproducible en experimentos academicos sobre UAVDT, dado que DetectionBench fija la receta de entrenamiento y evaluacion.
- Afinado para dominios especificos: el checkpoint puede reentrenarse con imagenes propias (por ejemplo, trafico en una ciudad concreta o un tipo de dron) para adaptar el detector a condiciones locales.
- Analisis post-incidente: procesamiento por lotes de grabaciones de dron para localizar vehiculos en un intervalo temporal, util en tareas de investigacion o peritaje.
- Prototipado rapido en edge: con 9,5 M de parametros y 21,7 GFLOPs, cabe en GPUs de consumo y en dispositivos embebidos con acelerador, lo que permite desplegar prototipos de deteccion aerea sin infraestructura pesada.
- Comparativa de arquitecturas: dentro del zoo UAVDT, permite contrastar YOLO11s frente a YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR con metricas homogeneas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, con el pipeline `detectionbench-evaluate` (no verificados por un tercero):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 29,1 |
| mAP@50-95 | 17,16 |
| Precision | 34,32 |
| Recall | 37,31 |
| F1 Score | 35,75 |
| Parametros | 9,5 M |
| FLOPs | 21,7 B (a 640 px) |

Comparativa dentro del zoo UAVDT publicado por el autor (mismos datos y misma receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s (este modelo) | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos FP32 a 640 px; el modelo completo ocupa aproximadamente 0,1 GB en disco. Con lotes grandes o resoluciones superiores, el consumo crece de forma proporcional.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Para produccion con video en tiempo real, una NVIDIA T4, L4 o RTX 3060 en adelante es suficiente. Para entrenamiento o afinado, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX Runtime, TensorRT, OpenVINO, TFLite y CoreML mediante `model.export()`. No se publican pesos GGUF ni integracion directa con Ollama o llama.cpp, que no aplican a modelos de vision de este tipo. Para servir en produccion, se puede envolver con FastAPI, Triton Inference Server o TorchServe.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, 21,7 GFLOPs por imagen a 640 px es un coste bajo que permite decenas o cientos de FPS en GPU moderna, pero no se aportan mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s (este modelo) | 9,5 M | 29,1 | 17,16 | AGPL-3.0 | Hugging Face |
| YOLO11n | no disponible | 28,56 | 16,3 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO11m | no disponible | 30,47 | 17,71 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv10s | no disponible | 28,85 | 16,48 | AGPL-3.0 | GitHub / Hugging Face |
| YOLOv9s | no disponible | 31,82 | 18,71 | GPL-3.0 | GitHub / Hugging Face |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | Apache-2.0 (Roboflow) | GitHub / Hugging Face |

La comparativa se limita al zoo UAVDT del autor, ya que no se dispone de resultados de estos modelos en otras fuentes con la misma receta. Destaca que RF-DETR Nano, con licencia permisiva, supera a este YOLO11s en mAP@50 y mAP@50-95, y que YOLO11m mejora ligeramente el rendimiento a costa de mas parametros.

## Limitaciones y advertencias

- Rendimiento modesto: un mAP@50 de 29,1 % y un mAP@50-95 de 17,16 % indican margen amplio de mejora; no es un detector listo para produccion sin afinado adicional o validacion en el dominio objetivo.
- Metricas no verificadas: los resultados proceden de la model card del autor y no han sido replicados por terceros.
- Precision y recall bajos: 34,32 % y 37,31 % respectivamente implican numerosos falsos positivos y falsos negativos en el split de test.
- Dominio estrecho: entrenado exclusivamente sobre UAVDT, con escenas de trafico urbano capturadas por dron. El rendimiento fuera de ese dominio (otras altitudes, sensores, condiciones meteorologicas o clases de objetos distintas) no esta documentado y probablemente se degrade.
- Sin documentacion de sesgos: no se detalla la composicion geografica, temporal ni de clases del dataset, por lo que no es posible evaluar sesgos de representacion.
- Riesgo de alucinacion en sentido figurado: como todo detector, puede producir detecciones espurias con alta confianza en imagenes fuera de distribucion; se recomienda calibrar el umbral de confianza en cada despliegue.
- Licencia AGPL-3.0: el uso en servicios en red obliga a liberar el codigo fuente derivado bajo la misma licencia. Para uso comercial cerrado, es necesario evaluar una licencia comercial de Ultralytics o sustituir el modelo.
- Formato unico: solo se publica `best.pt`; no hay pesos ONNX, TensorRT ni cuantizados listos para usar, lo que anade un paso de exportacion antes del despliegue.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje y no puede emplearse para tareas de generacion, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper YOLO11 / referencia citada en el repo (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Demo (video): https://huggingface.co/dronefreak/uavdt-yolo11s/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolo11s/resolve/main/assets/demo_banner_poster.jpg
