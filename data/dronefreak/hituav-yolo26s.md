# dronefreak/hituav-yolo26s

## Resumen

hituav-yolo26s es un modelo de deteccion de objetos en imagenes termicas infrarrojas aereas, obtenido por ajuste fino (*fine-tuning*) de Ultralytics YOLO26 en su variante pequeña (10,0 M de parametros) sobre el conjunto de datos HIT-UAV. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una receta de evaluacion comun para comparar modelos de deteccion de objetos.

El modelo resuelve la deteccion de personas y vehiculos desde drones (UAV) en imagenes termicas de 640x512 capturadas a altitudes de 60-130 m sobre colegios, parkings, carreteras y parques infantil. Es relevante porque las imagenes infrarrojas permiten operar de noche o con poca luz, pero presentan objetos muy pequeños (la caja mediana mide unos 20 px de ancho, el 0,13 % del area de la imagen), un regimen donde los detectores genericos pierden precision.

El modelo alcanza 87,76 % de mAP@50 y 58,63 % de mAP@50-95 en el split de test, con una latencia de 0,87 ms (1.156 FPS) por imagen en TensorRT bf16 sobre una RTX 4070 SUPER. La model card lo compara con RF-DETR y otras variantes de YOLO8/11/26 entrenadas con la misma receta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics, detector de objetos de una etapa, cabeza NMS-free opcional) |
| Parametros totales | 10,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible en la documentacion; pesos PyTorch nativos y exportacion a TensorRT bf16 documentada |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, `best.pt`) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26, que la model card cita junto al articulo arXiv 2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). Es un detector convolucional de una etapa de la familia YOLO, con variante pequeña "s" y 22,8 GFLOPs a 640 px. Segun las notas, YOLO26 puede ejecutarse con NMS por defecto o con su cabeza NMS-free (`nms=False`).

El ajuste fino se realizo con la receta de DetectionBench sobre el conjunto HIT-UAV: 150 epocas (parada real en la 92, paciencia 30), batch 16, resolucion de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. El conjunto tiene 17.518 cajas de entrenamiento y 4.780 de test, en imagenes termicas de 640x512 tomadas por un UAV a 60-130 m. Las metricas se midieron con Ultralytics 8.4.153 en PyTorch (no sobre el motor bf16).

## Capacidades

- Deteccion de objetos en imagenes termicas infrarrojas aereas, en 4 clases: Person, Car, Bicycle y OtherVehicle.
- Razonamiento espacial limitado a la localizacion de cajas; no genera texto ni responde a prompts.
- Sin tool calling, funcion calling, agentes ni razonamiento multietapa.
- Sin capacidades multilingues ni de generacion de lenguaje.
- Capacidad especial: robustez a objetos pequeños (caja mediana ~20 px) y a imagenes de baja iluminacion, por tratarse de infrarrojo.

## Casos de uso

- Vigilancia nocturna con drones: deteccion de personas en colegios, parkings, carreteras y zonas recreativas con camaras termicas a 60-130 m; el modelo esta entrenado especificamente en ese rango de altitud y composicion del terreno.
- Seguridad perimetral en instalaciones: supervision continua de perimetros con UAVs termicos, aprovechando la clase Person a 93,43 de mAP@50.
- Aforo y conteo de personas en recintos exteriores: deteccion de peatones en parques y zonas abiertas antes de aplicar seguimiento (tracking) para contar vehiculos y personas.
- Monitorizacion de trafico y aparcamientos: la clase Car es la mas robusta (96,29 de mAP@50), por lo que el modelo es adecuado para contar plazas ocupadas en parkings vistos desde dron.
- Busqueda y rescate en espacios abiertos: localizacion de personas en condiciones de poca luz o de noche, donde la camara RGB no rinde.
- Analisis pericial y estudios de habitabilidad urbana: la model card corresponde al proyecto DetectionBench, una receta de evaluacion donde este modelo actua como linea base dentro de una zoo de modelos; sirve para comparar arquitecturas bajo la misma metodologia.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, sin verificar):

| Metrica | Valor (test split) |
|---|---|
| mAP@50 | 87,76 % |
| mAP@50-95 | 58,63 % |
| Precision | 87,77 % |
| Recall | 83,47 % |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Person | 93,43 | 51,76 |
| Car | 96,29 | 72,90 |
| Bicycle | 92,46 | 58,63 |
| OtherVehicle | 68,85 | 51,21 |

Comparacion dentro de la zoo HIT-UAV (todas las filas con la misma receta de DetectionBench; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS en YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| **YOLO26s (este modelo)** | **87,76** | **58,63** | **87,77** | **83,47** | **0,87** |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Nota del autor: con la cabeza NMS-free (`nms=False`) el modelo obtiene 57,24 de mAP@50-95. YOLO y RF-DETR Nano/Small/Medium a 640 px; RF-DETR Large a 704 px.

## Requisitos de hardware

- Parametros: 10,0 M, con 22,8 GFLOPs a 640 px; el peso en GPU es pequeno (decenas de MB en fp32/bf16), por lo que cabe en cualquier GPU consumer actual.
- Latencia declarada: 0,87 ms por imagen (1.156 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS.
- GPU recomendadas: RTX 4070 SUPER (medida por el autor), RTX 4090, A100 o H100 para maxima concurrencia; cualquier GPU con soporte TensorRT de ultima generacion.
- Cabe en GPU consumer: si (por ejemplo, RTX 30/40 series), con holgura.
- Despliegues: Ultralytics (PyTorch) y exportacion a TensorRT; la model card solo documenta el flujo con `ultralytics` y `hf_hub_download`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Throughput: FPS limitado por la latencia de red (~1.156 FPS en TensorRT bf16 sobre RTX 4070 SUPER); anadir NMS reduce el valor efectivo.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Notas |
|---|---:|---:|---:|---|---|
| YOLO26s (este modelo) | 87,76 | 58,63 | 0,87 | AGPL-3.0 | 10,0 M parametros |
| YOLO26m | 89,34 | 60,45 | 1,74 | AGPL-3.0 | Mayor precision, mas latencia |
| RF-DETR Medium | 87,99 | 58,48 | 2,45 | no disponible | Precision y recall altos; sin NMS |
| RF-DETR Small | 87,22 | 57,54 | 2,38 | no disponible | Mas lento que YOLO26s |
| YOLOv8s | 87,19 | 57,7 | 0,79 | AGPL-3.0 | Latencia similar; cabeza con NMS |
| YOLO11x | 86,85 | 58,34 | 4,36 | AGPL-3.0 | Mas grande y mas lento |

Las comparativas de latencia se midieron con TensorRT bf16 sobre RTX 4070 SUPER, solo red. YOLO y RF-DETR Nano/Small/Medium a 640 px, RF-DETR Large a 704 px; RF-DETR no requiere NMS.

## Limitaciones y advertencias

- Entrenado y evaluado solo con imagenes termicas infrarrojas de UAV a 60-130 m; no probado en imagenes RGB ni en otras camaras termicas.
- La clase OtherVehicle es especialmente rara (102 de 17.518 cajas de entrenamiento y 34 de 4.780 de test) pero representa una cuarta parte del mAP; las diferencias de mAP entre modelos pueden provenir solo de esa clase.
- Objetos muy pequenos: la caja mediana mide ~20 px (0,13 % del area de la imagen); el rendimiento cae fuera de ese regimen (altura y resolucion de captura).
- Riesgo de alucinacion (falsos positivos) inherente a detectores con umbral bajo; la model card usa conf 0,001 para evaluacion y recomienda `conf=0.25` en inferencia.
- Licencia AGPL-3.0, con implicaciones de copyleft para uso en produccion o servicios en red; el conjunto HIT-UAV es CC BY 4.0 y exige atribucion a sus autores.
- Sesgos derivados del dataset: escenas escolares, parkings, carreteras y parques infantiles; no cubre otros entornos ni demografias.
- Las metricas se midieron en PyTorch con Ultralytics 8.4.153, no sobre el motor bf16; el mAP con cabeza NMS-free baja a 57,24 en mAP@50-95.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-yolo26s
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLO26: arXiv:2606.03748
- Articulo HIT-UAV: Suo et al., Scientific Data 10, 227 (2023), doi:10.1038/s41597-023-02066-6
- Modelo base: Ultralytics/YOLO26
