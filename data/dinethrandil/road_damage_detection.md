# dinethrandil/road_damage_detection

## Resumen

`dinethrandil/road_damage_detection` es un modelo de deteccion de objetos basado en YOLO26m (Ultralytics) entrenado para localizar danos en la superficie de la carretera y elementos viarios en imagenes. Lo publica el usuario de Hugging Face dinethrandil y resuelve una tarea de vision por computador muy concreta: detectar tres clases (Pothole, Crack y Manhole) en fotografias de calzada, con fines de inspeccion y mantenimiento.

El entrenamiento parte de los pesos preentrenados `yolo26m.pt` y se ha realizado durante 100 epocas a 640 x 640 con batch 16 sobre una NVIDIA T4 en Google Colab. Los datos provienen del dataset publico "Road Damage Dataset: Potholes, Cracks and Manholes" alojado en Zenodo (DOI 10.5281/zenodo.17834373). En validacion registra mAP@0.50 de 0.9319 y mAP@0.50:0.95 de 0.6078.

Su relevancia ahora es limitada pero practica: es un ejemplo de fine-tuning ligero y reproducible de un detector YOLO para una tarea sectorial (mantenimiento de infraestructuras), aunque el repositorio no declara licencia, no tiene descargas ni likes y, segun la propia model card, el checkpoint `best.pt` no esta incluido en el archivo de resultados subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26m (familia Ultralytics YOLO, red neuronal convolucional de una etapa) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada de entrenamiento 640 x 640) |
| Tipos de cuantizacion | No disponible (formato nativo PyTorch `.pt`; no se documentan variantes INT8/FP16/GGUF) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto; las etiquetas de clase estan en ingles) |
| Licencia | No disponible (la model card indica que no se declara licencia hasta confirmar los terminos de Ultralytics y del dataset) |
| Formato de pesos | PyTorch `.pt` (checkpoint Ultralytics; `best.pt`) |

Datos adicionales de entrenamiento: 100 epocas, `imgsz` 640, batch 16, pesos preentrenados activados (`yolo26m.pt`), plataforma Google Colab, GPU NVIDIA T4. Tamano del repositorio: 0.1 GB.

## Arquitectura y entrenamiento

El modelo es un detector YOLO26m de la libreria Ultralytics, es decir, un detector de una etapa basado en convoluciones que predice cajas delimitadoras y clases directamente sobre la imagen. Se ha inicializado desde el checkpoint preentrenado `yolo26m.pt` y se ha ajustado (fine-tuning) durante 100 epocas con imagenes de 640 x 640 y batch de 16, en una runtime de Google Colab con GPU NVIDIA T4.

El conjunto de datos empleado es el "Road Damage Dataset: Potholes, Cracks and Manholes" de Zenodo, con tres clases anotadas: Pothole, Crack y Manhole. No se documenta en la informacion disponible el numero de imagenes, la composicion del split train/val/test ni si hubo aumento de datos o tecnicas de regularizacion especificas. Tampoco se indica el uso de RLHF/DPO (no aplica a un detector) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card advierte de que el archivo de resultados subido incluye metricas y graficas de entrenamiento, pero no el checkpoint final entrenado (`best.pt`), que debe anadirse al repositorio para que el ejemplo de inferencia funcione.

## Capacidades

- Deteccion de objetos en imagenes de carretera con tres clases: Pothole (bache), Crack (grieta) y Manhole (tapa de registro).
- Prediccion de cajas delimitadoras con puntuacion de confianza por deteccion.
- Inferencia sobre imagenes estaticas, carpetas de imagenes y flujo de webcam mediante la API `model.predict()` de Ultralytics.
- Soporte de parametros estandar de inferencia: `imgsz` (resolucion), `conf` (umbral de confianza), `save` y `show`.
- Integracion directa con el ecosistema Ultralytics (exportacion a otros formatos via `model.export()`, aunque no documentada en la model card).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente ni multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Inspeccion automatica de firmes con vehiculos equipados con camara: el detector procesa fotogramas o imagenes a 640 x 640 y marca baches, grietas y tapas de registro, lo que permite priorizar tramos de carretera para reparacion sin revision manual previa.
- Procesamiento por lotes de inventarios fotograficos de carreteras: usar `model.predict(source="carpeta/", imgsz=640, conf=0.25, save=True)` para generar anotaciones y conteos por clase sobre miles de imagenes recopiladas por cuadrillas de mantenimiento.
- Monitorizacion en tiempo real desde webcam o camara embarcada: el ejemplo `model.predict(source=0, ...)` permite emitir alertas cuando la confianza de deteccion de bache supera un umbral configurable.
- Revisar y curar el dataset del proyecto: las detecciones del modelo pueden servir como preetiquetado para ampliar el dataset Zenodo con nuevas imagenes y clases, acelerando el etiquetado manual.
- Investigacion academica en vision por computador aplicada a infraestructuras: el repositorio publica curvas de entrenamiento, matriz de confusion, curvas precision-recall y F1, utiles como linea base reproducible de un ajuste de YOLO26m.
- Prototipado de sistemas de mantenimiento predictivo municipal: combinando las detecciones con metadatos de geolocalizacion de la camara se pueden construir mapas de deterioro del pavimento para planificar el asfaltado.
- Control de calidad en obras viales: usar las detecciones de Crack y Pothole como indicador preliminar del estado del firme antes de la recepcion de una obra, siempre con revision humana posterior.

## Benchmarks y rendimiento

Metricas de validacion registradas en la epoca 100 sobre el split de validacion del propio entrenamiento:

| Metrica | Resultado |
|---|---:|
| Precision | 0.9023 |
| Recall | 0.8747 |
| mAP@0.50 | 0.9319 |
| mAP@0.50:0.95 | 0.6078 |

Estas cifras proceden del split de validacion usado durante el entrenamiento y, segun la model card, no deben interpretarse como rendimiento garantizado en condiciones reales de carretera, camara o meteorologia. No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: se realizo en Google Colab con una NVIDIA T4 (16 GB de VRAM), batch 16 e imagenes de 640 x 640.
- Inferencia: el tamano del segmento "m" de YOLO (varios millones de parametros) cabe holgadamente en GPUs de consumo; se estima que una RTX 3060 o superior ejecuta inferencia a 640 x 640 sin problemas, aunque no se proporcionan cifras de VRAM ni latencia en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM (estimacion no confirmada por el autor); tambien puede ejecutarse en CPU con menor throughput.
- Opciones de despliegue: Ultralytics (`pip install ultralytics`) es la via documentada; exportacion a otros runtimes (ONNX, TensorRT, etc.) no esta documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinethrandil/road_damage_detection | No disponible | Entrada de imagen 640 x 640 | mAP@0.50 0.9319; mAP@0.50:0.95 0.6078 (validacion propia) | No disponible | Hugging Face, sin `best.pt` incluido segun la model card |
| YOLO26m preentrenado (Ultralytics) | No disponible | Entrada configurable | No disponible | Segun terminos de Ultralytics (no declarada aqui) | Disponible via Ultralytics |
| Modelos de deteccion de danos viarios en Zenodo/datasets publicos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas especificas de la misma tarea.

## Limitaciones y advertencias

- El checkpoint final `best.pt` no esta incluido en el repositorio segun la propia model card; sin el, el ejemplo de inferencia no funciona.
- No se declara licencia: antes de cualquier uso comercial o redistribucion hay que verificar los terminos de Ultralytics y la licencia del dataset de Zenodo (DOI 10.5281/zenodo.17834373).
- El rendimiento depende de iluminacion, meteorologia, posicion de la camara, tipo de firme, resolucion de imagen y region geografica; puede omitir danos, producir falsos positivos o confundir rasgos similares a las clases entrenadas.
- Las metricas son de validacion interna y no garantizan precision en carreteras reales fuera del dataset de entrenamiento.
- No debe usarse como unica base para decisiones de seguridad vial; la model card recomienda revision humana de las detecciones importantes.
- La generalizacion a condiciones ausentes del dataset (otros paises, pavimentos, climas) no esta verificada.
- No hay datos sobre sesgos por region geografica ni sobre el numero de imagenes por clase del dataset.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dinethrandil/road_damage_detection
- Dataset (Zenodo): https://zenodo.org/records/17834373
- DOI del dataset: https://doi.org/10.5281/zenodo.17834373
- Google Colab: https://colab.research.google.com/
- Colab FAQ: https://research.google.com/colaboratory/faq.html
