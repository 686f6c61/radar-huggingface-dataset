# dronefreak/gc10det-yolo26m

## Resumen

gc10det-yolo26m es un detector de objetos YOLO26m afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de defectos superficiales en superficies metalicas. El modelo forma parte de DetectionBench, un marco de trabajo que entrena y evalua detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas en multiples conjuntos de datos del mundo real, lo que permite comparaciones reproducibles entre arquitecturas.

El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se especializa en diez clases de defectos industriales: arrugas, huecos en media luna, inclusiones, manchas de aceite, agujeros de punzonado, picaduras de laminacion, manchas de seda, pliegues de cintura, manchas de agua y lineas de soldadura. Con 21,84 millones de parametros y 75,4 GFLOPs a 640 px, se situa en la gama media de la familia YOLO26, lo que lo hace adecuado para inspeccion visual en entornos de fabricacion con requisitos de latencia moderados.

Su relevancia actual radica en que ofrece una referencia publica y reproducible para la deteccion de defectos superficiales con una licencia AGPL-3.0, algo poco habitual en el ecosistema de inspeccion industrial. El modelo declara un mAP@50 de 73,97 % y un mAP@50-95 de 36,94 % en el split de test de GC10-DET, resultados que lo colocan en la parte media de la tabla comparativa del propio proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen; 640 px en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo; pesos best.pt para Ultralytics |
| FLOPs | 75,4 B a 640 px |
| Tamano del repositorio | 0,1 GB |
| Tarea | object-detection |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa perteneciente a la familia YOLO26 de Ultralytics, con 21,9 millones de parametros y un coste computacional de 75,4 GFLOPs a una resolucion de entrada de 640 px. El modelo se obtiene por ajuste fino supervisado de los pesos preentrenados de YOLO26m sobre el conjunto GC10-DET, utilizando el framework Ultralytics YOLO. No se dispone de informacion detallada sobre la composicion exacta del dataset de preentrenamiento ni sobre el numero de tokens o imagenes empleados, ya que no aplica el concepto de tokens en este dominio.

El entrenamiento se enmarca en DetectionBench, cuyo objetivo es aplicar una receta de entrenamiento identica y un pipeline de evaluacion comun (`detectionbench-evaluate`) a todos los modelos comparados. Esto garantiza que las diferencias de rendimiento reflejen la arquitectura y no variaciones en el procedimiento de entrenamiento. La model card no detalla hiperparametros completos, aumento de datos ni estrategia de validacion mas alla de la configuracion de entrenamiento truncada en la informacion disponible. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes industriales con diez clases de defectos superficiales en metal.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Inferencia de alta velocidad gracias a la arquitectura YOLO de una etapa y 21,9 M de parametros.
- Evaluacion estandarizada mediante el pipeline de DetectionBench, con metricas mAP@50, mAP@50-95, precision, recall y F1.
- Integracion directa con la libreria Ultralytics para prediccion, validacion y exportacion.
- Capacidad de ajuste posterior sobre otros conjuntos de defectos o dominios industriales similares.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Inspeccion automatica de superficies metalicas en linea de produccion: el modelo detecta arrugas, inclusiones, manchas de aceite y picaduras en imagenes de camara industrial, permitiendo rechazar piezas defectuosas antes del ensamblaje. Su coste de 75,4 GFLOPs a 640 px lo hace viable en GPU de gama media embebida en la celda de fabricacion.
- Control de calidad en laminacion en frio: las clases rolled_pit y welding_line alcanzan mAP@50 de 99,5 % y 96,63 % respectivamente, por lo que el modelo es especialmente fiable para detectar picaduras de laminacion y lineas de soldadura en bobinas y chapas.
- Clasificacion y triaje de defectos en lotes historicos: integrado en un pipeline de vision por lotes, el modelo puede etiquetar automaticamente miles de imagenes de archivo para construir datasets de entrenamiento o informes de trazabilidad.
- Mantenimiento predictivo y analisis de causa raiz: al registrar la distribucion de clases detectadas por turno y linea, los ingenieros de proceso pueden correlacionar la aparicion de manchas de agua o aceite con fallos en el sistema de refrigeracion o lubricacion.
- Deteccion de defectos en componentes de automocion y electrodomesticos: las clases punching_hole y crescent_gap, con mAP@50 de 91,87 % y 96,72 %, permiten verificar taladros y geometrias de corte en piezas estampadas.
- Prototipado rapido de sistemas de inspeccion con Ultralytics: al cargarse con `YOLO(weights)` y ejecutar `model.predict(source=..., conf=0.25)`, el modelo sirve como linea base para comparar nuevas arquitecturas o tecnicas de aumento de datos dentro de DetectionBench.
- Despliegue en el borde para preclasificacion: con 21,9 M de parametros y pesos en un repo de 0,1 GB, es exportable a formatos ligeros para ejecutarse en dispositivos con recursos limitados y filtrar imagenes antes de un analisis mas profundo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET mediante el pipeline de DetectionBench (no verificados por un tercero):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 73,97 |
| mAP@50-95 | 36,94 |
| Precision | 75,7 |
| Recall | 68,19 |
| F1 | 71,75 |

Comparativa dentro del model zoo de GC10-DET publicado por el autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m (este modelo) | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase en el test de GC10-DET:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| crease | 31,02 | 15,79 |
| crescent_gap | 96,72 | 60,27 |
| inclusion | 38,43 | 9,81 |
| oil_spot | 56,38 | 24,57 |
| punching_hole | 91,87 | 46,21 |
| rolled_pit | 99,5 | 41,1 |
| silk_spot | 52,75 | 24,22 |
| waist_folding | 88,97 | 47,57 |
| water_spot | 87,46 | 52,34 |
| welding_line | 96,63 | 47,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21,9 M de parametros en FP32 los pesos ocupan aproximadamente 87 MB, y el pico de memoria en inferencia a 640 px se situa tipicamente por debajo de 2 GB, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento o ajuste fino se recomienda una GPU de 16 GB o superior (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en GPUs integradas con soporte CUDA o en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Ultralytics (nativo), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante la propia libreria; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada; los 75,4 GFLOPs a 640 px permiten estimar una latencia de decenas de milisegundos en GPU de gama media, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gc10det-yolo26m | 21,9 M | 73,97 | 36,94 | AGPL-3.0 | Hugging Face |
| YOLO26s | no disponible | 75,77 | 38,15 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO26n | no disponible | 74,25 | 38,31 | AGPL-3.0 (Ultralytics) | Hugging Face |
| RF-DETR Small | no disponible | 76,07 | 42,51 | no disponible | Hugging Face |
| YOLOv8n | no disponible | 73,25 | 38,74 | AGPL-3.0 (Ultralytics) | Hugging Face |

En esta comparativa, YOLO26s y YOLO26n superan ligeramente a YOLO26m en mAP@50 y mAP@50-95 con menor o similar coste, mientras que RF-DETR Small lidera en ambas metricas principales. El modelo destaca por su precision relativamente alta frente a YOLOv8n, aunque con menor recall que YOLO26s.

## Limitaciones y advertencias

- El rendimiento es muy desigual por clase: crease (31,02 % mAP@50) e inclusion (38,43 %) son claramente inferiores a rolled_pit (99,5 %) o crescent_gap (96,72 %), lo que limita su uso en aplicaciones donde esos defectos sean criticos.
- Los resultados no estan verificados por un tercero (`verified: false` en el model-index) y proceden del propio autor; deben tomarse como referencia y no como garantia.
- El modelo esta entrenado exclusivamente sobre GC10-DET, por lo que su generalizacion a otras superficies, iluminaciones o tipos de defecto no esta demostrada.
- Riesgo de falsos negativos en defectos sutiles o de bajo contraste, coherente con el recall global del 68,19 %.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones con el equipo legal antes de integrarlo en produccion.
- No dispone de capacidades multimodales, de razonamiento ni de procesamiento de lenguaje; es exclusivamente un detector de objetos.
- La model card esta truncada en la seccion de configuracion de entrenamiento, por lo que no se conocen todos los hiperparametros ni el numero exacto de imagenes de entrenamiento.
- No se publican datos sobre sesgos, robustez ante dominios cambiantes ni comportamiento con imagenes de baja resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26m
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Paper de referencia (arxiv:2606.03748): https://arxiv.org/abs/2606.03748
