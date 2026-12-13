# 23f2001156/mosquito-yolo11m

## Resumen

mosquito-yolo11m es un modelo de deteccion de objetos basado en la arquitectura YOLO11m (la variante mediana de la familia YOLO11 de Ultralytics), afinado por el usuario 23f2001156 para la identificacion de especies de mosquito. El modelo clasifica y localiza seis categorias taxonomicas: *Aedes aegypti*, *Aedes albopictus*, *Anopheles*, *Culex*, *Culiseta* y el grupo *japonicus/koreicus*. El entrenamiento se realizo sobre un dataset asociado a la semana 10 de un curso DLP (probablemente "Deep Learning Practice"), segun indica la model card.

Se trata de un modelo de vision por computador puro, sin capacidades de generacion de texto ni de razonamiento linguistico. Su relevancia practica reside en la vigilancia entomologica: la deteccion automatica de especies de mosquito es un paso previo habitual en programas de control de vectores de enfermedades como el dengue, el zika, el chikungunya o la malaria. La eleccion de YOLO11m responde a un compromiso entre precision y coste computacional, adecuado para despliegue en dispositivos de borde o en estaciones de trampeo con camaras.

El repositorio es de caracter experimental y muy reciente (creado en diciembre de 2026), con cero descargas y cero likes en el momento de la consulta. La informacion publicada es minima: no hay licencia, idiomas declarados ni pipeline especificado en los metadatos de Hugging Face, y el peso del repositorio aparece como 0.0 GB, lo que sugiere que los pesos podrian no estar efectivamente subidos o que el dato esta desactualizado. Estos factores limitan seriamente su uso en produccion sin verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible (YOLO11m en su version estandar ronda los 20 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch `.pt`; exportable a ONNX/TensorRT mediante Ultralytics, no documentado por el autor) |
| Idiomas soportados | no disponible (sin componente linguistico) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch, segun el ejemplo de la model card: `best.pt`) |

## Arquitectura y entrenamiento

YOLO11m es un detector de objetos de una sola etapa con backbone convolucional y cabecera de prediccion densa, perteneciente a la generacion YOLO11 de Ultralytics. La variante "m" (medium) escala el numero de canales y repeticiones de bloques respecto a las variantes n y s, y se situa por debajo de las variantes l y x en capacidad. El modelo realiza simultaneamente regresion de cajas delimitadoras y clasificacion de clase sobre una rejilla multi-escala, lo que permite detectar objetos de distintos tamanos en una sola pasada.

El autor indica que el ajuste fino se realizo sobre el "DLP week 10 mosquito dataset" con seis clases. No se especifica el numero de imagenes de entrenamiento, la composicion del dataset, si se aplico aumento de datos durante el entrenamiento ni si se partio de pesos preentrenados en COCO. Tampoco se documentan hiperparametros (epocas, learning rate, batch size) ni el proceso de anotacion. La unica innovacion tecnica reseñable es la mencion en el ejemplo de inferencia del parametro `augment=True` (test-time augmentation) y un umbral de confianza muy bajo (`conf=0.001`), practica habitual en evaluacion de detectores para calcular mAP, pero que en produccion generaria un gran numero de falsos positivos.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica mosquitos en seis categorias taxonomicas.
- Clasificacion de especie: distingue entre *aegypti*, *albopictus*, *anopheles*, *culex*, *culiseta* y el grupo *japonicus/koreicus*.
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (`model.predict`).
- Soporte de test-time augmentation (`augment=True`) para mejorar marginalmente la robustez en evaluacion.
- Exportacion potencial a otros formatos (ONNX, TensorRT, OpenVINO) mediante las utilidades de Ultralytics, aunque el autor no lo documenta.
- No soporta tool calling, generacion de texto, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Vigilancia entomologica automatizada: procesar imagenes de trampas de luz o de ovitrampas para contar y clasificar mosquitos por especie, reduciendo el trabajo manual de identificacion taxonomica en programas de salud publica.
- Monitorizacion de especies invasoras: detectar la presencia de *Aedes albopictus* o del grupo *japonicus/koreicus* en regiones donde su aparicion es un indicador de riesgo, permitiendo activar alertas tempranas.
- Sistemas de trampeo inteligente en campo: integrar el modelo en estaciones con camara y placa de bajo consumo (Raspberry Pi, Jetson Nano) para clasificar capturas in situ, dado el tamano moderado de YOLO11m.
- Investigacion academica en ecologia de vectores: generar series temporales de abundancia relativa por especie a partir de imagenes recogidas en muestreos, facilitando analisis estadisticos a gran escala.
- Aplicaciones ciudadanas de ciencia participativa: permitir que usuarios envien fotos de mosquitos y obtener una clasificacion preliminar de especie, con revision humana posterior.
- Filtrado previo en pipelines de laboratorio: descartar imagenes sin mosquito o preclasificar muestras antes de la identificacion por expertos, acelerando el triaje de grandes volumenes de capturas.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son las metricas de validacion del conjunto de validacion del dataset de entrenamiento:

| Metrica | Valor |
|---|---|
| mAP50 (validacion) | 0.461 |
| mAP50-95 (validacion) | 0.346 |

No se han publicado resultados comparativos con otros modelos ni metricas por clase en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un YOLO11m en precision FP32 ocupa del orden de 80-100 MB de pesos; con activaciones y batch pequeno, el consumo tipico se situa por debajo de 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta estan sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos ocho anos, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportacion a ONNX Runtime, TensorRT, OpenVINO o TFLite; tambien es viable en dispositivos de borde (Jetson, Raspberry Pi con acelerador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del backend de exportacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-yolo11m (este) | no disponible (~20 M estimado) | imagen 640 px | mAP50 0.461 / mAP50-95 0.346 | no disponible | Hugging Face, repo de 0.0 GB |
| YOLO11m preentrenado en COCO (Ultralytics) | ~20 M | imagen 640 px | mAP50-95 ~0.51 en COCO | AGPL-3.0 / comercial bajo licencia Ultralytics | Ampliamente disponible |
| YOLOv8m (Ultralytics) | ~25 M | imagen 640 px | mAP50-95 ~0.50 en COCO | AGPL-3.0 / comercial bajo licencia Ultralytics | Ampliamente disponible |
| Faster R-CNN ResNet-50 (torchvision) | ~41 M | imagen variable | mAP COCO inferior a YOLO moderno | BSD-3 | Ampliamente disponible |

La comparacion con los modelos base es orientativa: las metricas de COCO no son directamente comparables con las del dataset especifico de mosquitos. No se dispone de otros detectores de especies de mosquito publicados en la informacion proporcionada para una comparacion directa.

## Limitaciones y advertencias

- El repositorio no declara licencia, lo que impide determinar si el uso comercial esta permitido; en ausencia de licencia explicita, los derechos quedan reservados por defecto.
- El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos podrian no estar disponibles o que el dato esta mal reportado; conviene verificar la descarga antes de cualquier uso.
- El mAP50 de 0.461 es moderado y el mAP50-95 de 0.346 es bajo, lo que indica localizacion imprecisa y riesgo considerable de falsos positivos y negativos, especialmente en imagenes con mosquitos pequenos, solapados o con fondo complejo.
- No se documenta el dataset de entrenamiento (tamano, procedencia, balance de clases), por lo que se desconoce el sesgo geografico y la representatividad de las seis especies.
- El umbral de confianza usado en el ejemplo (`conf=0.001`) es adecuado para calcular mAP pero no para produccion; en un despliegue real habria que calibrar un umbral mucho mas alto.
- El modelo no incluye capacidades de texto, razonamiento ni agentes; cualquier caso de uso que requiera interpretacion linguistica necesita un componente adicional.
- Al ser un modelo experimental de un curso, no hay garantias de mantenimiento, soporte ni actualizaciones.
- La fecha de creacion (diciembre de 2026) y la ausencia de descargas o likes indican que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/23f2001156/mosquito-yolo11m
- Documentacion de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
