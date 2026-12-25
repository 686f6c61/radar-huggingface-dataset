# dronefreak/rdd2022-yolov8n

## Resumen

rdd2022-yolov8n es un modelo de deteccion de objetos obtenido por ajuste fino (fine-tuning) de YOLOv8n de Ultralytics sobre el conjunto de datos RDD2022 de danos en la carretera. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion que permite comparar de forma homogenea varios detectores sobre el mismo split. El modelo resuelve la localizacion y clasificacion de cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta en piel de cocodrilo y bache.

Se trata de una red convolucional de deteccion de una sola etapa con 3.022.028 parametros (aproximadamente 3,2 M), el menor de la familia YOLOv8. Su interes practico reside en el equilibrio entre coste computacional y precision: con 8,7 GFLOPs a 640 px y una latencia de red de 0,44 ms en TensorRT bf16 sobre una RTX 4070 SUPER, alcanza 58,8 de mAP@50 y 32,05 de mAP@50-95 en el split de test, lo que lo hace desplegable en dispositivos de borde o en vehiculos para inventario de infraestructura viaria.

El modelo forma parte de un zoo mas amplio (RF-DETR Nano/Small/Medium, YOLOv8s/m, YOLO26s/m) entrenado con la misma receta, lo que facilita la seleccion segun el presupuesto de latencia y precision. La licencia es AGPL-3.0 y los pesos estan en formato safetensors y PyTorch (.pt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector convolucional de una etapa, Ultralytics) |
| Parametros totales | 3.022.028 (aproximadamente 3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; latencia declarada con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (.pt, archivo `best.pt`) |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8n de Ultralytics, un detector de objetos de una sola etapa basado en red convolucional con cabezal de prediccion sin anclas (anchor-free). El modelo base es Ultralytics/YOLOv8 y se ha ajustado en la tarea de deteccion sobre el dataset dronefreak/RDD2022. Los metadatos del Hub indican 3.022.028 parametros de pesos completos y el autor declara 8,7 GFLOPs a 640 px.

El entrenamiento se realizo durante 50 epocas con paciencia de early stopping de 10, batch 32, resolucion de entrada de 640 px, optimizador Adam con tasa de aprendizaje 0,001 y semilla 0. El split utilizado es 70/15/15 sobre las imagenes con etiquetas publicas, fusionadas entre paises; la evaluacion se hizo con `val` de Ultralytics a confianza 0,001 e IoU 0,7 en PyTorch, no sobre el motor bf16. La taxonomia se reduce a cuatro clases: longitudinal_crack, transverse_crack, alligator_crack y pothole; la quinta categoria "other" de los datos originales (unas 6.500 cajas con grietas en bloque, reparaciones y codigos especificos de pais) se descarto, por lo que esos tipos no se detectan.

## Capacidades

- Deteccion de objetos de cuatro clases de deterioro viario: grieta longitudinal, grieta transversal, grieta en piel de cocodrilo y bache.
- Prediccion de cajas delimitadoras con puntuacion de confianza por instancia en imagenes de carretera a 640 px.
- Inferencia muy rapida en GPU (0,44 ms por imagen de red en TensorRT bf16, aproximadamente 2271 FPS sin contar NMS).
- Procesamiento de imagenes procedentes de distintos dispositivos de captura: smartphone, camara de salpicadero y dron, segun la composicion del dataset.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision sin componente linguistico).
- No dispone de modo de razonamiento ni etiquetas think; su salida es exclusivamente detecciones.

## Casos de uso

- Inventario de estado del pavimento en flotas de inspeccion: procesar lotes de imagenes de camara de salpicadero para generar geopuntos de deterioro de forma automatizada, aprovechando la baja latencia para procesar miles de fotogramas por lote.
- Priorizacion de reparaciones municipales: clasificar y localizar baches y grietas en imagenes de moviles de operarios para dimensionar el trabajo antes de una revision presencial.
- Inspeccion aerea con dron de infraestructura viaria: integrar el modelo en un flujo de captura con dron sobre autovias y detectar deterioro de forma temprana en grandes superficies; la salida de deteccion se cruza con metadatos GPS.
- Conteo y estadistica de danos para investigacion: usar el modelo como detector de referencia en estudios comparativos de deterioro viario entre paises o regiones, aprovechando el split y la receta documentados en DetectionBench.
- Punto de partida (baseline) en proyectos propios: servir como modelo inicial de bajo coste que se reentrena con datos locales antes de escalar a variantes mayores del zoo (YOLOv8s/m o RF-DETR).
- Deteccion en borde o vehiculo con recursos limitados: desplegar el modelo en jetson o portatil con GPU de consumo para preavisos en tiempo real de tramos deteriorados, gracias a sus 3,2 M de parametros y 8,7 GFLOPs.
- Filtrado previo de imagenes sin dano: reducir el volumen de datos que llega a revision humana, dado que un tercio de las imagenes son carretera limpia y el modelo ha sido entrenado con ese tipo de negativos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (640 px, `val` de Ultralytics con confianza 0,001 e IoU 0,7; precision y recall a la mejor F1). Todos los valores estan marcados como no verificados (verified: false) en el model-index.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 58,8 |
| mAP@50-95 (%) | 32,05 |
| Precision (%) | 62,03 |
| Recall (%) | 56,08 |
| Latencia de red (ms) | 0,44 (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) |
| FPS declarados | 2271 (network only) |
| FLOPs | 8,7B a 640 px |

Resultados por clase en el mismo split:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 52,74 | 28,56 |
| transverse_crack | 50,57 | 24,24 |
| alligator_crack | 61,13 | 31,92 |
| pothole | 70,76 | 43,48 |

Nota: el autor advierte que las puntuaciones no son comparables con el leaderboard oficial de CRDDC2022 (el test set del reto no tiene etiquetas publicas) y solo son comparables entre los modelos del zoo de su model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 3,2 M de parametros el modelo es muy pequeno y, en FP32, los pesos ocupan aproximadamente 12 MB, por lo que la memoria requerida es dominada por las activaciones de la imagen y el batch.
- GPU recomendadas: el autor mide latencia en TensorRT bf16 sobre una RTX 4070 SUPER; no se indican requisitos minimos.
- Cabe en GPU de consumo: si, por su tamano (3,2 M de parametros); no se detalla una lista concreta de modelos verificados.
- Opciones de despliegue: Ultralytics (PyTorch) para inferencia desde Python; exportacion a TensorRT (bf16 es el formato medido); no se menciona en la model card compatibilidad probada con vLLM, llama.cpp, Ollama o TGI, que no aplican a deteccion de objetos YOLO.
- Latencia y throughput: 0,44 ms por imagen (aproximadamente 2271 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS.

## Comparativa con modelos similares

Modelos del mismo zoo RDD2022, con la misma receta DetectionBench y el mismo split de test. Latencia medida en TensorRT bf16 (batch 1, RTX 4070 SUPER, solo red); YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| **YOLOv8n** | **58,80** | **32,05** | **62,03** | **56,08** | **0,44** |

YOLOv8n es la variante mas rapida (0,44 ms frente a 0,79 ms de YOLOv8s y 2,22 ms de RF-DETR Medium) a cambio de entre 2 y 6 puntos de mAP@50 respecto a los modelos mayores. Las especificaciones detalladas (parametros, contexto, licencias) de estos modelos comparables no se recogen en la informacion proporcionada aparte de los resultados de la tabla; todos ellos comparten, segun el autor, la misma receta y evaluacion.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de CRDDC2022: el test set del reto carece de etiquetas publicas y el split de test usado es una particion retenida del 15 % (70/15/15) de las imagenes etiquetadas publicamente, fusionada entre paises. Las cifras solo son comparables con los modelos del zoo del autor.
- Desequilibrio de clases: longitudinal_crack es la clase mas frecuente (44,0 %) y pothole (18,1 %) y alligator_crack (17,9 %) son las mas raras, lo que se refleja en una precision desigual por clase (mAP@50-95 de 43,48 en pothole frente a 24,24 en transverse_crack).
- Taxonomia reducida a cuatro clases: se descarto la categoria "other" del dataset original (unas 6.500 cajas con grietas en bloque, reparaciones y codigos especificos de pais), por lo que esos tipos de dano no se detectan.
- Objetivos finos y dispersos: alrededor de un tercio de las imagenes no contiene dano de la taxonomia, con una media de 1,5 cajas por imagen; las grietas son estructuras finas que se pierden facilmente cuando imagenes grandes (algunas de mas de 4000 px de ancho) se reescalan a la entrada de 640 px.
- Mezcla irregular de paises y dispositivos: las imagenes provienen de seis paises y de varios sistemas de captura (smartphone, camara de salpicadero, dron) en proporciones muy distintas; el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones no vistas o a convenciones de dano distintas no esta validada.
- Riesgo de falsos positivos y omisiones en condiciones de iluminacion, pavimento humedo o texturas parecidas a fisuras; el author no reporta tasas de error fuera del conjunto de evaluacion.
- Precision y recall se reportan a la mejor F1, no a un umbral de confianza fijo; en produccion habra que recalibrar el umbral segun el coste de cada error.
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de compartir codigo fuente en servicios en red; no es una licencia permisiva para uso comercial cerrado. Los datos RDD2022 se publican bajo CC BY-SA 4.0, con obligaciones de atribucion y share-alike.
- La latencia declarada excluye NMS y se midio en TensorRT bf16, pero la exactitud se midio en PyTorch, no sobre el motor bf16; puede haber una pequena variacion de precision al desplegar en ese formato.
- No dispone de capacidades de texto, razonamiento ni agentes; solo debe usarse como detector de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8n
- Dataset RDD2022 en Hugging Face: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
