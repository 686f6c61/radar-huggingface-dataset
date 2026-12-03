# MBARI-org/i2MAP-rfdetrl

## Resumen

i2MAP-rfdetrl es un detector de objetos basado en la arquitectura RF-DETR en su variante Large, entrenado por el Monterey Bay Aquarium Research Institute (MBARI) sobre imagenes del proyecto i2MAP capturadas por vehiculos subacuaticos autonomos (AUV) en modo transecto. El modelo resuelve la primera etapa de un pipeline de dos fases (detectar y luego clasificar) para el analisis automatizado de imagenes de fondo marino profundo, un dominio donde los objetos suelen ser pequenos, poco contrastados y aparecen sobre fondos heterogeneos.

El entrenamiento se realizo sobre 13.841 imagenes positivas con 34.205 cajas anotadas y 488 imagenes negativas, procedentes de 73 inmersiones distintas entre 2016 y 2023 en la bahia de Monterey (California, EE. UU.), con un rango de profundidad de 100 a 1000 metros. El modelo tiene una unica clase generica ("object") y esta pensado explicitamente para deteccion de objetos pequenos en imagenes de transecto, no para clasificacion taxonomica.

Es relevante ahora porque demuestra el uso de detectores transformer de ultima generacion (RF-DETR, sucesor de DETR con mejoras de eficiencia) en un caso cientifico real de oceanografia, y porque se distribuye en formato ONNX ademas de los checkpoints PyTorch, lo que facilita su despliegue en pipelines de inferencia sobre grandes volumenes de imagenes de archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Large (detector transformer basado en DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX sin cuantizar declarada) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth: checkpoint_best_ema.pth, checkpoint_best_total.pth) y ONNX (rfdetrl.onnx) |

Otros datos: 35 epocas de entrenamiento, 1 clase ("object"), tamano del repositorio 0,4 GB, tarea de pipeline object-detection.

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer), que formula la deteccion como un problema de prediccion de conjuntos mediante un transformer encoder-decoder con matching hungaro. La variante Large incrementa la capacidad del backbone y del decoder respecto a las variantes base y nano. El modelo se entreno durante 35 epocas sobre el dataset i2MAP descrito, con 34.205 cajas en 13.841 imagenes positivas mas 488 imagenes negativas, cubriendo 73 inmersiones AUV entre 2016 y 2023 en la bahia de Monterey a 100-1000 m de profundidad.

El diseno esta optimizado para deteccion de objetos pequenos en imagenes de transecto de AUV, donde los objetos de interes ocupan pocos pixeles y el fondo marino presenta baja relacion senal-ruido. No se documenta en la informacion disponible el numero exacto de parametros, la composicion detallada del dataset ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas mas alla de las propias de RF-DETR. Los datos de entrenamiento no se publican porque incluyen imagenes no publicas.

## Capacidades

- Deteccion de objetos genericos en imagenes de fondo marino profundo (una unica clase "object").
- Deteccion de objetos pequenos en imagenes de transecto capturadas por AUV.
- Salida de cajas delimitadoras con puntuaciones de confianza, con umbral configurable (por ejemplo, threshold=0.5 en la API de ejemplo).
- Inferencia en PyTorch mediante la clase RFDETRLarge de la libreria rfdetr.
- Inferencia en ONNX Runtime mediante el fichero rfdetrl.onnx.
- Pensado como primera etapa de un pipeline detectar-clasificar de dos fases.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de deteccion.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Primera etapa de un pipeline de dos fases (detectar y clasificar) para inventario biologico: el modelo localiza objetos de interes en miles de imagenes de transecto AUV y un clasificador posterior asigna taxones, reduciendo el coste de revision manual.
- Procesamiento masivo de archivos historicos de MBARI: con 73 inmersiones entre 2016 y 2023 ya cubiertas en entrenamiento, el modelo puede aplicarse a nuevos videos e imagenes del mismo dominio para detectar eventos y objetos de forma automatica.
- Deteccion de objetos pequenos en imagenes de alta resolucion de fondo marino: el modelo esta disenado especificamente para este regimen, donde los objetos ocupan pocos pixeles y los detectores genericos fallan.
- Filtrado previo de imagenes negativas: con 488 imagenes negativas en entrenamiento, el modelo puede descartar rapidamente fotogramas sin objetos de interes antes de pasarlos a etapas mas costosas.
- Despliegue en entornos con recursos limitados mediante ONNX Runtime: el fichero rfdetrl.onnx permite inferencia en CPU o GPU sin dependencia de PyTorch, util en servidores de a bordo o en pipelines en la nube economicos.
- Investigacion en vision subacuatica: sirve como baseline reproducible (licencia Apache 2.0) para comparar detectores en el dominio i2MAP y para estudiar el rendimiento de RF-DETR en imagenes de baja visibilidad.
- Anotacion asistida: el modelo puede preanotar cajas en nuevas inmersiones para que los anotadores humanos solo revisen y corrijan, acelerando la creacion de nuevos datasets.

## Benchmarks y rendimiento

Metricas de validacion publicadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| val/F1 | 0,7076 |
| val/precision | 0,7446 |
| val/recall | 0,7223 |
| val/mAP_50 | 0,7619 |
| val/mAP_75 | 0,5482 |
| val/mAP_50_95 | 0,4804 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un detector RF-DETR Large en precision FP32 suele requerir del orden de varios GB de VRAM, pero no se confirma el dato para este checkpoint concreto.
- GPU recomendadas: no disponible. Por el tamano del repositorio (0,4 GB) y la naturaleza del modelo, es probable que quepa en GPUs de consumo como RTX 3060/4060/4090, pero no se confirma en la documentacion.
- Compatibilidad con GPU de consumo: probable pero no confirmada; el fichero ONNX permite ademas ejecucion en CPU.
- Opciones de despliegue: PyTorch con la libreria rfdetr (clase RFDETRLarge), ONNX Runtime (onnxruntime) y, en general, cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia cualitativa, RF-DETR Large pertenece a la familia de detectores DETR, comparable en categoria a otros detectores transformer como DINO-DETR o RT-DETR, pero no se han encontrado en la informacion disponible resultados que permitan una comparacion cuantitativa con este checkpoint concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| i2MAP-rfdetrl | no disponible | no aplica | mAP_50-95 = 0,4804 (validacion propia) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con imagenes i2MAP de la bahia de Monterey a 100-1000 m de profundidad; el rendimiento fuera de ese dominio (otras regiones, otras camaras, otras profundidades) no esta validado.
- Una sola clase generica ("object"): no distingue taxones ni tipos de objeto; requiere una etapa de clasificacion posterior.
- Datos de entrenamiento no publicos: no es posible reproducir el entrenamiento ni auditar la composicion del dataset, lo que limita la evaluacion independiente.
- Riesgo de falsos positivos y negativos: con precision 0,7446 y recall 0,7223 en validacion, aproximadamente una de cada cuatro detecciones es incorrecta y se pierde cerca de un 28 % de los objetos reales; en produccion conviene ajustar el umbral de confianza segun el coste relativo de cada error.
- Sin informacion sobre sesgos: no se documentan analisis de sesgo por tipo de fondo, iluminacion, turbidez o distribucion de tamanos de objeto.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier caso de uso debe plantearse como deteccion visual pura.
- Los datos de validacion no son publicos, por lo que las metricas reportadas no son verificables de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MBARI-org/i2MAP-rfdetrl
- DOI asociado: https://doi.org/10.57967/hf/11929
- Organizacion MBARI en Hugging Face: https://huggingface.co/MBARI-org
- Libreria rfdetr (referenciada en el ejemplo de uso): no disponible en la informacion proporcionada
- Paper de RF-DETR: no disponible en la informacion proporcionada
- Proyecto i2MAP de MBARI: no disponible en la informacion proporcionada
