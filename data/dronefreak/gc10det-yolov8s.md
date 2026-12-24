# dronefreak/gc10det-yolov8s

## Resumen

gc10det-yolov8s es un detector de objetos YOLOv8s afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, centrado en la deteccion de defectos superficiales en acero laminado. El modelo parte de los pesos Ultralytics/YOLOv8 y se entrena con la receta y el arnes de evaluacion del proyecto DetectionBench, que el autor mantiene en GitHub. Tiene 11.159.502 parametros y 28,6 GFLOPs a 640 px, lo que corresponde a la variante small de la familia YOLOv8.

El problema que resuelve es la inspeccion automatica de calidad en entornos industriales: detectar diez tipos de defectos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imagenes de linea en escala de grises. Es relevante porque forma parte de un zoo de modelos comparados bajo la misma receta sobre GC10-DET, lo que permite elegir entre familias YOLO y RF-DETR con criterios homogeneos de evaluacion.

No es un modelo de lenguaje ni un modelo generativo: es un checkpoint de deteccion listo para inferencia con la libreria Ultralytics, distribuido en formato PyTorch (.pt) ademas de safetensors. Su interes practico esta en ser un punto de partida afinado para pipelines de control de calidad, no en capacidades conversacionales ni multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, CNN, familia Ultralytics YOLOv8) |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px en entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (checkpoint PyTorch; admite exportacion a otros formatos via Ultralytics, no documentado en la model card) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | best.pt (PyTorch) y safetensors; libreria ultralytics / pytorch |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una etapa basado en CNN con cabeza de deteccion sin anclas, integrada en el framework Ultralytics. El checkpoint parte de Ultralytics/YOLOv8 y se afina sobre GC10-DET, un conjunto de imagenes industriales en escala de grises de superficies de acero laminado. El entrenamiento uso 180 epocas con parada anticipada en la epoca 80, paciencia 25, batch automatico, resolucion de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0.

No se documenta en la model card el numero de tokens (no aplica), la composicion detallada del dataset mas alla de las 2.300 imagenes totales y 1.840 de entrenamiento en 10 clases, ni el uso de tecnicas de RLHF o DPO (tampoco aplican a un detector). Como innovacion metodologica, el proyecto impone una particion determinista 80/10/10 sobre la lista de imagenes ordenada y barajada con semilla, porque el articulo original de GC10-DET no define split oficial. Esta particion condiciona la comparabilidad de las metricas con la literatura publicada.

## Capacidades

- Deteccion de objetos por caja delimitadora en imagenes de superficies metalicas, con diez clases de defecto.
- Localizacion de defectos en imagenes de linea en escala de grises de acero laminado.
- Inferencia mediante la API de Ultralytics (`YOLO(...).predict(...)`) con umbral de confianza configurable.
- Evaluacion integrada con `model.val()` de Ultralytics y metricas mAP@50, mAP@50-95, precision y recall.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de audio o vision-lenguaje.
- Capacidades multilingues: no aplica.
- Capacidad especial: pertenece a un zoo de modelos GC10-DET evaluados bajo una receta comun (YOLOv8, YOLO11, YOLO26, RF-DETR), util para comparacion controlada.

## Casos de uso

- Control de calidad en linea de produccion de acero: el modelo inspecciona imagenes de linea en escala de grises y marca defectos como rolled_pit o crescent_gap (mAP@50 de 99,5 y 97,39 respectivamente), lo que permite descartar bobinas o chapas con alta fiabilidad en esas clases.
- Clasificacion y triaje de defectos en planta: con precision del 78,54 % al mejor F1 sobre el test, el detector puede alimentar un sistema de alertas que priorice revision humana en las clases con menor rendimiento (inclusion, crease, silk_spot).
- Integracion en pipelines de inspeccion automatizada: al cargarse con Ultralytics y Hugging Face Hub (`hf_hub_download`), se integra en scripts Python existentes de vision industrial sin reentrenamiento.
- Punto de partida para ajuste fino en dominios cercanos: al estar afinado sobre imagenes industriales, sirve como inicializacion para otras lineas de fabricacion con imagenes metalicas similares.
- Evaluacion comparativa de detectores: el zoo del proyecto permite seleccionar entre YOLOv8s, YOLOv8n, YOLO11, YOLO26 y RF-DETR segun el compromiso entre mAP y recursos, usando este checkpoint como referencia de la familia YOLOv8s.
- Analisis de defectos en imagenes historicas de inspeccion: util para reprocesar archivos de linea ya capturados y medir la prevalencia de cada clase de defecto a lo largo del tiempo.
- Prototipado de sistemas de vision en investigacion: la receta reproducible (semilla 0, particion determinista) facilita experimentos academicos sobre deteccion de defectos superficiales.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test split de GC10-DET a 640 px, evaluados con `val` de Ultralytics (conf 0,001, IoU 0,7; precision y recall al mejor F1). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 72,54 |
| mAP@50-95 (%) | 37,79 |
| Precision (%) | 78,54 |
| Recall (%) | 65,23 |
| Parametros | 11,2 M |
| FLOPs | 28,6 B @ 640 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 42,08 | 20,01 |
| crescent_gap | 97,39 | 55,56 |
| inclusion | 26,1 | 7,08 |
| oil_spot | 54,88 | 23,11 |
| punching_hole | 89,64 | 51,2 |
| rolled_pit | 99,5 | 69,65 |
| silk_spot | 46,19 | 18,8 |
| waist_folding | 90,77 | 51,81 |
| water_spot | 90,79 | 55,12 |
| welding_line | 88,07 | 25,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tamano (11,2 M de parametros y 28,6 GFLOPs a 640 px), cabe con holgura en GPU de consumo, pero no se documentan cifras concretas.
- GPU recomendadas: no disponible en la model card.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (11,2 M) y FLOPs (28,6 B), aunque no se especifican modelos concretos.
- Opciones de despliegue: Ultralytics (PyTorch) via `YOLO`; descarga desde Hugging Face Hub con `hf_hub_download`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO, vLLM, llama.cpp ni TGI (estos ultimos no aplican a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Zoo de GC10-DET del mismo autor, evaluado con la misma receta y test split:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s (este modelo) | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

En mAP@50, YOLOv8s empata con YOLO11s (72,54) y queda por debajo de RF-DETR Small (76,07) y YOLO26s (75,77). Su recall (65,23) es de los mas bajos del zoo, mientras que su precision (78,54) es competitiva frente a YOLO11s (72,39) y YOLOv8n (67,99). No se comparan parametros ni licencias de los demas modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset presenta un desequilibrio severo de clases; `silk_spot` representa el 24,8 % de todas las cajas mientras que `crease` solo tiene 74 instancias (2,1 %), por lo que su rendimiento por clase es ruidoso y poco fiable.
- Riesgo de alucinacion: como detector de objetos no genera texto, pero puede producir falsos positivos en imagenes fuera del dominio de entrenamiento; la precision del 78,54 % al mejor F1 implica un porcentaje no trivial de detecciones incorrectas.
- Limitaciones de contexto o idioma: no aplica idioma; el dominio es exclusivamente imagenes industriales en escala de grises de acero laminado. Los resultados no dicen nada sobre deteccion en escenas naturales o exteriores.
- Tamano del dataset: solo 1.840 imagenes de entrenamiento (2.300 totales) en 10 clases, lo que hace las metricas sensibles a la particion concreta elegida.
- Particion no oficial: GC10-DET no define split train/valid/test en el articulo original; el autor crea uno determinista 80/10/10, de modo que los resultados no son directamente comparables con articulos que usen otra particion.
- Imagenes poco densas: promedio de 1,55 instancias por imagen (mediana 1, maximo 11), con cajas que ocupan una mediana del 3,48 % del area, por lo que no debe esperarse un rendimiento equivalente en tareas de deteccion de objetos pequenos o escenas congestionadas.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que impone obligaciones de liberacion de codigo modificado y puede ser problematica para uso comercial propietario; revisar implicaciones antes de integrar en productos cerrados.
- Caveat de produccion: las metricas estan declaradas por el autor y marcadas como no verificadas; no hay datos de latencia, throughput ni requisitos de hardware publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8s
- Dataset GC10-DET (autor): https://huggingface.co/datasets/dronefreak/GC10-DET
- Proyecto DetectionBench (GitHub): https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Articulo del dataset GC10-DET: https://doi.org/10.3390/s20061562
