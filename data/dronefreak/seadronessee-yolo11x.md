# dronefreak/seadronessee-yolo11x

## Resumen
`dronefreak/seadronessee-yolo11x` es un modelo de deteccion de objetos YOLO11x, en su variante extra large, ajustado mediante fine-tuning sobre el conjunto de datos SeaDronesSee, un benchmark maritimo de imagenes aereas capturadas desde drones (UAV). Lo publica el usuario dronefreak a traves del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion aplicada a una familia de detectores sobre el mismo dataset. El modelo resuelve la deteccion de personas en el agua, embarcaciones, motos de agua, boyas y material de salvamento en escenas aereas de busqueda y rescate maritimo.

El punto de partida es la arquitectura YOLO11 de Ultralytics en su escala `x`, con aproximadamente 57 millones de parametros y 196 GFLOPs a 640 px, lo que lo situa en la gama alta de la familia YOLO11 en cuanto a precision a costa de latencia. Es relevante porque el autor publica resultados comparables frente a RF-DETR y otras variantes de YOLO en el mismo banco de pruebas (DetectionBench), lo que permite evaluar si merece la pena el coste computacional de la escala `x` frente a modelos mas ligeros.

El modelo se distribuye como checkpoint de Ultralytics (`best.pt`) consumible con `ultralytics` y `huggingface_hub`, bajo licencia AGPL-3.0. No incorpora ventana de contexto ni procesamiento de lenguaje: es un detector de imagenes puro con cinco clases de salida (swimmer, boat, jetski, life_saving_appliances y buoy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (familia YOLO11 de Ultralytics, red convolutional de deteccion single-stage) |
| Parametros totales | 56.973.055 (57,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada en resolucion 640 px) |
| Tipos de cuantizacion | no disponible (el autor reporta latencias con TensorRT bf16, sin detallar conversiones publicadas) |
| Idiomas soportados | no disponible (no aplica: modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del repositorio) y `best.pt` (PyTorch, segun los ejemplos de uso) |
| Biblioteca | ultralytics |
| Pipeline | object-detection |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de ajuste | dronefreak/SeaDronesSee |
| Clases detectadas | swimmer, boat, jetski, life_saving_appliances, buoy |
| Resolucion de entrenamiento | 640 px |

## Arquitectura y entrenamiento
El modelo es un YOLO11 en escala `x`, la variante de mayor capacidad de la familia antes del salto a escalas adicionales. YOLO11 mantiene el esquema de red de deteccion single-stage de Ultralytics, con cabezal de prediccion denso y asignacion de etiquetas en una sola pasada. Segun los datos del propio repositorio, la red procesa imagenes de 640 px y su coste computacional es de 196,0 GFLOPs por imagen.

El ajuste fino se realizo mediante DetectionBench sobre el split de entrenamiento de SeaDronesSee con la siguiente configuracion declarada: 500 epochs con parada temprana en la epoca 170, paciencia 100, batch 8, resolucion 640 px, optimizador automatico, tasa de aprendizaje 0,001 y semilla 0. No se especifica si hubo refuerzo de datos adicional, ni detalles sobre la funcion de perdida o la composicion exacta del split de entrenamiento mas alla de las mencionadas en las notas sobre desbalanceo.

Las notas del autor documentan dos caracteristicas criticas del dataset que condicionan el entrenamiento. Por un lado, un desequilibrio severo de clases: `swimmer` (64,22%) y `boat` (22,55%) suman cerca del 87% de todas las cajas anotadas, mientras que `life_saving_appliances` supone solo un 1,60%. Por otro lado, una fuerte prevalencia de objetos pequenos: aproximadamente el 79% de las cajas cubren menos del 0,1% del area de la imagen, con nadadores y boyas como objetivos pequenos y de bajo contraste sobre el agua.

## Capacidades
- Deteccion de objetos en imagenes aereas de escenas maritimas, con cinco clases: nadador, embarcacion, moto de agua, material de salvamento y boya.
- Deteccion de objetos pequenos de bajo contraste sobre agua, un regimen poco habitual en detectores genericos.
- Inferencia por imagen individual o en lote mediante la API de `ultralytics` (`model.predict`) y exportacion a TensorRT en precision bf16, segun los datos de latencia reportados.
- Salida de cajas delimitadoras con puntuaciones de confianza y etiquetas de clase; umbral de confianza configurable en la inferencia (el ejemplo usa `conf=0.25`).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni procesamiento de lenguaje o audio: es exclusivamente un modelo de vision.

## Casos de uso
- **Busqueda y rescate maritimo con drones**: el modelo esta ajustado sobre SeaDronesSee, un benchmark de deteccion de personas en aguas abiertas desde UAV, y detecta nadadores y material de salvamento. La precision de 87,37% y el recall de 72,46% en validacion marcan el equilibrio tipico que reciben en este caso de uso: minimizar falsos positivos en una alerta operativa.
- **Vigilancia costera automatizada**: las clases `boat` y `jetski` presentan los mejores resultados por clase (mAP@50 de 96,69% y 91,65% respectivamente), por lo que es el modelo de la familia mas indicado para contar o clasificar embarcaciones y motos de agua en una camara fija o en un dron de patrulla.
- **Monitorizacion de flotas y trafico maritimo en playas**: combinando deteccion de nadadores y embarcaciones en la misma imagen, el modelo permite generar avisos de proximidad entre embarcaciones y personas en el agua, con la clase `boat` como referencia de alta precision.
- **Balizamiento y boyas de seguridad**: la clase `buoy` obtiene 66,62% de mAP@50, suficiente para tareas de inventario de boyas y verificacion de senalizacion antes de una operacion de navegacion.
- **Sistema de alerta en tiempo real embarcado en el dron**: con una latencia de 4,32 ms (232 FPS) sobre TensorRT bf16 en una RTX 4070 SUPER (solo red, sin NMS), el modelo permite procesar el flujo de video de una camara aerea a resolucion 640 px con margen para el resto del pipeline.
- **Construccion de bancos de pruebas y benchmarking**: el modelo se publica como baseline comparable con otras variantes de YOLO y RF-DETR evaluadas con la misma receta, util para quien necesite un punto de referencia reproducible en deteccion de objetos pequenos en escenas aereas.
- **Analisis offline de grabaciones de mision**: con un coste de inferencia bajo y un checkpoint ligero (0,2 GB de repositorio), se puede revisar un video aereo grabado y extraer conteos por clase para informes de mision.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (no verificados de forma independiente), evaluados sobre el split `valid` del dataset SeaDronesSee a 640 px con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7). La precision y el recall corresponden a la confianza de mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 | 74,82% |
| mAP@50-95 | 45,56% |
| Precision | 87,37% |
| Recall | 72,46% |

Rendimiento por clase (split `valid`):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 79,43 | 33,02 |
| boat | 96,69 | 72,81 |
| jetski | 91,65 | 63,16 |
| life_saving_appliances | 39,70 | 18,13 |
| buoy | 66,62 | 40,69 |

Latencia declarada: 4,32 ms (232 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS). La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware
- **VRAM estimada**: no disponible de forma explicita en la informacion proporcionada. Como referencia, un detector convolutional de 57 M de parametros a 640 px puede ejecutarse en GPU de consumo actuales; el autor no publica consumo de memoria.
- **GPU de referencia del autor**: RTX 4070 SUPER, con TensorRT bf16 y batch 1, midiendo 4,32 ms por imagen (232 FPS).
- **GPU profesionales**: no se reportan medidas especificas sobre A100, H100 u otras GPU de centro de datos.
- **Ajuste en GPU de consumo**: la configuracion medida por el autor es una GPU de consumo; no se aportan datos sobre GPUs de gama media con menos VRAM.
- **Mecanismo de despliegue**: Ultralytics Python con `ultralytics` y `huggingface_hub`, cargando `best.pt`. El autor reporta latencias con exportacion a TensorRT bf16. No se mencionan fragmentos de vLLM ni llama.cpp (son para modelos de lenguaje, no aplican a este caso); la exportacion a otros backends no esta documentada en la informacion disponible.
- **Throughput**: 232 FPS declarados en el escenario anterior.
- **Tamanos de repositorio**: 0,2 GB, lo que excluye pesos duplicados o datasets embebidos en el Hub.

## Comparativa con modelos similares
El autor publica una comparativa de la zoo de SeaDronesSee con la misma receta y evaluacion, en el split `valid`. Todas las latencias son TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| **YOLO11x (este modelo)** | **74,82** | **45,56** | **87,37** | **72,46** | **4,32** |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

En terminos de mAP@50, este YOLO11x se queda por debajo de YOLO26m, YOLO26s y RF-DETR Medium, todos ellos con latencias notablemente menores (0,85 ms a 2,20 ms), y solo supera a YOLOv8s y modelos mas pequenos de la familia. En mAP@50-95 el orden es mas favorable: 45,56 frente a 45,31 de RF-DETR Small. Los datos apuntan a que, con esta receta, el modelo extra large de YOLO11 no ofrece una ventaja clara frente a alternativas de la misma zoo en coste/rendimiento.

## Limitaciones y advertencias
- **Desbalanceo de clases**: las notas del autor indican que `swimmer` y `boat` suman cerca del 87% de las cajas del conjunto de entrenamiento, mientras que `life_saving_appliances` es solo el 1,60%. Por clase, `life_saving_appliances` obtiene tan solo 39,70% de mAP@50 y 18,13% de mAP@50-95 con muy pocos ejemplos de evaluacion; su fiabilidad practica es baja.
- **Objetos pequenos y de bajo contraste**: aproximadamente el 79% de las cajas cubren menos del 0,1% del area de imagen. El recall global (72,46%) refleja que los nadadores y boyas pequenos son el punto debil frente a las embarcaciones (96,69% de mAP@50).
- **Split de evaluacion no oficial**: no existe etiquetado publico para el split `test`; los resultados se miden sobre `valid`. Las cifras no son directamente comparables con las de la tabla oficial del leaderboard de SeaDronesSee.
- **Evaluacion no verificada**: los resultados estan marcados como no verificados en el model-index.
- **Sin evaluacion fuera de dominio**: la generalizacion a escenas aereas no maritimas, a condiciones de luz o de agua distintas, o a altitudes fuera del rango de captura del dataset no ha sido probada.
- **Latencia sin NMS**: las cifras de 4,32 ms excluyen el post-procesado de supresion no maxima, obligatorio en un detector basado en cajas, por lo que el tiempo por imagen en produccion sera mayor.
- **Licencia AGPL-3.0**: impone obligaciones de copyleft en el uso en red y redistribucion; debe revisarse explicitamente antes de integrar el modelo en un producto comercial cerrado.
- **Sin soporte multilingue ni de lenguaje**: cualquier aplicacion textual debe construirse con otro componente; este modelo solo devuelve detecciones.
- **Dependencia de la libreria `ultralytics`**: el uso practico esta ligado a esa biblioteca, lo que arrastra sus propios terminos y requisitos de version.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolo11x
- Dataset SeaDronesSee (Hub): https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper SeaDronesSee (arXiv): https://arxiv.org/abs/2105.01922
- Paper de analisis de la arquitectura YOLO11 (arXiv): https://arxiv.org/abs/2410.17725
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
