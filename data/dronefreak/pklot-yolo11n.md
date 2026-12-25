# dronefreak/pklot-yolo11n

## Resumen

`dronefreak/pklot-yolo11n` es un modelo de deteccion de objetos basado en YOLO11n (variante nano de Ultralytics) y ajustado por el usuario dronefreak sobre el conjunto de datos PKLot, orientado a la clasificacion de ocupacion de plazas de aparcamiento. Cada plaza marcada se trata como una caja que debe detectarse y clasificarse como `vacant` u `occupied`. El modelo resuelve el problema de monitorizar la ocupacion de aparcamientos en camaras fijas de vigilancia, un caso tipico de infraestructura y ciudad inteligente.

Con 2.605.606 parametros y una carga computacional de 14,8 GFLOPs a 960 px, es un detector muy ligero pensado para despliegue en tiempo real (el autor reporta 0,84 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS). En el split de test del dataset declara mAP@50 de 99,42 % y mAP@50-95 de 94,99 %, unas cifras muy altas que, segun advierte la propia model card, deben interpretarse con cautela porque el conjunto procede de tres camaras estaticas y favorece la memorizacion de la disposicion de las plazas.

Su relevancia practica esta en ser un ejemplo reproducible de pipeline completo (dataset PKLot con licencia AGPL-3.0, receta de entrenamiento via DetectionBench y comparativa con otras familias YOLO y RF-DETR Nano) para tareas de deteccion densa en vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics, detector de objetos one-stage basado en CNN, con C3k2 y atencion espacial en la cabeza) |
| Parametros totales | 2.605.606 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagenes a 960 px en evaluacion) |
| Tipos de cuantizacion | no especificados por el autor; TensorRT bf16 usado en los benchmarks de latencia |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub); el snippet de uso descarga `best.pt` (PyTorch) |

Otros datos: tarea `object-detection`, libreria `ultralytics`, dataset de entrenamiento `dronefreak/PKLot`, modelo base `Ultralytics/YOLO11`, FLOPs 14,8 B a 960 px y 122 descargas en el Hub.

## Arquitectura y entrenamiento

El modelo parte de **YOLO11n**, la variante mas pequena de la familia YOLO11 de Ultralytics. YOLO11 introduce bloques C3k2, un modulo de atencion espacial (C2PSA) y una cabeza de deteccion desacoplada; el analisis arquitectonico de referencia citado por el autor es Khanam y Hussain (arXiv:2410.17725). La red produce directamente cajas y clases por imagen, con postprocesado NMS en inferencia. El ajuste se realiza mediante la receta de DetectionBench, un framework del propio autor para entrenamiento y evaluacion uniforme de detectores.

El entrenamiento consistio en 60 epocas (detenido en la 57, paciencia 15), batch automatico, resolucion de entrada 960 px, optimizador AdamW con learning rate 0.001 y semilla 0. El dataset PKLot contiene 12.417 imagenes de tres camaras estaticas (PUCPR, UFPR04 y UFPR05) con una media de 56 cajas por imagen (mediana 40, maximo 100). Los splits estan agrupados por (aparcamiento, dia de captura), de modo que la validacion y el test miden la generalizacion a dias no vistos sobre camaras ya vistas. No se indica en la informacion disponible que se haya empleado RLHF, DPO ni tecnicas de supervision con modelos generativos; el entrenamiento es puramente supervisado de deteccion.

## Capacidades

- Deteccion de plazas de aparcamiento como cajas rectangulares, con dos clases: `vacant` (libre) y `occupied` (ocupada).
- Deteccion densa: maneja imagenes con hasta 100 cajas simultaneas y densidades medias de 56 objetos por imagen.
- Salida estructurada compatible con el pipeline de Ultralytics (`results.boxes`, coordenadas, confianza y clase).
- Inferencia en tiempo real: 0,84 ms por imagen (red estricta, sin NMS) en RTX 4070 SUPER con TensorRT bf16, equivalente a 1193 FPS.
- Soporte de entrenamiento adicional o fine-tuning con el framework Ultralytics.
- No incluye, segun la informacion disponible: deteccion generica de coches en escenas arbitrarias, segmentacion, seguimiento multiobjeto (tracking), vision lenguaje, audio ni generacion de texto.
- No soporta tool calling ni razonamiento multi-paso; es un modelo puramente perceptivo.

## Casos de uso

- Monitorizacion en directo de aparcamientos con camaras fijas: el modelo detecta cada plaza y clasifica su estado a un coste de 0,84 ms por imagen en GPU, suficiente para procesar decenas de camaras a 30 FPS con una sola RTX 4070 SUPER.
- Sistemas de gestion de aparcamiento de aeropuertos o centros comerciales: permite calcular en tiempo real la tasa de ocupacion por zona y publicar plazas libres en paneles digitales o aplicaciones moviles, aprovechando que el detector esta ajustado a la disposicion concreta de cada aparcamiento.
- Analitica historica de ocupacion: procesar en lote las 12.417 imagenes de PKLot o grabaciones propias para medir picos horarios, rotacion y dias de mayor demanda, empleando la salida de cajas y clases para construir series temporales.
- Integracion con sistemas de vision artificial en infraestructura (edge computing): al ser una red nano con 2,6 M de parametros, cabe en dispositivos embebidos tipo Jetson Orin Nano o NVIDIA T4, desplegando inferencia en el propio borde de la camara.
- Investigacion y reproduccion de benchmarks de deteccion densa: sirve como referencia para comparar nuevas arquitecturas (YOLO26, YOLOv8, RF-DETR) con una receta y un evaluador homogeneos (DetectionBench, mAP@50 a 960 px).
- Base para deteccion de ocupacion de vehiculos en aparcamientos privados y hospitales: al clasificar cada plaza marcada, se puede alimentar un sistema de auditoria de utilizacion y asignacion de plazas reservadas.
- Prototipado rapido de deteccion de activos en imagenes aereas/drones: sirve como punto de partida para fine-tuning en escenas con densidad muy alta, aunque la model card advierte que sus metricas no representan el rendimiento en camaras o lotes nuevos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de `dronefreak/PKLot` a 960 px, evaluados con Ultralytics `val` (conf 0.001, IoU 0.7). Precision y recall a la confianza optima de F1:

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,42 % |
| mAP@50-95 | 94,99 % |
| Precision | 99,78 % |
| Recall | 99,92 % |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| vacant | 99,49 | 97,02 |
| occupied | 99,36 | 92,95 |

Comparativa dentro del zoo PKLot del autor (todas las filas con la misma receta y split de test; latencias TensorRT bf16, batch 1, RTX 4070 SUPER, red estricta):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLO11n** (este modelo) | **99,42** | **94,99** | **99,78** | **99,92** | **0,84** |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 | 3,86 |

Notas sobre la comparativa: los datos de latencia se midieron con la red estricta, sin NMS para YOLOv8 y YOLO11; YOLO a 960 px y RF-DETR a 512 px. Las cifras no estan verificadas de forma independiente (`verified: false` en el model-index) y el autor indica que la precision se midio en PyTorch, no sobre el motor bf16. La model card senala ademas que el mAP@50 satura rapidamente por las peculiaridades del dataset, por lo que recomienda usar mAP@50-95 para discriminar entre modelos.

## Requisitos de hardware

- Huella de memoria pequena: 2,6 M de parametros; pesos en float32 del orden de 10 MB (orden de magnitud calculado a partir del numero de parametros; no lo reporta el autor). Cabe con holgura en practicamente cualquier GPU comercial y en CPU para inferencia por lotes.
- Rendimiento medido por el autor: 0,84 ms de red (1193 FPS) en TensorRT bf16 con batch 1 sobre una RTX 4070 SUPER, sin contar NMS. Los modelos de la comparativa del zoo se ejecutaron en esa misma GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4060, RTX 4070/4090, ya que la memoria ocupada es minima frente a los 8-24 GB habituales. Tambien es adecuado para sistemas embebidos con la GPU correspondiente (p. ej., Jetson).
- Despliegue: el autor documenta inferencia con la libreria `ultralytics` (PyTorch); el benchmark usa TensorRT bf16. No se mencionan, en la informacion disponible, exportaciones o despliegue con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de este tipo).
- Latencia y throughput: segun el autor, 0,84 ms por imagen en RTX 4070 SUPER con TensorRT bf16 y batch 1, sin NMS. No se han publicado datos de latencia en CPU ni en otros aceleradores.
- Resolucion de entrada recomendada por el entrenamiento: 960 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 PKLot (%) | mAP@50-95 PKLot (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11n (este modelo) | 2,6 M | 960 px | 99,42 | 94,99 | AGPL-3.0 | Hugging Face (dronefreak/pklot-yolo11n) |
| YOLO26n | no disponible | 960 px | 99,42 | 94,6 | no disponible en la ficha | Zoo PKLot del autor (DetectionBench) |
| YOLOv8n | no disponible | 960 px | 99,42 | 94,85 | no disponible en la ficha | Zoo PKLot del autor |
| RF-DETR Nano | no disponible | 512 px | 98,93 | 91,63 | no disponible en la ficha | Zoo PKLot del autor |
| YOLOv8m | no disponible | 960 px | 98,41 | 95,4 | no disponible en la ficha | Zoo PKLot del autor |

Los parametros de los competidores no se detallan en la informacion disponible; solo el modelo YOLO11n informa de 2,6 M de parametros y 14,8 GFLOPs a 960 px. Todos los modelos comparados en el zoo comparten receta, dataset y convenciones de evaluacion, por lo que la comparacion es homogenea, aunque los valores no estan verificados de forma independiente.

## Limitaciones y advertencias

- No es un detector generico de coches: la tarea de PKLot es la clasificacion por plaza en ubicaciones fijas por camara. El adaptador trata cada plaza como una caja a detectar/clasificar, por lo que las metricas no son comparables con la deteccion genérica de vehiculos ni con la literatura de clasificacion.
- Memorizacion de camaras fijas: las 12.417 imagenes provienen de 3 camaras estaticas (PUCPR, UFPR04, UFPR05) y cada plaza ocupa posiciones de pixel casi identicas. Los splits estan agrupados por (lote, dia de captura), asi que la validacion y el test miden generalizacion a dias nuevos en camaras ya vistas; no hay evidencia de que el rendimiento se mantenga en lotes o encuadres nuevos.
- Saturacion del mAP@50: como consecuencia de lo anterior, el mAP@50 es muy alto y satura rapidamente; el autor recomienda mirar mAP@50-95 para discriminar modelos.
- Densidad muy alta: unos 56 objetos por imagen de media (mediana 40, maximo 100). En el lote PUCPR hay mas de 100 plazas marcadas, por lo que aproximadamente un tercio de las imagenes alcanza el techo de 100 cajas.
- Cajas menos precisas en un subconjunto: 7.671 plazas etiquetadas (1,1 % del total, todas en UFPR04) carecen de poligono de contorno y usan solo un rectangulo rotado; su caja alineada a ejes es mas laxa (IoU medio ~0,85 frente a las derivadas de contorno), lo que puede rebajar la precision local.
- Clima poco representado: predominan dias soleados y nublados; las imagenes de lluvia son minoritarias, por lo que el rendimiento bajo lluvia se evalua con pocos ejemplos.
- Licencia AGPL-3.0: la licencia exige publicar el codigo fuente de las modificaciones o derivados si se distribuye el modelo como parte de un servicio en red; para uso comercial cerrado conviene revisar las implicaciones legales o contactar con el autor.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos/negativos en escenas con iluminacion o densidades distintas a las del dataset; el umbral de confianza (`conf`) debe calibrarse en produccion.
- Requisito de calibracion: las metricas publicadas estan medidas con conf 0.001 e IoU 0.7 en `val` de Ultralytics, asi que el rendimiento real en produccion dependera del umbral elegido y del postprocesado (NMS).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolo11n
- Dataset PKLot del autor: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Analisis arquitectonico YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Articulo PKLot (Almeida et al., 2015, Expert Systems with Applications): https://doi.org/10.1016/j.eswa.2015.02.009
