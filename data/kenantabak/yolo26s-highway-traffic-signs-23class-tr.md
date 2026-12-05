# kenantabak/yolo26s-highway-traffic-signs-23class-tr

## Resumen

`yolo26s-highway-traffic-signs-23class-tr` es un modelo de deteccion de objetos basado en la arquitectura YOLO26S, desarrollado por Kenan Tabak y publicado a traves de la plataforma EVREN (SSYZ, Turquia). Resuelve un problema concreto de vision por computador para conduccion autonoma y asistida: la deteccion de senales de trafico, limites de velocidad, semaforos y elementos viarios en imagenes de carretera, con 23 clases activas entrenadas sobre un subconjunto de un dataset turco de 40 clases.

El modelo parte de los pesos de YOLO26S (variante "small" de la familia YOLO26 de Ultralytics) y se ha ajustado con hiperparametros especificos para evitar la confusion entre senales con digitos (limites de velocidad) y flechas direccionales (giros a izquierda y derecha). Con un tamano de fichero de aproximadamente 19,4 MB y un repositorio total de 0,1 GB, es un modelo ligero pensado para inferencia en tiempo real en entornos con recursos limitados.

Su relevancia actual radica en la combinacion de un rendimiento alto en validacion (95,53 % mAP@50 y 80,05 % mAP@50-95) con un coste de entrenamiento muy bajo (0,256 GPU-horas) y una licencia permisiva CC BY 4.0 para los pesos, lo que facilita su adopcion en prototipos de sistemas ADAS y en investigacion aplicada sobre senalizacion vial de estilo europeo/turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato nativo Ultralytics; exportable a ONNX y otros formatos via Ultralytics) |
| Idiomas soportados | tr, en (etiquetas de clases y documentacion; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (pesos); el componente de framework Ultralytics se rige por AGPL-3.0 |
| Formato de pesos | pesos nativos Ultralytics (`.pt`); tag `onnx` indica soporte de exportacion a ONNX |
| Resolucion de entrenamiento | 768x768 (`imgsz=768`) |
| Tamano del modelo | 19,4 MB (fichero de pesos) |
| Numero de clases | 23 clases activas |
| Tarea | object-detection |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa de la familia YOLO26 de Ultralytics, en su variante "s" (small). La arquitectura sigue el diseno backbone-neck-head caracteristico de las YOLO modernas, con extraccion de caracteristicas multiescala y una cabeza de deteccion que predice cajas y clases directamente. El autor no detalla en la model card la composicion exacta de capas ni el numero de parametros, por lo que esos datos figuran como no disponibles.

El entrenamiento se realizo durante 55 epocas (mejor epoca en la 54) con `imgsz=768`, `batch=16`, `patience=18` y `cos_lr=True`, sobre el dataset "Cok Sinifli Trafik Isaretleri, Sinyalizasyon ve Yol Unsurlari Tespiti (40 Clases)" de la plataforma EVREN, del que se seleccionaron 23 clases activas tras eliminar 17 clases raras con menos de 50 cajas anotadas. La innovacion tecnica principal es la estrategia de aumento de datos orientada a preservar la semantica de las senales: se desactivan el volteo horizontal y vertical (`fliplr=0.0`, `flipud=0.0`) y la rotacion (`degrees=0.0`) para evitar que los digitos de los limites de velocidad y las flechas de giro se inviertan y confundan al modelo. Se emplea `mosaic=0.75` con `close_mosaic=12`, `scale=0.35`, `erasing=0.0` y ajustes HSV moderados. El coste total de entrenamiento fue de 0,256 GPU-horas.

## Capacidades

- Deteccion de objetos en imagenes de carretera con 23 clases: limites de velocidad (30, 50, 60, 70, 80, 100, 120), Stop, No Entry, Give Way, No Over Taking (incluida variante para camiones), Danger Ahead, Road Work, curvas (Right Curve Ahead, Right Sharp Curve, Left Sharp Curve), Turn Right, semaforos (RedSignal, GreenSignal), peatones (`Pedestrian`, `human`) y vehiculos (`Car`).
- Localizacion precisa de cajas delimitadoras con puntuaciones de confianza, apta para pipelines de percepcion en tiempo real.
- Inferencia sobre imagenes individuales o por lotes mediante la API de Ultralytics (`model.predict`).
- Exportacion a formatos alternativos (ONNX y otros soportados por Ultralytics) para despliegue en distintos runtimes.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural: es exclusivamente un modelo de vision.
- Capacidades multilingues limitadas a la nomenclatura de clases en turco e ingles; no procesa texto de entrada.

## Casos de uso

- Asistencia a la conduccion (ADAS): el modelo detecta limites de velocidad y senales de prohibicion en tiempo real desde la camara frontal, permitiendo al sistema mostrar alertas al conductor cuando se supera la velocidad indicada o se aproxima una senal de Stop.
- Conduccion autonoma nivel 2-3: integrado en el modulo de percepcion, alimenta al planificador de trayectorias con informacion sobre curvas, prohibiciones de adelantamiento y estado de los semaforos, gracias a su resolucion de entrenamiento de 768 px que favorece la deteccion de senales pequenas y lejanas.
- Inventario y mantenimiento de senalizacion vial: procesando imagenes de vehiculos de reconocimiento de carreteras, el modelo permite catalogar y localizar senales deterioradas o ausentes para planificar su reparacion.
- Analisis de infracciones de trafico: en sistemas de videovigilancia, detecta senales de No Entry o direcciones prohibidas para verificar el cumplimiento normativo en puntos conflictivos.
- Simulacion y validacion de sistemas autonomos: sirve como oraculo de deteccion de senales en entornos simulados para comparar el comportamiento de otros modelos o pipelines de percepcion.
- Prototipado rapido en investigacion: su tamano reducido (19,4 MB) y su licencia CC BY 4.0 permiten experimentar en laboratorios academicos con recursos de GPU limitados, reentrenando o ajustando el modelo sobre datasets propios.
- Aplicaciones moviles o embebidas: la exportacion a ONNX y el bajo coste computacional de la variante "s" permiten desplegarlo en dispositivos con recursos moderados para tareas de reconocimiento de senales en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 | 95,53 % |
| mAP@50-95 | 80,05 % |
| Precision | 96,55 % |
| Recall | 89,54 % |
| F1 | 92,58 % |
| Mejor epoca / total | 54/55 |
| Coste de entrenamiento | 0,256 GPU-horas |

Rendimiento por clase (seleccion de las mas relevantes):

| Clase | mAP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| Pedestrian | 99,50 % | 91,62 % | 100,00 % | 95,63 % |
| No Over Taking | 99,50 % | 94,43 % | 100,00 % | 97,14 % |
| Speed Limit 120 | 99,50 % | 98,34 % | 100,00 % | 99,17 % |
| Right Curve Ahead | 99,50 % | 91,15 % | 100,00 % | 95,37 % |
| Speed Limit 70 | 99,44 % | 100,00 % | 92,75 % | 96,24 % |
| Speed Limit 100 | 99,22 % | 97,45 % | 96,55 % | 97,00 % |
| Right Sharp Curve | 99,15 % | 84,93 % | 100,00 % | 91,85 % |
| Speed Limit 60 | 99,04 % | 99,21 % | 95,24 % | 97,18 % |
| Speed Limit 50 | 98,34 % | 93,40 % | 94,67 % | 94,03 % |
| No Entry | 98,08 % | 100,00 % | 86,17 % | 92,57 % |
| Road Work | 97,87 % | 100,00 % | 89,27 % | 94,33 % |
| No Over Taking Trucks | 97,84 % | 100,00 % | 86,26 % | 92,62 % |
| Stop | 97,79 % | 99,81 % | 96,09 % | 97,92 % |
| Speed Limit 30 | 97,05 % | 96,03 % | 87,37 % | 91,49 % |
| Speed Limit 80 | 96,93 % | 98,85 % | 89,53 % | 93,96 % |
| Car | 96,72 % | 96,30 % | 91,91 % | 94,05 % |
| Danger Ahead | 92,13 % | 100,00 % | 73,81 % | 84,93 % |
| RedSignal | 90,92 % | 96,43 % | 84,62 % | 90,14 % |
| Left Sharp Curve | 90,16 % | 93,93 % | 86,10 % | 89,85 % |
| human | 88,18 % | 98,62 % | 78,46 % | 87,39 % |
| Turn Right | 87,48 % | 100,00 % | 81,10 % | 89,57 % |
| GreenSignal | 86,88 % | 89,87 % | 73,91 % | 81,11 % |
| Give Way | 85,46 % | 98,74 % | 76,00 % | 85,89 % |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precision nativa y resolucion de entrada de 640-768 px; el fichero de pesos ocupa 19,4 MB, por lo que el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, asi como en GPUs de datacenter (A100, H100) para despliegues de alto throughput por lotes.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, e incluso en GPUs integradas o dispositivos embebidos tras exportacion a ONNX.
- Opciones de despliegue: Ultralytics (nativo `.pt`), ONNX Runtime, TensorRT (via exportacion Ultralytics), OpenVINO y otros runtimes soportados por el ecosistema Ultralytics.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la variante "s" y el tamano reducido, se espera inferencia en tiempo real en GPU consumer, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-highway-traffic-signs-23class-tr | no disponible (pesos de 19,4 MB) | 768x768 | mAP@50 95,53 %; mAP@50-95 80,05 % | CC BY 4.0 (pesos) | Hugging Face, EVREN |
| YOLO11s (base Ultralytics) | no disponible | configurable | no disponible en esta ficha | AGPL-3.0 | Ultralytics, Hugging Face |
| YOLO26s (base Ultralytics) | no disponible | configurable | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks de los modelos base YOLO11s y YOLO26s en la informacion proporcionada, ni de otros detectores especificos de senales de trafico comparables con resultados publicados en las mismas condiciones. La comparativa cuantitativa queda por tanto limitada a los resultados declarados por el autor de este modelo.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo se ha entrenado sobre un dataset turco de senales de trafico; su generalizacion a senalizacion de otros paises (por ejemplo, Espana) no esta garantizada y requeriria validacion o reentrenamiento.
- Las clases con menor rendimiento (`Give Way` 85,46 % mAP@50, `GreenSignal` 86,88 %, `Turn Right` 87,48 %, `human` 88,18 %) presentan recall bajo (73-81 %), lo que implica falsos negativos en escenarios reales con esas clases.
- Se eliminaron 17 clases raras con menos de 50 cajas, por lo que el modelo no detecta esas categorias aunque existan en el dataset original de 40 clases.
- Riesgo de confusion entre senales visualmente similares (limites de velocidad con digitos parecidos, flechas de giro) en condiciones de baja iluminacion, oclusion o desenfoque de movimiento; el autor mitigo parte de este riesgo desactivando el volteo en el entrenamiento, pero no se aportan datos de robustez en condiciones adversas.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el framework Ultralytics subyacente esta bajo AGPL-3.0, lo que puede imponer obligaciones adicionales de copyleft si se integra en productos propietarios; conviene revisar la compatibilidad de licencias antes de un despliegue comercial.
- No se documentan sesgos demograficos ni de otro tipo, pero al tratarse de un detector de peatones y vehiculos, podria heredar sesgos del dataset de entrenamiento en cuanto a condiciones de iluminacion, clima o geografia.
- No se proporcionan datos de latencia, throughput ni consumo energetico, por lo que las estimaciones de despliegue en produccion deben validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-highway-traffic-signs-23class-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/karayolu-trafik-isaretleri-hiz-siniri-ve-sinyalizasyon-tespiti-23-sinif
- Dataset de entrenamiento (40 clases, Grade A): https://evren.ssyz.org.tr/datasets/u19979974710e/cok-sinifli-trafik-isaretleri-sinyalizasyon-ve-yol-unsurlari-tespiti-40-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador turca en Hugging Face: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
