# dronefreak/hrp4k-yolov8n

## Resumen

hrp4k-yolov8n es un detector de objetos YOLOv8n (variante nano de Ultralytics) ajustado con fine-tuning sobre el conjunto de datos HRP4K para la deteccion de baches en imagenes de carretera en perspectiva de alta resolucion (4K, 3840x2160). Lo publica el usuario dronefreak en Hugging Face dentro de su zoo de modelos HRP4K, entrenados todos con la misma receta y evaluados con el framework DetectionBench.

El modelo resuelve un problema de vision por computador aplicada a inspeccion de infraestructuras: localizar grietas y baches (clase unica `pothole`) en fotografias de firmes viales capturadas con camaras de perspectiva. Su relevancia practica radica en que ofrece un punto de partida listo para usar con solo 3,2 millones de parametros y una latencia de red de 1,68 ms en TensorRT bf16 sobre una RTX 4070 SUPER, lo que permite desplegarlo en pipelines de inspeccion a gran escala o incluso en dispositivos de borde.

Al tratarse de un modelo de deteccion de objetos, no es un modelo de lenguaje: no maneja contexto de texto ni idiomas, y sus especificaciones se refieren a resolucion de entrada, parametros y metricas de deteccion (mAP, precision, recall).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de deteccion de objetos en una etapa, Ultralytics) |
| Parametros totales | 3.021.443 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrenado y evaluado a 1536 px) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia con TensorRT bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del repo) y `best.pt` (PyTorch, usado en el ejemplo de inferencia) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8n de Ultralytics, una red convolucional de deteccion en una sola etapa con cabeza de deteccion anclaje-libre, afinada sobre el conjunto HRP4K. El entrenamiento se realizo con DetectionBench durante 150 epocas con parada temprana en la epoca 86 (paciencia 30), batch automatico, resolucion de entrada de 1536 px, optimizador AdamW con learning rate 0,001 y semilla 0.

El conjunto de entrenamiento efectivo es de 2.286 imagenes con 2.790 cajas, porque el archivo `train.json` oficial referencia 4.203 imagenes pero solo se distribuyeron 2.286; las particiones de validacion y test estan completas con 900 imagenes cada una. Todas las imagenes son de 3840x2160, con una unica clase (`pothole`), aproximadamente 1,2 cajas por imagen y alrededor de un tercio de imagenes sin baches en cada particion. Los objetivos son muy pequenos en relacion con el fotograma: la mediana de ancho de bache es de unos 61 px (0,05 % del area de la imagen) y el 5 % mas pequeno mide menos de 16 px. Las cajas tienen una relacion de aspecto mediana de 2,9 (mas anchas que altas) por la perspectiva de la carretera. No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO, aumentos de datos o decodificacion especulativa (no aplicables a un detector).

## Capacidades

- Deteccion de baches (clase unica `pothole`) en imagenes de carretera en perspectiva de alta resolucion.
- Localizacion de objetivos pequenos en fotogramas 4K, especialmente cuando se mantiene la resolucion de inferencia cercana a la usada en entrenamiento (1536 px).
- Inferencia de red con latencia muy baja (1,68 ms en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) y 50,1 GFLOPs a 1536 px.
- Integracion directa con la libreria Ultralytics mediante `YOLO` y `predict`, incluyendo visualizacion (`results[0].show()`).
- Soporte de tool calling / function calling: no aplicable (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Capacidades multilingues: no aplicable.
- Capacidad especial: pensada para inspeccion de carreteras y deteccion de dano en firmes; no dispone de modo thinking, vision multimodal ni audio (su salida son cajas de deteccion).

## Casos de uso

- Inspeccion automatizada de carreteras: procesar fotos de camaras de perspectiva instaladas en vehiculos para detectar baches en tiempo real con una latencia de red de 1,68 ms, lo que permite senalizacion o registro en el propio vehiculo.
- Analisis por lotes de archivos historicos de 4K: usar el modelo a 1536 px para catalogar baches en miles de imagenes de una misma via y priorizar reparaciones por frecuencia y densidad.
- Despliegue en dispositivos de borde: con 3,2 M de parametros y 50,1 GFLOPs, es apto para unidades con GPU consumer o aceleradores integrados en vehiculos de mantenimiento, donde un modelo mayor no cabria.
- Pipeline de mantenimiento predictivo en infraestructuras: combinar las detecciones con geolocalizacion para generar mapas de deterioro y planificar el calendario de asfalto.
- Prototipado rapido en investigacion: el modelo forma parte de un zoo HRP4K evaluado con DetectionBench, por lo que sirve como linea base de comparacion frente a RF-DETR o YOLO26 con el mismo protocolo.
- Control de calidad en obras: verificar tras el asfaltado que no quedan baches detectables en las pasadas de una camara de perspectiva.
- Generacion de datos etiquetados asistida: usar las predicciones como pre-etiquetado (con `conf` ajustado) para revisar y corregir manualmente, acelerando la anotacion de nuevas imagenes de carretera.

## Benchmarks y rendimiento

Resultados declarados por el autor para el modelo (test split de HRP4K, 1536 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 48,58 % |
| mAP@50-95 | 26,24 % |
| Precision | 58,0 % |
| Recall | 46,58 % |
| Parametros | 3,2 M |
| FLOPs | 50,1 G @ 1536 px |
| Latencia | 1,68 ms (597 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo HRP4K publicado por el autor (mismo protocolo, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 | 4,76 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 | 6,64 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 | 3,29 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 | 9,92 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 | 4,55 |
| YOLOv8n (este modelo) | 48,58 | 26,24 | 58,00 | 46,58 | 1,68 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 | 3,72 |
| YOLOv8m | 47,26 | 26,77 | 59,56 | 44,52 | 9,13 |

Resultado por clase (unica clase `pothole`): mAP@50 48,58 % y mAP@50-95 26,24 %. La latencia se midio con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS; la precision/recall se calcularon en PyTorch, no sobre el motor bf16. YOLOv8 se evaluo a 1536 px y RF-DETR Nano/Small/Medium a 768/896/1024 px.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Por tamano (3,2 M de parametros y 50,1 GFLOPs a 1536 px) es un modelo muy ligero y cabe con holgura en cualquier GPU consumer, aunque no se da una cifra concreta de memoria.
- GPU recomendadas: RTX 4070 SUPER es la GPU usada por el autor para medir latencia; tambien es razonable esperar despliegue en GPUs de datacenter (A100, H100) y en GPUs consumer de gama media/baja, dado el reducido coste computacional.
- Cabe en GPU consumer: si; el autor reporta 1,68 ms por imagen (597 FPS) en una RTX 4070 SUPER con TensorRT bf16.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`) en el ejemplo de uso; TensorRT bf16 para latencia baja. No se detalla informacion sobre llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: 1,68 ms (597 FPS) a 1536 px en TensorRT bf16, batch 1, solo red, sin NMS, RTX 4070 SUPER.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | 1536 px | 48,58 | 26,24 | AGPL-3.0 | Hugging Face, repo `dronefreak/hrp4k-yolov8n` |
| RF-DETR Nano | no disponible | 768 px | 52,06 | 28,62 | no disponible | Zoo HRP4K (autor dronefreak) |
| YOLO26s | no disponible | no disponible | 48,65 | 27,16 | no disponible | Zoo HRP4K (autor dronefreak) |
| YOLOv8s | no disponible | 1536 px | 47,59 | 26,71 | no disponible | Zoo HRP4K (autor dronefreak) |

El YOLOv8n es el modelo mas rapido del zoo (1,68 ms) y sus resultados estan al nivel de YOLO26s y YOLOv8s en mAP@50, aunque por debajo de RF-DETR Nano, Small y Medium en precision global. Tambien es el unico del zoo con ficha de Hugging Face enlazada de forma directa en la informacion facilitada; no se dispone de licencias ni repositorios detallados del resto.

## Limitaciones y advertencias

- Conjunto de entrenamiento incompleto: el `train.json` oficial referencia 4.203 imagenes, pero en el archivo publicado solo hay 2.286, de modo que el modelo se entreno con 2.286 imagenes y 2.790 cajas.
- Clase unica y objetivos dispersos: todos los baches son `pothole`, con 1,2 cajas por imagen de media y alrededor de un tercio de imagenes sin baches; un falso positivo en una carretera limpia penaliza directamente la precision.
- Objetivos muy pequenos en fotogramas 4K: la mediana del bache mide unos 61 px (0,05 % del area) y el 5 % mas pequeno menos de 16 px; a 640 px los baches quedan reducidos a unos pocos pixeles, por lo que el rendimiento dependera fuertemente de la resolucion de inferencia.
- Cajas de perspectiva: la relacion de aspecto mediana es de 2,9 (mas anchas que altas); no se ha probado la generalizacion a otras posiciones de camara (aerea o montada en vehiculo).
- Test pequeno: 900 imagenes con 921 cajas; las diferencias de aproximadamente un punto de mAP entre modelos pueden estar dentro del ruido.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si existe riesgo de falsos positivos en futuras imagenes; la ficha no documenta sesgos conocidos especificos.
- Licencia AGPL-3.0: impone obligaciones de distribucion de codigo fuente a los servicios derivados que se ofrezcan por red; conviene revisar implicaciones para uso comercial en produccion.
- Precision y recall se midieron en PyTorch y con umbral de confianza al mejor F1, mientras que la latencia se midio sobre TensorRT bf16 sin NMS: las cifras no son directamente comparables entre si.
- No se proporcionan datos sobre cuantizaciones publicadas ni sobre rendimiento en otros idiomas (no aplica, al ser un detector).
- El modelo base es Ultralytics/YOLOv8 y la evaluacion se realizo con el framework DetectionBench del autor; los datos de benchmark estan sin verificar (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8n
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo del dataset: Chen, Hanshen; Tu, Zhoulin; Zhao, Yu; Ye, Jianfeng. "A high-resolution perspective-view road image dataset for pothole detection". Scientific Data, vol. 13, p. 961, 2026. DOI: https://doi.org/10.1038/s41597-026-07317-w
