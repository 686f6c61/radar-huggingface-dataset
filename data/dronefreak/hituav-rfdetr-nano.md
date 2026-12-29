# dronefreak/hituav-rfdetr-nano

## Resumen

`dronefreak/hituav-rfdetr-nano` es un modelo de deteccion de objetos en imagenes termicas infrarrojas obtenidas desde drones (UAV), resultado del ajuste fino de Roboflow RF-DETR Nano sobre el dataset HIT-UAV. Lo publica el usuario dronefreak mediante su receta de entrenamiento y evaluacion DetectionBench, con licencia Apache 2.0 y pesos distribuidos en formato safetensors y checkpoint de PyTorch.

El modelo resuelve la deteccion de personas, coches, bicicletas y otros vehiculos en vuelos de 60 a 130 m de altitud, donde el objeto mediano mide apenas unos 20 px. Sobre el split de test de HIT-UAV a 640 px declara 85,83 % de mAP@50, 56,74 % de mAP@50-95, 91,52 % de precision y 90,73 % de recall, con 30,5 M de parametros y una latencia de red de 2,33 ms (429 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque RF-DETR es una familia DETR de deteccion en tiempo real presentada en ICLR 2026 y este ajuste ofrece una alternativa abierta y ligera para vigilancia aerea con sensores termicos, un nicho con pocos modelos publicos y con metricas comparables dentro del zoo HIT-UAV del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), backbone DINOv2; deteccion end-to-end sin NMS |
| Parametros totales | 30,5 M (segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 px en entrenamiento) |
| Tipos de cuantizacion | no disponible de forma explicita; se reporta inferencia con engine TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 (el dataset HIT-UAV es CC BY 4.0) |
| Formato de pesos | safetensors y `checkpoint_best_total.pth` (PyTorch); repositorio de 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-nano`, un detector de la familia RF-DETR (Real-Time Detection Transformer) que combina un backbone de vision DINOv2 con un decoder Transformer para prediccion de cajas y clases de forma end-to-end, sin necesidad de supresion de no maximos (NMS). La resolucion de trabajo es de 640 px, el tamano empleado durante el ajuste.

El ajuste fino sobre HIT-UAV se realizo con la receta de DetectionBench: 60 epochs configurados, detenidos en el 40, paciencia 15, batch 9, optimizador AdamW con learning rate 0,0001 y semilla 42. No se documentan en la informacion disponible el numero de tokens o imagenes, la composicion completa del dataset ni tecnicas adicionales como RLHF o decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes termicas infrarrojas capturadas por UAV a 60-130 m de altitud.
- Cuatro clases: Person, Car, Bicycle y OtherVehicle.
- Deteccion end-to-end sin NMS, lo que simplifica el postprocesado en pipelines de tiempo real.
- Inferencia de alta velocidad (2,33 ms de red en TensorRT bf16, batch 1, RTX 4070 SUPER).
- Integracion mediante la libreria `rfdetr` con API `predict(image, threshold=...)`.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia aerea con drones termicos: el modelo detecta personas y vehiculos en imagenes de 640 px capturadas a 60-130 m con una precision declarada del 91,52 %, adecuado para patrullas nocturnas o busqueda y rescate.
- Monitorizacion de trafico desde UAV: la clase Car alcanza 97,31 de mAP@50, por lo que sirve para conteo y seguimiento de vehiculos en imagenes infrarrojas.
- Conteo de personas en operaciones de emergencia: la clase Person obtiene 93,54 de mAP@50, util para estimar densidad de personas en zonas de desastre donde la imagen RGB no es fiable.
- Integracion en sistemas embebidos de drones: con 30,5 M de parametros y 2,33 ms de latencia de red en TensorRT bf16, es viable en GPUs de clase consumer montadas en plataformas aereas o estaciones de tierra.
- Analisis forense de vuelos grabados: permite procesar clips termicos a 429 FPS teoricos para anotar automaticamente detecciones en video.
- Prototipado de pipelines de deteccion aerea: al compartir receta y evaluacion con el resto del zoo HIT-UAV, sirve como linea base ligera para comparar con YOLO y con RF-DETR de mayor tamano.
- Investigacion en deteccion termica de baja resolucion: el objeto mediano mide unos 20 px, por lo que el modelo es un punto de partida para experimentos con objetos pequenos en infrarrojo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de HIT-UAV a 640 px, metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5:

| Metrica | Valor |
|---|---|
| mAP@50 | 85,83 % |
| mAP@50-95 | 56,74 % |
| Precision | 91,52 % |
| Recall | 90,73 % |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) | 2,33 ms (429 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 93,54 | 51,0 |
| Car | 97,31 | 72,88 |
| Bicycle | 92,54 | 57,17 |
| OtherVehicle | 59,94 | 45,9 |

Nota del autor: la latencia se midio con TensorRT bf16 sobre RTX 4070 SUPER, batch 1, solo red y sin NMS; la exactitud se midio en PyTorch, no sobre el engine bf16.

## Requisitos de hardware

- Parametros: 30,5 M; el repositorio ocupa 0,3 GB.
- VRAM estimada: no disponible en la informacion proporcionada. Por el tamano del modelo (30,5 M de parametros) y la resolucion de 640 px cabe previsiblemente en GPUs consumer, pero no se aportan cifras medidas.
- GPU de referencia en las mediciones del autor: RTX 4070 SUPER con TensorRT bf16 (2,33 ms de red, batch 1).
- Otras GPU recomendadas: no disponible.
- Opciones de despliegue: libreria `rfdetr` con pesos PyTorch (`checkpoint_best_total.pth`) y engine TensorRT bf16 para inferencia optimizada. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 2,33 ms y 429 FPS en la configuracion medida por el autor (solo red, sin NMS).

## Comparativa con modelos similares

Comparativa dentro del zoo HIT-UAV del autor (misma receta DetectionBench, split de test, latencia TensorRT bf16 en RTX 4070 SUPER, solo red; YOLO y RF-DETR Nano/Small/Medium a 640 px, RF-DETR Large a 704 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 89,34 | 60,45 | 90,93 | 86,11 | 1,74 |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,7 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,5 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,2 | 86,22 | 1,94 |
| YOLO11n | 86,4 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

RF-DETR Nano queda ultimo en mAP@50 dentro del zoo, pero destaca en precision y recall y no necesita NMS; la latencia de los YOLO no incluye NMS.

## Limitaciones y advertencias

- Solo imagenes termicas infrarrojas capturadas por UAV a 60-130 m; no se ha probado con imagenes RGB ni con otras camaras termicas.
- La clase OtherVehicle es muy rara (102 de 17 518 cajas de entrenamiento y 34 de 4 780 de test) y representa una cuarta parte del mAP, por lo que pequenas diferencias entre modelos pueden deberse solo a esa clase.
- El split oficial coloca fotogramas del mismo vuelo en entrenamiento y test, por lo que en vuelos nuevos cabe esperar puntuaciones menores.
- El video de demostracion usa dos clips publicados por los autores de HIT-UAV y algunos de sus fotogramas estan en el set de entrenamiento.
- Riesgo de alucinacion o falsos positivos no documentado; al ser un detector, los errores se manifiestan como detecciones espurias o cajas mal localizadas, y no se reporta analisis de sesgos.
- Restricciones de licencia: el modelo es Apache 2.0, pero HIT-UAV es CC BY 4.0 y exige acreditar a los autores del dataset al usarlo.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; la exactitud se midio en PyTorch, no sobre el engine TensorRT bf16 que se usa para la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-rfdetr-nano
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper HIT-UAV (Scientific Data, 2023): https://doi.org/10.1038/s41597-023-02066-6
- Demo en video: https://huggingface.co/dronefreak/hituav-rfdetr-nano/resolve/main/assets/demo_banner.mp4
