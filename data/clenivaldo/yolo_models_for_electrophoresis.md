# clenivaldo/YOLO_Models_for_Electrophoresis

## Resumen

Repositorio de pesos entrenados de YOLO para la deteccion automatica de estructuras en imagenes de geles de electroforesis. Lo publica el usuario clenivaldo e incluye checkpoints entrenados sobre siete arquitecturas distintas de la familia YOLO (v5, v6, v7, v8, v9, v10 y v11), todas orientadas a la misma tarea de deteccion de objetos sobre imagenes de laboratorio.

El modelo resuelve un problema concreto de bioinformatica y biologia molecular: la identificacion y cuantificacion manual de bandas, marcadores moleculares y pocillos en geles de electroforesis, una tarea repetitiva y propensa a error cuando se realiza a ojo. Al proporcionar pesos entrenados para multiples arquitecturas bajo la misma interfaz, permite comparar variantes y elegir el mejor compromiso entre precision y coste computacional.

Es relevante porque ofrece una solucion lista para usar (pesos `.pt` descargables desde Hugging Face) con licencia Apache 2.0, lo que facilita su integracion en pipelines de analisis de laboratorio sin restricciones comerciales. El repositorio ocupa 1,3 GB y acumula 1217 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia YOLO (detectores de objetos de una etapa): YOLOv5, YOLOv6, YOLOv7, YOLOv8, YOLOv9, YOLOv10 y YOLOv11 |
| Parametros totales | No disponible (varia segun la arquitectura; no se especifica el tamano de cada checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en formato `.pt` de PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de vision; la model card declara `en` como idioma de documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoints de PyTorch / Ultralytics) |

## Arquitectura y entrenamiento

Se trata de una coleccion de detectores de objetos de una etapa de la familia YOLO, no de un modelo de lenguaje. Cada checkpoint (`yolov5.pt`, `yolov6.pt`, `yolov7.pt`, `yolov8.pt`, `yolov9.pt`, `yolov10.pt`, `yolov11.pt`) corresponde a una arquitectura distinta entrenada para la misma tarea de deteccion sobre imagenes de geles de electroforesis. La model card indica que los modelos base son los checkpoints oficiales de Ultralytics (`ultralytics/yolov5`, `yolov8`, `yolov9`, `yolov10`, `yolo11`), sobre los que se ha realizado un ajuste especifico para el dominio.

No se documenta en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset, el numero de epocas ni si se aplicaron tecnicas de aumento de datos o fine-tuning con estrategias concretas. Tampoco se detalla el esquema de anotacion ni la resolucion original de las imagenes. La inferencia documentada usa un tamano de entrada de 416x416, un umbral de confianza de 0,5 y un umbral de IoU de 0,4.

El modelo define cinco clases de objetos: `B` (banda), `L` (region de marcador), `M` (marcador individual), `P` (region de pocillo) y `Pc` (pocillo individual). Esta granularidad permite tanto localizar bandas sueltas como agrupar regiones completas de marcador y pocillo.

## Capacidades

- Deteccion de objetos en imagenes de geles de electroforesis con cinco clases: bandas (`B`), regiones de marcador (`L`), marcadores individuales (`M`), regiones de pocillo (`P`) y pocillos individuales (`Pc`).
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion.
- Procesamiento por lotes de imagenes mediante la API de Ultralytics (`model.predict`).
- Exportacion de imagenes anotadas con las detecciones superpuestas.
- Seleccion entre siete arquitecturas YOLO para ajustar precision frente a coste computacional.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, tool calling ni agentes; es un modelo puramente de vision por computador.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cuantificacion automatica de bandas en geles de agarosa o poliacrilamida: el modelo detecta cada banda con su caja delimitadora y permite contar y medir intensidades de forma reproducible, reduciendo el error del conteo manual en laboratorios de biologia molecular.
- Analisis de marcadores moleculares para estimar pesos: al detectar regiones de marcador (`L`) y marcadores individuales (`M`), se puede construir una curva de calibracion y asignar pesos aproximados a las bandas de las muestras.
- Control de calidad en laboratorios de diagnostico: verificacion automatica de que cada pocillo (`Pc`) contiene muestra y de que las bandas esperadas aparecen en el carril correcto, integrable en un pipeline de revision previa al analisis humano.
- Procesamiento por lotes de geles historicos: la API de Ultralytics permite recorrer directorios completos de imagenes y guardar resultados anotados, util para digitalizar y clasificar archivos de laboratorio.
- Comparativa de arquitecturas en investigacion: al incluir pesos de YOLOv5 a YOLOv11 bajo la misma tarea, un investigador puede evaluar que variante ofrece mejor relacion precision/latencia para su hardware concreto.
- Integracion en aplicaciones web o de escritorio de analisis de imagenes: los checkpoints `.pt` se cargan con `ultralytics` y `PyTorch`, lo que facilita incrustar la deteccion en herramientas de laboratorio existentes.
- Generacion de datasets etiquetados de forma asistida: las detecciones del modelo pueden usarse como preanotaciones para revisar y corregir manualmente, acelerando la creacion de nuevos conjuntos de datos.

## Benchmarks y rendimiento

La model card reporta resultados experimentales de mAP (%) para cada arquitectura. Se advierte de que son valores reportados por el proyecto y no benchmarks reproducidos de forma independiente.

| Modelo | mAP (%) |
|---|---:|
| YOLOv5 | 92,2 |
| YOLOv6 | 94,6 |
| YOLOv7 | 94,3 |
| YOLOv8 | 94,8 |
| YOLOv9 | 94,6 |
| YOLOv10 | 93,8 |
| YOLOv11 | 95,0 |
| YOLOv12 | 90,9 |

YOLOv11 obtiene el mAP mas alto reportado (95,0 %). No se proporcionan metricas de precision, recall, latencia ni resultados desglosados por clase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de detectores YOLO con entrada de 416x416, el consumo es bajo (tipicamente por debajo de 2 GB en FP32 para las variantes pequenas, aunque el repositorio no documenta el tamano exacto de cada checkpoint).
- GPU recomendadas: no se especifican. Cualquier GPU con soporte CUDA es suficiente; tambien es posible la inferencia en CPU.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, dado el bajo coste de los detectores YOLO a 416x416. No se confirma con datos del repositorio.
- Opciones de despliegue: la model card documenta el uso con la libreria `ultralytics` sobre PyTorch. No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. La unica comparacion interna es entre las siete arquitecturas YOLO incluidas en el propio repositorio, con los valores de mAP de la tabla anterior. No se dispone de datos de modelos comparables de terceros dedicados a deteccion de geles de electroforesis.

## Limitaciones y advertencias

- Los valores de mAP son resultados experimentales reportados por el autor y no han sido reproducidos de forma independiente; deben tomarse con cautela.
- No se documenta el dataset de entrenamiento, por lo que se desconoce su cobertura (tipos de gel, condiciones de iluminacion, resolucion, ruido) y el riesgo de sesgo hacia las condiciones del conjunto original.
- Riesgo de falsos positivos y falsos negativos en imagenes con bandas tenues, solapadas o con fondos ruidosos; no se aportan metricas por clase ni matrices de confusion.
- La compatibilidad de carga depende de la arquitectura y de la version instalada de Ultralytics; YOLOv5, YOLOv6 y otras variantes pueden requerir sus implementaciones originales en lugar de la interfaz de Ultralytics.
- El repositorio pesa 1,3 GB y contiene siete checkpoints; no se indica el tamano individual de cada uno, lo que complica planificar el despliegue.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las licencias de los modelos base de Ultralytics y de las dependencias (PyTorch, Ultralytics) para el uso en produccion.
- El modelo no realiza interpretacion biologica ni cuantificacion de pesos moleculares por si mismo; solo detecta y localiza estructuras, por lo que cualquier conclusion cientifica requiere post-procesado adicional.
- No dispone de soporte multilingue ni de texto; su ambito es exclusivamente la vision por computador sobre imagenes de geles.

## Enlaces

- Hugging Face: https://huggingface.co/clenivaldo/YOLO_Models_for_Electrophoresis
- Referencia cientifica citada: Da Silva, C. P. et al. (2025). Detection and Analysis of Electrophoresis Gels Using YOLO. IEEE Transactions on Computational Biology and Bioinformatics. DOI: https://doi.org/ (el identificador DOI no aparece completo en la informacion disponible)
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
