# mantelmoritz/Facecam-Portrait

## Resumen

Facecam-Portrait es un modelo de matting de retrato (separacion de persona y fondo con canal alfa) desarrollado por el usuario mantelmoritz y publicado en Hugging Face. Se trata de un fine-tune del modelo base Longpipe/longpipe orientado a recortar a una persona de una imagen de webcam grabada en una habitacion, conservando los valores RGB originales del sujeto, incluido el color de la ropa. El modelo resuelve el problema de la eliminacion de fondo en directo sin necesidad de croma (greenscreen), pensado para usarse como filtro en OBS.

El modelo es ligero: 3.206.121 parametros en un unico archivo de pesos safetensors (tamano del repositorio 0,1 GB), lo que lo hace apto para inferencia en tiempo real. Procesa la imagen a una resolucion interna de 640 x 400 y devuelve un matte en escala de grises de 16 bits y un recorte RGBA directo con las mismas dimensiones que la entrada. Incluye un adaptador temporal que utiliza la imagen y el matte previos para reducir el parpadeo en zonas estaticas en flujos de video.

Su relevancia radica en que sustituye a los flujos tradicionales de keying por color con un modelo de segmentacion entrenado especificamente para escenas de webcam en interiores, con tiempos de inferencia de aproximadamente 1,80 ms por fotograma a 1080p en una RTX 5070 Ti. La licencia es MIT, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decoder de Longpipe Large (fine-tune del decodificador); detalles de la arquitectura interna no disponibles |
| Parametros totales | 3.206.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por imagen; entrada interna de 640 x 400) |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors, .pt y un export ONNX usado para reconstruir pesos) |
| Idiomas soportados | no aplica (modelo de segmentacion de imagen; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (.pt) y export ONNX |
| Pipeline | image-segmentation |
| Libreria | PyTorch |
| Modelo base | Longpipe/longpipe (fine-tune) |
| Datasets de entrenamiento | mantelmoritz/Facecam-Rooms, mantelmoritz/CorridorKey-Facecam-Pairs |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de Longpipe Large y fine-tunea unicamente el decodificador en dos fases. En la primera fase se enfatizaron los bordes en movimiento; en la segunda se dio mas peso a mantener sin cambios los pixeles con alta confianza de primer plano y de fondo. Los pesos finales resultan de una combinacion fija de tres fuentes: 36 % del modelo base, 41,6 % de la primera ejecucion de fine-tune y 22,4 % de la segunda, integradas en una sola red de 3.206.121 parametros.

El entrenamiento uso 72 primeros planos (capas RGBA generadas en Facecam Pairs) y 18 habitaciones vacias (Facecam Rooms). Para esta ejecucion se usaron directamente los canales alfa de los primeros planos, sin cargar los mattes del profesor CorridorKey. La primera ejecucion tomo el paso 800 de un calendario de 1.200 pasos. El modelo incluye un adaptador temporal que emplea el fotograma y el matte anteriores para reducir el parpadeo en zonas estaticas, con un decaimiento rapido de la influencia del fotograma previo cuando un pixel cambia de color.

## Capacidades

- Generacion de mattes alfa de 16 bits en escala de grises y recortes RGBA directos a partir de imagenes webcam.
- Preservacion de los valores RGB originales del sujeto, incluido el color de la ropa (por ejemplo, una sudadera verde), sin eliminacion de fondo por clave de color.
- Procesamiento de video fotograma a fotograma con filtrado temporal antirparpadeo y reinicio del estado temporal en cortes de plano o cambios de camara.
- Entrada en sRGB, orden RGB, rango [0, 1]; salida con las mismas dimensiones que la entrada.
- Inferencia en GPU mediante `process_frame_gpu` con tensores bfloat16 y en CPU mediante `--device cpu`.
- Capacidades multilingues, tool calling, agentes, vision general, audio y razonamiento: no aplican o no estan disponibles; el modelo solo realiza matting de imagen.

## Casos de uso

- Grabaciones de webcam en OBS sin greenscreen: se instala `portrait_longpipe_v1.pt` en la carpeta `checkpoints` del filtro, se selecciona "Schnellstart, Einsatz, Kein Greenscreen" y se aplica la recomendacion; con este modelo funciona sin pantalla verde.
- Retransmisiones y videollamadas en directo con sustitucion de fondo: el modelo produce un matte alfa por fotograma y permite componer la persona sobre fondos virtuales sin usar croma.
- Postproduccion de videos grabados: el script `predict.py` genera un matte de 16 bits y un recorte RGBA para componer la persona sobre cualquier fondo en edicion.
- Integracion en pipeline de captura para aplicaciones propias en tiempo real: el motor expuesto (`load_engine`, `reset_temporal_state`, `process_frame_gpu`) permite llamar al modelo en cada fotograma con estado temporal reiniciable en cambios de camara.
- Procesamiento en CPU para pruebas o entornos sin GPU: el ejemplo del repo se puede replicar con `--device cpu` sobre `examples/room.png`.
- Evaluacion de calidad de matting en dataset sinteticos: el repositorio incluye metricas y scripts para comparar el fine-tune frente al modelo original con secuencias generadas a 1080p.
- Reconstruccion y reentrenamiento reproducible: `tools/prepare_portrait.py` y `tools/build_portrait.py` permiten reconstruir los pesos desde el export ONNX fijado y las dos ejecuciones de entrenamiento guardadas.

## Benchmarks y rendimiento

Metricas de error absoluto medio x 1.000 (menor es mejor) sobre las habitaciones reservadas, con 20 secuencias cortas y 160 fotogramas a 1080p:

| Metrica | Original (Longpipe Large) | Portrait |
|---|---:|---:|
| Imagen completa | 16,19 | 13,99 |
| Pixeles parcialmente cubiertos | 266,90 | 225,28 |
| Pixeles parcialmente cubiertos en el 60 % superior | 275,37 | 230,78 |
| Cambio de opacidad donde se movio al menos 0,15 | 311,99 | 289,66 |
| Cambio en pixeles casi estaticos y parcialmente cubiertos | 62,89 | 53,42 |
| Fondo que queda en el recorte | 5,37 | 5,79 |
| Opacidad ausente dentro del sujeto | 7,38 | 5,73 |

Tiempos de fotograma medidos en una GeForce RTX 5070 Ti con ruta D3D11 (360 fotogramas a 60 fps tras calentamiento): 1,80 ms por fotograma a 1080p (percentil 95 de 2,18 ms) y 2,10 ms a 4K (percentil 95 de 2,44 ms). Esta medicion cubre desde la textura de entrada hasta la textura de salida del modelo; la captura de camara, el renderizado de OBS y la codificacion de video anaden tiempo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3,2 M de parametros y pesos safetensors en un repo de 0,1 GB, la huella es minima y cabe en cualquier GPU consumer.
- GPU recomendadas: la referencia publicada es una GeForce RTX 5070 Ti; por tamano y latencia medidas, cualquier GPU CUDA reciente (incluidas RTX 40xx y 50xx) es suficiente.
- Cabe en GPU consumer: si, con amplio margen; el modelo tambien ejecuta en CPU segun las instrucciones del repo.
- Opciones de despliegue: PyTorch directo mediante `predict.py` y `load_engine`; export ONNX incluido para reconstruir pesos; integracion como filtro en OBS con `portrait_longpipe_v1.pt`; vLLM, llama.cpp, Ollama o TGI no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: 1,80 ms por fotograma a 1080p y 2,10 ms a 4K en la ruta D3D11 medida (percentiles 95 de 2,18 ms y 2,44 ms respectivamente), sin contar captura, renderizado ni codificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Facecam-Portrait | 3.206.121 | Entrada interna 640 x 400 | MAE imagen completa 13,99; 1,80 ms por fotograma a 1080p en RTX 5070 Ti | MIT | Hugging Face (mantelmoritz/Facecam-Portrait) |
| Longpipe Large (original) | no disponible | Entrada interna 640 x 400 | MAE imagen completa 16,19; mismo filtro temporal y redimensionado | no disponible | Hugging Face (Longpipe/longpipe) |
| Facecam Alpha (CorridorKey-Facecam-Alpha) | no disponible | no disponible | no disponible | no disponible | Hugging Face (mantelmoritz/CorridorKey-Facecam-Alpha); orientado a fondo verde |

No se han encontrado en la informacion disponible otros modelos comparables de matting de retrato para webcam con datos de rendimiento publicados.

## Limitaciones y advertencias

- El modelo ve la imagen a 640 x 400, por lo que una camara 4K no produce una prediccion separada por cada cabello.
- En los huecos estrechos junto a las gafas desaparecen algunos pelos cortos, segun la propia model card.
- En las entrevistas revisadas se aprecia color de fondo en las puntas del pelo suelto; no hay mattes de referencia de pelo para esas grabaciones.
- Un brazo de jirafa, un cable o una mano cerca del borde del encuadre pueden romperse en el recorte.
- El fine-tune incremento ligeramente el fondo que queda en el recorte (5,79 frente a 5,37 en el modelo original) y la prompt s6_p04 presento un error de imagen completa algo mayor.
- Las metricas de comparacion proceden de secuencias sinteticas; las tres entrevistas reales no tienen mattes de referencia.
- Ni la prediccion de imagen fija ni la ruta de OBS eliminan el verde del fondo; para fondo verde debe usarse Facecam Alpha.
- El estado temporal debe reiniciarse en cortes de plano y al cambiar de camara; de lo contrario se arrastra informacion del fotograma previo.
- Advertencia del autor: mantener cualquier elemento privado fuera del campo de vision de la camara, ya que el modelo no garantiza su eliminacion.
- Los tiempos publicados no incluyen captura de camara, renderizado de OBS ni codificacion de video, por lo que la latencia real en produccion sera mayor.
- Licencia MIT: sin restricciones conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mantelmoritz/Facecam-Portrait
- Modelo base: https://huggingface.co/Longpipe/longpipe
- Revision concreta del modelo base usada: https://huggingface.co/Longpipe/longpipe/tree/521aefefe13e238aeb8bab0916e6dfe2456bbdd1
- Alternativa para fondo verde: https://huggingface.co/mantelmoritz/CorridorKey-Facecam-Alpha
- Dataset Facecam-Rooms: https://huggingface.co/datasets/mantelmoritz/Facecam-Rooms/tree/v1.0
- Dataset CorridorKey-Facecam-Pairs: https://huggingface.co/datasets/mantelmoritz/CorridorKey-Facecam-Pairs/tree/unified-v1
- Ficheros de ejemplo incluidos en el repo: examples/room.png, examples/room_alpha.png, portrait_longpipe_v1.pt, predict.py, recipe.json
- Metricas incluidas en el repo: metrics/original/holdout.json, metrics/portrait/holdout.json, metrics/portrait/dev.json, metrics/portrait/camera.json, metrics/bridge60.json
