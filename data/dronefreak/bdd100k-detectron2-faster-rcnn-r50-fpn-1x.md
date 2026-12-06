# dronefreak/bdd100k-detectron2-faster-rcnn-r50-fpn-1x

## Resumen

El modelo `dronefreak/bdd100k-detectron2-faster-rcnn-r50-fpn-1x` es un detector de objetos basado en Faster R-CNN con backbone ResNet-50 y FPN, entrenado sobre el conjunto de datos BDD100K para deteccion de 10 clases de escenas de conduccion. Lo publica el usuario dronefreak como espejo (mirror) verificado de un checkpoint original de 2020 sin documentacion, alojado en el servidor de Berkeley. Resuelve la tarea de deteccion de objetos en imagenes y video de trafico rodado (peatones, vehiculos, senales y semaforos), un problema central para sistemas de percepcion en conduccion autonoma y analisis de video.

El checkpoint original se distribuyo sin configuracion, nombres de clase ni versiones, por lo que el autor reconstruyo la configuracion a partir del model zoo de detectron2 y la valido contra los pesos. El modelo tiene 41.447.492 parametros, un tamano de repositorio de 0,7 GB y se distribuye en formato safetensors junto con un script de inferencia (`infer.py`) y un entorno fijado con versiones concretas de dependencias.

Es relevante ahora porque ofrece un baseline reproducible y documentado de deteccion en BDD100K, con verificacion de pesos mediante SHA-256 y comparacion de predicciones contra las salidas originales del autor, algo poco habitual en espejos de checkpoints antiguos. Su licencia restringe el uso a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN, ResNet-50 + FPN, ROIAlignV2, cabeza de cajas con 2 capas FC |
| Parametros totales | 41.447.492 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada redimensionada a lado corto 800, lado largo maximo 1333) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BDD100K (uso educativo, de investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (equivalente al `.pth` original) |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos y una cabeza de clasificacion y regresion refina cada caja. El backbone es ResNet-50 con Feature Pyramid Network (FPN) y la cabeza de cajas usa ROIAlignV2 con dos capas totalmente conectadas. La configuracion corresponde a `COCO-Detection/faster_rcnn_R_50_FPN_1x.yaml` del model zoo de detectron2, adaptada a 10 clases.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 52.500 iteraciones con SGD (lr 0,02, momentum 0,9, weight decay 0,0001), con decaimientos en las iteraciones 36.000 y 48.000 y 1.000 iteraciones de warm-up, segun el estado del optimizador y del scheduler almacenado en el checkpoint. El tamano de lote no se conserva, aunque se estima en 16 (el valor por defecto de detectron2, equivalente a 12 epocas). La inicializacion del backbone no esta registrada, pero las estadisticas de pixeles almacenadas coinciden con los pesos ImageNet de ResNet-50 de detectron2 (estilo Caffe/MSRA).

La innovacion principal de esta publicacion no es arquitectonica, sino de trazabilidad: el autor reconstruyo la configuracion, verifico los pesos con SHA-256 (`0b30383c...`) y comparo las predicciones del espejo contra las salidas originales del autor (795 de 834 cajas coinciden con IoU >= 0,5). Tambien documento que la exportacion original del autor resta 1 px a `x2` e `y2` y usa nombres de clase de mmdetection en orden incorrecto, detalles corregidos en `infer.py`.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion.
- Deteccion de 10 clases: peaton, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Procesamiento de imagen individual, carpetas de imagenes, archivos de video y webcam.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3) y NMS con IoU 0,5, hasta 100 cajas por imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Percepcion para conduccion autonoma en investigacion: el modelo detecta peatones, vehiculos y senales en imagenes de trafico, sirviendo como baseline para comparar detectores sobre BDD100K.
- Analisis de video de trafico urbano: `infer.py` acepta archivos de video y procesa cada fotograma, permitiendo contar vehiculos o peatones en grabaciones de camara fija.
- Auditoria de datasets: generar predicciones en formato BDD100K (`--json`) para comparar contra anotaciones y detectar etiquetas erroneas o imagenes dificiles.
- Prototipado rapido en CPU: con 1,5 s por imagen en 8 hilos de CPU, permite validar pipelines sin GPU dedicada.
- Sistemas de alerta en tiempo real en GPU consumer: con 0,05 s por imagen en una RTX 4070 SUPER, es viable en prototipos de bajo coste.
- Investigacion academica reproducible: el entorno fijado y la verificacion de pesos permiten reproducir resultados y citar el baseline con garantias.
- Demostraciones con webcam: el script permite ejecutar deteccion en directo desde la camara (`python infer.py 0 --show`).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split de validacion de BDD100K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50:95 (val) | 30,9 |
| mAP@50 (val) | 57,2 |
| mAP@75 (val) | 28,5 |
| AP small | 14,7 |
| AP medium | 35,8 |
| AP large | 51,8 |

Rendimiento por clase (AP):

| Clase | AP |
|---|---|
| person | 32,9 |
| rider | 24,3 |
| car | 50,4 |
| bus | 45,8 |
| truck | 44,3 |
| bike | 24,2 |
| motor | 23,0 |
| traffic light | 25,8 |
| traffic sign | 38,4 |
| train | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 41,4 M de parametros en precision completa el peso de los pesos ronda los 170 MB, por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (0,05 s/imagen). El entorno CUDA 11.3 funciona en GPUs hasta la serie RTX 40.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja con suficiente memoria para el grafo de detectron2.
- Opciones de despliegue: detectron2 con el entorno fijado (`env/requirements-cu113.txt` para GPU o `env/requirements-cpu.txt` para CPU), Python 3.9, torch 1.10, detectron2 0.6. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 0,05 s/imagen en RTX 4070 SUPER; 1,5 s/imagen en CPU de 8 hilos.
- Throughput: aproximadamente 20 imagenes/s en RTX 4070 SUPER y 0,67 imagenes/s en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Dataset | mAP@50:95 | Licencia |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R50-FPN 1x) | Faster R-CNN + ResNet-50 + FPN | 41,4 M | BDD100K (10 clases) | 30,9 | BDD100K (solo investigacion) |
| Faster R-CNN R50-FPN 1x (COCO, detectron2) | Faster R-CNN + ResNet-50 + FPN | ~41,8 M | COCO (80 clases) | no disponible en esta ficha | Apache 2.0 (detectron2) |
| Otros baselines de BDD100K de 2020 | no disponible | no disponible | BDD100K | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido.
- El checkpoint original no incluia configuracion ni nombres de clase; la reconstruccion es del autor del espejo y podria no coincidir exactamente con el entrenamiento original.
- La clase `train` obtiene AP 0,0, probablemente por falta de ejemplos o por la rareza de la clase en el split de validacion.
- Rendimiento bajo en objetos pequenos (AP small 14,7), lo que limita su uso en escenas con objetos lejanos.
- Riesgo de falsos positivos y negativos: el umbral por defecto de 0,3 puede requerir ajuste segun la aplicacion.
- Solo detecta 10 clases de BDD100K; no cubre otras categorias de trafico ni objetos fuera de ese vocabulario.
- Requiere un stack antiguo y fijado (Python 3.9, torch 1.10, detectron2 0.6); no funciona con Pillow 10 ni numpy 2.
- No se han documentado sesgos especificos, pero al entrenarse con BDD100K hereda los sesgos de ese dataset (principalmente escenas de conduccion en EE. UU. y otras regiones concretas).
- La verificacion de predicciones muestra que 795 de 834 cajas coinciden con las del autor; la causa de las diferencias restantes es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-detectron2-faster-rcnn-r50-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-detectron2-faster-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original del checkpoint (Berkeley): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Repositorio de detectron2: https://github.com/facebookresearch/detectron2
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
