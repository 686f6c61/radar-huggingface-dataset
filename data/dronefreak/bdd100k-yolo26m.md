# dronefreak/bdd100k-yolo26m

## Resumen

YOLO26m Finetuned on BDD100K es un detector de objetos de la familia YOLO26 (Ultralytics) ajustado por el usuario dronefreak sobre el conjunto de datos de conduccion BDD100K. Resuelve el problema de deteccion de objetos en escenas de trafico: 10 clases que cubren personas, ciclistas, vehiculos (coche, camion, autobus, tren, moto, bici) y senalizacion (semaforos y senales de trafico). El modelo se distribuye en formato safetensors y como `best.pt` de Ultralytics, con 21,8 millones de parametros.

Es relevante porque ofrece una receta reproducible y comparativa ("recipe" de DetectionBench) contra otras familias YOLO (v8, v9, v10, v11, YOLO26) y RF-DETR bajo una misma evaluacion, a 960 px. Reporta 61,55 mAP@50 y 35,88 mAP@50-95 en el split de test definido por el autor, con una latencia de 3,71 ms por imagen (270 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

El contexto del modelo es de imagen, no de texto: no aplica ventana de contexto lingueistica. La salida es puramente de cajas delimitadoras y clases sobre 2D, sin anotaciones de carril ni de area transitable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (familia YOLO26 de Ultralytics) para deteccion de objetos |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por imagen, no de texto; entrada a 960 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; latencia reportada con TensorRT bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (Ultralytics) |
| Tarea | object-detection (10 clases BDD100K) |
| Resolucion de entrenamiento/evaluacion | 960 px |
| FLOPs | 169,7 B @ 960 px |
| Libreria | ultralytics |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Es un modelo de deteccion de objetos YOLO26 en variante "m" (medium), de 21,9 millones de parametros y 169,7 GFLOPs a 960 px, derivado por fine-tuning de Ultralytics/YOLO26. La informacion disponible no detalla la arquitectura interna de YOLO26 (backbone, neck ni cabeza), por lo que no se puede describir con mas precision que la pertenencia a la familia YOLO de Ultralytics.

El ajuste se realizo con la receta de DetectionBench: 50 epocas (detenido a la 47), paciencia 10, batch 16, entrada de 960 px, SGD con learning rate 0,01 y semilla 0. El conjunto de datos empleado es la version alojada en `dronefreak/BDD100K`, con etiquetas de deteccion originales de 2018. Aunque la model card menciona que el set de test del autor corresponde a la validacion oficial de BDD100K (10.000 imagenes) mas una porcion del 15% del train separada como validacion con semilla fija, no se especifican los hiperparametros de augmentacion ni la composicion exacta del split de entrenamiento. Tampoco se indica si hubo tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones particulares de YOLO26 (solo se menciona que YOLO26 no requiere NMS).

## Capacidades

- Deteccion de objetos en imagenes de escenas de trafico en 2D, en 10 clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light`, `traffic sign`.
- Inferencia directa con `ultralytics.YOLO` y prediccion con umbral de confianza configurable.
- Salida de cajas delimitadoras y clases (sin etiquetas de carril ni area transitable: solo deteccion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de vision, no de lenguaje).
- No es multilingue en el sentido linguistico; solo procesa imagenes.
- No dispone de modo "thinking", ni de capacidades de vision-lenguaje, audio o texto.
- La variante de inferencia en TensorRT bf16 se reporta a 3,71 ms por imagen (270 FPS) en RTX 4070 SUPER, a 960 px y batch 1, sin NMS.

## Casos de uso

- **Deteccion de trafico en sistemas de asistencia a la conduccion (ADAS):** el modelo procesa fotogramas de camara a 960 px a 270 FPS en GPU de gama media-alta, permitiendo a un sistema embarcado identificar coches, peatones, senales y semaforos en tiempo real.
- **Analisis de grabaciones de flota para logistica:** con 61,55 mAP@50 en BDD100K, se puede ejecutar sobre archivos de video para contar coches, camiones y autobuses, o etiquetar zonas con alta presencia de vehiculos.
- **Investigacion reproducible en deteccion de objetos:** los datos del "model zoo" permiten comparar de forma controlada YOLO26m frente a YOLOv8m, v10m, v11m y RF-DETR Nano bajo un mismo pipeline de evaluacion, util para publicar resultados o validar nuevas arquitecturas.
- **Prototipado de sistemas de vigilancia urbana no comercial:** al licenciarse bajo AGPL-3.0 y con datos BDD100K no comerciales, encaja en proyectos academicos o municipales sin animo de lucro para detectar personas, ciclistas y vehiculos en escenas de calle.
- **Monitorizacion de semaforos y senales:** las clases `traffic light` (73,19 mAP@50) y `traffic sign` (77,77 mAP@50) son las mejor resueltas en su categoria respectiva, permitiendo aplicar el modelo en inspeccion de senalizacion (con cautela, dado el pequeno tamano de estos objetos).
- **Benchmarking de cuantizacion y despliegue:** su tamano (21,9 M de parametros, 0,1 GB en repo) facilita integrarlo en pipelines de CI/CD para validar el impacto de cuantizaciones (bf16, int8) en precision frente a latencia.
- **Deteccion de pequenos objetos como reto de investigacion:** la mediana de las cajas es del 0,09% del fotograma a 1280x720, lo que convierte a este modelo en un caso interesante para evaluar tecnicas de super-resolucion o alta resolucion de entrada.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index; no verificados). Todos medidos en el split de test definido por el autor (validacion oficial de BDD100K + 15% del train), a 960 px, con la `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---:|
| mAP@50 | 61,55 % |
| mAP@50-95 | 35,88 % |
| Precision | 77,04 % |
| Recall | 56,05 % |
| Latencia | 3,71 ms (270 FPS) a 960 px, TensorRT bf16, batch 1, RTX 4070 SUPER, red sola (sin NMS) |

Comparativa del "model zoo" del propio autor (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLO26m** | **61,55** | **35,88** | **77,04** | **56,05** | **3,71** |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Desglose por clase de YOLO26m (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 73,33 | 39,11 |
| rider | 54,43 | 29,24 |
| car | 84,51 | 53,05 |
| truck | 70,88 | 52,35 |
| bus | 70,14 | 54,7 |
| train | 1,57 | 0,98 |
| motor | 53,35 | 27,45 |
| bike | 56,29 | 29,72 |
| traffic light | 73,19 | 29,53 |
| traffic sign | 77,77 | 42,69 |

Notas: la evaluacion de precision se hizo en PyTorch, no en el motor bf16; las latencias de YOLOv8, YOLOv9 y YOLO11 no incluyen NMS; RF-DETR se evaluo a 576 px (no a 960 px); el guion indica que no se midio.

## Requisitos de hardware

- **VRAM de inferencia:** no se detalla en la ficha. Para 21,9 M de parametros en un detector CNN a 960 px, la inferencia en bf16 suele requerir del orden de pocos GBs, pero el dato concreto no esta en la informacion disponible.
- **GPU recomendadas:** la latencia oficial se midio en RTX 4070 SUPER con TensorRT bf16 (3,71 ms por imagen, 270 FPS). El autor no reporta datos para A100, H100 u otras.
- **GPU de consumo:** por tamano (21,9 M de parametros, 0,1 GB de repo) y por el benchmark en RTX 4070 SUPER, cabe en GPUs consumer de gama media-alta. No hay datos de rendimiento para RTX 4090, RTX 3090 ni modelos inferiores.
- **Despliegue:** la model card usa la libreria `ultralytics` con `YOLO(hf_hub_download(..., "best.pt"))`. No se detallan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector CNN); si se reporta uso de TensorRT bf16 para la medida de latencia. El modelo no necesita NMS (nota del autor).
- **Latencia y throughput:** 3,71 ms por imagen / 270 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, a 960 px, red sola. Otras GPUs y cuantizaciones no tienen datos.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo (detectores BDD100K, misma receta, mismos datos, medidos a 960 px salvo RF-DETR a 576 px):

| Modelo | Parametros | Entrada | mAP@50 | mAP@50-95 | Latencia | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| YOLO26m (este) | 21,9 M | 960 px | 61,55 | 35,88 | 3,71 ms | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv10m | no disponible | 960 px | 61,13 | 35,63 | no medida | no disponible | no disponible |
| YOLO11m | no disponible | 960 px | 61,1 | 35,57 | 3,61 ms | no disponible | no disponible |
| YOLOv8m | no disponible | 960 px | 60,89 | 35,47 | 3,87 ms | no disponible | no disponible |
| RF-DETR Nano | no disponible | 576 px | 56,9 | 31,58 | 2,10 ms | no disponible | no disponible |

Todas las variantes comparadas pertenecen al mismo zoo gestionado por el autor y no se dispone de sus especificaciones completas (numero de parametros, licencia o procedencia de pesos) mas alla de los resultados. La latencia de YOLOv8m, YOLOv9t y YOLO11 no incluye NMS; la de YOLO26m es red sola.

## Limitaciones y advertencias

- **Clases muy desbalanceadas:** `car` (55,4% de las cajas), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan el dataset; `rider` (0,4%), `motor` (0,2%) y especialmente `train` (unas 150 cajas en todo el dataset) son muy raras. El resultado de `train` (mAP@50 = 1,57) es practicamente ruido.
- **Objetos pequenos:** la mediana de caja cubre solo el 0,09% del fotograma a 1280x720; las clases mas afectadas (semaforos y senales) dependen fuertemente de la resolucion de entrada.
- **Ambito geografico limitado:** BDD100K cubre escenas de carretera de Estados Unidos; la generalizacion fuera de ese dominio no esta probada.
- **Sin desglose por condiciones:** los resultados son agregados sobre clima, hora del dia y escenarios, sin reportar rendimiento por subgrupo.
- **Solo deteccion 2D:** se descartan las anotaciones de carril y de zona transitable de BDD100K.
- **No comparable con el leaderboard oficial:** el set "test" usado es esencialmente la validacion oficial (10.000 imagenes) mas un 15% del train; no corresponde al split de test oficial de BDD100K (cuyas etiquetas no son publicas).
- **Etiquetas de 2018:** las anotaciones corresponden a la version original de 2018, no a la publicacion de 2020, y provienen de un espejo de Kaggle de dos saltos; el autor advierte que no localizo una version posterior de etiquetas.
- **Licencia AGPL-3.0 para el modelo, con implicaciones de copyleft:** el uso comercial en productos derivados requiere cumplir AGPL (apertura del codigo que lo use en red) y, ademas, la licencia de los datos BDD100K permite redistribucion solo con fines educativos, de investigacion y no lucrativos con aviso; el uso comercial de los datos requiere permiso separado de UC Berkeley (Office of Technology Licensing).
- **Metricas no verificadas:** los valores de benchmark tienen `verified: false` en el model-index; precision/recall se midieron en PyTorch, no en el motor bf16 sobre el que se midio la latencia.
- **Riesgo de alucinacion:** no aplica en el sentido linguistico, pero la precision por clase (77% global, pero muy baja por ejemplo en `motor` y `train`) implica falsos positivos y falsos negativos en supervisiones automaticas.
- **Sin informacion de cuantizacion ni de soporte en plataformas embarcadas:** no hay datos de INT8 o despliegue en movil/edge.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26m
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Modelo base YOLO26 de Ultralytics: https://huggingface.co/Ultralytics/YOLO26
- Articulo referenciado en tags (arxiv:2606.03748): https://arxiv.org/abs/2606.03748
- Recursos de demo dentro del repo: https://huggingface.co/dronefreak/bdd100k-yolo26m/tree/main/assets
