# dronefreak/lisa-rfdetr-medium

## Resumen

`dronefreak/lisa-rfdetr-medium` es un modelo de deteccion de objetos especializado en semaforos de trafico, obtenido mediante ajuste fino de `Roboflow/rf-detr-medium` sobre el conjunto de datos LISA Traffic Lights. Lo publica el usuario `dronefreak` dentro de su proyecto DetectionBench, una iniciativa que agrupa y evalua con una receta comun distintas familias de detectores (RF-DETR y YOLO) sobre el mismo dataset para permitir comparaciones homogeneas.

El modelo resuelve la tarea de localizar y clasificar semaforos en imagenes de trafico urbano, distinguiendo siete clases: `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning` y `warningLeft`. Es relevante porque RF-DETR es un detector basado en transformer con backbone DINOv2, y esta ficha ofrece pesos ya entrenados para un dominio concreto de conduccion autonoma y ADAS, con metricas publicadas y comparativa frente a detectores YOLO de distintos tamanos.

El checkpoint ocupa aproximadamente 0,3 GB en el repositorio, declara 33,7 millones de parametros en la model card y se evalua a 576 px de resolucion de entrada. La licencia del repositorio es Apache 2.0, aunque el dataset de entrenamiento impone restricciones adicionales que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detector basado en transformer con backbone DINOv2) |
| Parametros totales | 33,7 M (segun la model card del autor) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de evaluacion 576 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 en el repositorio; el dataset LISA Traffic Lights es CC BY-NC-SA 4.0 |
| Formato de pesos | checkpoint PyTorch (`checkpoint_best_total.pth`); el repo declara tag `safetensors` |
| Libreria | `rfdetr` |
| Tarea | object-detection |
| Modelo base | Roboflow/rf-detr-medium |
| Dataset de entrenamiento | dronefreak/LISA-Traffic-Lights |
| FLOPs | no disponible (la model card indica N/A) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Medium, un detector de objetos en tiempo real basado en arquitectura transformer (DETR) que emplea un backbone DINOv2 preentrenado de forma auto-supervisada. RF-DETR se presenta en el articulo "RF-DETR: Real-Time Detection Transformer" (ICLR 2026, arXiv:2511.09554) y combina la formulacion de deteccion end-to-end de los DETR con un backbone de vision robusto, buscando mantener precision mientras se opera en regimen de tiempo real.

El ajuste fino se realizo con la receta de DetectionBench sobre el dataset LISA Traffic Lights: 500 epocas configuradas, detenidas en la epoca 102 por paciencia de 100, batch de 4, resolucion de 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. No se documentan en la informacion disponible detalles sobre el numero de imagenes de entrenamiento, la composicion exacta del split ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales.

## Capacidades

- Deteccion de objetos en imagenes: localiza semaforos y devuelve cajas delimitadoras con clase y puntuacion de confianza.
- Clasificacion en siete clases de semaforo: `go`, `goForward`, `goLeft`, `stop`, `stopLeft`, `warning` y `warningLeft`.
- Inferencia sobre imagenes individuales mediante la API de `rfdetr` (`model.predict("image.jpg", threshold=0.25)`).
- Deteccion en escenas de conduccion diurna y nocturna, segun los datos de entrenamiento (secuencias de San Diego).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni soporte multilingue: es un modelo puramente de vision por computador.
- No se documentan capacidades de segmentacion, estimacion de profundidad ni tracking multiobjeto.

## Casos de uso

- Asistencia a la conduccion (ADAS) en prototipos: el modelo puede integrarse en un pipeline de camara frontal para identificar el estado del semaforo (`go`, `stop`, `warning`) y emitir avisos al conductor. Su tamano reducido (33,7 M de parametros) facilita el despliegue en plataformas embebidas.
- Investigacion comparativa de detectores: al compartir receta y evaluacion con el resto del zoo de DetectionBench (YOLO26, YOLO11, YOLOv8, RF-DETR Nano/Small), sirve como referencia para estudiar el compromiso precision/velocidad entre familias de detectores.
- Etiquetado asistido de nuevos datasets de trafico: las detecciones del modelo pueden usarse como preanotaciones para acelerar el etiquetado manual de imagenes de semaforos, con revision humana posterior.
- Analisis offline de grabaciones de trafico: procesar secuencias de dashcam o camaras fijas para extraer estadisticas de estado de semaforos y validar hipotesis de investigacion en vision para ITS (intelligent transportation systems).
- Filtrado de clases de interes en pipelines de video: usar el modelo como primera etapa para localizar semaforos y recortar regiones que alimenten un clasificador mas especifico o un modelo de mayor resolucion.
- Benchmarking de tecnicas de cuantizacion y despliegue: al ser un checkpoint PyTorch pequeno y con metricas publicadas, es util para medir el impacto de cuantizacion, TensorRT o exportacion a ONNX en la precision de deteccion.
- Educacion y demostraciones: ejemplo autocontenido de ajuste fino de un detector transformer sobre un dataset publico con codigo de inferencia minimo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (test split a 576 px, metrica Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los datos estan marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 33,01 |
| mAP@50-95 (%) | 14,12 |
| Precision (%) | 69,37 |
| Recall (%) | 58,28 |

Comparativa dentro del zoo de DetectionBench sobre LISA Traffic Lights (mismos datos del autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| **RF-DETR Medium (este modelo)** | **33,01** | **14,12** | **69,37** | **58,28** |
| RF-DETR Small | 32,7 | 15,11 | 69,7 | 53,9 |
| YOLO26m | 29,08 | 13,68 | 43,79 | 29,71 |
| YOLO26x | 28,92 | 14,09 | 43,59 | 26,96 |
| RF-DETR Nano | 27,47 | 12,16 | 74,96 | 52,57 |
| YOLO26l | 27,28 | 13,54 | 41,42 | 27,99 |
| YOLO26s | 26,91 | 12,82 | 42,47 | 26,43 |
| YOLO11x | 26,4 | 13,09 | 53,98 | 24,38 |
| YOLOv8m | 25,07 | 11,91 | 38,16 | 25,15 |
| YOLO26n | 23,74 | 10,57 | 37,23 | 25,7 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| go | 65,38 | 32,49 |
| goForward | 0,0 | 0,0 |
| goLeft | 16,93 | 5,68 |
| stop | 63,34 | 23,78 |
| stopLeft | 15,85 | 6,68 |
| warning | 53,7 | 25,46 |
| warningLeft | 15,88 | 4,73 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,7 M de parametros y entrada de 576 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer reciente.
- GPU recomendadas: no se especifican en la documentacion; por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para inferencia en precision completa.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o similares, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: la model card solo documenta inferencia con la libreria `rfdetr` en Python (`rfdetr.RFDETRMedium(pretrain_weights=weights)`). No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (este ultimo no aplica a modelos de vision de este tipo).
- Latencia y throughput estimados: no disponible. La model card no publica tiempos de inferencia ni FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (LISA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium (este) | 33,7 M | 576 px | 33,01 | Apache 2.0 (repo); dataset CC BY-NC-SA 4.0 | Hugging Face |
| RF-DETR Small | no disponible | 576 px | 32,7 | no disponible | zoo DetectionBench |
| RF-DETR Nano | no disponible | 576 px | 27,47 | no disponible | zoo DetectionBench |
| YOLO26m | no disponible | 576 px | 29,08 | no disponible | zoo DetectionBench |
| YOLO11x | no disponible | 576 px | 26,4 | no disponible | zoo DetectionBench |
| YOLOv8m | no disponible | 576 px | 25,07 | no disponible | zoo DetectionBench |

La comparativa se limita a los modelos del mismo zoo, ya que no se dispone de datos de otros detectores de semaforos ajustados al mismo split. En mAP@50, RF-DETR Medium lidera el zoo por un margen estrecho sobre RF-DETR Small, mientras que RF-DETR Small obtiene mejor mAP@50-95 (15,11 frente a 14,12), lo que sugiere una localizacion mas precisa en umbrales de IoU altos.

## Limitaciones y advertencias

- Restriccion de licencia: aunque el repositorio declara Apache 2.0, el dataset LISA Traffic Lights es CC BY-NC-SA 4.0 (no comercial y share-alike), y la propia model card advierte de que esta restriccion se aplica a cualquier modelo entrenado con el, no solo a las imagenes originales. El uso comercial del modelo requiere revision legal.
- Clases raras con rendimiento muy bajo: `goForward` obtiene 0,0 de mAP@50, y `goLeft`, `stopLeft` y `warningLeft` se quedan entre 15,85 y 16,93. Estas clases tienen muchas menos muestras de entrenamiento que `go`, `stop` y `warning`.
- Sesgo geografico y de dominio: el entrenamiento y la evaluacion se limitan a secuencias de conduccion de San Diego (Pacific Beach, La Jolla), en condiciones diurnas y nocturnas. No se ha probado la generalizacion a otros tipos de semaforo, configuraciones de carretera o camaras.
- Posible fuga entre splits: al tratarse de fotogramas consecutivos de video dashcam, pueden aparecer imagenes visualmente muy similares en splits distintos, por lo que el rendimiento en escenas genuinamente nuevas puede diferir de las cifras del test.
- Objetos pequenos y lejanos: los semaforos pequenos o distantes se detectan con menos fiabilidad, un problema conocido en deteccion de objetos pequenos.
- Riesgo de falsos positivos y negativos: la precision (69,37 %) y el recall (58,28 %) implican un margen de error considerable para aplicaciones de seguridad critica; no debe usarse como unico sistema de decision en vehiculos reales.
- Ausencia de datos de latencia, cuantizacion y requisitos de hardware: no se han publicado, lo que dificulta planificar despliegues en produccion.
- Metricas no verificadas: el model-index marca los resultados como no verificados, por lo que conviene reproducirlos antes de tomarlos como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/lisa-rfdetr-medium
- Dataset LISA Traffic Lights: https://huggingface.co/datasets/dronefreak/LISA-Traffic-Lights
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Articulo RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Articulo DINOv2: https://arxiv.org/abs/2304.07193
- Articulo del dataset LISA (Jensen et al., 2016): https://doi.org/10.1109/TITS.2015.2509509
