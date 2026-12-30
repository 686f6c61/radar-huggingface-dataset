# daros10/road-damage-yolov8s-quito-mobile

## Resumen

`daros10/road-damage-yolov8s-quito-mobile` es un detector de daños en el pavimento derivado de YOLOv8s, desarrollado por Jordy Gabriel Cevallos Rea, Santiago Paul Guallichico Ati y Dario Wladimir Herrera Chávez en el marco de un Trabajo de Titulación de la Maestría en Inteligencia Artificial Aplicada de la Universidad Internacional del Ecuador (UIDE), 2026. El repositorio no contiene pesos entrenados nuevos, sino exportaciones LiteRT (TFLite) y ONNX en FP32 del modelo base `daros10/road-damage-yolov8s-quito`, pensadas para inferencia local en teléfono móvil sin conexión.

Detecta cuatro clases de deterioro del firme definidas según la taxonomía RDD2022: grieta longitudinal (D00), grieta transversal (D10), piel de cocodrilo (D20) y bache (D40). La salida son cajas, clase y confianza; no calcula medidas, severidad ni prioridad. El uso previsto es el modo en vivo de la aplicación RoadLens, que consume `best_640.tflite` con umbral de confianza 0,25 y IoU 0,7.

Su relevancia práctica es doble: sirve como ejemplo reproducible de exportación de un detector Ultralytics a LiteRT/ONNX con especificación exacta de entrada y salida, y como referencia de rendimiento real en dispositivo (unos 494 ms medianos por cuadro en un Galaxy S25 Ultra). No obstante, las métricas publicadas (mAP@0.5 de 0,311 en el conjunto de prueba a 640 px) lo sitúan como prueba de concepto, no como sistema de inventario viario en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de caja única, sin anclas), exportado a LiteRT/TFLite y ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 640x640 o 960x960 px) |
| Tipos de cuantizacion | ninguno: FP32 sin cuantizar en los cuatro archivos |
| Idiomas soportados | sin datos (tarea de detección de objetos) |
| Licencia | AGPL-3.0 (heredada de Ultralytics); atribución adicional CC BY 4.0 por RDD2022 y el modelo de partida |
| Formato de pesos | TFLite/LiteRT y ONNX (aproximadamente 45 MB por archivo, 0,2 GB de repo) |

| Archivo | Entrada | Salida | SHA-256 |
|---|---|---|---|
| `best_640.tflite` | `[1, 3, 640, 640]` | `[1, 8, 8400]` | `8888d6752928c1249c3de8af462f2f7e9f4273c48d32a54209a691a667b08bd0` |
| `best_640.onnx` | `[1, 3, 640, 640]` | `[1, 8, 8400]` | `6d081436432f93aafebeb990f053cd181131898b5655ee8bb44ad039e67e7061` |
| `best_960.tflite` | `[1, 3, 960, 960]` | `[1, 8, 18900]` | `c39775e95409a4e79cc0587168416db8dc6eca2150bde2852a93dfb51e5fe942` |
| `best_960.onnx` | `[1, 3, 960, 960]` | `[1, 8, 18900]` | `64532ffcefb32d3ab18dcbc4c506cc941ab79cde99fd6aef8e99b342f524b331` |

| Índice | Clase | Código RDD2022 | Daño |
|---|---|---|---|
| 0 | `longitudinal_crack` | D00 | Grieta longitudinal (vertical en la imagen) |
| 1 | `transverse_crack` | D10 | Grieta transversal |
| 2 | `alligator_crack` | D20 | Piel de cocodrilo |
| 3 | `pothole` | D40 | Bache |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8s, el detector de la familia Ultralytics sin anclas, con una única cabecera de decodificación. En esta exportación la entrada es una imagen RGB en NCHW con valores entre 0 y 1, redimensionada conservando la proporción y rellenada en gris (valor 114) hasta el cuadrado (*letterbox*). La salida es un tensor `[1, 8, N]` con N = 8.400 para 640 px y N = 18.900 para 960 px: las filas 0 a 3 contienen `cx, cy, w, h` (normalizadas entre 0 y 1 en TFLite, en píxeles de la entrada en ONNX) y las filas 4 a 7 contienen las puntuaciones por clase con la sigmoide ya aplicada. El grafo exportado no incluye supresión de no máximos: la aplica el programa consumidor.

No se detalla en este repositorio el procedimiento de entrenamiento (número de tokens de imagen, composición del dataset, uso de RLHF o DPO, cuya relevancia es nula en un detector). El autor remite a la ficha del modelo de origen, `daros10/road-damage-yolov8s-quito`, para el detalle de datos y entrenamiento. Sí se indica que los datos proceden de fotografías de una sola ciudad (Quito) tomadas con teléfono móvil, y que el modelo de partida es `SreekarAditya/yolo-rdd2022-benchmark`, entrenado sobre RDD2022. Se verificó que la exportación es fiel al modelo PyTorch: sobre una misma entrada, la salida difiere como máximo en 0,002 en las coordenadas.

## Capacidades

- Detección de objetos en imagen: cajas delimitadoras, clase y confianza para cuatro clases de daño del pavimento.
- Clases soportadas: grieta longitudinal, grieta transversal, piel de cocodrilo y bache (taxonomía RDD2022 D00, D10, D20 y D40).
- Inferencia local sin conexión en dispositivo mediante LiteRT (TFLite) o mediante ONNX Runtime.
- Dos resoluciones de entrada: 640x640 (la usada por RoadLens) y 960x960.
- Preprocesado definido de forma explícita (letterbox con relleno gris 114, normalización 0-1), lo que permite replicar exactamente el pipeline fuera de la aplicación.
- No incluye NMS en el grafo: requiere postprocesado en el consumidor.
- No realiza medidas métricas del daño, ni estimación de severidad, ni priorización de intervenciones.
- No dispone de tool calling, modo agente, capacidades multilingües, visión generalista, audio ni razonamiento multi-paso.

## Casos de uso

- Inventario visual asistido de acera o calzada: el operario fotografía un desperfecto con el teléfono y obtiene una propuesta de clase y caja en local, sin cobertura, a partir de `best_640.tflite`. Es adecuado porque el modelo funciona sin red y la latencia de ~494 ms por cuadro es aceptable cuando el teléfono está quieto.
- Prelabelado de conjuntos de datos propios de daño viario: ejecutando `best_640.onnx` o `best_960.onnx` en un equipo de escritorio se generan cajas candidatas que un anotador revisa y corrige, reduciendo el tiempo de etiquetado manual. Encaja con un modelo cuyo objetivo declarado es la prueba de concepto con revisión humana.
- Integración en la aplicación móvil RoadLens: el repositorio publica la especificación exacta de entrada y salida, hashes SHA-256 y los umbrales usados (confianza 0,25, IoU 0,7), lo que permite integrar o reproducir el modo en vivo de forma determinista.
- Base para reentrenamiento y ajuste fino con datos locales: al derivar de RDD2022 y de un YOLOv8s estándar, el modelo sirve de punto de partida para añadir clases (por ejemplo, baches profundos o señalización desgastada) o adaptarlo a otra ciudad con el pipeline de Ultralytics.
- Filtro de primera pasada en inspecciones periódicas de bajo coste: se procesan fotografías tomadas por personal no especializado y las detecciones con confianza alta se envían a revisión técnica, mientras que las imágenes sin detecciones se descartan. Es realista dado el nivel de mAP actual y el requisito de supervisión humana.
- Docencia y evaluación de despliegues móviles de visión: el repositorio documenta arquitectura de exportación, formato de tensor, latencia por etapa (preprocesado, inferencia y total) y degradación de precisión tras la conversión, lo que lo convierte en un caso de estudio reproducible en asignaturas de IA aplicada o sistemas empotrados.
- Detección de baches como señal de alerta temprana en rutas internas de bajo tráfico (aparcamientos, accesos privados) donde el desplazamiento a velocidad reducida compensa los ~2 cuadros por segundo del dispositivo medido.

## Benchmarks y rendimiento

Métricas de detección medidas con los pesos originales en PyTorch:

| Conjunto | Resolución | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|---|
| Validación (172 imágenes) | 640 px | 0,281 | 0,133 |
| Validación (172 imágenes) | 960 px | 0,274 | 0,112 |
| Prueba (407 imágenes) | 640 px | 0,311 | 0,137 |
| Prueba (407 imágenes) | 960 px | 0,268 | 0,100 |

En validación, `best_640.tflite` con la entrada cuadrada de la aplicación obtuvo mAP@0.5 de 0,265 y mAP@0.5:0.95 de 0,126, es decir, una pérdida aproximada de 0,016 y 0,007 respectivamente frente a PyTorch. No hay comparación con otros modelos publicada en la información disponible.

Latencia medida de `best_640.tflite` en un Samsung Galaxy S25 Ultra (SM-S938B), Android 17, cuatro hilos de CPU, aplicación en modo release, 446 cuadros:

| Etapa | Mediana | Percentil 95 |
|---|---|---|
| Preprocesado | 57 ms | 75 ms |
| Inferencia | 435 ms | 494 ms |
| Total por cuadro | 494 ms | 558 ms |

Esto equivale a unos 2 cuadros por segundo. La medición corresponde a un único teléfono; no se publican datos de throughput en GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indican cifras; cada archivo ocupa unos 45 MB en FP32 y no hay versiones cuantizadas, por lo que el consumo en memoria del grafo es reducido comparado con modelos de lenguaje.
- GPU recomendadas: no disponible. El modelo está exportado para LiteRT y ONNX y no se publican resultados por hardware de aceleración.
- Cabe en GPU de consumo: el tamaño (~45 MB por archivo, YOLOv8s) permite ejecutarlo en cualquier GPU de consumo con ONNX Runtime o PyTorch; no obstante, no hay cifras de latencia para confirmarlo.
- Opciones de despliegue: LiteRT/TFLite en Android o ejecución de `best_640.tflite` en el entorno de la aplicación; ONNX Runtime; y, por ser originado en Ultralytics, exportable de nuevo a otros formatos del ecosistema (no documentado en esta ficha).
- Latencia y throughput estimados: ~494 ms medianos por cuadro totales (57 ms de preprocesado y 435 ms de inferencia) en un Galaxy S25 Ultra con CPU de cuatro hilos, lo que da aproximadamente 2 cuadros por segundo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (por ejemplo, otros detectores YOLOv8 sobre RDD2022) con métricas verificadas, contexto o licencia para construir una tabla fiable. Los únicos elementos de comparación citados son el modelo de origen `daros10/road-damage-yolov8s-quito` (misma arquitectura y métricas PyTorch de la tabla anterior) y `SreekarAditya/yolo-rdd2022-benchmark` como punto de partida.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `daros10/road-damage-yolov8s-quito-mobile` | no disponible | no aplica (imagen 640/960 px) | mAP@0.5 de 0,311 en prueba (640 px, PyTorch) | AGPL-3.0 | Hugging Face |
| `daros10/road-damage-yolov8s-quito` | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| `SreekarAditya/yolo-rdd2022-benchmark` | no disponible | no aplica | no disponible | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor lo declara prueba de concepto: omite una parte importante de los daños y produce falsos positivos; requiere revisión humana antes de cualquier decisión.
- Las grietas (longitudinal, transversal y piel de cocodrilo) son las clases más débiles, con mAP@0.5:0.95 cercanos a 0,10-0,14 en el conjunto de prueba.
- Entrenado con fotografías de una sola ciudad (Quito) y tomadas con teléfono móvil: previsible degradación de dominio en otras zonas, condiciones de iluminación o cámaras distintas.
- A 960 px el mAP es inferior al de 640 px en ambos conjuntos; la resolución mayor no compensa en precisión y aumenta las dimensiones del tensor de salida.
- Sólo sirve para revisar un daño con el teléfono quieto: con ~2 cuadros por segundo no es apto para inspección en movimiento.
- Las coordenadas de salida difieren entre TFLite (normalizadas) y ONNX (en píxeles); consumir el archivo equivocado sin adaptar el postprocesado produce cajas incorrectas.
- El grafo no incluye NMS: si el consumidor no la aplica, obtendrá detecciones duplicadas.
- Licencia AGPL-3.0: el uso en producto, incluso como servicio de red, impone obligaciones de distribución del código fuente derivado. Si el producto es propietario, debe evaluarse la compatibilidad.
- Requiere atribución adicional bajo CC BY 4.0 por RDD2022 y por `SreekarAditya/yolo-rdd2022-benchmark`, según indica el propio repositorio.
- Repositorio de reciente creación (noviembre de 2026) con 60 descargas y 0 likes; sin soporte ni mantenimiento garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/daros10/road-damage-yolov8s-quito-mobile
- Modelo de origen (detalle de entrenamiento y datos): https://huggingface.co/daros10/road-damage-yolov8s-quito
- Modelo de partida: https://huggingface.co/SreekarAditya/yolo-rdd2022-benchmark
- Dataset de referencia RDD2022: no se aporta enlace en la información disponible.
- El único resultado adicional de la búsqueda web remite a una página de soporte personalizado de RBC Royal Bank (https://www.rbcroyalbank.com/ways-to-bank/tutorials/general/personalized-support.html?msockid=26632734ab33663b036a3f0baa416767), sin relación con el modelo.
