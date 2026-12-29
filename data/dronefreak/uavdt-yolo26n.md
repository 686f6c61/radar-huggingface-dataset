# dronefreak/uavdt-yolo26n

## Resumen

uavdt-yolo26n es un modelo de deteccion de objetos fine-tuneado por el usuario dronefreak sobre la arquitectura YOLO26n de Ultralytics, especializado en deteccion de vehiculos (coche, camion y autobus) en imagenes aereas capturadas por drones. Se ha entrenado sobre el dataset UAVDT (UAV Detection and Tracking) mediante el framework DetectionBench, del propio autor.

El modelo parte del checkpoint Ultralytics/YOLO26 y cuenta con 2,6 millones de parametros, lo que lo situa en la gama nano de la familia YOLO, pensada para inferencia de muy baja latencia en hardware modesto. En la configuracion evaluada (1024 px, TensorRT bf16, RTX 4070 SUPER) alcanza 0,98 ms por imagen, equivalentes a 1026 FPS sin incluir NMS.

Su relevancia actual es acotada pero util: sirve como referencia de partida y como comparativa dentro del zoo UAVDT publicado por el autor, que evalua de forma homogenea mas de 25 detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR). Los resultados absolutos son bajos (mAP@50 de 28,88 %), pero el autor advierte explicitamente de que el regimen de objetos muy pequenos y el fuerte desbalance de clases hacen que las cifras deban leerse como comparativa relativa y no como detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 2.523.962 (2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No especificados por el autor; el benchmark usa TensorRT bf16 |
| Idiomas soportados | No aplica (vision); no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo; `best.pt` (PyTorch) para Ultralytics |

Datos adicionales: FLOPs 15,6B a 1024 px; libreria `ultralytics`; pipeline `object-detection`; modelo base `Ultralytics/YOLO26`; dataset `dronefreak/UAVDT`; descargas 157; likes 0; fecha de creacion 2026-09-20, ultima actualizacion 2026-12-28.

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa de la familia YOLO26 en su variante nano (sufijo `n`). No se proporciona en la informacion disponible el detalle interno de la arquitectura de YOLO26n (bloques, atencion, cabezal), mas alla de que procede de Ultralytics y se ejecuta mediante su libreria.

El fine-tuning se realizo con DetectionBench sobre el dataset UAVDT, con la siguiente receta: 30 epocas (parada anticipada en la 14), paciencia de 8, batch automatico, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La evaluacion se hizo en el split de test a 1024 px con `val` de Ultralytics (confianza 0,001, IoU 0,7), y precision y recall se reportan en la confianza de mejor F1. La latencia se midio con TensorRT bf16, batch 1, en una RTX 4070 SUPER, solo red (sin NMS); la exactitud se midio en PyTorch, no sobre el motor bf16.

Dos caracteristicas del dataset condicionan fuertemente el entrenamiento: el fuerte desbalance de clases (coche 94,6 % de las cajas anotadas, camion 3,1 % y autobus 2,3 %) y la presencia de objetos muy pequenos (la caja mediana cubre solo el 0,14 % del area de la imagen; la media, el 0,26 %). Ademas, las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video, por lo que hay fotogramas consecutivos casi duplicados; el split de validacion se separa por secuencia (no por fotograma) para evitar fuga de datos.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron con tres clases: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos en regimen de alta densidad (hasta 22,7 instancias por imagen en test).
- Inferencia de muy baja latencia: 0,98 ms por imagen a 1024 px en RTX 4070 SUPER con TensorRT bf16, lo que permite procesado de video en tiempo real.
- Integracion nativa con la libreria `ultralytics` (`YOLO.predict`), lo que facilita el post-procesado, NMS y visualizacion.
- Exportacion a formatos de despliegue soportados por Ultralytics (el autor demuestra TensorRT bf16); no se enumeran otros formatos en la informacion disponible.
- No dispone de capacidades de lenguaje, razonamiento, generacion de texto, codigo ni tool calling: es un modelo exclusivamente de vision.
- No se mencionan capacidades de segmentacion, pose, seguimiento multiobjeto ni funciones de agente.

## Casos de uso

- Prototipado de detector de trafico aereo: sirve como linea base rapida para nuevos datasets de vigilancia con dron, ya que se carga en dos lineas con `ultralytics` y permite iterar sobre la receta de fine-tuning.
- Procesado de video en directo en hardware de gama media: con 0,98 ms por imagen en TensorRT bf16, puede procesar multiples streams de video en resolucion 1024 px en una sola GPU consumer.
- Monitorizacion de aparcamientos o vias desde dron centrada en coches: la clase `car` alcanza 70,95 % de mAP@50, lo que la hace util si el escenario es casi exclusivamente de turismos.
- Benchmarking interno de detectores: el zoo UAVDT del autor permite comparar YOLO26n frente a YOLOv8n, YOLO11n, YOLOv10n y RF-DETR Nano bajo un protocolo comun.
- Aprendizaje y docencia: ejemplo reproducible de fine-tuning con deteccion de objetos pequenos, desbalance de clases y evaluacion por clase.
- Filtro de primera etapa en pipelines de analitica: por su bajo coste computacional puede actuar como pre-filtro que descarta fotogramas sin trafico y deriva el resto a modelos mayores.
- Investigacion sobre deteccion aerea: punto de partida para estudiar tecnicas de mejora en clases minoritarias (`truck`, `bus`), donde el modelo apenas alcanza 4,58 % y 11,11 % de mAP@50.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub), evaluados en el split de test de UAVDT a 1024 px:

| Metrica | Valor |
|---|---|
| mAP@50 | 28,88 % |
| mAP@50-95 | 16,79 % |
| Precision | 33,14 % |
| Recall | 35,66 % |
| Parametros | 2,6 M |
| FLOPs | 15,6 B a 1024 px |
| Latencia | 0,98 ms (1026 FPS), TensorRT bf16, RTX 4070 SUPER, sin NMS |

Resultados por clase del propio modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 70,95 | 39,58 |
| truck | 4,58 | 2,85 |
| bus | 11,11 | 7,96 |

Comparativa dentro del zoo UAVDT del autor (mismo protocolo; latencias en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | – |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | – |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| **YOLO26n (uavdt-yolo26n)** | **28,88** | **16,79** | **33,14** | **35,66** | **0,98** |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Notas del benchmark: las latencias de YOLO se midieron a 1024 px y las de RF-DETR a 640 px; no incluyen NMS para YOLOv8, YOLOv9, YOLO11 ni YOLO26; un guion indica que no se midio. UAVDT no tiene pruebas publicadas de MMLU, HumanEval ni GSM8K por su naturaleza de tarea.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 2,6 M de parametros y pesos en precision de 32 o 16 bits (del orden de 10-5 MB de pesos), el consumo dominante es el de las activaciones a 1024 px; el modelo cabe holgadamente en cualquier GPU consumer contemporanea.
- GPU recomendadas: cualquier GPU con soporte de TensorRT bf16 para maximizar rendimiento; el autor reporta las cifras en una RTX 4070 SUPER. Tambien es viable en CPU para batch pequeno por el tamano reducido de la red.
- Cabe en GPU consumer: si; no se detalla una lista concreta de modelos soportados.
- Opciones de despliegue: la libreria `ultralytics` en PyTorch es el flujo documentado; el autor demuestra exportacion y ejecucion con TensorRT bf16. No se mencionan en la informacion disponible ni vLLM, ni llama.cpp, ni Ollama, ni TGI (no aplican o no han sido probados).
- Latencia y throughput: 0,98 ms por imagen y 1026 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS). La exactitud reportada es de PyTorch, no del motor bf16.

## Comparativa con modelos similares

Comparativa con otros detectores nano del mismo zoo UAVDT (mismo protocolo de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| uavdt-yolo26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | – |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |

Observaciones: uavdt-yolo26n obtiene el mejor mAP@50 entre las variantes nano de la familia YOLO evaluadas, con un coste de latencia ligeramente superior a YOLOv8n y YOLO11n. RF-DETR Nano, a 640 px, supera ampliamente a todas las nano de YOLO tanto en mAP como en precision y recall, a costa de mayor latencia. Frente a familias mayores (YOLO26s o YOLO26m), la brecha de mAP es de 4 a 5 puntos, con latencias 2 a 4 veces superiores. La licencia de uavdt-yolo26n es AGPL-3.0, mientras que la de los otros modelos del zoo no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Resultados absolutos bajos: mAP@50 de 28,88 % y mAP@50-95 de 16,79 %; el autor indica que las cifras deben interpretarse como comparativa relativa entre modelos, no como detector de calidad de produccion.
- Fuerte desbalance de clases: `car` concentra el 94,6 % de las cajas; `truck` (4,58 % mAP@50) y `bus` (11,11 % mAP@50) se evaluan sobre muy pocos ejemplos y el rendimiento en ellas es muy bajo.
- Objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen, regimen que degrada el mAP de todas las arquitecturas.
- Correlacion entre fotogramas: las ~40,7k imagenes provienen de 50 secuencias de video con fotogramas casi duplicados; la diversidad efectiva es mucho menor que el conteo de imagenes. Las 50 secuencias de solo tracking de UAVDT, sin etiquetas de deteccion, quedan excluidas.
- Densidad desigual por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test; las metricas de validacion no predicen directamente las de test.
- Restriccion del dataset: UAVDT se distribuye solo con fines de investigacion y sin permiso de redistribucion, por lo que el dataset no se replica en el Hub; debe obtenerse de la fuente oficial.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere revision legal.
- Caveat de medicion: la exactitud se reporto en PyTorch y la latencia en TensorRT bf16, por lo que las cifras de rendimiento y exactitud no provienen del mismo motor; el NMS no esta incluido en la latencia.
- Sin datos de sesgos, idiomas ni alucinacion: no aplican o no estan disponibles para un modelo de vision de este tipo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26n
- Dataset UAVDT (Hub): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Referencia arXiv declarada en los tags: arXiv:2606.03748 (no se incluye URL directa en la informacion proporcionada)
- Recursos del repo: `best.pt`, `confusion_matrix_normalized.png` y demo `assets/demo_banner.mp4` / `assets/demo_banner_poster.jpg` en https://huggingface.co/dronefreak/uavdt-yolo26n/resolve/main/
