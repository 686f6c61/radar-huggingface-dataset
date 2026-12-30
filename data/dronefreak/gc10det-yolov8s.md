# dronefreak/gc10det-yolov8s

## Resumen

`dronefreak/gc10det-yolov8s` es un checkpoint de deteccion de objetos YOLOv8s (Ultralytics) afinado sobre el conjunto de datos GC10-DET, una coleccion de 2.300 imagenes de linea en escala de grises de superficies de acero laminado con 10 clases de defectos superficiales. Lo publica el usuario dronefreak dentro del proyecto DetectionBench y esta pensado para inspeccion industrial y control de calidad en fabricacion metalica.

El modelo resuelve la localizacion y clasificacion de defectos como aranazos, inclusiones, manchas de aceite y lineas de soldadura sobre imagenes industriales, un escenario donde los detectores genericos de escenas naturales rinden peor por la diferencia de dominio. Con 11,2 M de parametros y 28,6 GFLOPs a 640 px, esta disenado para inferencia de baja latencia en linea de produccion.

Su relevancia actual radica en que forma parte de un zoo comparativo con receta y evaluacion homogeneas (YOLOv8n/s/m, YOLO11, YOLO26 y RF-DETR), lo que permite evaluar compromisos de precision y latencia en un mismo protocolo. El checkpoint obtiene 72,54 % de mAP@50 y 37,79 % de mAP@50-95 en el split de test declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, CNN con cuello PAN-FPN y cabeza desacoplada; Ultralytics YOLOv8) |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de inferencia de 640 px segun la evaluacion del autor) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub) y `best.pt` (PyTorch, usado en el ejemplo de inicio rapido) |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una etapa basado en una red troncal convolucional con bloques C2f, cuello de agregacion de caracteristicas tipo PAN-FPN y cabeza de deteccion desacoplada con asignacion de etiquetas dinamica. El checkpoint parte de los pesos Ultralytics/YOLOv8 y se afina sobre el dataset dronefreak/GC10-DET con la receta de DetectionBench: 180 epocas configuradas con parada temprana en la epoca 80, paciencia 25, tamano de imagen de 640 px, batch automatico, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0.

El dataset tiene 2.300 imagenes en total (1.840 de entrenamiento) repartidas en un split determinista 80/10/10 generado con semilla sobre la lista de imagenes ordenada y despues mezclada, ya que el articulo original de GC10-DET no define division oficial. La distribucion es dispersa y desequilibrada: 1,55 instancias por imagen de media (mediana 1, maximo 11), `silk_spot` concentra el 24,8 % de las cajas y `crease` solo tiene 74 instancias (2,1 %). No se menciona RLHF ni tecnicas de ajuste por refuerzo, al no tratarse de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes: localizacion con cajas delimitadoras y clasificacion en 10 clases de defectos superficiales de acero laminado (`crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot`, `welding_line`).
- Inferencia sobre imagenes industriales de linea en escala de grises, con cajas grandes y poco densas (mediana del 3,48 % del area de la imagen).
- Integracion con la libreria Ultralytics (`YOLO(...).predict` y `results[0].show()` segun el ejemplo del autor).
- Exportacion y despliegue con TensorRT en bf16, con latencia de red de 0,80 ms por imagen a 640 px en una RTX 4070 SUPER (sin NMS).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No se declaran capacidades de vision-lenguaje, segmentacion, audio ni modo de razonamiento.

## Casos de uso

- Inspeccion en linea de produccion de acero laminado: el modelo procesa imagenes de camaras de linea con 0,80 ms de latencia de red en TensorRT bf16, lo que permite evaluar cada fotograma dentro del ciclo de la linea y marcar piezas con defectos en tiempo real.
- Control de calidad automatizado en planta: las 10 clases cubren defectos tipicos de laminacion (`rolled_pit`, `punching_hole`, `welding_line`, `waist_folding`), de modo que se puede generar un informe por lote con conteo y tipo de defecto detectado.
- Clasificacion y triaje de imagenes archivadas: con 1,55 instancias por imagen de media, el modelo es adecuado para procesar imagenes individuales de pieza completa y decidir si requieren revision humana.
- Deteccion de defectos graves con alta prioridad: clases como `rolled_pit` (99,5 % mAP@50) y `crescent_gap` (97,39 %) permiten construir alertas de rechazo automatico para los defectos mejor detectados.
- Prototipado rapido de pipelines de inspeccion: al cargarse con `ultralytics` y `best.pt`, se puede integrar en un script de Python en pocas lineas para validar viabilidad antes de invertir en un sistema dedicado.
- Banco de comparacion de detectores: al compartir receta y evaluacion con el resto del zoo de DetectionBench (YOLOv8n/m, YOLO11, YOLO26, RF-DETR), sirve como referencia para elegir arquitectura segun el compromiso precision-latencia en el mismo dominio.
- Despliegue en hardware de borde: con 11,2 M de parametros y 28,6 GFLOPs a 640 px, es candidato para GPUs de gama media o Jetson, aunque no se proporcionan mediciones en esos dispositivos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1.

| Metrica | Valor |
|---|---:|
| mAP@50 | 72,54 % |
| mAP@50-95 | 37,79 % |
| Precision | 78,54 % |
| Recall | 65,23 % |
| Parametros | 11,2 M |
| FLOPs | 28,6 G a 640 px |
| Latencia | 0,80 ms (1256 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo GC10-DET publicado por el autor (mismo split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s (este modelo) | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase de este checkpoint:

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

Nota del autor: la latencia se midio en TensorRT bf16, batch 1, en una RTX 4070 SUPER, solo red y sin NMS para YOLOv8, YOLO11 y YOLO26; RF-DETR se evaluo a 384/512/576 px. La precision se midio en PyTorch, no en el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11,2 M de parametros en float32 (unos 45 MB de pesos) y activaciones a 640 px, cabe holgadamente en cualquier GPU consumer, pero no se publican cifras de memoria.
- GPU recomendadas: el autor reporta 0,80 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER. No se proporcionan medidas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: si, por el tamano del modelo; la medicion publicada es en RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (medida por el autor) y, al ser un YOLOv8 estandar, exportacion a ONNX/OpenVINO via Ultralytics; no se confirman formatos GGUF ni despliegue con vLLM/TGI/Ollama, que no aplican a un detector de vision.
- Latencia y throughput: 0,80 ms y 1256 FPS de red en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS (el postprocesado anadiria tiempo no cuantificado).
- Descargas en el Hub: 258 descargas y 0 likes en la fecha de actualizacion (2026-12-28).

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Small | no disponible | 76,07 | 42,51 | 1,64 | no disponible | zoo GC10-DET del autor |
| YOLO26s | no disponible | 75,77 | 38,15 | 0,85 | no disponible | zoo GC10-DET del autor |
| YOLOv8s (este modelo) | 11,2 M | 72,54 | 37,79 | 0,80 | AGPL-3.0 | Hugging Face |
| YOLOv8n | no disponible | 73,25 | 38,74 | 0,44 | AGPL-3.0 (Ultralytics) | zoo GC10-DET del autor |
| YOLO11s | no disponible | 72,54 | 35,07 | 0,79 | no disponible | zoo GC10-DET del autor |

Frente a alternativas del mismo zoo, RF-DETR Small lidera en mAP@50 (76,07) y mAP@50-95 (42,51) a costa de duplicar la latencia (1,64 ms frente a 0,80 ms). YOLOv8n ofrece una latencia casi mitad (0,44 ms) con mAP@50 similar, pero menor precision (67,99 % frente a 78,54 %). La licencia y los parametros de los demas modelos no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Sin split oficial: GC10-DET no define division train/valid/test, por lo que el reparto 80/10/10 se genero con semilla; los resultados no son comparables con articulos que usen otro split.
- Dataset pequeno: 1.840 imagenes de entrenamiento y 2.300 totales en 10 clases; las puntuaciones absolutas son sensibles al split concreto y las clases raras son ruidosas.
- Desequilibrio severo: `silk_spot` supone el 24,8 % de las cajas y `crease` solo 74 instancias (2,1 %); la puntuacion por clase de `crease` (42,08 mAP@50) e `inclusion` (26,1) debe interpretarse con cautela.
- Dominio visual distinto: imagenes industriales de linea en escala de grises de acero laminado, no escenas naturales; el rendimiento no es extrapolable a deteccion exterior o natural y viceversa.
- Escenas dispersas: 1,55 instancias por imagen (mediana 1) y cajas grandes (3,48 % del area), por lo que no hay evidencia de rendimiento en deteccion de objetos pequenos o densos.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de distribucion de codigo fuente en uso en red, lo que puede ser restrictivo para integracion comercial propietaria; debe revisarse con asesoramiento legal antes de produccion.
- Latencia reportada solo para red y sin NMS, y medida en una unica GPU (RTX 4070 SUPER) con TensorRT bf16; el rendimiento real en produccion dependera del postprocesado y del hardware.
- Precision medida en PyTorch y no sobre el motor bf16, por lo que puede haber pequenas diferencias respecto al despliegue final.
- Riesgo de falsos negativos en las clases con bajo recall global (65,23 %), relevante en control de calidad donde un defecto no detectado implica producto defectuoso entregado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base (Ultralytics YOLOv8): https://huggingface.co/Ultralytics/YOLOv8
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- Articulo del dataset (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
