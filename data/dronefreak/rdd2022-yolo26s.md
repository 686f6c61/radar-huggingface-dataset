# dronefreak/rdd2022-yolo26s

## Resumen

`dronefreak/rdd2022-yolo26s` es un modelo de deteccion de objetos derivado de Ultralytics YOLO26 en su variante small, afinado para detectar daños en la carretera (grietas longitudinales, transversales, grietas tipo piel de cocodrilo y baches) sobre el dataset RDD2022. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que permite comparar distintas familias de detectores sobre el mismo split.

El modelo cuenta con 9.988.944 parametros (aproximadamente 10,0 M) y un coste de 22,8 GFLOPs a 640 px, lo que lo situa en la gama ligera de detectores en tiempo real. Se distribuye en formato PyTorch (`.pt`, con pesos en safetensors en el Hub) y se usa a traves de la libreria `ultralytics`, con un flujo de inferencia de una sola llamada.

Su relevancia practica radica en que ofrece un punto de partida listo para usar en tareas de inspeccion de infraestructura viaria, con metricas publicadas sobre un split de test retenido del 15 % del dataset etiquetado publicamente. La licencia AGPL-3.0 y la taxonomia de cuatro clases son restricciones importantes a tener en cuenta antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos en tiempo real de una etapa |
| Parametros totales | 9.988.944 (aproximadamente 10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors en el Hub |
| Coste computacional | 22,8 GFLOPs a 640 px |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de entrenamiento | dronefreak/RDD2022 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics YOLO26 small, un detector de una etapa orientado a inferencia en tiempo real. La informacion disponible no detalla la arquitectura interna concreta de YOLO26 (backbone, neck y cabeza), pero si indica que el modelo base es `Ultralytics/YOLO26` y que el afinado se ha realizado con la receta de DetectionBench, comun a todos los modelos del zoo publicado por el autor.

El entrenamiento se realizo durante 50 epocas con paciencia de 10, batch de 16, resolucion de 640 px, optimizador Adam con learning rate 0,001 y semilla 0. El dataset RDD2022 se dividio en 70/15/15 (entrenamiento/validacion/test) y se fusiono entre paises. La evaluacion se hace con `val` de Ultralytics a 640 px, confianza 0,001 e IoU 0,7, y la precision y el recall se reportan en la confianza de mejor F1.

## Capacidades

- Deteccion de objetos en imagenes de carretera en cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia en tiempo real con un coste de 22,8 GFLOPs a 640 px y 10,0 M de parametros.
- Integracion directa con la API de Ultralytics (`model.predict`), con visualizacion de resultados incluida.
- Funciona sobre imagenes de distintos dispositivos de captura (smartphone, camara de salpicadero y dron), segun la composicion del dataset.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.
- No dispone de modo de pensamiento ni de capacidades de audio.

## Casos de uso

- Inspeccion automatizada de carreteras: el modelo puede procesar imagenes capturadas por vehiculos de inspeccion o drones y localizar grietas y baches con cajas delimitadoras, gracias a su coste de 22,8 GFLOPs que permite procesar frames en tiempo real en GPU de gama media.
- Mantenimiento predictivo de infraestructura viaria: integrado en un pipeline que recorre imagenes historicas de una via, permite cuantificar la evolucion de la degradacion (numero y area de baches y grietas) a lo largo del tiempo.
- Sistemas de alerta para flotas: montado en vehiculos con camara de salpicadero, detecta baches y grietas en la calzada para avisar al conductor o registrar incidencias en un mapa.
- Analisis de imagenes de dron: al haber sido entrenado con datos de dron entre otros, puede usarse para inspeccion aerea de tramos viarios y priorizar reparaciones por tramo.
- Etiquetado asistido y control de calidad: el modelo puede pre-anotar imagenes de nuevas carreteras para acelerar el etiquetado manual, aunque su recall del 57,13 % exige revision humana.
- Prototipado de investigacion en deteccion de daños: al compartir receta y split con el resto del zoo de DetectionBench, sirve como linea base reproducible para comparar arquitecturas (YOLOv8, RF-DETR, YOLO26) sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split de test, 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en la confianza de mejor F1). No verificados.

| Metrica | Valor |
|---|---|
| mAP@50 (test split) | 61,27 % |
| mAP@50-95 (test split) | 33,30 % |
| Precision (test split) | 64,42 % |
| Recall (test split) | 57,13 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 54,67 | 29,67 |
| transverse_crack | 53,81 | 25,94 |
| alligator_crack | 62,08 | 32,12 |
| pothole | 74,52 | 45,48 |

Comparativa dentro del zoo del autor (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| **YOLO26s** | **61,27** | **33,30** | **64,42** | **57,13** |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- El modelo tiene 10,0 M de parametros y 22,8 GFLOPs a 640 px, por lo que cabe holgadamente en cualquier GPU de consumo actual.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo es del orden de unos pocos cientos de MB en precision completa, pero no se ha publicado una cifra concreta.
- GPU recomendadas: no se especifican en la informacion disponible; por su coste computacional es adecuado para RTX 3060/4060 o superiores, y tambien para GPUs de datacenter (A100, H100) si se procesan muchos frames en paralelo.
- Despliegue: la model card solo documenta el uso con la libreria `ultralytics` mediante `hf_hub_download` y `YOLO(...).predict(...)`. No se mencionan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (RDD2022, test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s (este modelo) | 10,0 M | No aplica | 61,27 | AGPL-3.0 | Hugging Face, via ultralytics |
| YOLOv8s | No disponible | No aplica | 61,45 | AGPL-3.0 (Ultralytics) | Hugging Face / ultralytics |
| RF-DETR Small | No disponible | No aplica | 64,71 | No disponible | Proyecto RF-DETR |
| RF-DETR Medium | No disponible | No aplica | 65,08 | No disponible | Proyecto RF-DETR |
| YOLOv8n | No disponible | No aplica | 58,80 | AGPL-3.0 (Ultralytics) | Hugging Face / ultralytics |

Las cifras de mAP@50 corresponden al mismo zoo y split del autor, por lo que son directamente comparables entre si. Los parametros y licencias de los modelos alternativos no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de CRDDC2022: el test set oficial no tiene etiquetas publicas, y el `test` empleado aqui es un 15 % retenido del conjunto etiquetado publicamente. Las puntuaciones solo son comparables entre los modelos del zoo del autor.
- Desequilibrio de clases: `longitudinal_crack` (44,0 %) es la clase mas frecuente, mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; el rendimiento por clase difiere de forma notable.
- Taxonomia de solo cuatro clases: se descarto la quinta categoria "other" del dataset original (grietas de bloque, reparaciones y codigos especificos por pais, unos 6,5k cajas), por lo que esos tipos de daño no se detectan.
- Objetivos escasos y finos: aproximadamente un tercio de las imagenes no contienen daño dentro de la taxonomia (carreteras limpias), con 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden facilmente al reducir imagenes grandes (algunas de mas de 4000 px de ancho) a la resolucion de entrada del modelo.
- Mezcla desigual de paises y dispositivos de captura: las imagenes provienen de seis paises y varios sistemas de captura (smartphone, camara de salpicadero, dron) en proporciones muy distintas, por lo que el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones o convenciones de daño no vistas no esta probada.
- Licencia AGPL-3.0: impone obligaciones de compartir codigo fuente en caso de distribucion o uso en red, lo que puede ser restrictivo para uso comercial propietario.
- Los datos de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y share-alike.
- Riesgo de falsos positivos y negativos: con precision del 64,42 % y recall del 57,13 %, no es adecuado para decisiones automaticas sin revision humana.
- No se han publicado datos sobre cuantizacion, latencia ni sesgos especificos mas alla de los derivados del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26s
- Dataset RDD2022 (dronefreak): https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper Ultralytics YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
