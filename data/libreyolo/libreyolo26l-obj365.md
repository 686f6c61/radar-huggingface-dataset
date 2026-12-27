# LibreYOLO/LibreYOLO26l-obj365

## Resumen

LibreYOLO26l-obj365 es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por LibreYOLO y publicado bajo licencia Apache 2.0. Se trata de la variante grande ("l") preentrenada sobre Objects365 v2, un conjunto de datos con 365 categorias de objetos cotidianos, por lo que funciona como punto de partida para ajuste fino (fine-tuning) en dominios propios mas que como detector listo para las 80 clases COCO.

El modelo toma imagenes de 640 x 640 pixeles, cuenta con 31,67 millones de parametros y un coste de 96,4 GFLOPs, y alcanza un Box mAP 50:95 de 37,5 sobre la validacion de Objects365 v2. La libreria `libreyolo` lo expone con una API de alto nivel para entrenamiento e inferencia, y la distribucion se hace en un unico fichero de pesos PyTorch (`LibreYOLO26l-obj365.pt`, 127,5 MB) con hash SHA-256 verificado.

Es relevante ahora porque amplia el ecosistema de deteccion open source (que en la practica dominan YOLOv8, YOLO11 y derivados de Ultralytics con licencia AGPL) con pesos y biblioteca en Apache 2.0, cubriendo una necesidad comun en produccion: un backbone preentrenado con 365 clases que generaliza mejor que los pesos COCO de 80 clases cuando se ajusta a nuevos datasets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia LibreYOLO26 (detector YOLO de una etapa) con backbone HGNetv2 (inicializado desde el checkpoint Objects365 de D-FINE); detalles internos no disponibles |
| Parametros totales | 31,67 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada fija de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible (solo pesos `.pt` en el repositorio) |
| Idiomas soportados | No disponible (tarea de vision, sin lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (127,5 MB, SHA-256 `b57a3de4477dbb1489b88ae8af4ff31de3ec5754cda8b100ccea2ff3862ba65f`) |

Otros datos: coste computacional de 96,4 GFLOPs, 365 clases (Objects365 v2), libreria `libreyolo` (>= 1.10.0), pipeline `object-detection`.

## Arquitectura y entrenamiento

LibreYOLO26l-obj365 es un detector de una etapa de la familia LibreYOLO26. El backbone es HGNetv2, inicializado a partir del checkpoint de Objects365 de D-FINE (`dfine_l_obj365.pth`), que a su vez parte de pesos ImageNet de PaddleClas. Sobre ese backbone se entrena el detector completo con Objects365 v2, lo que da 365 clases y un mAP50:95 de 37,5 en la validacion de ese mismo conjunto. No se publican en la informacion disponible detalles del cuello (neck) o cabeza (head), del esquema de asignacion de etiquetas ni de la funcion de perdida.

El entrenamiento tiene dos etapas documentadas: primero los pesos de inicializacion del backbone (D-FINE Objects365 sobre ImageNet), despues el entrenamiento completo del detector sobre Objects365 v2. No se indica el numero de tokens (no aplica), el numero de imagenes, las epocas, la resolucion de entrenamiento, el uso de aumentos de datos ni si hubo etapas de refinamiento tipo RLHF/DPO (no aplicables a deteccion). Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, attention lineal u otras). La model card indica explicitamente que los pesos COCO de 80 clases de la familia (LibreYOLO26l) se derivan de este modelo mediante fine-tuning, lo que convierte a esta variante en el punto de partida recomendado para nuevos dominios.

## Capacidades

- Deteccion de objetos en imagen en tiempo real (caja delimitadora y clase) sobre 365 categorias de Objects365 v2.
- Entrada fija de 640 x 640 pixeles, pensada para inferencia por lotes o en flujo continuo.
- Punto de partida para fine-tuning: la API `model.train(data="dataset.yaml", epochs=100)` permite adaptar el detector a conjuntos propios con la libreria `libreyolo`.
- Compatible con el resto de la familia LibreYOLO26, que cubre tareas de deteccion, segmentacion, pose, orientacion (OBB) y clasificacion.
- Hereda la inicializacion de backbone de D-FINE entrenado en Objects365, lo que suele facilitar la convergencia en ajuste fino frente a backbones solo ImageNet.
- Sin capacidades de texto, vision-lenguaje, audio, tool calling, agentes ni razonamiento multi-paso (no aplica a un detector).
- Multilingue: no aplica.

## Casos de uso

- Fine-tuning para vigilancia industrial: el modelo parte de 365 clases y 31,67 M de parametros, de modo que con unas pocas epocas sobre un dataset de defectos o piezas se obtiene un detector adaptado sin entrenar desde cero.
- Deteccion en video en tiempo real en dispositivos perifericos: los 96,4 GFLOPs y la entrada de 640 x 640 permiten ejecutar el modelo en GPU de gama media o en placas embebidas con TensorRT/ONNX, siempre que el rendimiento medido sea suficiente para el flujo objetivo.
- Preentrenamiento para dominios con objetos poco comunes: al cubrir 365 clases de Objects365, el modelo aporta representaciones de categorias que no estan en COCO, utiles como base para datasets de retail, logistica o agricultura.
- Generacion de etiquetas automaticas (auto-labeling): el detector puede proponer cajas sobre imagenes no etiquetadas y filtrar las de mayor confianza para arrancar un dataset propio mas rapido.
- Pipelines de analisis de imagenes por lotes: integrar el modelo en un servicio de inferencia que procese imagenes de camaras o repositorios y almacene detecciones estructuradas (clase, caja, confianza).
- Investigacion comparativa en deteccion: usar los pesos Apache 2.0 como linea base libre de restricciones AGPL frente a YOLOv8/YOLO11 de Ultralytics en experimentos publicables.
- Deteccion en vehiculos o robots (percepcion): el modelo y la libreria permiten exportar y ajustar el detector a clases de entorno de conduccion, sirviendo de base para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Objects365 v2 val; el autor advierte que no son comparables con puntuaciones COCO). No estan verificados (`verified: false` en el model-index).

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| LibreYOLO26s-obj365 | 30,8 | 41,0 | 9,30 | 28,1 |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| **LibreYOLO26l-obj365** | **37,54** | **48,4** | **31,67** | **96,4** |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

El modelo de este ficha ocupa la posicion intermedia-alta de la escala: mejora en 4,64 puntos de mAP50:95 a la variante m con 2,5 veces mas parametros, y cede 3,06 puntos frente a la xl a cambio de casi la mitad de parametros y FLOPs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia del orden de magnitud, con 31,67 M de parametros en FP32 los pesos ocupan unos 127 MB (el fichero publicado pesa 127,5 MB), por lo que la memoria dominante sera la de activaciones y buffer de inferencia a 640 x 640.
- GPU recomendadas: no disponibles en la informacion proporcionada. No se han publicado mediciones de latencia ni de throughput.
- GPU de consumo: no se indica; no disponible.
- Opciones de despliegue: la via documentada es la libreria `libreyolo` (>= 1.10.0), que descarga los pesos en el primer uso. No se listan exportaciones a otros formatos (ONNX, TensorRT, CoreML, TFLite) en el repositorio, por lo que cualquier despliegue alternativo debera validarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros (M) | Entrada | Metricas publicadas | Licencia |
|---|---|---|---:|---|---|
| LibreYOLO26l-obj365 | Detector Objects365 (365 clases) | 31,67 | 640 x 640 | 37,54 mAP50:95 (Objects365 v2 val) | Apache 2.0 |
| LibreYOLO26l | Detector COCO (80 clases) | no disponible en la informacion proporcionada | 640 x 640 | 56,0 box mAP (COCO) | Apache 2.0 |
| LibreYOLO26xl-obj365 | Detector Objects365 (365 clases) | 55,50 | 640 x 640 | 40,6 mAP50:95 (Objects365 v2 val) | Apache 2.0 |
| D-FINE-L (Objects365) | Detector Objects365 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

Nota: los datos de D-FINE-L no se han podido confirmar en la informacion facilitada; es relevante porque el backbone de LibreYOLO26l-obj365 se inicializa desde ese checkpoint. No se dispone de los datos de licencia, parametros ni metricas de D-FINE-L en el material proporcionado.

## Limitaciones y advertencias

- Puntuaciones de Objects365 v2 no comparables con COCO: el autor advierte explicitamente que el mAP de este modelo no debe compararse con el de los modelos de la familia entrenados en COCO (56,0 para LibreYOLO26l).
- Metrica no verificada: el resultado de 37,54 mAP50:95 esta marcado como `verified: false` en el model-index; proviene del autor y no ha sido auditado de forma independiente.
- No es un detector listo para produccion: esta pensado como base para fine-tuning, no como solucion final para las 365 clases de Objects365.
- Sin cuantizaciones publicadas ni exportaciones documentadas: no hay pesos en GGUF, ONNX, TensorRT ni TFLite en el repositorio, por lo que el despliegue en entornos sin PyTorch requiere trabajo adicional y validacion.
- Sin datos de sesgo: no se documenta la composicion demografica ni geografica de Objects365 v2 en esta ficha, ni el impacto de sesgos en subgrupos; no disponible.
- Sin datos de latencia ni memoria: no estan publicados el throughput ni el pico de VRAM, lo que impide garantizar requisitos de sistemas en tiempo real.
- Alucinacion: en el sentido clasico no aplica a un detector, pero si existe riesgo de falsos positivos y cajas mal calibradas, especialmente en clases escasas de Objects365; no se documentan calibraciones ni umbrales recomendados.
- Idioma: no aplica (vision); se desconoce el rendimiento en imagenes con texto o escenas con idiomas no presentes en el entrenamiento.
- Licencia: Apache 2.0 en los pesos, con creditos en el fichero NOTICE; se debe revisar ese NOTICE para las licencias de los componentes de terceros (HGNetv2, D-FINE, PaddleClas).
- Proyecto muy reciente: el modelo se publico el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de consulta, y depende de `libreyolo` >= 1.10.0 para cargar los pesos. El soporte y la mantenibilidad a largo plazo son un riesgo a considerar.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Coleccion LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Checkpoint de inicializacion del backbone (D-FINE Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Variante COCO derivada de este modelo: https://huggingface.co/LibreYOLO/LibreYOLO26l
