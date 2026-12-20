# dronefreak/rdd2022-yolo26m

## Resumen

`dronefreak/rdd2022-yolo26m` es un modelo de deteccion de objetos YOLO26m (familia Ultralytics YOLO26) ajustado mediante fine-tuning sobre el dataset RDD2022 de danos en carreteras. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion para comparar detectores sobre el mismo conjunto de datos. El modelo detecta cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.

El modelo parte de Ultralytics/YOLO26 y se entrena durante 50 epocas a 640 px con Adam (lr 0.001), batch 16 y paciencia de 10. Cuenta con 21,8 millones de parametros y 75,4 GFLOPs a 640 px, lo que lo situa en el rango medio de la familia YOLO. Su relevancia practica reside en que ofrece un punto de partida listo para usar en inspeccion de carreteras, mantenimiento predictivo de infraestructura y sistemas de conduccion autonoma, con metricas publicadas y comparables frente a otros detectores del mismo zoo (YOLOv8, RF-DETR y variantes de YOLO26).

La licencia AGPL-3.0 y el origen share-alike de los datos (CC BY-SA 4.0) condicionan su uso comercial, un aspecto clave a evaluar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 21.835.248 (21,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Tarea | object-detection (deteccion de objetos) |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLO26 |
| Dataset de entrenamiento | dronefreak/RDD2022 (RDD2022 Road Damage) |
| FLOPs | 75,4 GFLOPs a 640 px |
| Clases | 4: longitudinal_crack, transverse_crack, alligator_crack, pothole |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26 de Ultralytics, en su variante de tamano medio (sufijo `m`). La arquitectura sigue el paradigma YOLO: backbone convolucional de extraccion de caracteristicas, cuello de agregacion multi-escala y cabeza de deteccion que predice cajas y clases en una sola pasada. No se trata de un transformer ni de un modelo MoE; es una red puramente de vision orientada a inferencia en tiempo real.

El ajuste fino se realizo sobre el dataset RDD2022 con la receta de DetectionBench: 50 epocas, paciencia de 10, batch 16, resolucion de entrada 640 px, optimizador Adam con learning rate 0.001 y semilla 0. El conjunto de datos se dividio en 70/15/15 (entrenamiento/validacion/test) sobre las imagenes con etiquetas publicas, agregando imagenes de seis paises. La taxonomia se redujo a cuatro clases, descartando la quinta categoria "other" (grietas en bloque, reparaciones y codigos especificos de pais, unas 6.500 cajas). No se documentan tecnicas como RLHF, DPO ni decodificacion especulativa, al no ser aplicables a un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes de carreteras con cuatro clases de dano: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.
- Inferencia en tiempo real gracias a la arquitectura YOLO de una etapa y al tamano medio del modelo (21,9 M de parametros, 75,4 GFLOPs a 640 px).
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`) y carga de pesos desde Hugging Face mediante `hf_hub_download`.
- Salida con cajas delimitadoras, clases y puntuaciones de confianza; soporta umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card).
- Evaluacion reproducible con el comando `val` de Ultralytics (conf 0.001, IoU 0.7) sobre el split de test.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de lenguaje natural: es exclusivamente un modelo de vision.
- No se documentan capacidades multimodales (audio, video nativo) ni modos especiales de razonamiento.

## Casos de uso

- Inspeccion automatizada de carreteras: el modelo se aplica sobre imagenes capturadas por vehiculos equipados con camaras o por drones para localizar grietas y baches, sustituyendo la revision manual de miles de fotogramas. Su tamano contenido permite procesar lotes grandes en GPU de gama media.
- Mantenimiento predictivo de infraestructura: integrado en un pipeline que recorre imagenes historicas de una misma via, el detector permite cuantificar la evolucion del deterioro (densidad de grietas y baches por tramo) y priorizar reparaciones.
- Sistemas de conduccion autonoma y ADAS: como modulo de percepcion que detecta baches y grietas en el firme para ajustar la velocidad o la trayectoria; la arquitectura YOLO de una etapa facilita el cumplimiento de requisitos de latencia en tiempo real.
- Analisis de flotas de captura movil: al soportar imagenes de movil, camara de salpicadero y dron, el modelo puede procesar fuentes heterogeneas de un mismo territorio y generar mapas de danos por region.
- Control de calidad en obra y post-obra: verificacion automatica de superficies asfaltadas para detectar defectos tempranos antes de la recepcion de la obra, usando el umbral de confianza ajustable para reducir falsos positivos.
- Investigacion y benchmarking: al compartir receta y evaluacion con el resto del zoo de DetectionBench, sirve como linea base reproducible para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre RDD2022.
- Inventario de activos viarios: combinando las detecciones con metadatos GPS de las imagenes, se puede construir un inventario georreferenciado de puntos de dano para planificacion de presupuestos de conservacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (640 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall al mejor F1). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| mAP@50 | 61,24 % |
| mAP@50-95 | 33,38 % |
| Precision | 63,7 % |
| Recall | 57,27 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 56,38 | 30,43 |
| transverse_crack | 53,1 | 25,71 |
| alligator_crack | 61,55 | 32,2 |
| pothole | 73,94 | 45,18 |

Comparativa dentro del zoo RDD2022 del autor (mismo split de test y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 |
| **YOLO26m (este modelo)** | **61,24** | **33,38** | **63,7** | **57,27** |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 21,9 M de parametros en precision FP32 los pesos ocupan aproximadamente 87 MB; en FP16 alrededor de 44 MB. La memoria real depende del tamano de lote y de la resolucion de entrada (640 px por defecto).
- GPU recomendadas: no se especifican en la model card. Por el tamano del modelo (75,4 GFLOPs a 640 px), es adecuado para GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y para GPU de datacenter como A100 o H100 en despliegues de alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM para inferencia a 640 px, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: libreria Ultralytics (PyTorch), carga de pesos via `huggingface_hub` (`hf_hub_download`), y en general los formatos de exportacion de Ultralytics (ONNX, TensorRT, etc., no documentados en la ficha). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | 61,24 | 33,38 | AGPL-3.0 | Hugging Face (dronefreak/rdd2022-yolo26m) |
| YOLO26s | no disponible | 61,27 | 33,3 | no disponible | Zoo DetectionBench del autor |
| YOLOv8m | no disponible | 62,03 | 34,08 | no disponible | Zoo DetectionBench del autor |
| YOLOv8s | no disponible | 61,45 | 33,53 | no disponible | Zoo DetectionBench del autor |
| RF-DETR Medium | no disponible | 65,08 | 36,02 | no disponible | Zoo DetectionBench del autor |
| RF-DETR Small | no disponible | 64,71 | 35,73 | no disponible | Zoo DetectionBench del autor |
| RF-DETR Nano | no disponible | 60,85 | 33,22 | no disponible | Zoo DetectionBench del autor |
| YOLOv8n | no disponible | 58,8 | 32,05 | no disponible | Zoo DetectionBench del autor |

En el zoo del autor, RF-DETR Medium y RF-DETR Small superan a YOLO26m en mAP@50 (65,08 y 64,71 frente a 61,24), mientras que YOLOv8m queda ligeramente por encima (62,03). YOLO26m supera a YOLO26s, YOLOv8s, RF-DETR Nano y YOLOv8n en mAP@50, aunque las diferencias con YOLO26s y YOLOv8s son minimas. Las metricas de precision y recall siguen convenciones de mejor F1 propias de cada framework, por lo que no son estrictamente comparables entre familias.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset presenta desequilibrio de clases. `longitudinal_crack` es la clase mas frecuente (44,0 %), mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; el rendimiento por clase varia notablemente (pothole mAP@50 73,94 frente a transverse_crack 53,1).
- Mezcla desigual de paises y configuraciones de captura: las imagenes provienen de seis paises y de setups muy distintos (movil, camara de salpicadero, dron), por lo que el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones o convenciones de dano no vistas no esta probada.
- Riesgo de alucinacion / falsos positivos: no se reportan tasas de falsos positivos especificas, pero al ser un detector de objetos existe riesgo de detecciones espurias, especialmente en imagenes sin dano (aproximadamente un tercio de las imagenes no contienen dano dentro de la taxonomia).
- Limitaciones de contexto y resolucion: los objetivos son estructuras finas y dispersas (1,5 cajas por imagen de media); las grietas se pierden facilmente al reducir imagenes grandes (algunas de mas de 4000 px de ancho) a la entrada del modelo (640 px).
- Cobertura de clases limitada: solo cuatro clases. La categoria "other" del dataset original (grietas en bloque, reparaciones y codigos por pais, unas 6.500 cajas) fue descartada, por lo que esos tipos de dano no se detectan.
- Restricciones de licencia: el modelo se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft en uso comercial y de red. Ademas, las imagenes de RDD2022 son CC BY-SA 4.0 (share-alike), con requisitos de atribucion y comparticion.
- Comparabilidad de metricas: los resultados no son comparables con el leaderboard oficial de CRDDC2022, ya que el split de test aqui es una particion retenida del 15 % de las imagenes con etiquetas publicas, no el conjunto de test oficial (sin etiquetas publicas). Las puntuaciones solo son comparables entre los modelos del zoo de la model card.
- Caveat para produccion: las metricas declaradas no estan verificadas de forma independiente (`verified: false`). Conviene validar el modelo sobre imagenes propias de la region y del tipo de camara antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26m
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper Ultralytics YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
