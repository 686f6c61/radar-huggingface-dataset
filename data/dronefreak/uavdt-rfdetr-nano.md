# dronefreak/uavdt-rfdetr-nano

## Resumen

uavdt-rfdetr-nano es un modelo de deteccion de objetos basado en RF-DETR Nano, desarrollado por el usuario dronefreak, afinado sobre el conjunto de datos UAVDT para detectar vehiculos (coche, camion y autobus) en imagenes aereas captadas desde drones. Pertenece a la familia RF-DETR de Roboflow, un detector transformer con arquitectura DETR (sin necesidad de NMS) que en su variante Nano cuenta con 30,5 millones de parametros.

El modelo resuelve el problema de la deteccion de objetos pequenos en escenarios de trafico y vigilancia aerea, un regimen dificil donde la mediana de las cajas anotadas ocupa solo el 0,14 % del area de la imagen. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y un checkpoint `.pth` compatible con la libreria `rfdetr`. En el split de test de UAVDT a 640 px alcanza un mAP@50 de 32,78 % y un mAP@50-95 de 20,31 %, con una latencia de 2,31 ms (433 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia actual radica en que ofrece una alternativa compacta y rapida a los detectores YOLO clasicos en tareas de deteccion aerea, con precision y recall altos (73,6 % y 66,98 % al umbral que maximiza F1) gracias a la eliminacion del postprocesado NMS. El modelo forma parte de un zoo de modelos UAVDT publicado por el autor usando la misma receta de entrenamiento y evaluacion desde el repositorio DetectionBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector transformer tipo DETR, sin NMS) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px en entrenamiento) |
| Tipos de cuantizacion | bf16 (motor TensorRT medido); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin capacidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint `.pth` (`checkpoint_best_total.pth`) |

## Arquitectura y entrenamiento

El modelo es un afinamiento de `Roboflow/rf-detr-nano`, un detector de objetos basado en la arquitectura RF-DETR (familia DETR, con prediccion directa de cajas sin necesidad de supresion de no maximos). La model card cita los articulos arXiv:2511.09554 y arXiv:2304.07193 como referencias tecnicas. El afinamiento se realizo con la receta de DetectionBench sobre el conjunto UAVDT (autorreportado: `dronefreak/UAVDT`), con 20 epocas configuradas aunque el entrenamiento se detuvo a la epoca 7 con paciencia 5, batch 14, resolucion 640 px, optimizador AdamW con lr 5e-05 y semilla 42.

El conjunto de datos UAVDT utilizado contiene aproximadamente 40,7 k imagenes etiquetadas procedentes de 50 secuencias de video, con fuerte desequilibrio de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son muy minoritarias. La validacion se separo por secuencia (no por fotograma) para evitar fuga de informacion, aunque la diversidad efectiva es menor de lo que sugiere el numero de imagenes por la alta correlacion entre fotogramas consecutivos. No se documenta uso de RLHF u otras tecnicas de alineacion, al tratarse de un modelo de vision por computador.

## Capacidades

- Deteccion de objetos en imagenes aereas y captadas por drones, en regimen de objetos muy pequenos.
- Clasificacion en tres clases de vehiculo: `car`, `truck` y `bus`.
- Inferencia en una sola pasada sin NMS, lo que reduce el coste de postprocesado y simplifica el pipeline.
- Alta velocidad: 433 FPS medidos en TensorRT bf16 sobre RTX 4070 SUPER con batch 1.
- Deteccion en imagenes a 640 px (resolucion de entrenamiento) o superior, segun `rfdetr.RFDETRNano(resolution=...)`.
- Integracion directa con la libreria Python `rfdetr` y descarga de pesos mediante `huggingface_hub`.
- No dispone de capacidades de texto, razonamiento, tool calling, vision generativa, audio ni agentes; es exclusivamente un modelo de deteccion de objetos.
- No se documentan capacidades multilingues al no operar sobre lenguaje natural.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en imagenes de dron a 640 px con una latencia de 2,31 ms, lo que permite procesar streams de video en tiempo real a bordo o en un servidor de borde con una RTX 4070 SUPER o superior.
- Monitorizacion de carreteras y conteo de vehiculos: la clase `car` domina el conjunto de datos (94,6 % de las cajas), por lo que el modelo es especialmente adecuado para contar y rastrear turismos en secuencias aereas, donde se obtiene mAP@50 de 72,1 % para esta clase.
- Analisis de imagenes satelitales o aereas de bajo coste: la ausencia de NMS y el reducido tamano (30,5 M de parametros) permiten desplegarlo en GPU de gama media para procesar lotes de imagenes de misiones de dron sin postprocesado adicional.
- Investigacion en deteccion de objetos pequenos: el modelo sirve como baseline reproducible dentro del zoo UAVDT del autor, con la misma receta de entrenamiento y evaluacion desde DetectionBench, para comparar con YOLOv8, YOLOv9, YOLOv10, YOLO11 y YOLO26.
- Integracion en pipelines de vision en tiempo real: al ejecutarse en la libreria `rfdetr` con llamadas a `model.predict(image, threshold=0.25)`, se puede integrar facilmente en un servicio Python que consuma fotogramas de un dron o camara fija.
- Prototipado rapido de sistemas de conteo de autobuses y camiones: aunque las clases minoritarias rinden peor (mAP@50 de 19,42 % para `bus` y 6,81 % para `truck`), sirve para experimentacion inicial o como punto de partida para un afinamiento adicional con datos propios.
- Despliegue en edge computing con TensorRT: al haberse medido la latencia en un motor TensorRT bf16, el modelo es apto para entornos de borde siempre que el hardware soporte TensorRT y bf16.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre el split de test de UAVDT a 640 px, con metrica de Supervision. Precision y recall al umbral de confianza que maximiza F1 (IoU 0,5).

| Metrica | Valor |
|---|---:|
| mAP@50 | 32,78 % |
| mAP@50-95 | 20,31 % |
| Precision | 73,6 % |
| Recall | 66,98 % |
| Parametros | 30,5 M |
| FLOPs | no disponible |
| Latencia | 2,31 ms (433 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER |

Resultados por clase (split de test, autorreportados):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,1 | 42,36 |
| truck | 6,81 | 4,42 |
| bus | 19,42 | 14,15 |

Comparativa dentro del zoo UAVDT del autor (mismos datos, misma receta; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, red sola; YOLO a 1024 px y RF-DETR a 640 px; NMS de YOLO no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano (este modelo) | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLO10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |

Nota del autor: la precision y el recall se miden con la convencion de mejor F1 de cada framework, por lo que no son directamente comparables entre familias; la comparacion debe hacerse por mAP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 30,5 M de parametros, en bf16 los pesos ocupan aproximadamente 61 MB (dato derivado del numero de parametros, no publicado por el autor).
- GPU recomendada segun las mediciones del autor: RTX 4070 SUPER para la latencia reportada de 2,31 ms a batch 1 con TensorRT bf16.
- Cabe en GPU de consumo (RTX 4070 SUPER o equivalente); no se reportan mediciones en GPUs de datacenter (A100, H100) ni en RTX 4090.
- Opciones de despliegue: libreria `rfdetr` en PyTorch (`model.predict`), exportacion y ejecucion en TensorRT bf16 (usada para la latencia reportada). No se documenta soporte de llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput: 2,31 ms por imagen, 433 FPS a batch 1 en RTX 4070 SUPER, red sola, TensorRT bf16 sin NMS. La precision se midio en PyTorch, no sobre el motor bf16.
- No se publican requisitos de VRAM de entrenamiento ni de inferencia en otros formatos.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Nano (este modelo) | 30,5 M | 32,78 | 20,31 | 2,31 | Apache 2.0 | Hugging Face (dronefreak/uavdt-rfdetr-nano) |
| RF-DETR Small | no disponible | 32,62 | 20,21 | 2,37 | Apache 2.0 (segun modelo base) | Hugging Face |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 2,43 | Apache 2.0 (segun modelo base) | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | 4,03 | no disponible | no disponible |
| YOLO26s | no disponible | 32,98 | 19,61 | 1,79 | no disponible | no disponible |
| YOLOv8m | no disponible | 31,42 | 18,8 | 4,16 | no disponible | no disponible |

En el zoo UAVDT del autor, RF-DETR Nano iguala en mAP@50 a YOLO26s y queda por debajo de YOLO26m y RF-DETR Medium, pero con un mAP@50-95 superior al de todas las variantes YOLO listadas (20,31 frente a 19,61 de YOLO26s y 19,56 de YOLO26m). La latencia medida incluye solo la red en RF-DETR, mientras que en YOLO el NMS no esta contabilizado.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `car` domina el 94,6 % de las cajas anotadas; `truck` (3,1 %) y `bus` (2,3 %) son raras y el modelo rinde mucho peor en ellas (mAP@50 de 6,81 % y 19,42 % respectivamente), medido sobre pocos ejemplos.
- Objetos muy pequenos: la mediana de las cajas ocupa el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil donde todos los modelos del zoo obtienen mAP bajo. Los numeros deben leerse como comparacion relativa, no como calidad de produccion.
- Fotogramas altamente correlacionados: las ~40,7 k imagenes provienen de 50 secuencias de video; la validacion se separa por secuencia pero la diversidad efectiva es menor de lo que sugiere el recuento de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Datos de solo investigacion: UAVDT se distribuye "for research purpose only" y no se replica en el repositorio; debe obtenerse de la fuente oficial. El uso comercial del modelo afinado puede verse condicionado por los terminos de uso del conjunto de datos, aunque la licencia del modelo es Apache 2.0.
- Metricas no verificadas: todos los valores de benchmarks tienen `verified: false` y provienen del propio autor.
- Convenciones de precision y recall distintas entre frameworks: no comparables directamente con la de YOLO.
- No aplica a tareas de texto, razonamiento, tool calling ni agentes; es un detector de objetos puro.
- Riesgo de alucinacion: presente en el sentido habitual de falsos positivos en deteccion, especialmente en las clases minoritarias `truck` y `bus`.
- No se documentan sesgos geograficos o de iluminacion concretos mas alla de los derivados del conjunto UAVDT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-nano
- Dataset UAVDT (autorreportado): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Articulo arXiv:2511.09554: https://arxiv.org/abs/2511.09554
- Articulo arXiv:2304.07193: https://arxiv.org/abs/2304.07193
- Demo (banner del modelo): https://huggingface.co/dronefreak/uavdt-rfdetr-nano/resolve/main/assets/demo_banner.mp4
