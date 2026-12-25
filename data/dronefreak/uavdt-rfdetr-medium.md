# dronefreak/uavdt-rfdetr-medium

## Resumen

`dronefreak/uavdt-rfdetr-medium` es un modelo de deteccion de objetos especializado en imagenes aereas de dron, obtenido mediante ajuste fino del detector RF-DETR Medium de Roboflow sobre el conjunto de datos UAVDT (UAV Detection and Tracking). Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, una iniciativa que compara de forma homogenea distintas familias de detectores (RF-DETR frente a YOLO v8, v9, v10, v11 y v26) bajo una misma receta de entrenamiento y evaluacion.

El modelo resuelve la deteccion de vehiculos (coche, camion y autobus) en imagenes captadas desde plataformas aereas no tripuladas, un escenario caracterizado por objetos de tamano muy reducido (la mediana de las cajas anotadas ocupa solo el 0,14 % del area de la imagen) y un fuerte desequilibrio entre clases. Con 33,7 M de parametros, alcanza 33,28 % de mAP@50 y 20,54 % de mAP@50-95 en el split de test, ademas de 73,03 % de precision y 70,03 % de recall, con una latencia de 2,43 ms (412 FPS) sobre una RTX 4070 SUPER en TensorRT bf16.

Su relevancia actual radica en que la arquitectura RF-DETR (basada en DETR con attention y sin necesidad de NMS) esta demostrando ser competitiva frente a los detectores YOLO clasicos en regimenes de objetos pequenos, un terreno historicamente dominado por las familias one-stage ancla o anchor-free. La licencia Apache 2.0 sobre los pesos facilita su uso y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer basado en DETR con decoder de queries, sin NMS) |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible de forma explicita; el autor reporta inferencia con TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo: 0,4 GB); el quick start descarga `checkpoint_best_total.pth` (PyTorch) |
| Pipeline | object-detection (libreria `rfdetr`) |
| Datos de entrenamiento | dataset `dronefreak/UAVDT` (~40,7k imagenes etiquetadas, 50 secuencias de video) |
| Clases detectadas | car, truck, bus |
| Modelo base | Roboflow/rf-detr-medium |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-medium`, un detector de la familia RF-DETR que emplea un backbone y un decoder transformer basado en queries (estilo DETR) para predecir cajas y classes directamente, lo que elimina la necesidad de aplicar NMS posterior, tal como senala la model card ("no NMS needed"). El ajuste fino se realizo con la receta de DetectionBench: 20 epocas con early stopping (parada en la epoca 0 del ciclo reportado, paciencia 5), batch de 12, resolucion de 640 px, optimizador AdamW con learning rate 5e-5 y semilla 42.

Los datos proceden de UAVDT, un conjunto de video aereo de trafico con 50 secuencias y aproximadamente 40,7k imagenes etiquetadas. El split de validacion se construyo separando por secuencia (no por fotograma) para evitar fuga de informacion, pero el autor advierte que la diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes, porque los fotogramas consecutivos son casi duplicados. El conjunto presenta un desequilibrio severo: `car` representa el 94,6 % de las cajas anotadas, `truck` el 3,1 % y `bus` el 2,3 %. Ademas, los objetos son muy pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media del 0,26 %). El propio autor califica estos numeros como una comparativa relativa entre modelos y no como un detector de calidad de produccion.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron: clases `car`, `truck` y `bus`.
- Deteccion de objetos pequenos en regimen de baja relacion area/objeto (cajas medianas de 0,14 % del area de la imagen).
- Inferencia sin NMS (eliminacion no maxima), lo que simplifica y acelera el postprocesado.
- Salida de cajas delimitadoras con etiqueta de clase y confianza, consumible como pipeline `object-detection`.
- Integracion directa con la libreria `rfdetr` (clase `RFDETRMedium`) mediante `predict(image, threshold=...)`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multilingue ni otras capacidades de un LLM; es exclusivamente un modelo de vision por computador.
- Peso ligero (33,7 M de parametros) apto para despliegue en tiempo real en borde o en GPU de gama media.

## Casos de uso

- Vigilancia de trafico aereo a baja altitud: el modelo detecta vehiculos (`car`, `truck`, `bus`) en fotogramas de video de dron a 640 px y 412 FPS, lo que permite procesar en tiempo real secuencias de trafico captadas por una plataforma aerea.
- Analisis de imagenes de satelite o dron para conteo de vehiculos en zonas concretas: con la latencia de 2,43 ms por imagen sobre RTX 4070 SUPER, se pueden procesar gratuitamente lotes grandes de fotogramas para estimar densidad de trafico en una carretera o un aparcamiento.
- Base para sistemas de monitorizacion inteligente de infraestructuras viales: integrar el detector en un pipeline que clasifique y cuente vehiculos por tipo, sabiendo que `car` funciona razonablemente pero `truck` y `bus` presentan un rendimiento mucho menor.
- Investigacion comparativa de detectores: usar este checkpoint junto con el resto del zoo UAVDT de DetectionBench (YOLO26, YOLOv8-v11, RF-DETR Nano/Small) para reproducir la tabla comparativa de mAP y latencia documentada por el autor.
- Prototipado de sistemas de alerta temprana en escenarios de trafico aereo: combinar el detector con reglas de conteo por zona para lanzar avisos cuando se supere un umbral de vehiculos en una region de la imagen.
- Despliegue en soluciones de borde: gracias a los 33,7 M de parametros y a la salida sin NMS, el modelo cabe en GPU consumer (por ejemplo RTX 4070 SUPER) y puede embeberse en sistemas de vision con requisitos de baja latencia.
- Etiquetado asistido de nuevos datasets aereos: usar las detecciones con umbral bajo como pre-anotaciones para acelerar el etiquetado manual de imagenes de UAV, revisando manualmente las clases minoritarias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (valores no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 33,28 |
| mAP@50-95 (%) | 20,54 |
| Precision (%) | 73,03 |
| Recall (%) | 70,03 |
| Latencia | 2,43 ms (412 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo UAVDT del autor (todos evaluados con la misma receta, split de test, RF-DETR a 640 px y YOLO a 1024 px, latencia TensorRT bf16 en RTX 4070 SUPER, sin NMS para YOLOv8/9/11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| **RF-DETR Medium** | **33,28** | **20,54** | **73,03** | **70,03** | **2,43** |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |

Resultados por clase (split de test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 74,75 | 43,64 |
| truck | 6,73 | 4,51 |
| bus | 18,37 | 13,46 |

## Requisitos de hardware

- Parametros: 33,7 M. Tamano del repo: 0,4 GB. No se han publicado cifras de VRAM oficiales; a partir del tamano de pesos, en bf16/fp16 el modelo ocupa aproximadamente 67 MB solo en pesos, mas activaciones y buffers de inferencia. Como referencia practica, debe caber holgadamente en GPU consumer de gama media.
- GPU de referencia del autor: RTX 4070 SUPER para la medicion de latencia (TensorRT bf16, batch 1), con 2,43 ms / 412 FPS solo de red.
- Compatible con GPU consumer (RTX 30xx, RTX 40xx, RTX 20xx) en fp16/bf16; el modelo no requiere A100/H100 para inferencia en tiempo real a 640 px.
- Opciones de despliegue: libreria `rfdetr` (PyTorch), exportacion a TensorRT (formato usado por el autor), e integracion con `huggingface_hub` para descarga de `checkpoint_best_total.pth`. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un detector).
- El autor indica que la exactitud se midio en PyTorch, no sobre el motor bf16 de TensorRT; la latencia es mediada sin NMS.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo UAVDT (datos del autor, mismos splits y receta):

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Notas |
|---|---:|---:|---:|---|
| RF-DETR Medium (este) | 33,28 | 20,54 | 2,43 | 33,7 M params, Apache 2.0 |
| RF-DETR Small | 32,62 | 20,21 | 2,37 | mismo zoo, parametros menores |
| RF-DETR Nano | 32,78 | 20,31 | 2,31 | mismo zoo, parametros menores |
| YOLO26m | 33,43 | 19,56 | 4,03 | mejor mAP@50, peor mAP@50-95 y mas lento |
| YOLO26s | 32,98 | 19,61 | 1,79 | mas rapido, ligeramente por debajo en mAP@50 |

En terminos de mAP@50-95, RF-DETR Medium encabeza el zoo UAVDT (20,54), por delante de RF-DETR Nano (20,31) y Small (20,21) y de todos los YOLO evaluados. En mAP@50 esta a 0,15 puntos de YOLO26m. La precision y recall reportados para los RF-DETR (73,03/70,03) son mucho mayores que los de los YOLO (38-44), aunque el autor advierte que cada framework usa su propia convencion de mejor F1, por lo que esa comparacion no es homogenea.

## Limitaciones y advertencias

- Rendimiento bajo en clases minoritarias: `truck` (mAP@50 6,73) y `bus` (18,37) estan muy por debajo de `car` (74,75) debido al desequilibrio 94,6 % / 3,1 % / 2,3 % en las cajas anotadas.
- Regimen de objetos muy pequenos: la mediana de caja ocupa 0,14 % del area imagen; los mAP absolutos son bajos y el propio autor los describe como una comparativa relativa, no como calidad de produccion.
- Frames correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados; la diversidad efectiva es menor de lo que sugiere el conteo.
- Densidad distinta por split: 15,7 instancias/imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion, por lo que el dataset no se replica en el repo; hay que obtenerlo de la fuente oficial.
- Licencia de pesos Apache 2.0, pero la del dataset y sus condiciones de uso para investigacion condicionan el uso comercial del modelo entrenado.
- Metricas no verificadas (`verified: false` en el model-index); conviene reproducirlas con DetectionBench antes de usarlas en produccion.
- No es un modelo multimodal: no genera texto ni razona sobre las imagenes, solo devuelve cajas y clases.
- Riesgo de falsos positivos/negativos en escenarios aereos con oclusiones o iluminacion adversa no estudiados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-medium
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Dataset: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio de evaluacion (DetectionBench): https://github.com/dronefreak/DetectionBench
- Demo (video en HF): https://huggingface.co/dronefreak/uavdt-rfdetr-medium/resolve/main/assets/demo_banner.mp4
- Paper RF-DETR: https://arxiv.org/abs/2511.09554
- Paper DETR: https://arxiv.org/abs/2304.07193
