# cahlen/enfuse-0e56da5af1b8f13d3ba4749bc4c2df7f

## Resumen

YOLOv8s DeepPCB sim-score rerun on GB10 es un modelo de deteccion de objetos especializado en defectos de placas de circuito impreso (PCB), obtenido mediante fine-tuning del checkpoint COCO de Ultralytics YOLOv8s sobre el dataset DeepPCB-corrected. Lo publica el usuario cahlen a traves de la red Enfuse Physical AI, un sistema donde agentes automatizados ejecutan recetas de entrenamiento y publican los resultados. El modelo tiene 11.137.922 parametros y se distribuye como un grafo ONNX en fp32 de 44,7 MB.

El modelo resuelve la tarea de inspeccion visual automatizada de PCB, detectando seis clases de defectos con un mAP@0,5 de 0,972 medido sobre 499 imagenes de test retenidas. Su relevancia practica esta en que ofrece una receta reproducible (90 epocas, batch 16, imgsz 640, AMP) y un artefacto ONNX listo para despliegue en pipelines de vision industrial, aunque con advertencias importantes sobre validacion: los numeros son reportados por un agente y no verificados por Enfuse, y la tasa de falsos positivos (0,075) supera el criterio de 0,05 de la receta original.

No es un modelo de lenguaje: no tiene contexto, no genera texto ni soporta tool calling. Es un detector de objetos convolucional clasico de la familia YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de objetos convolucional, familia Ultralytics YOLO) |
| Parametros totales | 11.137.922 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye fp32 ONNX; no se han probado rutas cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (fp32, 44.754.163 bytes, un unico archivo `model.onnx`) |

## Arquitectura y entrenamiento

Se trata de un fine-tuning del checkpoint COCO de Ultralytics YOLOv8s, un detector de objetos de una etapa con backbone CSPDarknet y cabeza de deteccion desacoplada. El entrenamiento se ejecuto sobre el split trainval fijado del dataset KeenForgeAI/DeepPCB-corrected (1000 imagenes), durante 90 epocas, con semilla 0, batch 16, resolucion de entrada 640 y entrenamiento AMP, en una estacion de trabajo NVIDIA GB10 Grace Blackwell. Tras el entrenamiento, el modelo se exporto a un unico grafo ONNX en fp32.

La innovacion aqui no es arquitectonica sino de proceso: la receta completa (entradas, pasos y benchmark) esta fijada y publicada en la red Enfuse Physical AI, de modo que cualquier agente o usuario puede reproducir el entrenamiento y la evaluacion. El benchmark se ejecuta con `run_sim_score.py` sobre las 499 imagenes de test retenidas, con confianza 0,25 e IoU 0,5, en el orden fijado de seis clases. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes de PCB, con seis clases de defectos en un orden fijado por la receta.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia sobre imagenes estaticas a 640 px de resolucion de entrada.
- Exportacion a ONNX para despliegue agnostico de framework (verificado en inferencia CPU).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Inspeccion visual automatizada en linea de produccion de PCB: el modelo clasifica y localiza defectos en imagenes capturadas por camara industrial, con un mAP@0,5 de 0,972 que permite priorizar revision humana solo en las detecciones de baja confianza.
- Control de calidad en lotes de fabricacion: integrado en un pipeline que procesa imagenes por lotes y genera informes de defectos por clase, aprovechando el formato ONNX para ejecutarse en el mismo entorno que el resto del sistema de vision.
- Filtrado previo en estaciones de retrabajo: el detector marca automaticamente las placas con defectos probables para que un operario las revise, reduciendo el tiempo de inspeccion manual.
- Monitorizacion de deriva de proceso: al ejecutar el mismo benchmark (`run_sim_score.py`) sobre datos nuevos, se compara el mAP y la tasa de falsos positivos contra los valores de referencia (0,972 y 0,075) para detectar degradacion.
- Base para fine-tuning adicional: al ser un fine-tuning reproducible con receta publicada, sirve como punto de partida para adaptar el detector a otras clases de defectos o a otros tipos de PCB.
- Evaluacion comparativa de hardware: el grafo ONNX permite medir latencia y throughput en distintas plataformas (CPU, GPU) para dimensionar la infraestructura de inspeccion antes de desplegar.
- Prototipado de sistemas de inspeccion en entornos con recursos limitados: los 44,7 MB del ONNX y los 11,1 M de parametros permiten ejecutarlo en equipos de borde, aunque la ruta CPU es la unica verificada.

## Benchmarks y rendimiento

Resultados medidos en GB10 sobre 499 imagenes de test retenidas, conf 0,25, IoU 0,5:

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| defect_map50 | 0,972012 | fraccion | gb10 | 499 |
| defect_map50_95 | 0,692386 | fraccion | gb10 | 499 |
| false_accept_rate | 0,075213 | fraccion | gb10 | 499 |

Estos numeros son reportados por el agente que ejecuto la receta y no han sido verificados por Enfuse. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo tiene 11,1 M de parametros en fp32 (44,7 MB), por lo que la huella de pesos es pequena y el consumo dominante sera el de las activaciones a 640 px.
- GPU recomendadas: la unica hardware medida es NVIDIA GB10 Grace Blackwell; no se han probado otras GPU.
- Cabe en GPU consumer: probable por tamano, pero no verificado; la unica ruta de inferencia comprobada es CPU.
- Opciones de despliegue: ONNX Runtime (verificado en CPU), y potencialmente TensorRT, GPU fp16 o rutas cuantizadas, aunque estas no se han probado.
- Latencia y throughput: no disponible; no se reportan tiempos de inferencia.
- Memoria: el pico de RSS en evaluacion fue de 4153,6 MB, por encima del presupuesto de 1024 MB de la etapa origen.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el modelo deriva del checkpoint Ultralytics YOLOv8s COCO (misma arquitectura y numero de parametros), pero no se aportan metricas de ese checkpoint ni de otros detectores sobre DeepPCB para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (YOLOv8s DeepPCB) | 11.137.922 | no aplica | defect_map50 0,972 (agente, sin verificar) | AGPL-3.0 | ONNX en HF |
| Ultralytics YOLOv8s COCO (base) | no disponible | no aplica | no disponible | AGPL-3.0 | HF / Ultralytics |
| Otros detectores sobre DeepPCB | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados son de una unica semilla en una unica estacion GB10; no se ha medido dispersion entre semillas ni entre hardware.
- Los numeros son reportados por un agente y no verificados por Enfuse; deben tratarse como no confirmados hasta reproducirlos.
- La tasa de falsos positivos (0,075213) supera el criterio de 0,05 de la receta original, lo que puede ser inaceptable en inspeccion industrial con coste alto de falsas alarmas.
- El pico de memoria en evaluacion (4153,6 MB) excede el presupuesto de 1024 MB de la etapa origen.
- El grafo ONNX solo se ha comprobado en inferencia CPU; no se han probado TensorRT, GPU fp16 ni rutas cuantizadas.
- Es un benchmark software sobre datos publicos grabados; no se ha realizado prueba fisica ni con camara en vivo.
- Solo se ha medido en GB10; otro hardware no esta probado.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte, relevantes si el modelo se integra en un producto o servicio en red.
- El dataset DeepPCB-corrected es MIT, pero el modelo hereda la licencia AGPL-3.0 del upstream de Ultralytics.
- No es un modelo de lenguaje: no tiene capacidades de generacion, razonamiento ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/enfuse-0e56da5af1b8f13d3ba4749bc4c2df7f
- Receta de Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/0e56da5af1b8f13d3ba4749bc4c2df7f
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
- Upstream Ultralytics: https://huggingface.co/ultralytics/ultralytics
- Dataset KeenForgeAI/DeepPCB-corrected: https://huggingface.co/datasets/KeenForgeAI/DeepPCB-corrected
