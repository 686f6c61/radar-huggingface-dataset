# dronefreak/hituav-rfdetr-medium

## Resumen
hituav-rfdetr-medium es un modelo de deteccion de objetos en imagenes termicas infrarrojas aereas, obtenido por ajuste fino de Roboflow/rf-detr-medium sobre el dataset HIT-UAV y empaquetado por el usuario dronefreak mediante el pipeline DetectionBench. El modelo detecta cuatro clases de interes operativo (persona, coche, bicicleta y "OtherVehicle") en capturas tomadas por drones a altitudes de 60-130 m, donde el objeto mediano mide apenas unos 20 px de ancho. La arquitectura subyacente es RF-DETR (Real-Time Detection Transformer), un detector basado en transformer con backbone DINOv2 que no requiere NMS ni postprocesado de anclas.

El modelo tiene 33,7 millones de parametros y se distribuye en un repositorio de 0,3 GB con pesos en formato safetensors/PyTorch, bajo licencia Apache 2.0. En el split de test oficial de HIT-UAV a 640 px alcanza 87,99 mAP@50, 58,48 mAP@50-95, 91,39 % de precision y 91,92 % de recall, con una latencia de red de 2,45 ms (408 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Es relevante ahora porque RF-DETR se ha publicado en ICLR 2026 (arXiv:2511.09554) y este modelo demuestra un flujo reproducible (receta comun, evaluacion comun) para tareas de vigilancia aerea y busqueda-rescate con sensores termicos de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (detection transformer con backbone DINOv2, sin NMS) |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: modelo de vision por imagen; entrada a 640 px |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos PyTorch; el autor evalua latencia en TensorRT bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 (dataset HIT-UAV bajo CC BY 4.0) |
| Formato de pesos | safetensors y checkpoint PyTorch (`checkpoint_best_total.pth`); libreria `rfdetr` |
| Pipeline | object-detection |
| Tarea | deteccion de objetos en imagenes termicas infrarrojas (UAV) |
| Clases | Person, Car, Bicycle, OtherVehicle |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Roboflow/rf-detr-medium |

## Arquitectura y entrenamiento
RF-DETR es un detector transformer de tipo DETR con backbone DINOv2 (ViT) afinado para deteccion. A diferencia de los detectores YOLO clasicos, el cabezal de matching bipartito produce predicciones sin necesidad de NMS, lo que simplifica el despliegue y reduce la latencia de postprocesado. El backbone DINOv2 aporta representaciones visuales robustas aprendidas de forma auto-supervisada, tal como se describe en Oquab et al. (arXiv:2304.07193). La variante Medium de RF-DETR que se ha afinado tiene 33,7 M de parametros y se evalua a resolucion 640 px.

El ajuste fino sobre HIT-UAV (Suo et al., Scientific Data 2023) se realizo durante 60 epocas con parada temprana en la 52, paciencia 15, batch 9, resolucion 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset contiene imagenes termicas infrarrojas capturadas por UAV a 60-130 m; los autores del modelo declaran que no hay datos de entrenamiento con RLHF/DPO por tratarse de una tarea de vision y que el modelo no se ha probado sobre imagenes RGB ni sobre camaras termicas distintas. El entrenamiento se gestiono con el framework DetectionBench del propio autor, que unifica la receta de entrenamiento y evaluacion para toda la familia HIT-UAV.

## Capacidades
- Deteccion de objetos en imagenes termicas infrarrojas aereas (UAV) en las cuatro clases del dataset: Person, Car, Bicycle y OtherVehicle.
- Deteccion de objetos muy pequenos (mediana en torno a 20 px de ancho) gracias al entrenamiento a resolucion 640 px.
- Inferencia en tiempo real (408 FPS en TensorRT bf16 sobre RTX 4070 SUPER, solo red, sin NMS).
- Integracion directa con la libreria `rfdetr` y con `huggingface_hub` para descarga y carga del checkpoint.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-turno (es un modelo de vision puro).
- No dispone de capacidades multilingues ni de generacion de texto (no es un modelo de lenguaje).
- Capacidad especial: salida de detecciones sin postprocesado NMS.

## Casos de uso
- Vigilancia perimetral y seguridad en recintos criticos: el modelo detecta personas y vehiculos en imagenes termicas nocturnas o con baja visibilidad, un escenario donde la camara RGB convencional falla; se integraria en el bucle de control de un dron o torre fija con inferencia en tiempo real (2,45 ms en GPU de gama media-alta).
- Busqueda y rescate en entornos de montana o bosque: la clase Person con mAP@50 de 94,42 permite localizar esquiadores, excursionistas o personas extraviadas de noche a traves de su firma termica a 60-130 m de altitud.
- Monitorizacion de trafico y ocupacion de vias: las clases Car (mAP@50 97,33) y Bicycle (93,34) permiten contar y clasificar vehiculos en carreteras, parkings o carriles bici desde plataformas aereas, con precision superior al 91 %.
- Inspeccion de infraestructura con vehiculos de servicio: la clase OtherVehicle, aunque minoritaria, cubre camiones, autobuses y maquinaria; util en seguimiento de flotas y control de accesos en obras.
- Deteccion de intrusos en zonas restringidas de noche: la combinacion de 91,92 % de recall y ausencia de NMS simplifica el despliegue en el borde (edge), por ejemplo en drones con Jetson Orin que disparen alertas en tiempo real.
- Investigacion en vision termica aerea: el modelo sirve como baseline reproducible (receta y evaluacion compartidas en el zoo del autor) para comparar arquitecturas DETR frente a YOLO en este dominio y para desarrollar tecnicas de deteccion de objetos pequenos.
- Sistemas antiincendios o vigilancia forestal: la deteccion de personas y vehiculos en zonas de riesgo permite comprobar desalojos y controlar accesos de vehiculos de emergencia en condiciones de humo o baja visibilidad.

## Benchmarks y rendimiento
Resultados en el split de test de HIT-UAV a 640 px, con la metrica Supervision mAP. La precision y el recall se reportan con la confianza que maximiza F1 a IoU 0,5. La latencia corresponde a TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red y sin NMS (necesario para RF-DETR); la precision se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 87,99 |
| mAP@50-95 (%) | 58,48 |
| Precision (%) | 91,39 |
| Recall (%) | 91,92 |
| Parametros | 33,7 M |
| FLOPs | no disponible |
| Latencia | 2,45 ms (408 FPS) |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 94,42 | 51,89 |
| Car | 97,33 | 73,63 |
| Bicycle | 93,34 | 58,79 |
| OtherVehicle | 66,87 | 49,62 |

Comparativa dentro del zoo HIT-UAV del mismo autor (misma receta DetectionBench; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, RF-DETR Nano/Small/Medium y YOLO a 640 px, RF-DETR Large a 704 px; YOLO sin incluir NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| **RF-DETR Medium** | **87,99** | **58,48** | **91,39** | **91,92** | **2,45** |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,70 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,50 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,20 | 86,22 | 1,94 |
| YOLO11n | 86,40 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo tiene 33,7 M de parametros y un repositorio de 0,3 GB, lo que en la practica implica una huella muy reducida, pero el dato no se declara.
- GPU recomendadas: el autor evalua la latencia en una RTX 4070 SUPER; no aporta datos sobre A100, H100 u otras GPU de centro de datos.
- Cabe en GPU consumer: si, segun la referencia de latencia de la model card (RTX 4070 SUPER, TensorRT bf16, 2,45 ms por imagen).
- Opciones de despliegue: libreria `rfdetr` (PyTorch) y exportacion a TensorRT como se uso en la medicion de latencia. No consta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector de vision).
- Latencia y throughput estimados: 2,45 ms por imagen (408 FPS) en TensorRT bf16, batch 1, red solo, RTX 4070 SUPER.

## Comparativa con modelos similares
Alternativas dentro del mismo zoologico HIT-UAV del autor y modelos del mismo dominio (deteccion de objetos termicos UAV) reportados en la model card:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| **RF-DETR Medium (este modelo)** | 33,7 M | 87,99 | 58,48 | 2,45 | Apache 2.0 | Hugging Face (dronefreak) |
| RF-DETR Large | no disponible | 88,77 | 59,45 | 3,04 | Apache 2.0 | Hugging Face (zoologico dronefreak) |
| RF-DETR Small | no disponible | 87,22 | 57,54 | 2,38 | Apache 2.0 | Hugging Face (zoologico dronefreak) |
| YOLO26m | no disponible | 89,34 | 60,45 | 1,74 | no disponible | no disponible en este modelo |
| YOLOv8s | no disponible | 87,19 | 57,70 | 0,79 | no disponible | no disponible en este modelo |

Frente a RF-DETR Large, Medium es mas ligero y rapido con una perdida de ~0,8 mAP@50 y ~1 punto de mAP@50-95. Frente a YOLO26m, Medium cede ~1,3 mAP@50 pero gana ~2,7 puntos de recall y elimina el NMS, a cambio de una latencia algo mayor (2,45 ms frente a 1,74 ms).

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos; el dominio de entrenamiento se limita a imagenes termicas infrarrojas capturadas por UAV a 60-130 m, por lo que el rendimiento fuera de ese rango de altitud o sobre otra clase de sensor no esta garantizado.
- Riesgo de alucinacion/deteccion espuria: los autores no reportan tasas de falsos positivos por imagen, solo precision global (91,39 %), lo que limita la evaluacion de falsos positivos en escenas complejas.
- Dependencia de la clase OtherVehicle: es muy rara (102 de 17.518 cajas de entrenamiento y 34 de 4.780 de test) pero supone una cuarta parte del mAP, por lo que pequenas diferencias globales entre modelos pueden deberse solo a esta clase.
- Objetos muy pequenos: la mediana del objeto es de unos 20 px de ancho; en imagenes con resolucion inferior a la de entrenamiento o con objetos menores, el recall puede caer.
- Fuga entre particiones: el split oficial coloca fotogramas del mismo vuelo en entrenamiento y test, de modo que las puntuaciones sobre vuelos nuevos seran previsiblemente inferiores.
- Solo termico: el modelo no se ha probado con imagenes RGB ni con otras camaras termicas; no debe asumirse generalizacion entre sensores.
- Licencia y atribucion: los pesos son Apache 2.0, pero el dataset HIT-UAV es CC BY 4.0; es obligatorio citar a los autores del dataset (Suo et al., Scientific Data 2023) cuando se use el modelo.
- Reproduccion de la demo: el video de demostracion emplea dos clips publicados por los autores de HIT-UAV, con algunos fotogramas presentes en el conjunto de entrenamiento, por lo que los resultados visuales pueden ser optimistas.
- Cifras no verificadas: los resultados del model card figuran como `verified: false`; la precision se midio en PyTorch y no sobre el motor TensorRT bf16, de modo que la latencia y la calidad no se han medido en la misma configuracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-rfdetr-medium
- Dataset HIT-UAV en Hugging Face: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper HIT-UAV (Scientific Data 2023), DOI: https://doi.org/10.1038/s41597-023-02066-6
