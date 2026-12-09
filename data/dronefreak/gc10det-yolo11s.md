# dronefreak/gc10det-yolo11s

## Resumen

gc10det-yolo11s es un detector de objetos YOLO11s afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de inspeccion visual de defectos superficiales en superficies metalicas. El modelo parte de los pesos preentrenados de Ultralytics/YOLO11 y se entrena y evalua dentro de DetectionBench, un marco de trabajo para comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas. Con 9,46 millones de parametros y 21,7 GFLOPs a 640 px, es un modelo compacto orientado a despliegue en entornos industriales con recursos limitados.

La relevancia de este modelo no reside en una innovacion arquitectonica propia, sino en su funcion como referencia reproducible: permite comparar YOLO11s contra otras familias (YOLOv8, YOLO26, RF-DETR) sobre el mismo dataset y la misma tuberia de evaluacion. Su tarea es la deteccion de diez clases de defectos metalurgicos (arrugas, inclusiones, poros, manchas de aceite y agua, lineas de soldadura, entre otras), lo que lo situa en el ambito del control de calidad automatizado en manufactura.

El modelo se distribuye bajo licencia AGPL-3.0, con pesos en formato PyTorch (.pt) y safetensors, y se carga mediante la libreria Ultralytics. No es un modelo de lenguaje ni procesa texto: es exclusivamente un detector de imagenes, por lo que las filas de la ficha relativas a contexto, idiomas o cuantizacion de pesos se indican como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (CNN de deteccion en una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 9.461.646 (9,5 M) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, best.pt) y safetensors |
| FLOPs | 21,7 GFLOPs a 640 px |
| Tarea | Deteccion de objetos (object-detection) |
| Dataset de entrenamiento | GC10-DET (dronefreak/GC10-DET) |
| Modelo base | Ultralytics/YOLO11 (YOLO11s) |
| Libreria | ultralytics |
| Numero de clases | 10 |

## Arquitectura y entrenamiento

La arquitectura es YOLO11s, la variante pequena de la familia YOLO11 de Ultralytics: un detector de una sola etapa basado en redes convolucionales, con cuello de agregacion de caracteristicas multi-escala y cabecera de prediccion de cajas y clases. El modelo parte de pesos preentrenados en COCO y se afina sobre GC10-DET, un conjunto de imagenes de superficies metalicas con anotaciones de diez tipos de defecto. El entrenamiento se realiza con el framework Ultralytics YOLO; la model card no detalla el numero de epocas, el tamano de lote, la resolucion de entrenamiento ni la composicion exacta del split, por lo que esos datos se consideran no disponibles.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion (no aplicables a un detector). La innovacion metodologica del proyecto es externa al modelo: DetectionBench impone una receta de entrenamiento y una tuberia de evaluacion comunes (`detectionbench-evaluate`) para que las comparaciones entre detectores sean justas. La model card no menciona tecnicas como decodificacion especulativa, atencion lineal ni modulos hibridos.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica diez tipos de defectos superficiales en superficies metalicas (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot, welding_line).
- Prediccion de cajas delimitadoras con puntuaciones de confianza por clase, con umbral de confianza configurable en inferencia (`conf=0.25` en el ejemplo de la model card).
- Inspeccion visual industrial: disenado especificamente para control de calidad en manufactura y deteccion de defectos superficiales.
- Inferencia por imagen mediante la API de Ultralytics (`model.predict`), con soporte de visualizacion de resultados.
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingues: no es un modelo generativo de texto.
- No dispone de modo thinking, vision-lenguaje, audio ni otras modalidades mas alla de la imagen de entrada.

## Casos de uso

- Control de calidad en linea de produccion metalica: el modelo se integra en la camara de inspeccion de una planta para detectar en tiempo real defectos como poros, inclusiones o lineas de soldadura en piezas recien fabricadas, con 9,5 M de parametros y 21,7 GFLOPs que permiten inferencia en GPU de gama media o incluso CPU.
- Clasificacion y triaje de lotes rechazados: ante una pieza sospechosa, el detector localiza y etiqueta el tipo de defecto, lo que permite enrutar la pieza a retrabajo, chatarra o inspeccion manual segun la clase detectada.
- Auditoria de proveedores: procesar lotes de imagenes historicas de superficies metalicas para cuantificar la tasa de defectos por clase y comparar proveedores, aprovechando las metricas por clase publicadas (por ejemplo, mAP@50 de 99,5 en rolled_pit frente a 30,37 en inclusion).
- Generacion de datasets aumentados y preetiquetado: usar el modelo para preanotar nuevas imagenes de superficies metalicas y reducir el coste de etiquetado manual, revisando despues las detecciones de baja confianza.
- Investigacion en deteccion de defectos: servir como linea base reproducible dentro de DetectionBench para comparar nuevas arquitecturas o recetas de entrenamiento sobre GC10-DET con la misma tuberia de evaluacion.
- Despliegue en dispositivos de borde: al ser un modelo de 9,5 M de parametros, puede ejecutarse en GPUs de consumo o en hardware embebido con CUDA, lo que habilita inspeccion en camaras inteligentes o en estaciones de trabajo sin conexion a la nube.
- Monitorizacion de mantenimiento predictivo: detectar patrones de desgaste superficial (por ejemplo, aranas o marcas de rodadura) en componentes metalicos para programar sustituciones antes de fallos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET, con la tuberia de evaluacion de DetectionBench (metricas no verificadas de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 72,54 |
| mAP@50-95 | 35,07 |
| Precision | 72,39 |
| Recall | 66,80 |
| F1 | 69,48 |

Comparativa del zoo de modelos del autor sobre GC10-DET (mismos datos declarados):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s (este modelo) | 72,54 | 35,07 | 72,39 | 66,80 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95, %):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 32,91 | 11,09 |
| crescent_gap | 96,35 | 58,80 |
| inclusion | 30,37 | 9,40 |
| oil_spot | 52,90 | 22,06 |
| punching_hole | 89,63 | 47,11 |
| rolled_pit | 99,50 | 49,75 |
| silk_spot | 54,59 | 21,13 |
| waist_folding | 88,50 | 46,43 |
| water_spot | 89,66 | 56,37 |
| welding_line | 91,01 | 28,56 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precision FP32 (9,5 M de parametros, aproximadamente 38 MB de pesos) mas el coste de activaciones y buffers de inferencia; en la practica, menos de 2 GB en total a 640 px.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo tambien puede ejecutarse en CPU para lotes pequenos.
- Cabe holgadamente en GPU de consumo (RTX 3050, GTX 1660, RTX 4090) y en hardware embebido con soporte CUDA o incluso en CPU.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada; a modo de referencia cualitativa, 21,7 GFLOPs a 640 px es una carga ligera para GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | mAP@50-95 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s (este modelo) | 9,5 M | 72,54 | 35,07 | AGPL-3.0 | Hugging Face |
| YOLOv8s | no disponible | 72,54 | 37,79 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLO11n | no disponible | 70,44 | 40,09 | AGPL-3.0 | Ultralytics / Hugging Face |
| RF-DETR Small | no disponible | 76,07 | 42,51 | no disponible en esta ficha | Hugging Face / Roboflow |

El modelo queda en la zona media del zoo en mAP@50, empatado con YOLOv8s y por debajo de RF-DETR Small y YOLO26s, aunque con mejor mAP@50-95 que YOLO11n. La comparacion debe leerse con cautela: son resultados declarados por el mismo autor y no verificados de forma independiente.

## Limitaciones y advertencias

- Modelo especializado: solo detecta las diez clases de defectos de GC10-DET; no generaliza a otras clases ni a otros dominios visuales sin reentrenamiento.
- Clases con rendimiento muy bajo: inclusion (mAP@50 de 30,37) y crease (32,91) son practicamente inutilizables en produccion sin umbrales ajustados o datos adicionales; oil_spot y silk_spot tambien quedan por debajo del 55 % de mAP@50.
- Riesgo de falsos negativos: con un recall del 66,8 %, aproximadamente un tercio de los defectos reales no se detectan en el split de test, lo que es critico en control de calidad.
- Licencia AGPL-3.0: el uso comercial en un servicio en red puede obligar a liberar el codigo fuente del servicio; conviene revisar las implicaciones legales con el equipo juridico antes de desplegarlo en produccion.
- Resultados no verificados: las metricas son declaradas por el autor y no han sido replicadas de forma independiente.
- Sin datos de sesgo ni de robustez: no se documenta el comportamiento ante cambios de iluminacion, angulo, camara o material, factores habituales en entornos industriales.
- Sin informacion sobre cuantizacion ni exportaciones validadas: no se confirma el rendimiento tras exportar a ONNX, TensorRT o formatos de borde.
- Modelo de vision sin capacidades de texto: no debe evaluarse con criterios de modelos de lenguaje (contexto, idiomas, tool calling).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de referencia citado en los tags (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
