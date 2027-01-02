# berkimren/urban-flood-planetscope-yolo26s-seg-640-v1

## Resumen

`urban-flood-planetscope-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para segmentar superficies de agua (agua de inundacion y agua permanente) en imagenes satelitales PlanetScope de entornos urbanos. Resuelve una tarea de teledeteccion con aplicaciones directas en respuesta a desastres: identificar que zonas de una ciudad estan cubiertas por agua tras un evento de inundacion.

El modelo se entrena desde pesos preentrenados en COCO, a una resolucion de 640 px y durante hasta 100 epocas en una unica GPU, sobre el dataset `berkimren/urban-flood-planetscope-yoloseg` (215 recortes PlanetScope de 1.024x1.024 px, unos 3 m por pixel, procedentes de 14 eventos de inundacion entre 2017 y 2021, con 8.924 poligonos de una sola clase: `surface_water`). La etiqueta `yolo26` en el nombre hace referencia a la version de arquitectura de Ultralytics usada como baseline.

El propio autor advierte de que las metricas son bajas y que el modelo debe tratarse como un baseline, no como un detector terminado. Su interes actual es mas metodologico (reproducibilidad del pipeline de entrenamiento y referencia para futuros fine-tunings) que de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de la familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` de PyTorch; no se documentan conversiones a FP16/INT8/GGUF) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), consumido via libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo es una instancia de segmentacion de la familia YOLO26 de Ultralytics, la variante de tamano S, orientada a segmentacion de instancias sobre imagenes de entrada de 640 px. Se parte de pesos preentrenados en COCO y se hace fine-tuning sobre el dataset especifico de inundaciones urbanas, con hasta 100 epocas y una sola GPU. No se documenta en la informacion disponible informacion sobre innovaciones tecnicas concretas de la arquitectura (tipo de backbone, cabezas de prediccion, funciones de perdida o tecnicas de decodificacion especulativa).

Los datos de entrenamiento son 215 imagenes PlanetScope de 1.024x1.024 px (aproximadamente 3 m por pixel), correspondientes a 14 eventos de inundacion entre 2017 y 2021, con 8.924 poligonos de la clase unica `surface_water` (agua de inundacion y agua permanente juntas). Las imagenes son composiciones en falso color de las bandas infrarrojo cercano, rojo y verde, con un estiramiento de contraste por imagen. Las mascaras dibujadas a mano se convirtieron a poligonos descartando partes menores de 60 px; la mediana de IoU entre poligonos y mascaras es 0,99. El particionado es por evento de inundacion (135 / 33 / 47), sin que un mismo evento aparezca en dos splits. No se etiqueta agua bajo nubes, tejados o arboles. No se documenta el uso de RLHF o DPO (no procede en esta tarea, aunque tampoco se reporta ningun tipo de ajuste por preferencias).

## Capacidades

- Segmentacion de instancias de superficies de agua en imagenes satelitales de tipo PlanetScope en composicion falso color.
- Deteccion de agua de inundacion y de agua permanente, tratadas como una unica clase `surface_water`.
- Inferencia via la libreria `ultralytics` con `model.predict(..., imgsz=640)`.
- No se documenta soporte de tool calling, function calling ni agentes (no aplica a un modelo de vision de este tipo).
- No se documenta capacidad multilingue ni de generacion de texto.
- Resolucion de entrada fija de 640 px para la que el modelo ha sido entrenado.

## Casos de uso

- Mapeo rapido de zonas inundadas tras un evento: el modelo devuelve mascaras de `surface_water` sobre recortes PlanetScope a 3 m/pixel, lo que permite generar un mapa binario de superficie cubierta por agua para priorizar intervenciones de emergencia.
- Analisis comparativo pre/post evento: al estar entrenado con datos de 14 eventos distintos entre 2017 y 2021, puede aplicarse a la misma zona en dos fechas para estimar el aumento de superficie de agua tras una lluvia extrema.
- Estudio piloto de validacion de datasets: sirve como referencia base (baseline) para comparar el rendimiento de futuros modelos con arquitecturas o tamanos mayores sobre el mismo dataset de inundaciones urbanas.
- Automatizacion de pipelines de teledeteccion con Ultralytics: al cargarse como `YOLO` de Ultralytics, se integra directamente en scripts de procesado por lotes (Python) que iteran sobre recortes PlanetScope y guardan mascaras de prediccion.
- Segmentacion de agua permanente en entornos urbanos: aunque el modelo no distingue agua de inundacion de agua permanente, sus predicciones sirven para generar una capa de agua estructural (rios, lagos, canales) en la zona cubierta por las imagenes de entrenamiento.
- Prototipado academico y docencia: con 8.924 poligonos etiquetados y particionado por evento, es un conjunto util para ensenar el pipeline de fine-tuning de un modelo de segmentacion en tareas de respuesta a desastres.
- Documentacion y reproducibilidad de experimentos: el enlace a la plataforma EVREN y al dataset con DOI permite reproducir el entrenamiento y usar el modelo como punto de partida verificable para nuevos experimentos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (verificacion: no verificados por terceros) sobre el dataset `berkimren/urban-flood-planetscope-yoloseg`, clase unica `surface_water`:

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 29,9 % | 26,4 % |
| mAP@50-95 | 14,7 % | 9,9 % |
| Precision | 40,5 % | 39,4 % |
| Recall | 32,3 % | 29,0 % |

Desglose por clase (declarado por el autor):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| surface_water | 29,9 % | 40,6 % | 32,2 % |

No se han publicado otros resultados de benchmarks (comparativas, ablaciones, evaluacion por evento o por region) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un YOLO de tamano S a 640 px, la inferencia cabe holgadamente en cualquier GPU consumer moderna (categoria orientativa, no dato declarado).
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo en una unica GPU sin modelo especificado.
- Cabe en GPU consumer: si, por categoria de modelo (YOLO-S a 640 px); no obstante, no se documentan medidas concretas de VRAM ni tiempos.
- Opciones de despliegue: la libreria `ultralytics` con el archivo `best.pt` (carga via `huggingface_hub.hf_hub_download`). No se documentan conversiones a ONNX, TensorRT, OpenVINO ni otras opciones de despliegue.
- Latencia y throughput estimados: no disponible. No se publican tiempos de inferencia ni FPS.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada. Las alternativas mas cercanas serian otros detectores-segmentadores de la familia Ultralytics YOLO (por ejemplo, variantes S de YOLOv8-SEG, YOLO11-SEG o YOLO26-SEG) o modelos de segmentacion de agua en imagenes de satelite; sin embargo, no se aportan metricas ni enlaces que permitan construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urban-flood-planetscope-yolo26s-seg-640-v1 | no disponible | no aplica | mAP50 box 29,9 % | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG / YOLO11-SEG / YOLOv8-SEG (sin fine-tuning en inundaciones) | no disponible | no aplica | no disponible | AGPL-3.0 / Ultralytics | Ultralytics |
| Modelos de segmentacion de agua en teledeteccion | no disponible | no aplica | no disponible | no disponible | no disponible |

No se aportan datos suficientes para afirmar que este modelo sea mejor o peor que alternativas concretas en tareas de segmentacion de inundaciones.

## Limitaciones y advertencias

- El propio autor advierte de que las metricas son bajas (mAP@50 box de 29,9 %, mAP@50-95 mask de 9,9 %) y que el modelo debe tratarse como un baseline, no como un detector terminado.
- Riesgo elevado de falsos negativos: el recall es de 32,3 % (box) y 29,0 % (mask), lo que significa que cerca de dos tercios de las superficies de agua etiquetadas no se recuperan.
- Una unica clase `surface_water`: el modelo no distingue agua de inundacion de agua permanente, ni entre agua y otras superficies oscuras parecidas en falso color.
- No detecta agua bajo nubes, tejados ni arboles: el propio dataset excluye esas regiones del etiquetado, por lo que el modelo no aprendera a senalarlas.
- Entrenado sobre imagenes PlanetScope a ~3 m/pixel en composicion falso color (NIR, rojo, verde) con estiramiento de contraste por imagen: aplicar el modelo sobre otro sensor, otra composicion de bandas o una resolucion muy distinta no es fiable.
- El dataset es pequeno (215 recortes, 14 eventos de inundacion, 8.924 poligonos de una clase). La variabilidad geografica, estacional y de tipo de ciudad esta acotada a esos 14 eventos; sesgos por sesgo de seleccion de zonas inundadas y por disponibilidad de nubes son plausibles.
- La licencia AGPL-3.0 de los pesos (impuesta por el uso de Ultralytics) obliga a liberar obras derivadas compatibles con AGPL y requiere licencia comercial de Ultralytics para uso propietario. Los datos de entrenamiento son CC BY 4.0, por lo que es obligatorio atribuir a los autores del dataset (Mukherjee et al., 2026, Zenodo).
- No se han documentado evaluaciones independientes ni verificacion externa de las metricas (`verified: false` en todos los resultados del model-index).
- No se documentan cuantizaciones, exportaciones a ONNX/TensorRT ni tiempos de inferencia, por lo que el despliegue en produccion requiere trabajo adicional de conversion y medida.
- Calidad de documentacion limitada: no hay informacion sobre parametros totales, hiperparametros exactos, funcion de perdida ni version concreta de la arquitectura YOLO26.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/urban-flood-planetscope-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/urban-flood-planetscope-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.23426661
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/uydu-goruntusunde-kentsel-sel-ve-su-yuzeyi-bo-yolo26s-seg
- Citacion del dataset: Mukherjee, R., Friedrich, H., Tellman, E., & Zhang, Z. (2026). Urban Flood Observations. Zenodo. https://doi.org/10.5281/zenodo.23426661 (CC BY 4.0).
