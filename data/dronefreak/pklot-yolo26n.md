# dronefreak/pklot-yolo26n

## Resumen

pklot-yolo26n es un detector de objetos YOLO26n afinado por el usuario dronefreak sobre el conjunto de datos PKLot para estimar la ocupación de plazas de aparcamiento. Cada plaza marcada se trata como una caja que el modelo clasifica como `vacant` u `occupied`, de modo que la salida no es una detección genérica de vehículos sino una clasificación por plaza en ubicaciones fijas de cámara. El modelo parte de Ultralytics/YOLO26 en su variante nano y se ha entrenado con el flujo de trabajo del repositorio DetectionBench.

Con 2,52 millones de parámetros y 13,7 GFLOPs a 960 píxeles, es un modelo pensado para inferencia en tiempo real y despliegue en el borde. El autor declara en el split de test de PKLot un mAP@50 del 99,42 %, un mAP@50-95 del 94,6 %, una precisión del 99,66 % y un recall del 99,37 %, con una latencia de 0,91 ms (1096 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia práctica radica en que sirve como referencia reproducible de un detector diminuto para visión aplicada a infraestructura urbana. Conviene interpretar las métricas con cautela: el propio autor advierte de que las imágenes proceden de tres cámaras estacionarias y de que las particiones están agrupadas por día de captura, por lo que los valores reflejan memorización de la disposición de cada cámara más que generalización a nuevas instalaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (familia Ultralytics YOLO26, red de deteccion de un solo paso) |
| Parametros totales | 2.523.572 (2,6 M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin ventana de texto) |
| Tipos de cuantizacion | no disponible de forma explicita; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); libreria ultralytics |
| Tarea | object-detection (`vacant` / `occupied`) |
| Resolucion de evaluacion | 960 px |
| FLOPs | 13,7 B a 960 px |

## Arquitectura y entrenamiento

El modelo es un YOLO26 en su variante nano (YOLO26n), una red de deteccion de objetos de un solo paso de la familia Ultralytics. Segun la model card, la arquitectura de referencia es la descrita en el articulo arXiv:2606.03748, "Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models". En la evaluacion declarada no se necesita NMS, lo que apunta a un diseño de asignacion y decodificacion extremo a extremo.

El ajuste fino se hizo sobre el conjunto PKLot con la receta de DetectionBench. Los hiperparametros declarados son 60 epocas, paciencia de 15, batch automatico, resolucion de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto se divide agrupando por (aparcamiento, dia de captura), de modo que validacion y test miden la generalizacion a dias no vistos en camaras ya vistas.

No se documenta en la informacion disponible el numero de tokens ni un volumen de datos en términos de imágenes de entrenamiento más allá de las 12.417 imágenes totales citadas en las notas del autor, ni el uso de tecnicas de RLHF o DPO, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos por plaza de aparcamiento con clasificacion binaria entre `vacant` y `occupied`.
- Deteccion densa: alrededor de 56 cajas por imagen de media (mediana 40, hasta 100), adecuada para escenas con decenas de plazas marcadas.
- Inferencia en tiempo real: 0,91 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER.
- Integracion directa con la libreria `ultralytics` mediante `YOLO.predict`.
- Evaluacion reproducible con el framework DetectionBench.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades linguisticas; es exclusivamente un detector de imagenes.

## Casos de uso

- Monitorizacion de ocupacion en aparcamientos existentes: el modelo detecta cada plaza marcada y la clasifica como libre u ocupada, permitiendo calcular la tasa de ocupacion por franja horaria a partir de la salida de cajas.
- Sistemas de guiado en aparcamientos (smart parking): la inferencia a 1096 FPS en una GPU de consumo permite procesar multiples camaras simultaneamente y publicar plazas libres en un panel o aplicacion movil.
- Integracion en infraestructura de vigilancia urbana: al ser un modelo de 2,6 M de parametros puede ejecutarse en dispositivos de borde con GPU integrada o Jetson, procesando flujos de camaras fijas sin depender de la nube.
- Deteccion de incidencias operativas: contando plazas ocupadas frente a la capacidad marcada por camara se puede alertar de saturacion, bloqueos o plazas ocupadas de forma permanente.
- Analitica historica de afluencia: procesando grabaciones de dias pasados con la API de `ultralytics` se obtienen series temporales de ocupacion para planificacion de capacidad.
- Punto de partida para reentrenamiento en nuevos aparcamientos: el modelo sirve como base afinable con la misma receta de DetectionBench sobre imagenes propias con plazas marcadas, reduciendo el coste de entrenamiento desde cero.
- Validacion de pipelines de vision: por su tamano minimo y su latencia sub-milisegundo es util como caso de prueba para medir rendimiento de motores TensorRT o comparar librerias de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de PKLot a 960 px, con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7). Precisión y recall se reportan en la confianza de mejor F1. La latencia se midio en TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red y sin NMS; la exactitud se midio en PyTorch, no en el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 99,42 |
| mAP@50-95 (%) | 94,6 |
| Precision (%) | 99,66 |
| Recall (%) | 99,37 |
| Latencia | 0,91 ms (1096 FPS) |
| Parametros | 2,6 M |
| FLOPs | 13,7 B a 960 px |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| vacant | 99,49 | 97,03 |
| occupied | 99,36 | 92,17 |

Comparativa publicada por el autor dentro del zoo de PKLot, con la misma receta y el mismo split de test:

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n (este modelo) | 99,42 | 94,6 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 | 3,86 |

Nota de latencia: YOLO evaluado a 960 px y RF-DETR a 512 px; la latencia de YOLOv8 y YOLO11 no incluye NMS. Todos los valores son declarados por el autor y figuran sin verificar (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,6 M de parametros y modelos en bf16 o fp32, el peso de los pesos es del orden de unos pocos MB, y el consumo dominante es la activacion a 960 px.
- GPU recomendadas: cualquier GPU modernas con soporte de TensorRT o CUDA; el autor reporta mediciones en RTX 4070 SUPER.
- Compatibilidad con GPU de consumo: si, el modelo cabe ampliamente en GPUs de consumo (desde RTX 30/40 y modelos inferiores compatibles con TensorRT). Para despliegue en borde no se ha publicado medicion especifica.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a TensorRT (medida por el autor en bf16); el autor no documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput conocidos: 0,91 ms por imagen y 1096 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red.
- Resolucion de trabajo: 960 px, lo que implica imagenes de entrada relativamente grandes para un modelo nano y afecta al coste de activaciones.

## Comparativa con modelos similares

Todos los modelos de la tabla pertenecen al mismo zoo de PKLot publicado por el autor y comparten receta de entrenamiento, split y protocolo de evaluacion. La comparativa mas relevante es entre detectores de tamano nano de la misma tarea:

| Modelo | Parametros | Contexto / resolucion | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n (este modelo) | 2,6 M | 960 px | 94,6 | AGPL-3.0 | Hugging Face |
| YOLO11n | no disponible | 960 px | 94,99 | no disponible en esta ficha | zoo del autor |
| YOLOv8n | no disponible | 960 px | 94,85 | no disponible en esta ficha | zoo del autor |
| RF-DETR Nano | no disponible | 512 px | 91,63 | no disponible en esta ficha | zoo del autor |

En mAP@50-95, YOLO11n supera ligeramente a YOLO26n (94,99 frente a 94,6) y YOLOv8n queda en 94,85, mientras que YOLO26n es el unico de los modelos nano que el autor reporta sin necesidad de NMS. Toda la familia nano empata en mAP@50 al 99,42 %, lo que el autor atribuye a la saturacion de esa metrica en este conjunto.

## Limitaciones y advertencias

- No es deteccion generica de vehiculos: la tarea real de PKLot es clasificar plazas en ubicaciones fijas por camara. El modelo trata cada plaza marcada como una caja que clasifica entre `vacant` y `occupied`, por lo que sus metricas reflejan esa tarea mas sencilla y no deben compararse con resultados de deteccion de coches de proposito general.
- Memorizacion de camara fija: las 12.417 imagenes proceden de tres camaras estacionarias (PUCPR, UFPR04, UFPR05) y cada plaza ocupa una posicion de pixel practicamente identica en todos los fotogramas. Las particiones agrupan por (aparcamiento, dia de captura), de modo que test mide generalizacion a dias no vistos en camaras ya vistas, no a nuevos aparcamientos ni nuevas posiciones de camara.
- Saturacion de mAP@50: el autor advierte de que mAP@50 se satura rapidamente y recomienda usar mAP@50-95 para discriminar entre modelos.
- Densidad muy alta: unas 56 cajas por imagen de media, con hasta 100 en el aparcamiento PUCPR, donde cerca de un tercio de las imagenes alcanzan ese techo.
- Cajas menos ajustadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) solo disponen de rectangulo rotado sin poligono de contorno, con un IoU medio aproximado de 0,85 frente a las derivadas de contorno.
- Clima poco representado: predominan dias soleados y nublados; los fotogramas de lluvia son comparativamente escasos, por lo que el rendimiento con lluvia se mide sobre menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software derivado y puede condicionar su uso en productos propietarios; debe revisarse antes de un despliegue comercial.
- Riesgo de alucinacion en el sentido habitual no aplica (modelo de deteccion), pero si existen falsos positivos y falsos negativos en escenas distintas a las de entrenamiento; las metricas altisimas del test no deben extrapolarse sin validacion local.
- Idiomas: no aplica, el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26n
- Conjunto de datos PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Articulo original del conjunto PKLot (de Almeida et al., 2015): https://doi.org/10.1016/j.eswa.2015.02.009
