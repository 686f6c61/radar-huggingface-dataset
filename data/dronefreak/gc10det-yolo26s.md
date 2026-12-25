# dronefreak/gc10det-yolo26s

## Resumen

gc10det-yolo26s es un detector de objetos YOLO26s afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de deteccion de defectos superficiales en acero laminado. El modelo parte de Ultralytics/YOLO26 y se entrena con la receta y el pipeline de evaluacion de DetectionBench, un proyecto del mismo autor orientado a comparar familias de detectores sobre un protocolo comun.

Se trata de un detector de una sola etapa con unos 10,0 millones de parametros y 22,8 GFLOPs a 640 px, pensado para inspeccion industrial en tiempo real. Sobre el split de test alcanza un mAP@50 del 75,77 % y un mAP@50-95 del 38,15 %, con una latencia reportada de 0,85 ms por imagen (1172 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER sin NMS.

Su relevancia radica en que es el primer dataset de inspeccion industrial dentro de DetectionBench y en que la arquitectura YOLO26 prescinde de NMS, lo que simplifica el despliegue en linea de produccion frente a generaciones anteriores (YOLOv8, YOLO11). La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 9.993.588 (~10,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; evaluacion en TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, best.pt (PyTorch); exportable a TensorRT |

## Arquitectura y entrenamiento

YOLO26 es la generacion de detectores de Ultralytics presentada en el articulo arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). La variante s (small) tiene 10,0 M de parametros y 22,8 GFLOPs a 640 px. Una de las caracteristicas tecnicas destacadas de esta familia es que es end-to-end y no requiere NMS posterior, lo que explica que la latencia reportada (0,85 ms) se mida solo como coste de red.

El ajuste fino se realizo con la receta de DetectionBench: 180 epocas configuradas con parada temprana en la 117, paciencia de 25, batch automatico, resolucion de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto GC10-DET contiene 2.300 imagenes (1.840 de entrenamiento tras el split 80/10/10 determinista generado por el autor) repartidas en 10 clases de defecto, con una media de 1,55 instancias por imagen. No se reporta el uso de RLHF/DPO ni tecnicas de refuerzo, algo esperable en un detector supervisado.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y clase asociada, en 10 categorias de defecto superficial: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia en tiempo real: 0,85 ms por imagen a 640 px en TensorRT bf16, sin paso de NMS.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`) y exportacion a TensorRT, entre otros formatos soportados por Ultralytics.
- Vision artificial industrial sobre imagenes de linea en escala de grises de acero laminado; no se reporta soporte para escenas naturales, video, texto, tool calling, agentes ni capacidades multilingues.
- Salida con confianza por deteccion (se recomienda umbral conf=0,25 en el ejemplo de la model card).

## Casos de uso

- Inspeccion en linea de acero laminado: el modelo analiza imagenes de camara de linea a 640 px y emite cajas con la clase de defecto; su latencia sub-milisegundo en TensorRT permite procesar cada fotograma de una linea de produccion sin acumular retraso.
- Control de calidad en fabricacion de chapa: deteccion de defectos como rolled_pit (mAP@50 99,5 %) o water_spot (89,58 %) para clasificar lotes y disparar alertas antes del embalaje.
- Clasificacion y enrutado de material defectuoso: uso de la clase detectada y la confianza para decidir si una bobina se descarta, se recalifica o se revisa manualmente.
- Aplicaciones de mantenimiento predictivo de utillaje: detectar patrones recurrentes (por ejemplo crescent_gap o punching_hole) en imagenes de produccion para correlacionar con desgaste de troqueles.
- Benchmarking interno de detectores: emplear las cifras del zoo de DetectionBench (YOLO26s, YOLOv8, YOLO11, RF-DETR) como linea base para comparar cambios de receta, datos o hardware bajo un protocolo comun.
- Prototipado academico o de investigacion en vision industrial: fine-tuning posterior sobre nuevos defectos con la misma receta (640 px, AdamW, 180 epocas) y evaluacion reproducible con split por semilla.
- Anotacion asistida: usar el modelo como pre-anotador de imagenes nuevas para reducir el tiempo de etiquetado en tareas de inspeccion superficial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET (validacion de Ultralytics, conf 0,001, IoU 0,7; precision y recall en el mejor F1). Ninguno de los valores figura como verificado de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 75,77 % |
| mAP@50-95 | 38,15 % |
| Precision | 77,16 % |
| Recall | 74,07 % |
| Latencia | 0,85 ms (1172 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Comparacion con otros modelos de la misma receta y mismo split:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s (este modelo) | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Desglose por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 41,14 | 14,24 |
| crescent_gap | 97,88 | 58,77 |
| inclusion | 41,84 | 11,4 |
| oil_spot | 47,35 | 18,75 |
| punching_hole | 90,24 | 48,1 |
| rolled_pit | 99,5 | 49,75 |
| silk_spot | 54,86 | 23,05 |
| waist_folding | 98,59 | 56,29 |
| water_spot | 89,58 | 50,16 |
| welding_line | 96,75 | 51,01 |

## Requisitos de hardware

- Inferencia a 640 px con 10,0 M de parametros y 22,8 GFLOPs: cabe con holgura en cualquier GPU de consumo con mas de 4-6 GB de VRAM en precisiones FP16/BF16; no se proporcionan cifras oficiales de VRAM.
- GPU de referencia del autor: RTX 4070 SUPER, con 0,85 ms por imagen en TensorRT bf16 y batch 1 (sin NMS).
- Encaja en GPU de consumo: si, incluidas RTX 3060/4060/4090 o inferiores con capacidad suficiente para la resolucion de entrada.
- Opciones de despliegue: Ultralytics Python, exportacion a TensorRT (medicion oficial), y en principio cualquier backend que cargue pesos PyTorch o TorchScript/ONNX generados por Ultralytics; no se reportan pruebas con vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de vision de esta naturaleza).
- Latencia y throughput: 0,85 ms/imagen y 1172 FPS en RTX 4070 SUPER (TensorRT bf16, batch 1). La precision se evaluo en PyTorch, no sobre el motor bf16, segun la model card.
- Rendimiento en CPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (GC10-DET) | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---|---|---:|---:|---|
| YOLO26s (este) | 10,0 M | imagen 640 px | 75,77 | 38,15 | 0,85 | AGPL-3.0 |
| YOLO26n | no disponible | imagen 640 px | 74,25 | 38,31 | 0,53 | AGPL-3.0 (base Ultralytics) |
| YOLO11s | no disponible | imagen 640 px | 72,54 | 35,07 | 0,79 | AGPL-3.0 (base Ultralytics) |
| YOLOv8s | no disponible | imagen 640 px | 72,54 | 37,79 | 0,80 | AGPL-3.0 (base Ultralytics) |
| RF-DETR Small | no disponible | imagen 512 px | 76,07 | 42,51 | 1,64 | no disponible en la informacion facilitada |

Frente a RF-DETR Small, YOLO26s obtiene menos mAP@50-95 (38,15 frente a 42,51) pero es casi la mitad de lento en latencia y tiene mayor recall. Frente a YOLO11s y YOLOv8s, gana en mAP@50 (75,77 frente a 72,54 en ambos) con latencia similar.

## Limitaciones y advertencias

- Split no oficial: GC10-DET no define divisiones train/valid/test; este adaptador crea un split 80/10/10 determinista con semilla sobre la lista ordenada y barajada, por lo que los resultados no son directamente comparables con articulos que usen otro reparto.
- Conjunto pequeno: 1.840 imagenes de entrenamiento y 2.300 totales en 10 clases; las puntuaciones absolutas son sensibles al split y las clases raras presentan ruido.
- Desequilibrio severo de clases: silk_spot representa el 24,8 % de las cajas mientras que crease solo tiene 74 instancias (2,1 %); las metricas por clase de las clases raras (crease mAP@50 41,14, inclusion 41,84) deben interpretarse con cautela.
- Escenas dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11) y cajas grandes (mediana del 3,48 % del area de la imagen); no es un problema de deteccion de objetos pequenos ni de escenas densas.
- Dominio visual distinto: imagenes industriales de linea en escala de grises, no escenas naturales; los resultados no predicen su comportamiento en deteccion outdoor y viceversa.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y en servicios en red; hay que revisar implicaciones legales antes de integrarlo en productos propietarios.
- Riesgo de alucinacion/falsos positivos: al ser un detector, el riesgo se traduce en detecciones espurias o clases confundidas, especialmente en las clases con menor soporte; se recomienda calibrar el umbral de confianza (el ejemplo usa 0,25).
- La evaluacion de precision se hizo en PyTorch y no sobre el motor TensorRT bf16, por lo que puede haber pequenas diferencias entre la cifra reportada y el despliegue final.
- Metricas no verificadas de forma independiente (campo `verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLO26: arXiv:2606.03748
- Articulo original de GC10-DET: Lv et al., "Deep Metallic Surface Defect Detection: The New Benchmark and Detection Network", Sensors 20(6), 1562, 2020, doi:10.3390/s20061562
- Repositorio de referencia de Ultralytics YOLO: no disponible en la informacion facilitada
