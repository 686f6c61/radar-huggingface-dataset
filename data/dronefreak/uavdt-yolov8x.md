# dronefreak/uavdt-yolov8x

## Resumen

`dronefreak/uavdt-yolov8x` es un detector de objetos basado en YOLOv8x (Ultralytics) afinado sobre el conjunto de datos UAVDT para la deteccion de vehiculos en imagenes aereas captadas por drones. Lo publica el usuario `dronefreak` como parte de su zoo de modelos de DetectionBench, un banco de comparacion en el que se evalua la misma receta de entrenamiento sobre distintas familias de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR).

El modelo resuelve un problema concreto: la deteccion de objetos muy pequenos (la caja mediana ocupa solo el 0,14 % del area de la imagen) en imagenes de vigilancia aerea, con tres clases (coche, camion y autobus) y un fuerte desequilibrio de clases (el 94,6 % de las cajas anotadas son coches). Su interes actual es mas metodologico que de producto: sirve como referencia reproducible de un detector grande y de alta resolucion (1024 px) dentro de una comparativa abierta de arquitecturas.

El modelo tiene 68,2 millones de parametros, 660,0 GFLOPs a 1024 px y una latencia declarada de 11,71 ms (85 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. No es un modelo de lenguaje: no tiene ventana de contexto, no procesa texto y no soporta tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8x (Ultralytics), tarea de deteccion de objetos |
| Parametros totales | 68.213.577 (68,2 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (la model card solo cita motores TensorRT bf16 para medir latencia) |
| Idiomas soportados | No aplica; no es un modelo de lenguaje |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch), repositorio con safetensors y 0,3 GB de tamano |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv8x de Ultralytics: un detector de una sola etapa con backbone y cuello convolucionales y cabecera de deteccion sin anclas. El autor parte del modelo base `Ultralytics/YOLOv8` y lo afina sobre el conjunto UAVDT mediante su receta DetectionBench.

Los hiperparametros declarados son: 30 epocas maximas (se detuvo en la 14), paciencia de early stopping de 8, tamano de lote 8, resolucion de entrada de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. No se indica el numero total de tokens ni composicion de datos al uso, pero si las cifras clave del dataset: unas 40,7 mil imagenes etiquetadas procedentes de 50 secuencias de video, con division de validacion separada por secuencia (no por fotograma) para evitar fuga entre conjuntos. La densidad media de instancias por imagen es de 15,7 en entrenamiento, 28,0 en validacion y 22,7 en test, ya que las particiones contienen secuencias distintas.

El conjunto UAVDT se distribuye solo para fines de investigacion y el autor no lo replica en el Hub; debe obtenerse de su fuente oficial. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni modo de razonamiento, porque no aplican a este dominio.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones, en tres clases: coche, camion y autobus.
- Deteccion de objetos muy pequenos, con resolucion de inferencia configurable (los resultados declarados son a 1024 px).
- Inferencia de alta velocidad: 11,71 ms por imagen en TensorRT bf16, sin incluir NMS, sobre RTX 4070 SUPER.
- Integracion directa con la libreria Ultralytics (`YOLO(...)` y `model.predict(...)`).
- Exportacion a formatos de despliegue compatibles con Ultralytics (TensorRT, ONNX, etc.); la model card solo documenta latencias en TensorRT bf16.
- No soporta tool calling, function calling, agentes ni razonamiento multiturno.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de vision-lenguaje ni salida textual de ningun tipo.

## Casos de uso

- Deteccion de trafico en grabaciones de dron: el modelo localiza coches, camiones y autobuses en fotogramas de video aereo a 1024 px; su rendimiento es especialmente bueno en la clase coche (mAP@50 de 71,98), por lo que resulta util para conteo y trazas preliminares en tramos con predominio de turismos.
- Linea base para proyectos de investigacion en deteccion aerea de objetos pequenos: al estar integrado en DetectionBench, permite reproducir la evaluacion y comparar directamente con YOLOv8m, YOLO11x, RF-DETR o YOLO26 usando la misma receta, lo que ahorra reentrenar cada arquitectura desde cero.
- Prototipado rapido de sistemas de vigilancia de trafico con Ultralytics: carga con `hf_hub_download` y `YOLO(...)` en pocas lineas y se ejecuta en Python; adecuado para validar un pipeline de captura, inferencia y visualizacion antes de invertir en un modelo propio.
- Investigacion sobre desequilibrio de clases: el modelo y su evaluacion por clase (coche 71,98, camion 9,59, autobus 9,85 en mAP@50) sirven como punto de partida documentado para estudiar tecnicas de reequilibrio o aumento de datos en clases minoritarias.
- Generacion de datos etiquetados asistida en vehiculos: en flujos de alta densidad de turismos, las detecciones pueden pre-etiquetarse para revision humana, lo que reduce trabajo manual en la clase dominante.
- Evaluacion comparativa de motores de inferencia: las cifras de latencia y la configuracion TensorRT del autor permiten contrastar el rendimiento de un detector grande a 1024 px en GPUs de gama media antes de escalar a hardware de produccion.
- Monitorizacion y analitica en escenarios de baja criticidad: con advertencias por la baja precision en camiones y autobuses, puede emplearse en cuadros de mando o estadisticas exploratorias donde el error no tenga consecuencias operativas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros), sobre el split de test de UAVDT a 1024 px con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall se miden en la confianza del mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 30,47 |
| mAP@50-95 (%) | 17,66 |
| Precision (%) | 39,61 |
| Recall (%) | 36,16 |
| Parametros | 68,2 M |
| FLOPs | 660,0 B a 1024 px |
| Latencia | 11,71 ms (85 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Rendimiento por clase (split de test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| coche | 71,98 | 39,28 |
| camion | 9,59 | 6,57 |
| autobus | 9,85 | 7,12 |

Comparativa dentro del zoo UAVDT del propio autor (misma receta; latencias en TensorRT bf16 a 1024 px salvo RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x (este modelo) | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | – |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | – |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Nota del autor: la latencia es de la red sin NMS en YOLOv8, YOLOv9, YOLO11 y YOLO26, y el guion significa no medido. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio pesa 0,3 GB (pesos `best.pt` para 68,2 M de parametros), por lo que la huella de memoria en precision FP32 ronda el orden de decenas de MB en pesos, con overhead adicional por activaciones que depende del lote y de la resolucion de entrada (1024 px).
- GPU recomendadas: el autor mide latencias en una RTX 4070 SUPER con TensorRT bf16, batch 1, obteniendo 11,71 ms por imagen sin NMS. Ello indica que cabe y funciona en GPU de consumo de gama alta; no se aportan datos para A100, H100 u otras.
- Compatibilidad con GPU de consumo: si, segun la medicion del autor en RTX 4070 SUPER; no hay datos para GPUs de gama media o inferior.
- Opciones de despliegue: Ultralytics (libreria oficial), con exportacion a TensorRT bf16 (verificada en la model card) y, por compatibilidad general de Ultralytics, otros formatos de exportacion no documentados aqui. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 11,71 ms (85 FPS) por imagen, TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS.

## Comparativa con modelos similares

Todos los modelos siguientes pertenecen al mismo zoo UAVDT del autor y comparten receta y evaluacion, por lo que la comparacion es directamente valida. Los datos de parametros, contexto y licencia de los alternativos no se detallan en la informacion disponible salvo la latencia y metricas mostradas.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLOv8x (este modelo) | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 | AGPL-3.0 |
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 | no disponible |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 | no disponible |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 | no disponible |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 | no disponible |

Lectura practica: YOLOv8x queda por detras en mAP de alternativas mas pequenas y casi tres veces mas rapidas en latencia (YOLO26m, RF-DETR Medium), que tambien ofrecen precision y recall muy superiores en el caso de RF-DETR. YOLOv8x solo presenta un recall ligeramente inferior a YOLOv8m y YOLO11x y una precision intermedia.

## Limitaciones y advertencias

- Desequilibrio de clases severo: el coche supone el 94,6 % de las cajas anotadas, frente al 3,1 % de camion y el 2,3 % de autobus. Las metricas de camion y autobus se calculan sobre pocos ejemplos y el rendimiento por clase es muy bajo (mAP@50 de 9,59 y 9,85 frente a 71,98 en coche).
- Objetos muy pequenos: la caja mediana cubre el 0,14 % del area de la imagen (media 0,26 %). El autor advierte que los valores absolutos de mAP son bajos para todas las arquitecturas y que las cifras deben leerse como comparativa relativa, no como detector de calidad de produccion.
- Frames altamente correlacionados: las cerca de 40,7 mil imagenes etiquetadas proceden de 50 secuencias de video, con fotogramas consecutivos casi duplicados. La diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes; las 50 secuencias de UAVDT solo de seguimiento no tienen etiquetas de deteccion y quedan excluidas.
- Densidad distinta por particion: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque las particiones contienen secuencias diferentes. Las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft. Cualquier uso en servicio en red requiere distribuir el codigo fuente modificado o integrarlo bajo la misma licencia; conviene revisarlo legalmente antes de un despliegue comercial cerrado.
- Datos solo para investigacion: UAVDT se distribuye unicamente con fines de investigacion y sin permiso de redistribucion, por lo que su uso fuera de ese contexto no esta autorizado y el dataset no esta replicado en el Hub.
- Metricas no verificadas: todos los resultados del model-index figuran con `verified: false` y proceden del propio autor; no hay evaluacion independiente publicada.
- No es un modelo de lenguaje: carece de contexto textual, generacion de texto, razonamiento de multiples pasos, tool calling y capacidades multilingues; cualquier requisito de ese tipo debe cubrirse con otro componente.
- Precision medida en PyTorch, no sobre el motor TensorRT bf16; y la latencia notificada excluye el coste de NMS, por lo que el rendimiento real por imagen en un pipeline completo sera mayor que el reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8x
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench (codigo y evaluacion): https://github.com/dronefreak/DetectionBench
- Demostracion en video (assets del repositorio): https://huggingface.co/dronefreak/uavdt-yolov8x/resolve/main/assets/demo_banner.mp4
- Poster de la demostracion: https://huggingface.co/dronefreak/uavdt-yolov8x/resolve/main/assets/demo_banner_poster.jpg
- Modelo base YOLOv8 (Ultralytics): https://huggingface.co/Ultralytics/YOLOv8
