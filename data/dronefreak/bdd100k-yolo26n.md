# dronefreak/bdd100k-yolo26n

## Resumen

YOLO26n finetuneado sobre BDD100K es un detector de objetos de 2,6 millones de parámetros derivado de la familia Ultralytics YOLO26, ajustado por el autor dronefreak con su receta DetectionBench. Resuelve la tarea de detección 2D de objetos en escenas de conducción (10 clases: persona, ciclista, coche, camión, autobús, tren, moto, bicicleta, semáforo y señal de tráfico) sobre el dataset BDD100K, el benchmark de referencia para percepción en vehículos autónomos.

Su relevancia reside en la combinación de tamaño mínimo (2,6 M de parámetros, 13,7 GFLOPs a 960 px) y latencia de 0,91 ms en TensorRT bf16 sobre una RTX 4070 SUPER (unos 1097 FPS sin NMS), lo que lo sitúa como la variante más ligera de la comparativa publicada por el autor dentro del zoo BDD100K, superando en mAP@50 a los nano de YOLOv8, YOLOv9, YOLOv10 y YOLO11 con una sola receta y evaluación comunes.

El modelo está publicado con licencia AGPL-3.0 en Hugging Face, con 218 descargas y actualización el 28 de diciembre de 2026. Todos los resultados de precisión son declarados por el autor y no están verificados en la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen a 960 px) |
| Tipos de cuantizacion | No disponible explicitamente; el autor evalua el motor TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub); pesos Ultralytics `best.pt` para inferencia |

## Arquitectura y entrenamiento

YOLO26 es un detector de una etapa de Ultralytics orientado a latencia baja; el modelo base es `Ultralytics/YOLO26` y esta variante es un finetune completo sobre BDD100K. Los detalles internos de la arquitectura (tipo de backbone, neck, head y componentes de asignación) no están descritos en la información disponible; únicamente se declara la librería `ultralytics`, la etiqueta `safetensors` y el coste computacional de 13,7 GFLOPs a 960 px con 2,6 M de parámetros.

El entrenamiento siguió la receta DetectionBench: 50 épocas, paciencia 10, batch automático, resolución de entrada de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. Se ajustó sobre la partición `test` de BDD100K en el Hub (que corresponde al conjunto de validación oficial de 10.000 imágenes, pues el test-server oficial no tiene etiquetas liberadas) y se reservó un 15% con semilla del entrenamiento oficial como validación. No se especifica en la información disponible el uso de RLHF/DPO (no aplica) ni la composición exacta del dataset más allá de las estadísticas de la model card: `car` concentra el 55,4% de las cajas, `traffic sign` el 18,6% y `traffic light` el 14,5%, mientras que `rider` (0,4%), `motor` (0,2%) y `train` (unas 150 cajas en todo el dataset) son clases muy raras.

## Capacidades

- Detección de objetos 2D en escenas de conducción sobre 10 clases específicas de BDD100K: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia a 960 px de resolución de entrada (configuración de evaluación declarada).
- Ejecución en PyTorch mediante Ultralytics `YOLO.predict` y exportación a TensorRT bf16 (latencia medida sobre RTX 4070 SUPER).
- Integración directa con el ecosistema Ultralytics y descarga vía `huggingface_hub` (`hf_hub_download` del archivo `best.pt`).
- Cobertura de imágenes con variaciones de clima, hora del día y tipo de escena, si bien todas procedentes de carreteras de EE. UU.
- No incluye segmentación de carriles ni de área transitable (esas anotaciones de BDD100K se descartan).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión puro sin entrada de texto.

## Casos de uso

- Percepción embebida en vehículos y robots: el modelo ocupa 2,6 M de parámetros y 13,7 GFLOPs a 960 px, lo que permite ejecutarlo en plataformas con presupuesto térmico y de cómputo muy ajustado para detección de peatones, vehículos y señalización en tiempo real.
- Prototipado rápido de pipelines ADAS: la latencia de 0,91 ms por fotograma en TensorRT bf16 (sin NMS) permite procesar flujos de vídeo a decenas o cientos de FPS en una GPU de gama media, útil para iterar sobre lógica de aviso y fusión con otros sensores.
- Monitorización de tráfico en cámaras fijas: detección de coches, autobuses, camiones, motos y bicicletas en imágenes de carretera para conteo y clasificación de flujo vehicular, aprovechando la clase `car` con mAP@50 de 79,54.
- Detección de señalización y semáforos en capturas de alta resolución: las clases `traffic sign` (mAP@50 68,57) y `traffic light` (65,81) están entrenadas específicamente para objetos pequeños (medianas de ~21 px y ~16 px a resolución nativa), por lo que el modelo sirve para inventariado de señalización a partir de fotos aéreas o de vehículo.
- Benchmarking y ablaciones de recetas de detección: el autor publica un zoo con la misma receta y evaluación (YOLO26, YOLOv8/9/10/11, RF-DETR), de modo que este checkpoint sirve como línea base nano reproducible (seed 0) para comparar cambios de datos o hiperparámetros.
- Base para finetune en dominios concretos: al ser una variante nano con licencia AGPL-3.0 y pesos Ultralytics, es un punto de partida económico para reentrenar sobre datasets propios de interior, obra o logística, siempre que se respete la licencia.
- Selección de fotogramas clave en pipelines de datos: usar el detector como filtro para etiquetar automáticamente imágenes con presencia de peatones, ciclistas o vehículos antes de un etiquetado humano.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la partición `test` de `dronefreak/BDD100K`, a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 | 52,25 |
| mAP@50-95 | 29,23 |
| Precision | 72,56 |
| Recall | 46,87 |
| Parametros | 2,6 M |
| FLOPs | 13,7 B @ 960 px |
| Latencia | 0,91 ms (1097 FPS) |

Comparativa del zoo BDD100K publicado por el autor (misma receta, misma evaluación; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| **YOLO26n** | **52,25** | **29,23** | **72,56** | **46,87** | **0,91** |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Desglose por clase de YOLO26n (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,39 | 30,65 |
| rider | 41,68 | 20,22 |
| car | 79,54 | 49,08 |
| truck | 61,51 | 44,87 |
| bus | 60,53 | 46,58 |
| train | 0,0 | 0,0 |
| motor | 42,38 | 19,6 |
| bike | 41,07 | 19,99 |
| traffic light | 65,81 | 25,06 |
| traffic sign | 68,57 | 36,23 |

Nota de comparación: los resultados corresponden a precisión medida en PyTorch, no sobre el motor bf16; las latencias de RF-DETR se midieron a 576 px y las de los YOLO a 960 px.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 2,6 M de parámetros en precisión completa los pesos ocupan del orden de 10 MB, pero las activaciones a 960 px y el framework Ultralytics dominan el consumo.
- GPU recomendadas: RTX 4070 SUPER para la latencia de referencia declarada (0,91 ms, TensorRT bf16, batch 1, red sin NMS). Cualquier GPU consumer con soporte bf16/FP16 debería ejecutarlo; no hay mediciones publicadas en A100, H100 ni en GPUs integrda.
- Cabe en GPU consumer: sí, el propio autor mide sobre una RTX 4070 SUPER. No se han publicado mediciones en GPUs de portátil, iGPU ni aceleradores integrados.
- Opciones de despliegue: Ultralytics en PyTorch (vía `YOLO.predict`) y exportación a TensorRT bf16 (medida por el autor). No se mencionan en la información disponible integraciones con vLLM, llama.cpp, Ollama, TGI ni OpenVINO/ONNX Runtime, que por otra parte no son aplicables a un detector de objetos.
- Latencia y throughput: 0,91 ms por imagen en TensorRT bf16 batch 1 sobre RTX 4070 SUPER (unos 1097 FPS), sin NMS y solo red. En PyTorch con NMS la latencia será mayor; no se ha publicado ese dato.

## Comparativa con modelos similares

Comparamos YOLO26n con las variantes nano del mismo zoo, entrenadas con la misma receta y evaluadas en el mismo split:

| Modelo | Tamano | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLO26n (este) | n (2,6 M) | 52,25 | 29,23 | 0,91 | AGPL-3.0 | Hugging Face, repo dronefreak |
| YOLOv9t | t | 52,04 | 29,46 | 1,38 | No disponible | Repo del zoo (no enlazado en la card) |
| YOLOv10n | n | 51,95 | 29,31 | – | No disponible | Repo del zoo |
| YOLOv8n | n | 51,67 | 29,09 | 0,77 | No disponible | Repo del zoo |
| YOLO11n | n | 51,63 | 29,06 | 0,84 | No disponible | Repo del zoo |

Frente a RF-DETR Nano, que ofrece 56,9 mAP@50 y mayor recall (64,78) pero con latencia de 2,10 ms a 576 px, YOLO26n sacrifica precisión a cambio de una velocidad 2,3x mayor. Las licencias, requisitos de hardware y formato de pesos de los modelos comparados no se detallan en la información disponible.

## Limitaciones y advertencias

- No comparable con el leaderboard oficial de BDD100K: la partición `test` del Hub corresponde al conjunto de validación oficial (10.000 imágenes) porque el test-server no libera etiquetas; además se reservó un 15% del entrenamiento oficial como validación.
- Desequilibrio severo de clases: `train` tiene unas 150 cajas en todo el dataset y obtiene mAP nulo (0,0); las métricas de `motor` (0,2% de las cajas) y `rider` (0,4%) se miden sobre muy pocos ejemplos y son casi ruido.
- Objetos pequeños: la caja mediana cubre solo el 0,09% del fotograma de 1280x720; semáforos y señales tienen medianas de ~16 px y ~21 px a resolución nativa, por lo que sus resultados dependen mucho de la resolución de entrada y a resoluciones reducidas caerán apreciablemente.
- Solo detección 2D: las anotaciones de líneas de carril y área transitable de BDD100K se descartan; no hay segmentación.
- Condiciones no desglosadas: las puntuaciones se agregan sobre clima, hora del día y tipo de escena, y la generalización fuera de carreteras estadounidenses (origen de BDD100K) no está testeada.
- Antigüedad de etiquetas: las etiquetas de detección son de la release de 2018, obtenidas por un espejo de Kaggle en dos saltos, no la release de 2020 del paper.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí riesgo de falsos positivos y negativos: el recall de 46,87 implica que más de la mitad de los objetos no se recuperan a ese umbral, y la precisión de 72,56 deja una fracción no trivial de falsas detecciones.
- Licencia AGPL-3.0: obliga a liberar el código derivado bajo la misma licencia si se distribuye o se ofrece como servicio en red; además, los datos originales de BDD100K solo permiten redistribución para fines educativos, de investigación y sin ánimo de lucro con aviso, y su uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley.
- Los resultados están marcados como `verified: false`: el autor no ha sido validado formalmente en la plataforma.
- El modelo no tiene medida la latencia con NMS incluido ni sobre otros backends o GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26n
- Dataset en el Hub: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper (referencia arxiv declarada en tags): arxiv:2606.03748
- Vídeo demo: https://huggingface.co/dronefreak/bdd100k-yolo26n/resolve/main/assets/demo_banner.mp4
- Matriz de confusión: https://huggingface.co/dronefreak/bdd100k-yolo26n/resolve/main/confusion_matrix_normalized.png
