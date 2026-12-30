# cnpcshangbo/visdrone-yolo26s

## Resumen

visdrone-yolo26s es un punto de control (checkpoint) de YOLO26s ajustado mediante fine-tuning sobre VisDrone2019-DET, un conjunto de datos de deteccion de objetos en imagenes aereas captadas por drones. Lo publica el usuario cnpcshangbo en Hugging Face y su proposito declarado es doble: servir como entrada en la clasificacion de la comunidad VisDrone (jiahui111/VisDrone-Leaderboard) y funcionar como contador de vehiculos en trabajos de flujo de trafico en intersecciones grabadas desde drone, donde el recuento por imagen importa mas que el AP a nivel de caja.

El modelo parte de la arquitectura estandar de Ultralytics YOLO26s (escala s, `nc=10`) inicializada con pesos COCO de Ultralytics (assets v8.4.0) y no introduce ninguna innovacion metodologica: es un fine-tuning limpio y documentado, con 9.955.604 parametros (el metadato del Hub indica 9.993.588) y pesos en `model.safetensors` con 708 tensores en float32. Su relevancia ahora radica en que publica de forma conjunta las metricas por clase, los numeros de conteo a varios umbrales de confianza y el protocolo exacto de entrenamiento y evaluacion, lo que permite reproducir y auditar el resultado.

No se dispone de informacion sobre ventana de contexto, idiomas ni cuantizaciones, puesto que no es un modelo de lenguaje sino un detector de objetos de una sola etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s estandar de Ultralytics (`yolo26s.yaml`, `nc=10`, cabecera end-to-end sin NMS, `end2end=True`), sin cabecera personalizada |
| Parametros totales | 9.955.604 segun la model card; 9.993.588 segun metadatos del Hub |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (detector de objetos; resolucion de entrada `imgsz 1280`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en float32) |
| Idiomas soportados | No disponibles (modelo de vision; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `model.safetensors` (state dict, 708 tensores, float32; recarga estricta con `strict=True` sobre un yolo26s nuevo con `nc=10`) |

## Arquitectura y entrenamiento

Es un detector de objetos de una sola etapa basado en la arquitectura YOLO26s de Ultralytics, configurada como detector end-to-end sin NMS (`end2end=True` en el YAML de arquitectura). Tiene 10 clases correspondientes a los IDs 1-10 de VisDrone, en orden: 0 pedestrian, 1 people, 2 bicycle, 3 car, 4 van, 5 truck, 6 tricycle, 7 awning-tricycle, 8 bus y 9 motor. No existe un canal adicional "others". Los pesos se inicializan desde la version COCO preentrenada de Ultralytics (assets v8.4.0, SHA256 `646f8bc3fe0a656803d95c294f7852321748cb29d13466a1af8862e2db384a1b`) y se ajustan unicamente con el split de entrenamiento de VisDrone2019-DET (6.471 imagenes); el split de validacion (548 imagenes) se usa solo para seleccionar el checkpoint y test-dev no se utiliza en entrenamiento ni en seleccion.

Las anotaciones se convirtieron a formato YOLO descartando las filas con score 0 (regiones ignoradas) y las categorias 0 u 11 (ignored/others), ademas de una caja degenerada de coche con altura 0. Quedan 343.204 instancias en entrenamiento y 38.759 en validacion. La receta emplea `imgsz 1280`, lote 16 (el lote 32 agotaba la memoria de la GPU de 32 GB), 50 epocas, AMP, EMA, coseno de learning rate, aumentacion por defecto de Ultralytics (mosaic cerrado en las ultimas 10 epocas), semilla 0 y `deterministic=False`. El optimizador `auto` de Ultralytics selecciono AdamW con `lr 0.000714`. El entrenamiento se hizo con Ultralytics 8.4.75 sobre PyTorch 2.11.0+cu128 en una RTX 5090, con 2,28 horas-GPU en total (8.195 s para las 50 epocas, mediana de unas 157 s por epoca) y mejor epoca 40 segun la metrica de ajuste por epoca (AP50-95). Nota de version: la clasificacion se evalua con Ultralytics 8.4.182, frente a la 8.4.75 usada en entrenamiento y exportacion.

## Capacidades

- Deteccion de objetos de 10 clases propias de escenas aereas (peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, triciclos con toldo, autobuses y motocicletas).
- Recuento de vehiculos por imagen (car + van + truck + bus) a partir de una unica pasada de inferencia, filtrando las detecciones por umbral de confianza.
- Salida end-to-end sin NMS: el limite de `max_det` (hasta 1000) se aplica como top-k de la cabecera, lo que simplifica el postprocesado.
- Evaluacion por clase con numeros concretos en el split de validacion (AP50, AP50-95 y MAE/RMSE/sesgo de conteo).
- Recarga estricta y determinista del state dict sobre la arquitectura estandar de Ultralytics, lo que facilita la reproduccion del checkpoint.
- No soporta tool calling, agentes, lenguajes naturales, audio ni vision general; es exclusivamente un detector de objetos.

## Casos de uso

- Contaje de trafico en intersecciones grabadas desde drone: el modelo genera directamente el recuento de vehiculos por fotograma con un MAE de 4,47 sobre 31,1 vehiculos de media en el split de validacion; es adecuado porque fue entrenado con ese objetivo explicito y el autor documenta los numeros a varios umbrales.
- Estimacion de densidad y flujo vehicular en tramos aereos: a partir de las series temporales de conteo por imagen, se pueden derivar metricas de ocupacion; el modelo es util para fotogramas con 0-5 vehiculos (MAE 0,03-0,45) y requiere cautela en tramos densos (MAE 8,84 en imagenes con 41 o mas vehículos).
- Monitorizacion de aforo de peatones y grupos de personas en espacios abiertos: las clases pedestrian y people permiten segmentar recuentos diferenciados (AP50 de 66,84 y 52,71 respectivamente).
- Analisis de seguridad vial y deteccion de infractor de zona: la combinacion de clases (triciclos, motos, ciclistas, vehiculos) permite localizar objetos no automovilisticos en imagenes de drone con fines de auditoria.
- Benchmark de la comunidad: sirve como punto de partida reproducible en la clasificacion VisDrone-Leaderboard, dado que el repositorio incluye `val_metrics.json` en formato legible por maquina.
- Investigacion en deteccion aerea: el checkpoint y su receta detallada permiten estudiar el rendimiento de YOLO26s en escenas de drone y reproducir experimentos con la misma configuracion.
- Integracion en pipelines de vision industrial o agricola con dron: al ser un detector de una sola etapa y formato safetensors, se puede desplegar en entornos Ultralytics para procesar imagenes aereas de granjas, obras o instalaciones.

## Benchmarks y rendimiento

Resultados de validacion (n=548, `imgsz 1280`, `conf 0.001`, `max_det 1000`, cabecera end-to-end sin NMS). No es comparable al protocolo test-dev de la clasificacion (split distinto y FP16 en la clasificacion).

| Metrica | Valor |
|---|---:|
| AP50-95 | 33,46 |
| AP50 | 54,40 |
| AP75 | 34,34 |

| Clase | AP50 | AP50-95 |
|---|---:|---:|
| pedestrian | 66,84 | 34,15 |
| people | 52,71 | 22,97 |
| bicycle | 35,02 | 17,29 |
| car | 87,71 | 63,61 |
| van | 54,47 | 39,27 |
| truck | 47,52 | 32,84 |
| tricycle | 44,52 | 26,22 |
| awning-tricycle | 21,96 | 14,41 |
| bus | 70,73 | 52,63 |
| motor | 62,50 | 31,16 |

Conteo de vehiculos en validacion (sesgado por seleccion; 17.040 vehiculos reales, media 31,1, mediana 27, maximo 153; 29 imagenes sin vehiculos):

| Conf | Exact | MAE | RMSE | Bias (pred - GT) | Media predicha |
|---:|---:|---:|---:|---:|---:|
| 0,10 | 0,100 | 10,29 | 15,36 | +9,52 | 40,61 |
| 0,15 | 0,131 | 6,23 | 9,81 | +4,30 | 35,39 |
| 0,25 (primario) | 0,192 | 4,47 | 8,10 | -1,07 | 30,03 |
| 0,35 | 0,184 | 5,58 | 10,05 | -4,34 | 26,75 |
| 0,50 | 0,164 | 8,15 | 13,41 | -7,79 | 23,30 |

Desglose del error a conf 0,25: MAE 0,03 en imagenes sin vehiculos (n=29), 0,45 en 1-5 (n=33), 2,41 en 11-20 (n=115), 3,95 en 21-40 (n=171) y 8,84 con sesgo -4,84 en 41 o mas (n=160, media GT 60,4). Un predictor constante que siempre devuelve 31 obtiene exacto 0,018 y MAE 18,45 en las mismas imagenes, por lo que el detector aporta informacion real pero no esta terminado como contador de trafico. El desglose de MAE por clase a conf 0,25 aparece truncado en la model card (solo se indica "car 4…").

## Requisitos de hardware

- El entrenamiento se completo en una RTX 5090 (32 GB) con lote 16 e `imgsz 1280`; con lote 32 se agotaba la memoria.
- VRAM de inferencia estimada: no disponible en la informacion proporcionada. Con 9,96 M de parametros en float32 (unos 40 MB de pesos) entra con holgura en cualquier GPU consumer actual, pero no se dispone de medicion exacta para resolucion 1280.
- GPU recomendadas: cualquiera con suficiente memoria para `imgsz 1280`; el autor no publica requisitos de inferencia ni GPU recomendadas.
- Opciones de despliegue: libreria `ultralytics` (recarga del state dict con `strict=True` sobre `yolo26s.yaml` con `nc=10`); no se mencionan exportaciones a ONNX, TensorRT, GGUF ni despliegues con vLLM, llama.cpp o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks en la informacion proporcionada para comparar este checkpoint con otros modelos de deteccion aerea (por ejemplo, variantes de YOLO grande o DETR adaptadas a VisDrone). La model card menciona la clasificacion comunitaria jiahui111/VisDrone-Leaderboard, pero no incluye numeros de los modelos comparados. Tampoco se dispone de especificaciones de modelos YOLO26s oficiales mas alla de los 9.955.604 parametros con `nc=10` aqui reportados. Por tanto, la comparativa se limita a senalar que este modelo es un fine-tuning de referencia de YOLO26s sin cambios arquitectonicos y que su rendimiento debe medirse bajo el mismo protocolo test-dev FP16 de la clasificacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| visdrone-yolo26s | 9.955.604 (card) / 9.993.588 (Hub) | No disponible | AP50-95 33,46 en val (n=548) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte que es un fine-tuning convencional sin metodo nuevo; el valor esta en el checkpoint y la documentacion, no en una innovacion tecnica.
- Las metricas de validacion son del split usado para seleccionar el checkpoint, por lo que estan sesgadas; el autor espera que el AP en test-dev sea "varios puntos inferior" por sesgo de seleccion y cambio de split.
- Diferencia de versiones: entrenado y exportado con Ultralytics 8.4.75, evaluado en la clasificacion con 8.4.182. El autor considera que no deberia importar por la recarga estricta, pero la discrepancia existe.
- La cabecera es end-to-end y Ultralytics no aplica NMS a su salida; el `iou=0.50` pasado en validacion no tiene efecto sobre el resultado y `max_det 1000` actua como top-k de la cabecera. Cualquier evaluacion externa debe tenerlo en cuenta.
- Las regiones ignoradas se eliminaron de las etiquetas de validacion, por lo que las detecciones dentro de ellas cuentan ya como falsos positivos.
- En conteo, el error crece con la densidad: MAE 8,84 y subconteo medio de 4,84 vehiculos en imagenes con 41 o mas; no es adecuado como contador de trafico de produccion en escenas densas sin trabajo adicional.
- Confusiones entre van, truck y car: en conteo una confusion entre esas clases sigue contando como un vehiculo, pero una furgoneta no detectada si penaliza.
- La licencia AGPL-3.0 es copyleft: el uso comercial en servicios en red puede obligar a liberar el codigo fuente modificado; debe revisarse antes de un despliegue en producto.
- No hay informacion sobre sesgos de genero, etnia o demograficos, ni sobre sesgos de dominio (escenas diurnas, condiciones atmosfericas, alturas de vuelo); la model card no los documenta.
- La model card parece truncada en el desglose de MAE por clase a conf 0,25 (solo aparece "car 4"), por lo que esos numeros por clase no estan disponibles.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cnpcshangbo/visdrone-yolo26s
- Clasificacion VisDrone comunitaria: https://github.com/jiahui111/VisDrone-Leaderboard (referencia citada en la model card; no se ha verificado la URL exacta en la busqueda web)
- Dataset VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset (referencia del dataset; no verificada en la busqueda web)
- Ultralytics: https://github.com/ultralytics/ultralytics (libreria `ultralytics` citada en la model card; no verificada en la busqueda web)
- No se han encontrado papers, blogs, demos ni otros repositorios en la informacion proporcionada.
