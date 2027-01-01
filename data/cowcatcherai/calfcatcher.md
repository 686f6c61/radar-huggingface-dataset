# CowcatcherAI/Calfcatcher

## Resumen

Calfcatcher es un modelo de segmentación de instancias basado en Ultralytics YOLO26m-seg, desarrollado por CowcatcherAI, disenado para detectar y segmentar individualmente terneros en imagenes de establos ganaderos y clasificar su postura (de pie o tumbado). A diferencia de los modelos fundacionales de lenguaje, se trata de un modelo de vision por computador especializado, entrenado sobre 4.427 imagenes anotadas con poligonos de segmentacion YOLO que cubren tres tipos de instalaciones: boxes individuales cerrados, un corral abierto con camara fija y un corral abierto grande con cuatro camaras sincronizadas.

El modelo devuelve, para cada ternero detectado, una mascara de segmentacion, una caja delimitadora y una puntuacion de confianza, con dos clases (`standing` y `laying`). Su relevancia radica en el seguimiento automatizado del bienestar animal en explotaciones ganaderas: permite monitorizar la postura de los animales de forma continua con camaras de bajo coste y sin intervencion humana, una tarea que tradicionalmente depende de observacion manual.

El checkpoint liberado corresponde al epoch 83 de una ejecucion de 100 epochs con Ultralytics 8.4.48, entrada de 640 px y batch de 8 sobre el modelo preentrenado `yolo26m-seg.pt`. El repositorio ocupa 0,1 GB y se publica bajo licencia GNU AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26m-seg (segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`), archivo `calfcatcherV1-seg.pt` |

Otras especificaciones relevantes: pipeline `image-segmentation`, libreria `ultralytics` (version 8.4.48), resolución de entrada de entrenamiento e inferencia de 640 px, dos clases (`0: standing`, `1: laying`), tamano del repositorio de 0,1 GB.

## Arquitectura y entrenamiento

Calfcatcher emplea la arquitectura de segmentacion de instancias de Ultralytics YOLO26 en variante `m` (media), ajustada desde el checkpoint preentrenado `yolo26m-seg.pt`. La salida combina cajas delimitadoras y mascaras de segmentacion para cada instancia detectada, con dos clases de postura. No se documenta el numero exacto de parametros ni la composicion interna de la red en la informacion disponible.

El conjunto de entrenamiento consta de 4.427 imagenes con poligonos YOLO de segmentacion anotados sobre las partes visibles de cada ternero: 3.627 imagenes de boxes individuales cerrados (2.577 de entrenamiento y 1.050 de validacion), 556 de un corral abierto con una camara fija (475/81) y 244 de un corral abierto grande con cuatro camaras (196/48); en total, 3.248 de entrenamiento y 1.179 de validacion. Los 244 imagenes del corral grande provienen de 61 momentos de grabacion sincronizados con cuatro camaras, y 409 imagenes anadidas posteriormente quedan fuera de esta ejecucion de entrenamiento. Para la serie de boxes cerrados, la division entre entrenamiento y validacion se hizo por dia de grabacion; para los dos corrales abiertos se mantuvieron las asignaciones existentes. La dataset es de gestion privada y no se publica.

La ejecucion se realizo con Ultralytics 8.4.48, entrada de 640 px, batch de 8, semilla fija 0, modo determinista y precision mixta (AMP), durante 100 epochs con paciencia de early stopping de 20 y optimizador automatico. Las aumentaciones incluyeron rotacion de mas-menos 10 grados, traslacion maxima del 10 %, variacion de escala, volteo horizontal, perturbaciones HSV y mosaic desactivado en las ultimas 10 epochs. No se documenta uso de RLHF, DPO ni tecnicas de aprendizaje por refuerzo, algo ajeno a un modelo de vision de este tipo.

## Capacidades

- Segmentacion de instancias de terneros individuales en imagenes de establo, con mascara por animal.
- Deteccion y localizacion con caja delimitadora y puntuacion de confianza por instancia.
- Clasificacion de postura en dos clases: de pie (`standing`) y tumbado (`laying`).
- Inferencia sobre imagenes captadas desde distintas instalaciones documentadas: boxes individuales cerrados, corral abierto con camara fija y corral abierto grande con cuatro camaras sincronizadas.
- Procesamiento de imagenes a 640 px mediante la API de Ultralytics (`model.predict`), con guardado de resultados.
- Capacidades multilingues: no aplica; el modelo es puramente visual.
- Tool calling, agentes y razonamiento multi-paso: no aplica a este tipo de modelo.
- No dispone de modo de razonamiento, audio ni video nativo; el procesado de video requeriria ejecutar la inferencia sobre fotogramas sucesivos.

## Casos de uso

- Monitorizacion del bienestar animal en boxes individuales: el modelo segmenta cada ternero y clasifica su postura frame a frame sobre el flujo de la camara 8 de la instalacion cerrada, permitiendo detectar periodos prolongados de tumbado o de pie como indicador de salud y descanso.
- Deteccion temprana de anomalias de comportamiento: al registrar la postura con una puntuacion de confianza, el sistema puede alertar cuando un ternero permanece demasiado tiempo en una posicion inusual, gracias a la segmentacion por instancia que distingue individuos.
- Inventario y conteo de animales: la deteccion de instancias permite contar cuantos terneros hay en el corral abierto grande cubierto por cuatro camaras sincronizadas, facilitando el control diario de presencia.
- Control de seguimiento en corrales abiertos: la mascara y la caja delimitadora permiten asociar detecciones entre fotogramas de camaras sincronizadas para reconstruir trayectorias y distribucion espacial en el corral.
- Automatizacion de auditorias ganaderas: el modelo puede integrarse en pipelines de procesado por lotes de imagenes almacenadas para generar informes periodicos de postura, reduciendo el trabajo de inspeccion manual.
- Investigacion en etologia aplicada: la salida estructurada (mascara, caja y confianza) sirve para crear conjuntos de datos etiquetados y entrenar modelos posteriores de comportamiento, usando el checkpoint como linea base en el instante actual.
- Deteccion de ocupacion en explotaciones pequenas: con 556 imagenes de un corral abierto de camara fija de referencia, el modelo es adecuado para escenarios de una sola camara con instalacion similar, desplegable sobre hardware modesto.

## Benchmarks y rendimiento

Resultados de validacion del checkpoint publicado, evaluados sobre la split conjunta de 1.179 imagenes (coinciden con el epoch 83 del registro de entrenamiento):

| Salida | Precision | Recall | mAP50 | mAP50–95 |
|---|---:|---:|---:|---:|
| Mascaras | 96,59 % | 96,75 % | 98,04 % | 89,88 % |
| Cajas delimitadoras | 96,59 % | 96,75 % | 98,04 % | 90,72 % |

No se han publicado comparaciones con otros modelos en la informacion disponible. Las metricas corresponden a las instalaciones de entrenamiento; el rendimiento en nuevos establos, camaras o condiciones de iluminacion no ha sido determinado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es un YOLO26m-seg a 640 px, del que no se publican parametros ni requisitos de memoria. Los modelos YOLO de tamano medio en este rango suelen ejecutarse en GPU de consumo, pero no hay dato confirmado para este checkpoint.
- GPU recomendadas: no disponible en la documentacion. El script de entrenamiento usa `device=0`, batch de 8 y AMP en una sola GPU, lo que sugiere una GPU con memoria suficiente para entrenamiento de un YOLO medio, aunque no se indica el modelo concreto.
- Cabe en GPU de consumo: no confirmado; no se documenta ni descarta.
- Opciones de despliegue: la documentacion oficial indica `pip install ultralytics==8.4.48` y la API de Python `YOLO(...).predict(..., imgsz=640, save=True)`. No se mencionan exportaciones a ONNX, TensorRT, GGUF, OpenVINO ni servidores como vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables publicados con los que contrastar parametros, contexto, rendimiento o licencia; por tanto, la comparativa es "no disponible". La unica referencia interna es el propio YOLO26m-seg preentrenado de Ultralytics, sobre el que se ajusta el checkpoint, y un modelo de cajas delimitadoras mencionado en el repositorio con pesos y resultados reservados pero sin datos publicados.

## Limitaciones y advertencias

- Sesgos y generalizacion limitada: la validacion cubre solo las instalaciones descritas; el rendimiento en establos, camaras, angulos o iluminaciones nuevas no esta determinado.
- Riesgo de error por oclusion: los polygoneos se anotan sobre las partes visibles de cada ternero, por lo que animales ocultos o parcialmente tapados pueden afectar a la segmentacion.
- Dependencia de la postura anotada: el modelo solo distingue dos clases (`standing` y `laying`); posturas intermedias o anomalas quedan fuera de su taxonomia.
- Clases en ingles y en codigos: los identificadores de clase y las etiquetas son en ingles (`standing`, `laying`), sin traduccion documentada.
- Licencia restrictiva para produccion: el checkpoint se publica bajo GNU AGPL-3.0, que impone obligaciones de copyleft sobre el software derivado y de red; ademas, Ultralytics dispone de su propia licencia comercial y de informacion sobre el uso, por lo que el uso comercial cerrado debe revisarse con cuidado.
- Dataset privado: no se publican las imagenes ni una dataset abierta, lo que impide reproducir el entrenamiento o auditar los datos.
- Metadatos incompletos: no se documentan parametros totales, cuantizaciones, latencia, throughput ni requisitos de VRAM, lo que dificulta estimar el coste de despliegue.
- Repositorio sin uso acumulado: el modelo no tiene descargas ni likes registrados y su version es V1, por lo que debe tratarse como un lanzamiento inicial sin validacion externa.
- El repositorio no documenta el modelo de cajas delimitadoras separado; estos resultados no deben confundirse con las metricas del modelo de segmentacion aqui publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CowcatcherAI/Calfcatcher
- Licencia GNU AGPL-3.0 del repositorio: https://huggingface.co/CowcatcherAI/Calfcatcher/blob/main/LICENSE
- Checkpoint de segmentacion: `weights/segmentation/calfcatcherV1-seg.pt` (dentro del repositorio)
- Configuracion del entrenamiento: `results/segmentation/args.yaml` (dentro del repositorio)
- Registro de epochs: `results/segmentation/results.csv` (dentro del repositorio)
- Curvas y matriz de confusion: `results/segmentation/results.png`, `MaskPR_curve.png`, `MaskF1_curve.png`, `confusion_matrix_normalized.png` (dentro del repositorio)
- Penalizaciones de cajas delimitadoras (pendientes de documentar): `weights/bbox/README.md` y `results/bbox/README.md`
- Informacion de licencia de Ultralytics: https://www.ultralytics.com/license
- No se han encontrado otros enlaces a papers, blogs, repositorios o demos en la informacion disponible.
