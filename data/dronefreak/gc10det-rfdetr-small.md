# dronefreak/gc10det-rfdetr-small

## Resumen

`dronefreak/gc10det-rfdetr-small` es un detector de objetos RF-DETR Small ajustado (fine-tuning) sobre el conjunto de datos GC10-DET de defectos superficiales en acero laminado. Lo publica el usuario dronefreak como parte del zoo de modelos de DetectionBench, un proyecto que aplica una receta de entrenamiento y evaluacion comun a varios detectores para compararlos de forma homogenea. El modelo parte de `Roboflow/rf-detr-small` y se distribuye con licencia Apache 2.0.

El problema que resuelve es la inspeccion automatica de superficies metalicas en entornos industriales: detectar diez tipos de defecto (arrugas, inclusiones, manchas de aceite, poros de punzonado, lineas de soldadura, entre otros) en imagenes de linea en escala de grises. El modelo tiene 32,1 millones de parametros y, segun el autor, alcanza 76,07 de mAP@50 y 42,51 de mAP@50-95 en el split de test de GC10-DET, con una latencia de 1,64 ms por imagen (610 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque RF-DETR es una arquitectura de deteccion en tiempo real basada en transformer presentada en ICLR 2026, y este checkpoint demuestra su aplicacion a un dominio industrial concreto con datos escasos (1.840 imagenes de entrenamiento). Ademas, la model card documenta de forma transparente las limitaciones del split y del conjunto, lo que facilita evaluar si el modelo es trasladable a un caso real de control de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector transformer basado en DINOv2, con backbone preentrenado) |
| Parametros totales | 32,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 512 px en evaluacion) |
| Tipos de cuantizacion | no disponible (la model card menciona inferencia en TensorRT bf16, no cuantizacion del checkpoint) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y PyTorch (`checkpoint_best_total.pth`); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Small, un detector de objetos en tiempo real de la familia RF-DETR (Real-Time Detection Transformer), presentada en el articulo `arxiv:2511.09554` (ICLR 2026). La arquitectura combina un backbone de vision tipo DINOv2 (referenciado en `arxiv:2304.07193`) con un decodificador transformer de deteccion, y segun la model card no requiere NMS en la etapa de inferencia. El checkpoint se obtiene por fine-tuning de `Roboflow/rf-detr-small`.

El ajuste se realizo con DetectionBench sobre GC10-DET: 180 epocas configuradas, detenido en la epoca 47, paciencia 25, batch de 6, imagenes a 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto tiene 2.300 imagenes (1.840 de entrenamiento) y 10 clases de defecto. La model card indica que GC10-DET no define un split oficial, por lo que el adaptador crea un split determinista 80/10/10 sobre la lista de imagenes ordenada y barajada con semilla. No se menciona uso de RLHF, DPO ni etapas de alineacion, algo esperable en un modelo de deteccion.

## Capacidades

- Deteccion de objetos en imagenes industriales en escala de grises de superficies de acero laminado.
- Clasificacion y localizacion de 10 clases de defecto: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Inferencia en tiempo real: 1,64 ms por imagen (610 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red.
- Sin NMS: la prediccion es directa del decoder transformer.
- API de prediccion sencilla mediante la libreria `rfdetr` (`model.predict("image.jpg", threshold=0.25)`).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un modelo puramente de vision.
- No hay modo thinking, vision multimodal ni audio.

## Casos de uso

- Inspeccion en linea de bobinas de acero: el modelo procesa imagenes de camaras de linea en grises a 512 px y marca defectos como `rolled_pit` o `welding_line`, que en la evaluacion obtienen 100,0 y 99,45 de mAP@50 respectivamente, lo que permite descartar material defectuoso en la propia linea de produccion.
- Control de calidad en fabricacion de chapa: con 87,86 de precision a umbral de maximo F1, se usa como filtro previo para reducir falsos positivos antes de la revision humana de las piezas marcadas.
- Monitorizacion de plantas con deteccion en tiempo real: los 610 FPS en TensorRT bf16 sobre una GPU de gama media permiten procesar varias camaras simultaneamente en un unico servidor.
- Generacion de conjuntos de datos etiquetados asistida: el modelo puede preetiquetar imagenes nuevas de superficies metalicas y un operario solo revisa y corrige, reduciendo el coste de anotacion.
- Integracion en pipelines de mantenimiento predictivo: al detectar manchas de aceite (`oil_spot`, 69,72 de mAP@50) o inclusiones (`inclusion`, 37,42), se pueden disparar alertas de mantenimiento o ajustes de proceso.
- Baseline para nuevos dominios industriales: DetectionBench y este checkpoint sirven como punto de partida reproducible para ajustar RF-DETR a otros conjuntos de defectos con la misma receta.
- Demostraciones y prototipos de inspeccion visual: la API de `rfdetr` y el checkpoint en `.pth` permiten montar una demo en minutos con una sola GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de GC10-DET, a 512 px, metrica de Supervision mAP. Precision y recall se calculan en el umbral de confianza que maximiza F1 (IoU 0,5).

| Metrica | Valor |
|---|---:|
| mAP@50 | 76,07 |
| mAP@50-95 | 42,51 |
| Precision | 87,86 |
| Recall | 65,03 |
| Latencia | 1,64 ms (610 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo GC10-DET de DetectionBench (mismos datos y receta; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px; NMS de YOLOv8 y YOLO11 no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **RF-DETR Small (este modelo)** | **76,07** | **42,51** | **87,86** | **65,03** | **1,64** |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase de este checkpoint:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 25,05 | 12,4 |
| crescent_gap | 97,66 | 60,76 |
| inclusion | 37,42 | 9,83 |
| oil_spot | 69,72 | 26,69 |
| punching_hole | 85,23 | 47,21 |
| rolled_pit | 100,0 | 70,0 |
| silk_spot | 67,2 | 29,15 |
| waist_folding | 88,36 | 55,35 |
| water_spot | 90,57 | 59,33 |
| welding_line | 99,45 | 54,41 |

## Requisitos de hardware

- Parametros: 32,1 M. El tamano del repo es de 0,3 GB; la model card advierte que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano exacto de los pesos ni la VRAM.
- VRAM estimada: no disponible como cifra oficial. Con 32,1 M de parametros y entrada de 512 px, cabe holgadamente en cualquier GPU consumer moderna; la medicion de latencia se hizo en una RTX 4070 SUPER.
- GPUs recomendadas: RTX 4070 SUPER para la latencia declarada (1,64 ms en TensorRT bf16). Por encima, cualquier GPU Ampere o superior (A100, H100, RTX 4090) reducira aun mas la latencia. No se han publicado mediciones en A100 ni H100.
- GPU consumer: si, cabe en RTX 4060, 4070, 4080, 4090 y equivalentes; no se proporcionan cifras de VRAM exactas.
- Despliegue: libreria `rfdetr` (PyTorch) y TensorRT bf16, que es la configuracion usada en la medicion de latencia. No se documenta soporte de llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 1,64 ms por imagen, 610 FPS, batch 1, TensorRT bf16, RTX 4070 SUPER, solo red y sin NMS. La precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Small (este) | 32,1 M | imagen 512 px | 76,07 | Apache 2.0 | Hugging Face, `dronefreak/gc10det-rfdetr-small` |
| RF-DETR Medium | no disponible | imagen 576 px | 75,93 | no disponible | zoo DetectionBench |
| RF-DETR Nano | no disponible | imagen 384 px | 70,17 | no disponible | zoo DetectionBench |
| YOLO26s | no disponible | imagen 640 px | 75,77 | no disponible | zoo DetectionBench |
| YOLO11s | no disponible | imagen 640 px | 72,54 | no disponible | zoo DetectionBench |

Frente a los YOLO, RF-DETR Small obtiene el mejor mAP@50 y mAP@50-95 del zoo, con mayor precision (87,86 frente a 77,16 de YOLO26s) pero menor recall (65,03 frente a 74,07) y mayor latencia que YOLO26n o YOLOv8n. La comparativa de parametros y licencias de los modelos alternativos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Split no oficial: GC10-DET no define division train/valid/test en su articulo; este adaptador crea un split determinista 80/10/10 con semilla. Los resultados no son directamente comparables con articulos que usen otro split.
- Conjunto pequeno: 2.300 imagenes totales (1.840 de entrenamiento) y 10 clases; las puntuaciones absolutas son sensibles al split concreto y las clases raras son ruidosas.
- Desbalance severo de clases: `silk_spot` supone el 24,8 % de las cajas, mientras que `crease` tiene solo 74 instancias (2,1 %) en todo el conjunto; su mAP@50 de 25,05 se mide sobre muy pocos ejemplos y debe interpretarse con cautela. `inclusion` tambien es baja (37,42 de mAP@50, 9,83 de mAP@50-95).
- Imagenes dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11), con cajas grandes (mediana del 3,48 % del area de la imagen). No es un problema de deteccion de objetos pequenos ni de escenas densas; el rendimiento en escenas congestionadas no esta evaluado.
- Dominio visual distinto: GC10-DET son imagenes industriales de linea en escala de grises, no escenas naturales. Los resultados no dicen nada sobre el rendimiento en deteccion exterior o natural, ni viceversa; es el primer conjunto de inspeccion industrial de DetectionBench.
- Riesgo de falsos positivos y negativos: con recall de 65,03 y precision de 87,86 al umbral de maximo F1, un 35 % de los defectos no se detectan en ese punto de operacion; en produccion habria que ajustar el umbral segun el coste de cada error.
- Advertencia del autor: el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Licencia Apache 2.0: permite uso comercial y modificacion siempre que se mantengan los avisos de copyright y atribucion; no hay restricciones adicionales documentadas.
- La precision se midio en PyTorch y la latencia en TensorRT bf16; no se ha verificado que ambas configuraciones den resultados identicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-small
- Conjunto de datos GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Articulo DINOv2: https://arxiv.org/abs/2304.07193
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Articulo original de GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
