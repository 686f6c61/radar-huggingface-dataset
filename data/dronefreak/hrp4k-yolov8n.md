# dronefreak/hrp4k-yolov8n

## Resumen

hrp4k-yolov8n es un modelo de deteccion de objetos basado en YOLOv8n (Ultralytics) y ajustado por dronefreak sobre el dataset HRP4K para detectar baches en imagenes de carretera de alta resolucion (4K). Pertenece a la familia de detectores ligeros de un solo disparo y su proposito es localizar danos en la calzada con un coste computacional minimo para inspeccion de infraestructuras.

El modelo es relevante porque mantiene un tamano de tan solo 3,2 millones de parametros y una latencia de 1,68 ms (597 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, lo que permite procesar flujos de video o campanas masivas de imagenes en tiempo real. El ajuste se ha realizado a resolucion de 1536 px, sensiblemente superior a la resolucion nativa de 640 px de YOLOv8, para no perder los objetos pequenos de la escena.

La evaluacion se ha llevado a cabo con la receta de DetectionBench sobre el split de test de HRP4K, con una unica clase (pothole) y un conjunto de datos especialmente desafiante: imagenes de 3840x2160, cajas medianas de unos 61 px de ancho y un tercio de imagenes sin ningun bache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de un solo disparo, familia YOLOv8n (Ultralytics) |
| Parametros totales | 3.021.443 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision, no de secuencia de texto) |
| Resolucion de entrenamiento y evaluacion | 1536 px |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt segun el ejemplo de uso) |
| Libreria | Ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de ajuste | dronefreak/HRP4K |

## Arquitectura y entrenamiento

YOLOv8n es una red neuronal convolucional de deteccion de objetos en una sola pasada, desarrollada por Ultralytics. Es la variante "nano" de la familia YOLOv8, optimizada para inferencia de baja latencia y despliegue en hardware modesto. El ajuste fino se realizo sobre el dataset HRP4K (imagenes de carretera en perspectiva, 4K) con la receta de DetectionBench, un conjunto de scripts publicados por el autor.

Los detalles de entrenamiento reportados son: 150 epocas planificadas con parada temprana en la epoca 86, paciencia de 30, batch automatico, resolucion de 1536 px, optimizador AdamW con lr 0,001 y semilla 0. El conjunto de entrenamiento efectivo fue de 2.286 imagenes con 2.790 cajas, ya que el archivo train.json original referencia 4.203 imagenes pero la distribucion publicada solo incluye 2.286. Los splits de validacion y test estan completos con 900 imagenes cada uno. No se informa de uso de RLHF/DPO ni refinamientos posteriores al ajuste supervisado.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica baches en imagenes de carretera.
- Clase unica: el modelo solo detecta la clase `pothole`.
- Deteccion de objetos pequenos en imagenes de alta resolucion (3840x2160), recomendada la inferencia a 1536 px.
- Salida de cajas delimitadoras y puntuaciones de confianza en formato Ultralytics.
- Inferencia en tiempo real (1,68 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS).
- Integracion directa con la API `ultralytics.YOLO` y `huggingface_hub.hf_hub_download`.
- No soporta texto, vision multimodal, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Inspeccion masiva de carreteras con drones o vehiculos: el modelo permite procesar campanas de imagenes 4K de forma automatizada, infiriendo a 1536 px para conservar los baches pequenos y generando un inventario georreferenciado de danos.
- Mantenimiento predictivo de infraestructura municipal: integrado en un pipeline periodico que clasifica fotos de las calles y prioriza reparaciones segun la densidad y tamano de baches detectados.
- Procesamiento de video en tiempo real: con 597 FPS en TensorRT bf16 sobre RTX 4070 SUPER, es adecuado para analizar grabaciones de vehiculos en marcha y emitir alertas inmediatas al conductor o al sistema de gestion.
- Despliegue en dispositivos embebidos o vehiculos con GPU integrada: sus 3,2 M de parametros y su bajo coste por inferencia permiten ejecutarlo en Jetson o microservidores de borde sin necesidad de un centro de datos.
- Generacion de datos etiquetados a gran escala: el modelo puede usarse como preanotador de imagenes de carretera para construir o ampliar datasets de potholes con revision humana posterior.
- Integracion en flujos de mantenimiento con `ultralytics`: se carga con `YOLO(hf_hub_download("dronefreak/hrp4k-yolov8n", "best.pt"))` y se combina con backends de tracking o base de datos para almacenar detecciones por trayecto.
- Investigacion en deteccion de objetos pequenos: sirve como baseline ligero para experimentos sobre alta resolucion y comparativas de familias de detectores (YOLO, YOLO26, RF-DETR).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HRP4K (1536 px, `ultralytics.val` con conf 0,001 e IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 48,58 |
| mAP@50-95 (%) | 26,24 |
| Precision (%) | 58,0 |
| Recall (%) | 46,58 |
| Parametros | 3,2 M |
| FLOPs | 50,1 B @ 1536 px |
| Latencia | 1,68 ms (597 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS |

Comparativa publicada por el autor dentro del zoo HRP4K (mismos splits y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,9 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n | 48,58 | 26,24 | 58,0 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,3 | 3,72 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Notas del autor sobre la medicion: la latencia es de red unicamente (NMS no incluido) en TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 1536 px y RF-DETR Nano/Small/Medium a 768/896/1024 px. La precision reportada se midio en PyTorch, no sobre el motor bf16. Todas las metricas del model-index llevan `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3,2 M de parametros (unos 12,8 MB en fp32 y unos 6,4 MB en bf16/fp16), el modelo cabe con holgura en cualquier GPU consumer; la memoria real la determinan las activaciones a 1536 px y el tamano del batch.
- GPU recomendadas: RTX 4070 SUPER (medicion reportada con TensorRT bf16, 1,68 ms). Cualquier GPU NVIDIA con soporte TensorRT o CUDA de gama media o superior deberia manejar el modelo con soltura; no hay datos publicados para A100, H100 ni otras GPUs.
- GPU consumer: si, cabe en cualquier GPU consumer con CUDA, incluidas RTX 30/40/50 y GTX con soporte TensorRT o PyTorch.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT (configuracion usada para la latencia reportada). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput reportados: 1,68 ms y 597 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, red unicamente sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| hrp4k-yolov8n | 3,2 M | 48,58 | 26,24 | 1,68 | AGPL-3.0 | Hugging Face y DetectionBench |
| hrp4k-yolov8s | no disponible | 47,59 | 26,71 | 3,72 | no disponible | zoo HRP4K |
| hrp4k-yolov8m | no disponible | 47,26 | 26,77 | 9,13 | no disponible | zoo HRP4K |
| hrp4k-YOLO26s | no disponible | 48,65 | 27,16 | 4,55 | no disponible | zoo HRP4K |
| hrp4k-YOLO26m | no disponible | 51,62 | 29,83 | 9,92 | no disponible | zoo HRP4K |
| hrp4k-RF-DETR Nano | no disponible | 52,06 | 28,62 | 3,29 | no disponible | zoo HRP4K |
| hrp4k-RF-DETR Small | no disponible | 56,04 | 31,54 | 4,76 | no disponible | zoo HRP4K |
| hrp4k-RF-DETR Medium | no disponible | 55,66 | 31,81 | 6,64 | no disponible | zoo HRP4K |

Posicionamiento: hrp4k-yolov8n es la variante mas rapida del zoo y la de mejor mAP@50 dentro de la familia YOLOv8 en este dataset, pero queda por debajo de YOLO26s/m y de todas las variantes de RF-DETR en precision media. El resto de licencias de la comparativa no aparece en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset es de un unico dominio (carretera en perspectiva, camaras concretas) y una sola clase (`pothole`); la generalizacion a vistas aereas o camaras de otro angulo no se ha probado.
- Riesgo de alucinacion: como detector, el riesgo se traduce en falsos positivos y falsos negativos; el autor advierte de que un tercio de las imagenes del test no contienen baches, por lo que un falso positivo sobre carretera limpia reduce directamente la precision.
- Resolucion: a 640 px la mayoria de los baches quedan reducidos a pocos pixeles y el rendimiento cae; el modelo esta entrenado y evaluado a 1536 px.
- Objetos muy pequenos: la mediana de los baches es de unos 61 px de ancho (0,05 % del area de la imagen) y el 5 % mas pequeno mide menos de 16 px, lo que complica la deteccion.
- Forma de las cajas: la caja mediana es 2,9 veces mas ancha que alta por la perspectiva de la calzada, lo que limita la transferencia a otros puntos de vista.
- Tamano del conjunto de test: 900 imagenes con 921 cajas; las diferencias de aproximadamente un punto de mAP entre modelos quedan dentro del ruido.
- Entrenamiento parcial: el split de entrenamiento usado tiene 2.286 imagenes en lugar de las 4.203 referenciadas en el archivo original, por lo que el modelo no ha visto todo el conjunto previsto.
- Licencia: AGPL-3.0, con obligaciones de copyleft; el uso comercial en productos propietarios exige revisar el cumplimiento de la licencia o negociar una licencia alternativa con Ultralytics.
- Metrica no verificada: los resultados del model-index aparecen con `verified: false` y la precision se midio en PyTorch, no sobre el motor TensorRT bf16 usado para la latencia.
- No dispone de capacidades multilingues ni de procesamiento de texto; no es aplicable a tareas fuera de deteccion de imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8n
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo del dataset HRP4K (Scientific Data): https://doi.org/10.1038/s41597-026-07317-w
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
