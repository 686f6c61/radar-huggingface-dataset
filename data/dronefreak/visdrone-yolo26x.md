# dronefreak/visdrone-yolo26x

## Resumen

visdrone-yolo26x es un modelo de deteccion de objetos en imagenes aereas obtenido mediante ajuste fino de Ultralytics/YOLO26 (variante "x", la mas grande de la familia) sobre el conjunto de datos Voxel51/VisDrone2019-DET. Lo publica el usuario dronefreak en Hugging Face y resuelve el problema de detectar categorias propias de la observacion con dron (peatones, personas, vehiculos y ciclomotores) en escenas capturadas desde el aire, donde los objetos son pequenos y estan densamente agrupados.

El modelo cuenta con 58.939.770 parametros (59,0 M segun la model card) y un coste de 209,5 GFLOPs por inferencia. Se distribuye en formato safetensors y como punto de control de PyTorch (best.pt) para la libreria ultralytics, con un tamano de repositorio de 0,3 GB. Los resultados declarados por el autor en el split de test son 38,33 de mAP@50, 22,48 de mAP@50-95, 52,91 % de precision y 41,06 % de recall.

Su relevancia actual radica en que ofrece una linea base ya entrenada para deteccion aerea con la arquitectura YOLO26, evitando al desarrollador tener que reproducir un ajuste fino de 300 epocas sobre VisDrone. La model card incluye ademas una comparativa del zoo de modelos VisDrone evaluados con la receta DetectionBench, lo que permite situar el rendimiento relativo frente a YOLO11, YOLOv8, YOLOv9, YOLOv10 y RF-DETR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics YOLO26, variante x), red de deteccion de objetos de una etapa |
| Parametros totales | 58.939.770 (59,0 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; no dispone de ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones; al ser un punto de control PyTorch/ultralytics es compatible con las exportaciones habituales de la libreria, pero no se declara ninguna) |
| Idiomas soportados | no disponible (modelo de vision sin entrada ni salida de texto) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch, libreria ultralytics) |

Datos adicionales declarados: 209,5 GFLOPs, repositorio de 0,3 GB, modelo base Ultralytics/YOLO26, tarea object-detection, 490 descargas y 4 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26 en su variante x, una red de deteccion de objetos de una etapa de la familia Ultralytics. El modelo parte de los pesos de Ultralytics/YOLO26 y se ajusta fino sobre Voxel51/VisDrone2019-DET durante 300 epocas. La model card no detalla la composicion del dataset de entrenamiento, el esquema de aumento de datos ni si se emplearon tecnicas de optimizacion adicionales; unicamente indica el numero de epocas y la herramienta de entrenamiento.

El ajuste se realizo con el VisDrone Dataset Python Toolkit (version 2.0.0), no con la receta DetectionBench que se usa en el zoo comparativo de la propia model card. El autor advierte explicitamente de que, por esta diferencia de receta, los resultados de este modelo no son directamente comparables con los de la tabla del zoo. La evaluacion se hizo con el mismo toolkit sobre el split de test de VisDrone.

## Capacidades

- Deteccion de objetos en imagenes aereas y capturas de dron, con 10 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia mediante la API de Ultralytics (model.predict) con umbral de confianza configurable.
- Salida de cajas delimitadoras y clases con puntuaciones de confianza.
- Procesamiento de imagen individual o por lotes segun la pipeline de ultralytics.
- Exportacion a otros formatos de despliegue a traves de las utilidades de Ultralytics (no documentada en la model card para este punto de control concreto).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni procesamiento de voz o texto; es exclusivamente un detector de objetos.

## Casos de uso

- Inspeccion de trafico urbano con dron: el modelo detecta vehiculos y peatones en imagenes aereas de 1280 px, y sus clases coinciden con las categorias de VisDrone (car, bus, truck, van), lo que permite contar flujos y estimar densidad de trafico en estudios de movilidad.
- Vigilancia de aglomeraciones y conteo de personas: las clases pedestrian y people permiten estimar ocupacion en espacios publicos, aunque el autor advierte de degradacion en multitudes muy densas y con oclusiones severas.
- Control de accesos y estacionamientos desde el aire: la deteccion de car y motor sobre imagenes de dron sirve para inventariar plazas ocupadas o vehiculos mal estacionados en campanas de imagen periodicamente capturada.
- Monitorizacion de obra y logistica en exterior: las clases truck, van y bus permiten auditar la presencia y posicion de vehiculos de transporte en recintos industriales capturados por dron.
- Linea base de investigacion en deteccion aerea: al estar entrenado sobre VisDrone2019-DET y evaluado con el VisDrone Dataset Python Toolkit, sirve como punto de partida reproducible para comparar nuevas tecnicas de deteccion de objetos pequenos.
- Etiquetado asistido y preanotacion de datasets: las detecciones del modelo pueden usarse para preanotar imagenes aereas y reducir el coste manual de anotacion, con revision humana posterior.
- Prototipado rapido sobre hardware de consumo: con 59,0 M de parametros y un repositorio de 0,3 GB, el modelo se puede cargar y probar en una GPU RTX 4070 SUPER como la empleada por el autor en sus mediciones de latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET, evaluados con el VisDrone Dataset Python Toolkit (no verificados por terceros):

| Metrica | Valor |
|---|---:|
| mAP@50 | 38,33 |
| mAP@50-95 | 22,48 |
| Precision | 52,91 |
| Recall | 41,06 |

Resultados por clase del mismo modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 38,06 | 15,93 |
| people | 22,47 | 8,15 |
| bicycle | 14,75 | 6,26 |
| car | 77,26 | 49,99 |
| van | 39,69 | 27,36 |
| truck | 47,38 | 31,10 |
| tricycle | 24,71 | 14,04 |
| awning-tricycle | 20,60 | 12,40 |
| bus | 58,98 | 42,89 |
| motor | 39,44 | 16,66 |

Zoo comparativo de la model card (receta DetectionBench sobre el split de test; no directamente comparable con la fila anterior). Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px; NMS excluido para YOLOv8, YOLOv9, YOLO11 y YOLO26:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion facilitada. Con 59,0 M de parametros, los pesos en punto flotante de 32 bits ocupan aproximadamente 236 MB, y en 16 bits unos 118 MB; a ello hay que sumar activaciones, que dependen de la resolucion de entrada (el autor evalua a 1280 px).
- GPU recomendadas: el autor ha medido latencias con TensorRT bf16 en una RTX 4070 SUPER, por lo que esa clase de GPU de consumo es suficiente para inferencia. No se han publicado mediciones para A100, H100 ni otras GPU de centro de datos.
- Cabe en GPU de consumo: si, el repositorio completo es de 0,3 GB y la medicion de latencia del zoo se realizo en una RTX 4070 SUPER.
- Opciones de despliegue: la model card documenta la carga mediante huggingface_hub y la clase YOLO de Ultralytics (pip install ultralytics huggingface_hub). Tambien se menciona TensorRT bf16 para las mediciones de latencia. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no se publica la latencia especifica de visdrone-yolo26x. En el zoo, con la receta DetectionBench y TensorRT bf16 sobre RTX 4070 SUPER, los modelos de la familia YOLO26 registran 6,31 ms (YOLO26m), 2,65 ms (YOLO26s) y 1,32 ms (YOLO26n), sin incluir NMS. No hay dato de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 / mAP@50-95 (VisDrone, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visdrone-yolo26x (este) | 59,0 M | no aplica | 38,33 / 22,48 (toolkit VisDrone) | agpl-3.0 | Hugging Face |
| YOLO26m (entrenado en el zoo) | no disponible en la informacion | no aplica | 49,11 / 29,24 (DetectionBench) | no disponible en la informacion | el autor lo lista en el zoo de la model card |
| YOLO11m (entrenado en el zoo) | no disponible en la informacion | no aplica | 48,03 / 28,56 (DetectionBench) | no disponible en la informacion | el autor lo lista en el zoo de la model card |
| RF-DETR Medium | no disponible en la informacion | no aplica | 39,62 / 21,99 (DetectionBench) | no disponible en la informacion | el autor lo lista en el zoo de la model card |

Advertencia: la fila de visdrone-yolo26x no es directamente comparable con el resto, porque el autor declara que se entreno con el VisDrone Dataset Python Toolkit y no con la receta DetectionBench usada en el zoo. A igualdad de receta, los modelos del zoo de la misma familia (YOLO26m, YOLO11m) presentan valores de mAP superiores en la tabla del autor.

## Limitaciones y advertencias

- Licencia del modelo: AGPL-3.0, con las obligaciones de copyleft que implica para obras derivadas y servicios en red.
- Restriccion del dataset: el autor advierte de que VisDrone se distribuye bajo CC BY-NC-SA 3.0, solo para investigacion no comercial, y senala que esta restriccion se extiende a cualquier modelo entrenado con el, no solo a las imagenes originales. Es un caveat critico antes de cualquier uso en produccion comercial.
- Riesgo de degradacion del rendimiento segun el propio autor: multitudes extremadamente densas, oclusiones severas, desenfoque de movimiento acusado, objetos muy pequenos de solo unos pixeles y escenas aereas nocturnas o con poca luz.
- Clases con rendimiento bajo en la evaluacion declarada: bicycle (14,75 mAP@50), awning-tricycle (20,60) y people (22,47), frente a car (77,26) y bus (58,98).
- Metricas no verificadas: los cuatro valores de benchmark estan marcados con "verified: false" en el model-index.
- No se documentan sesgos demograficos ni geograficos del dataset, ni la composicion de las escenas de entrenamiento.
- No es un modelo multimodal ni conversacional: no acepta texto ni genera lenguaje, por lo que no debe emplearse para tareas de razonamiento o descripcion.
- La model card no documenta cuantizaciones soportadas ni rendimiento tras cuantizacion, por lo que cualquier despliegue optimizado requerira validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo26x
- VisDrone Dataset Python Toolkit (repositorio de entrenamiento y evaluacion): https://github.com/dronefreak/VisDrone-dataset-python-toolkit
- Dataset Voxel51/VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base Ultralytics/YOLO26 en Hugging Face: https://huggingface.co/Ultralytics/YOLO26
- Paper de VisDrone: Zhu, Pengfei; Wen, Longyin; Du, Dawei; Bian, Xiao; Ling, Haibin; Hu, Qinghua, "Vision Meets Drones: A Challenge", International Journal of Computer Vision, 2021.
