# arianaz/yolo26s-uavdt-vehicle-detection

## Resumen

`arianaz/yolo26s-uavdt-vehicle-detection` es un modelo de deteccion de objetos basado en YOLO26s (Ultralytics) y ajustado sobre el conjunto de datos UAVDT de imagenes aereas captadas por drones. Detecta tres clases de vehiculos —`car`, `truck` y `bus`— y devuelve cajas delimitadoras del vehiculo completo con su etiqueta de clase. El modelo tiene aproximadamente 9,47 millones de parametros y un coste computacional de 20,8 GFLOPs a 640 px y 47,4 GFLOPs a 960 px.

Es relevante porque aborda la deteccion de vehiculos desde perspectiva aerea, un escenario con objetivos pequenos, camaras en movimiento y fuerte desbalance de clases, y porque sus pesos pueden encadenarse directamente con trackers como BoT-SORT o ByteTrack para seguimiento multiobjeto en video. El autor reporta mAP@50 de 74,04 % y mAP@50:95 de 41,70 % sobre su propia particion de validacion, con una advertencia explicita de que esa particion no es comparable con el split oficial de UAVDT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de una etapa |
| Parametros totales | ~9,47 M (9.466.341 en fusion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, 20,4 MB) |
| Idiomas soportados | zh, en (etiquetas de la model card; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |
| Entrada recomendada | 960 px (hasta 1024/1280 para objetivos pequenos) |
| Clases | 0 = `car`, 1 = `truck`, 2 = `bus` |
| Coste computacional | 20,8 GFLOPs @640 / 47,4 GFLOPs @960 |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, inicializado desde `yolo26s.pt`. La model card indica que YOLO26 emplea una perdida `l1_loss` en lugar de DFL. El ajuste se realizo durante 100 epocas con tamano de entrada 960, batch 16, `patience=0` (sin parada temprana), optimizador `auto`, learning rate inicial 0,01, `close_mosaic=10`, semilla 0 y precision AMP, sobre Ultralytics 8.4.161 y una NVIDIA RTX 3090 (unos 31,6 minutos, 1897 segundos).

Los datos provienen de UAVDT, con 1809 imagenes anotadas de 118 secuencias de video, repartidas por secuencia completa en train 1267 / val 271 / test 271 para evitar fuga entre fotogramas adyacentes. El desbalance es extremo: en train hay 37.033 cajas de `car`, 251 de `truck` y 1.175 de `bus`. El peso `best.pt` corresponde a la epoca 49, seleccionada por el mejor fitness (mAP50-95); a partir de la epoca 50 se observa sobreajuste (epoca 100: P 0,713 / R 0,706 / mAP50 65,93 % / mAP50-95 35,99 %).

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron con tres clases: `car`, `truck` y `bus`.
- Salida de cajas delimitadoras del vehiculo completo con clase y puntuacion de confianza.
- Seguimiento multiobjeto en video mediante `model.track()` con `botsort.yaml` (compensacion de movimiento de camara) o `bytetrack.yaml`.
- Filtrado por clase en inferencia y seguimiento (por ejemplo, `classes=[0]` para seguir solo coches).
- Entrada configurable (`imgsz`), con recomendacion de 960 px y posibilidad de subir a 1024/1280 para objetivos pequenos.
- Integracion con el ecosistema Ultralytics (Python API y CLI `yolo predict`).
- No dispone de capacidades de lenguaje, razonamiento, tool calling ni agentes: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas de camara aerea y, combinado con `botsort.yaml`, mantiene identificadores estables pese al movimiento de la camara, lo que permite contar flujos y estimar densidades.
- Analisis de aforos y ocupacion en autopistas: procesando video a 960 px se obtienen cajas por fotograma que, agregadas por tracker, permiten estimar numero de vehiculos y velocidad relativa por carril.
- Monitorizacion de aparcamientos y zonas industriales: la deteccion de `car`, `truck` y `bus` sirve para inventariar ocupacion y detectar presencia de vehiculos pesados en areas restringidas.
- Busqueda y rescate asistida: la deteccion de vehiculos en imagenes de dron acelera la localizacion de coches o camiones en zonas extensas, con la salvedad de la debil precision en `truck`.
- Etiquetado asistido y preanotacion de datasets: el modelo puede generar cajas iniciales sobre nuevas imagenes aereas para revision humana, reduciendo el coste de anotacion.
- Analisis forense de video aereo: extraccion de trayectorias de vehiculos a partir de video ya grabado, con evaluacion mediante MOTA, IDF1 e ID switches.
- Prototipos de investigacion en vision aerea: linea base rapida para comparar resoluciones de entrada, trackers o estrategias de aumento de datos antes de entrenar modelos mayores.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre su particion de validacion (271 imagenes, 5984 cajas, dividida por secuencia de video):

| Metrica | Valor |
|---|---|
| Precision | 0,788 |
| Recall | 0,730 |
| mAP@50 | 74,04 % |
| mAP@50:95 | 41,70 % |

Matriz de confusion en validacion: `car` ~96 % correcto y ~2 % de falsos negativos; `truck` ~66 % correcto, ~15 % confundido con `bus` y ~15 % no detectado; `bus` ~68 % correcto, ~16 % confundido con `car`, ~9 % con `truck` y ~7 % no detectado.

No se han publicado resultados de benchmarks comparables con el split oficial de UAVDT o DetectionBench en la informacion disponible; el propio autor advierte de que sus cifras no son directamente comparables con resultados publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~9,47 M de parametros y pesos de 20,4 MB, el consumo es bajo y cabe con holgura en GPU de consumo.
- GPU de entrenamiento usada por el autor: NVIDIA RTX 3090 (100 epocas en ~31,6 minutos con AMP a 960 px).
- GPU recomendadas para produccion: cualquier GPU NVIDIA moderna (RTX 3060/4060 en adelante) es suficiente; A100/H100 solo aportan valor con lotes grandes o video de alta resolucion.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6-8 GB o menos, aunque el dato exacto de VRAM no esta publicado.
- Opciones de despliegue: Ultralytics (Python API y CLI), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc., segun la libreria; no detallado en la model card), y despliegue en CPU para prototipos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianaz/yolo26s-uavdt-vehicle-detection` | ~9,47 M | Imagen 960 px (hasta 1024/1280) | mAP@50 74,04 %; mAP@50:95 41,70 % (val propia) | AGPL-3.0 | Hugging Face |
| YOLO26s base (Ultralytics) | ~9,47 M (misma familia) | Imagen configurable | No disponible en la informacion proporcionada | AGPL-3.0 | Ultralytics |
| Otros detectores YOLO ajustados a UAVDT | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de modelos alternativos comparables en la informacion proporcionada; cualquier comparacion numerica con resultados publicados sobre el split oficial de UAVDT no seria valida segun las advertencias del autor.

## Limitaciones y advertencias

- Desbalance extremo de clases: en entrenamiento hay 37.033 cajas de `car` frente a 251 de `truck` y 1.175 de `bus`; la precision y el recall de `truck` y `bus` son claramente inferiores.
- Confusion entre `truck` y `bus` (~15 % y ~16 % de confusiones cruzadas en validacion) y falsos negativos en clases minoritarias.
- Precision de localizacion limitada: la brecha entre mAP@50 (74,04 %) y mAP@50:95 (41,70 %) indica que las cajas se localizan de forma aproximada; subir la resolucion de entrada suele ayudar mas que usar un modelo mayor.
- Sobreajuste tras la epoca 50: debe usarse `best.pt` (epoca 49) y no `last.pt`.
- Particion propia por secuencia de video, distinta del split oficial de UAVDT/DetectionBench: los resultados no son comparables con cifras publicas.
- El repositorio no incluye imagenes de entrenamiento ni validacion; `metrics/` solo contiene curvas agregadas y matrices de confusion.
- Uso previsto exclusivamente de investigacion y asistencia; no apto para escenarios criticos de seguridad.
- Licencia AGPL-3.0: el uso comercial o la distribucion de servicios basados en el modelo exige cumplir las obligaciones de copyleft de AGPL (publicacion del codigo fuente derivado), lo que puede ser restrictivo en productos propietarios.
- El modelo no procesa texto ni comprende instrucciones; las etiquetas zh/en de la model card son metadatos, no capacidades linguisticas.

## Enlaces

- Hugging Face: https://huggingface.co/arianaz/yolo26s-uavdt-vehicle-detection
- Video de demostracion: https://huggingface.co/arianaz/yolo26s-uavdt-vehicle-detection/resolve/main/assets/demo_banner.mp4
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Dataset UAVDT (referencia publica del conjunto de datos): no se proporciona enlace en la informacion disponible
