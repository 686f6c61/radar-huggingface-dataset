# dronefreak/uavdt-yolo11s

## Resumen

`dronefreak/uavdt-yolo11s` es un ajuste fino del detector de objetos YOLO11s de Ultralytics, especializado en deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones. Lo publica el usuario `dronefreak` dentro de su zoo de modelos UAVDT, entrenados todos con la misma receta del proyecto DetectionBench, lo que permite comparar arquitecturas en igualdad de condiciones sobre el mismo conjunto de datos.

El modelo se apoya en el backbone y la cabeza de deteccion de YOLO11s (9,46 millones de parametros y 55,6 GFLOPs a 1024 px) y se ha entrenado sobre el dataset UAVDT, un corpus de vigilancia aerea con objetos muy pequenos y fuerte desequilibrio de clases. Su interes practico radica en que ofrece una linea base ligera y muy rapida (1,69 ms por imagen en TensorRT bf16, unos 591 FPS en una RTX 4070 SUPER) para pipelines de vision aerea en tiempo real, aunque sus metricas absolutas son modestas: 29,1 % de mAP@50 y 17,16 % de mAP@50-95 en el split de test.

La relevancia de esta ficha es doble: por un lado, documenta un detector de objetos pequenos en regimen dificil; por otro, sirve de referencia metodologica por el debate explicito del autor sobre fuga de datos entre frames de video y desequilibrio de clases. No es un modelo de lenguaje: no tiene ventana de contexto, ni capacidades de razonamiento, ni soporte multilingue en el sentido habitual de las fichas de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 9.458.937 (9,5 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no especificados por el autor; se documenta un motor TensorRT en bf16 para medir latencia |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y pesos PyTorch (`best.pt` en el repo) |

Datos adicionales: coste computacional de 55,6 GFLOPs a 1024 px, tamano de repositorio de 0,1 GB, pipeline `object-detection`, libreria `ultralytics` y modelo base `Ultralytics/YOLO11` (ajuste fino).

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLO11s, la variante pequena de la familia YOLO11 de Ultralytics. Se trata de un detector de una etapa con backbone convolucional, cuello de agregacion multi-escala y cabeza de prediccion ancor-free, disenado para localizar y clasificar objetos directamente sobre la imagen en una sola pasada. La entrada de trabajo es de 1024 px, un tamano alto que busca preservar detalle en objetos diminutos tipicos de imagenes de dron.

El entrenamiento se ejecuto con la receta de DetectionBench: 30 epocas configuradas (con parada temprana en la epoca 10), paciencia 8, batch automatico, imagen de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto de datos es UAVDT, con aproximadamente 40,7 mil imagenes etiquetadas derivadas de 50 secuencias de video; las 50 secuencias adicionales solo de seguimiento se excluyeron por carecer de etiquetas de deteccion. El split de validacion se separa por secuencia completa, y no por frame, para evitar fuga de informacion entre fotogramas casi duplicados. No se documenta uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un detector de vision.

La innovacion metodologica destacable no esta en la arquitectura sino en la evaluacion: el autor publica un zoo comparativo con mas de veinte detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo la misma receta y el mismo protocolo de validacion de Ultralytics (confianza 0,001, IoU 0,7), y advierte explicitamente de los sesgos del conjunto.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron, con tres clases anotadas: `car`, `truck` y `bus`.
- Localizacion de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media del 0,26 %).
- Inferencia en tiempo real: 591 FPS de red (sin NMS) en TensorRT bf16 a 1024 px sobre RTX 4070 SUPER.
- Integracion directa con la libreria Ultralytics mediante `YOLO(...)` y `model.predict(...)`, con soporte de umbral de confianza y visualizacion de resultados.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, function calling, capacidades de agente, decodificacion especulativa ni modo de pensamiento.
- No soporta audio, video nativo ni procesamiento de lenguaje natural. El procesamiento de video se hace fotograma a fotograma en el pipeline del usuario.
- Capacidades multilingues: no aplicables; las etiquetas de salida son las tres clases del dataset.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta coches, camiones y autobuses sobre fotogramas de 1024 px a casi 600 FPS de red, lo que permite procesar flujos de video en tiempo real con una sola GPU de gama media.
- Auditoria de flotas y ocupacion de vias: combinando las detecciones con un rastreador externo (por ejemplo ByteTrack) se pueden contar vehiculos por carril y estimar densidad de trafico, aprovechando la ligereza de YOLO11s para desplegar en nodos edge.
- Linea base para investigacion en deteccion de objetos pequenos: al venir con receta y evaluacion reproducibles, sirve para comparar nuevas propuestas de aumentado de datos, funciones de perdida o arquitecturas contra un punto de referencia bien documentado.
- Seleccion de arquitectura en proyectos de vision aerea: el zoo comparativo de DetectionBench permite decidir entre YOLO11s y alternativas como RF-DETR Small (32,62 % de mAP@50, con mucha mayor precision y recall) segun el compromiso entre exactitud y latencia.
- Monitorizacion de accesos y zonas restringidas: deteccion de vehiculos en aproximaciones a instalaciones criticas, con alerta cuando el numero de detecciones supera un umbral, siempre asumiendo que la sensibilidad real es baja (recall 37,31 %).
- Prototipado academico de vigilancia urbana: util para cursos y proyectos de fin de master por su bajo coste de inferencia, su licencia abierta (AGPL-3.0) y la disponibilidad de codigo de evaluacion y matriz de confusion en el repositorio.
- Preetiquetado asistido de nuevos datasets: las detecciones (con umbral de confianza bajo) pueden usarse como propuestas iniciales que un anotador humano revisa, reduciendo el tiempo de etiquetado de vehiculos en imagenes aereas.

## Benchmarks y rendimiento

Los resultados que siguen son los declarados por el autor en el model-index y en la model card; la metrica de precision y recall se calcula en el punto de mejor F1, y los valores marcados como `verified: false` no cuentan con verificacion independiente.

| Metrica (split de test) | Valor |
|---|---|
| mAP@50 | 29,10 % |
| mAP@50-95 | 17,16 % |
| Precision | 34,32 % |
| Recall | 37,31 % |
| Parametros | 9,5 M |
| FLOPs | 55,6 G a 1024 px |
| Latencia | 1,69 ms (591 FPS), TensorRT bf16, batch 1, red sin NMS, RTX 4070 SUPER |

Resultados por clase a nivel de mAP:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,08 | 38,97 |
| truck | 5,34 | 3,52 |
| bus | 12,89 | 8,98 |

Comparativa del zoo UAVDT publicado por el autor (misma receta DetectionBench, split de test, latencia TensorRT bf16 sin NMS; YOLO a 1024 px y RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | – |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | – |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| **YOLO11s (este modelo)** | **29,10** | **17,16** | **34,32** | **37,31** | **1,69** |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Por el tamano de pesos (9,5 M de parametros, unos 38 MB en fp32 y unos 19 MB en fp16/bf16), la huella de memoria es muy reducida, pero el autor no publica cifras de VRAM.
- GPU de referencia usada en las mediciones: RTX 4070 SUPER, con motor TensorRT bf16, batch 1 y 1,69 ms por imagen (591 FPS) excluyendo NMS.
- Cabe holgadamente en GPU de consumo; el autor no detalla el listado concreto de tarjetas soportadas. Dado el tamano del modelo es razonable esperar ejecucion en cualquier GPU consumer moderna, aunque esto no esta verificado en la informacion disponible.
- Opciones de despliegue: la model card muestra el uso con Ultralytics (`pip install ultralytics huggingface_hub` y `YOLO(hf_hub_download(...))`), y las mediciones de latencia se hicieron con TensorRT bf16. No se mencionan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Nota de rendimiento: la precision se midio en PyTorch y la latencia en el motor bf16, no sobre el mismo backend; los valores de FPS no incluyen NMS.
- Throughput adicional: el zoo incluye latencias de otros detectores en la misma GPU, de 0,83 ms (YOLOv8n) a 23,43 ms (YOLOv9e), util como referencia de escalado.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo UAVDT (misma receta, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| YOLO11s (este) | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 | AGPL-3.0 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 | AGPL-3.0 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 | AGPL-3.0 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 | AGPL-3.0 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 | no disponible |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 | no disponible |

Lectura practica: YOLO26s mejora a YOLO11s en mAP@50 (+3,88 puntos) con practicamente la misma latencia (1,79 ms frente a 1,69 ms), y RF-DETR Small logra un salto mucho mayor en precision y recall (73,83 / 71,63 frente a 34,32 / 37,31) con 2,37 ms de latencia. YOLO11s se justifica, por tanto, solo cuando se prioriza el minimo coste de red y la maxima simplicidad.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras `truck` (3,1 %) y `bus` (2,3 %) son raras; el propio autor advierte que la precision en las clases minoritarias se mide sobre muy pocos ejemplos y que cae drasticamente (mAP@50 de 5,34 % en `truck` y 12,89 % en `bus`).
- Objetos extremadamente pequenos: la caja mediana cubre el 0,14 % del area de la imagen, lo que situa el problema en un regimen dificil y hace que los valores absolutos de mAP sean bajos para todas las arquitecturas. El autor recomienda leer los numeros como comparacion relativa entre modelos, no como detector de calidad productiva.
- Frames altamente correlacionados: las 40,7 mil imagenes etiquetadas proceden de 50 secuencias de video, de modo que los fotogramas consecutivos son casi duplicados. El split de validacion se separa por secuencia para evitar fuga, pero la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test, porque los splits contienen secuencias distintas; las metricas de validacion no son directamente predictivas de las de test.
- Licencia AGPL-3.0: implica obligaciones de copyleft de red si el modelo se ofrece como servicio; requiere revision legal antes de uso comercial propietario.
- Dato de investigacion solo para el dataset: UAVDT se distribuye con la restriccion "for research purpose only" y sin permiso de redistribucion, por lo que el autor no lo replica en el Hub; hay que obtenerlo de la fuente oficial, lo que condiciona la reproduccion exacta y el uso comercial de los pesos derivados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero existe riesgo de falsos positivos y falsos negativos; con recall del 37,31 % en test el modelo omite una proporcion muy alta de vehiculos reales.
- Evaluacion no verificada: las metricas del model-index estan marcadas como `verified: false`; ademas, la precision se midio en PyTorch y la latencia en un motor TensorRT bf16 distinto, por lo que no son directamente comparables entre si.
- No hay informacion sobre sesgos demograficos, geograficos o de dominio (pais, tipo de via, condiciones meteorologicas), ni sobre calibracion de puntuaciones; todo el rendimiento se evaluo exclusivamente sobre UAVDT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11s
- Dataset UAVDT (dronefreak/UAVDT): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Articulo arXiv referenciado (2410.17725): https://arxiv.org/abs/2410.17725
- Demo y recursos del modelo: https://huggingface.co/dronefreak/uavdt-yolo11s/resolve/main/assets/demo_banner.mp4
