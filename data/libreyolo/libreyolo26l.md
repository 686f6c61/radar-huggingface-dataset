# LibreYOLO/LibreYOLO26l

## Resumen

LibreYOLO26l es un detector de objetos YOLO de gran tamano (31,39 M de parametros) desarrollado por el proyecto LibreYOLO y publicado en Hugging Face bajo licencia Apache 2.0. Detecta las 80 clases del dataset COCO a partir de imagenes de entrada de 640 x 640 pixeles, y su model card declara un mAP de caja de 55,97 en COCO val2017 con 95,1 GFLOPs y 8,54 ms por imagen en una GPU NVIDIA T4.

El modelo se obtiene por fine-tuning en COCO de LibreYOLO26l-obj365, que a su vez parte de un backbone HGNetv2 inicializado desde el checkpoint de D-FINE en Objects365 y, en ultima instancia, de pesos de PaddleClas en ImageNet. Es la variante "large" de la familia LibreYOLO26, que cubre cinco tamanos (n, s, m, l, xl) y seis tareas (deteccion, segmentacion, pose, orientada, clasificacion y Objects365); en RF100-VL, el benchmark de aprendizaje con imagenes propias, el autor declara 60,9 mAP, superior a otros YOLO populares del mismo tamano.

Su relevancia inmediata reside en que, a diferencia de versiones anteriores de la familia YOLO popular, esta implementacion es abierta y Apache 2.0, lo que permite uso comercial sin las restricciones tipicas de licencias AGPL o GPL. En el momento de la consulta el modelo acumula 0 descargas y 0 "likes", lo que indica un lanzamiento muy reciente (creado el 24 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO de una etapa con backbone HGNetv2 y cabecera de deteccion (familia LibreYOLO26) |
| Parametros totales | 31,39 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, segun el ejemplo de la model card; repositorio de 0,1 GB) |
| Coste computacional | 95,1 GFLOPs por imagen de 640 x 640 |
| Datasets de entrenamiento | COCO (fine-tuning); etapa previa en Objects365 v2 |
| Modelo base | LibreYOLO/LibreYOLO26l-obj365 (fine-tuning) |
| Libreria | `libreyolo` (>= 1.10.0) |
| Pipeline | `object-detection` |
| Clases | 80 clases COCO |

## Arquitectura y entrenamiento

La arquitectura es un detector YOLO de una sola etapa construido sobre un backbone HGNetv2. No se detallan en la informacion disponible el modulo de cuello (neck), la cabecera (head) ni la funcion de perdida, ni si incorpora mecanismos como decodificacion especulativa o atencion lineal propios de otras familias. El dato disponible es que el modelo se evalua a una resolucion de entrada fija de 640 x 640 pixeles y que el coste computacional es de 95,1 GFLOPs con 31,39 M de parametros, lo que lo situa en la gama "large" de la familia.

El entrenamiento se realiza en tres etapas segun la model card: (1) el backbone HGNetv2 parte del checkpoint `dfine_l_obj365.pth` de D-FINE en Objects365, que a su vez se inicializo con pesos de PaddleClas en ImageNet; (2) se entrena el detector completo en Objects365 v2, generando LibreYOLO26l-obj365; y (3) se hace fine-tuning en COCO para obtener el modelo publicado. No se indican el numero de tokens o imagenes vistas, la composicion exacta del dataset de fine-tuning, ni si se aplicaron tecnicas de RLHF, DPO o similares; en vision por computador tampoco se detalla el esquema de augmentacion ni la politica de learning rate. El autor documenta la metodologia en un repositorio tipo paper, aunque no se ha proporcionado el contenido del articulo.

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases de COCO, con cajas delimitadoras y puntuaciones de confianza, a 640 x 640 pixeles.
- Inferencia paralela por lotes en GPU con la libreria `libreyolo` (API `LibreYOLO("LibreYOLO26l.pt")`), con opcion de guardar visualizaciones (`save=True`).
- Punto de partida de fine-tuning para dominios propios: el autor reporta 60,9 mAP en RF100-VL, la metricas media de aprendizaje en 100 datasets reales.
- Variantes de la misma familia con la misma interfaz: segmentacion (48,0 mask mAP), pose (71,1 keypoint mAP), deteccion orientada OBB (42,0 rotated mAP), clasificacion (82,4 top-1) y Objects365 (37,5 mAP).
- No dispone de soporte de tool calling, generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, agentes, audio ni modo de razonamiento extendido: es exclusivamente un modelo de vision por computador.
- Capacidades multilingues: no aplica.

## Casos de uso

- Vigilancia y conteo de personas en tiempo real: con 8,54 ms por imagen en T4 (mas de 100 FPS teoricos), LibreYOLO26l cabe en un flujo de video 24/7 y permite contar, localizar y seguir personas en camaras IP mediante deteccion por fotograma y post-procesado de tracking.
- Analisis de trafico y aparcamiento: la deteccion de clases COCO como coche, autobus, moto, semaforo y senales permite estimar ocupacion de plazas y densidad de trafico; el coste de 95,1 GFLOPs es asumible en GPUs de borde de gama media.
- Inspeccion de inventario en tienda o almacen: el fine-tuning en 100 datasets del RF100-VL con 60,9 mAP indica que el modelo transfiere bien a categorias nuevas, por lo que se puede adaptar a productos concretos reentrenando con unas pocas imagenes etiquetadas.
- Deteccion de defectos en linea de produccion: al ser Apache 2.0 y con pesos descargables desde Hugging Face, se integra sin friccion legal en sistemas de control de calidad que requieran reentrenamiento periodico con imagenes de la planta.
- Filtro previo para pipelines multimodales: usarlo como etapa de deteccion rapida (8,54 ms por imagen) para recortar regiones de interes antes de pasarlas a un modelo de vision-lenguaje o de reconocimiento, reduciendo el coste del modelo mayor.
- Monitorizacion de obra y seguridad laboral: deteccion de personas, cascos o vehiculos en imagenes fijas de camara, con despliegue en servidor o en GPU T4/L4 para un flujo de alertas por eventos.
- Deteccion en plataformas de comercio o moderacion de contenido: localizar objetos y personas en imagenes subidas por usuarios antes de aplicar reglas de negocio o redimensionar, sirviendose de la licencia permisiva.
- Prototipado e investigacion academica: la API `libreyolo` y la disponibilidad de las cinco variantes (n a xl) permiten ajustar precision frente a latencia en estudios de comparacion de detectores sin restricciones de licencia.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card y el model-index (verificacion: los valores del model-index estan marcados como `verified: false`).

| Modelo | Box mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| **LibreYOLO26l** | **55,97** | **31,39** | **95,1** | **8,54** |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Metrica principal: Box mAP 50:95 en COCO val2017 (valor exacto declarado en el model-index: 55,97; la tabla de la model card lo redondea a 56,0).

Fine-tuning: el autor declara 60,9 mAP en RF100-VL, promedio de 100 datasets reales; no se proporcionan los resultados por dataset ni el listado de modelos comparados en la grafica de la model card.

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) porque no son aplicables a un detector de objetos.

## Requisitos de hardware

- VRAM estimada en precision completa (FP32, 31,39 M de parametros): aproximadamente 0,13 GB de pesos, mas activaciones de la entrada 640 x 640; en la practica cabe en cualquier GPU con 2 GB o mas. En FP16/BF16 el peso ronda los 0,06 GB y las activaciones dominan la huella.
- GPU recomendadas: NVIDIA T4 (referencia del autor, 8,54 ms por imagen), NVIDIA L4, L40S, A10G, A100 y H100 para lotes grandes y mayor throughput. La T4 es la baseline declarada, por lo que cualquier GPU moderna de centro de datos ofrece margen.
- GPUs de consumo: cabe sin problema en RTX 4090, 4080, 3090, 3080, 4070, 4060 Ti y GTX 1660 o superiores, siempre que haya al menos 2-4 GB de VRAM libres para lotes moderados. Es apto para Raspberry Pi con aceleracion, Jetson Orin/Nano o CPU con ONNX por latencia, aunque los valores no estan publicados.
- Opciones de despliegue: la libreria oficial `libreyolo` (pip install -U libreyolo, >= 1.10.0) es la ruta documentada. Exportacion a ONNX, TensorRT, OpenVINO o TFLite no se menciona en la informacion disponible; para esos formatos habria que usar herramientas de conversion de terceros.
- Latencia y throughput: 8,54 ms por imagen en T4 (aproximadamente 117 FPS por imagen, sin contar preprocesado ni postprocesado), declarado por el autor. No se publican latencias para otras GPUs ni throughput en lote.
- Cuantizacion: no se informa de pesos cuantizados ni de calibracion INT8; la cuantizacion deberia hacerse externamente.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26l | 31,39 | Imagen 640 x 640 | 55,97 Box mAP COCO val2017; 8,54 ms en T4 | Apache 2.0 | Hugging Face, libreria `libreyolo` |
| LibreYOLO26m | 12,37 | Imagen 640 x 640 | 52,4 Box mAP; 4,70 ms en T4 | Apache 2.0 | Hugging Face, misma familia |
| LibreYOLO26xl | 55,18 | Imagen 640 x 640 | 57,7 Box mAP; 14,00 ms en T4 | Apache 2.0 | Hugging Face, misma familia |
| LibreYOLO26l-obj365 | No disponible | Imagen 640 x 640 | 37,5 Objects365 mAP | Apache 2.0 | Hugging Face |

Comparativa con otros detectores de terceros (por ejemplo, versiones YOLO de Ultralytics o D-FINE): el autor afirma en la model card que "LibreYOLO26l obtiene 60,9 mAP, superior a otros YOLO populares del mismo tamano" en RF100-VL, pero no se proporcionan los valores numericos de los modelos de referencia ni se citan en la informacion disponible; por tanto, la comparacion directa con terceros no se puede tabular con numeros. La ventaja estructural verificable es la licencia Apache 2.0 frente a licencias AGPL/GPL de algunas familias YOLO, y el hecho de estar disponible en Hugging Face con la misma API para todas las variantes y tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos del dataset ni analisis de subgrupos. Al entrenarse en COCO y Objects365, puede heredar los sesgos de esas fuentes en cuanto a distribucion geografica, tipos de escena y categorias sobrerrepresentadas.
- Riesgo de falsos positivos y negativos: el modelo declara un mAP de caja 55,97, lo que implica una precision imperfecta; para aplicaciones criticas de seguridad conviene calibrar umbrales de confianza y validar con un conjunto propio.
- Clases limitadas: 80 clases COCO. Cualquier objeto fuera de esas categorias no se detectara salvo reentrenamiento. El fine-tuning en RF100-VL sugiere buena transferencia, pero no hay garantia para todas las categorias.
- Resolucion de entrada fija de 640 x 640: objetos pequenos o muy lejanos pueden pasar desapercibidos; no se documentan estrategias de teselado o multi-escala.
- Idiomas: no aplica; no hay procesamiento de texto.
- Cuantizacion y despliegue en borde: no hay pesos cuantizados publicados ni exportaciones a ONNX/TensorRT/OpenVINO documentadas, lo que exige trabajo adicional si se necesita optimizar para hardware especifico.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos. Conviene revisar los terminos de la libreria `libreyolo` y de los checkpoints base de D-FINE y PaddleClas, cuya licencia no se detalla en la informacion proporcionada.
- Modelo reciente con muy poca traccion: 0 descargas y 0 "likes" en Hugging Face en el momento de la consulta, y los valores del model-index estan marcados como no verificados (`verified: false`). Conviene reproducir los resultados antes de usarlo en produccion.
- No es un modelo multimodal: no genera texto ni razona; no confundir con los modelos de la familia LibreYOLO26 clasificadores o segmentadores, que son modelos distintos con pesos separados.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Modelo base (Objects365): https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Variante segmentacion: https://huggingface.co/LibreYOLO/LibreYOLO26l-seg
- Variante pose: https://huggingface.co/LibreYOLO/LibreYOLO26l-pose
- Variante OBB: https://huggingface.co/LibreYOLO/LibreYOLO26l-obb
- Variante clasificacion: https://huggingface.co/LibreYOLO/LibreYOLO26l-cls
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio tipo paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook quickstart (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- RF100-VL (benchmark de fine-tuning): https://rf100-vl.org
- Checkpoint base de D-FINE en Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
