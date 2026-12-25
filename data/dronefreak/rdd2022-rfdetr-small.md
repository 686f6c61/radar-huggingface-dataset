# dronefreak/rdd2022-rfdetr-small

## Resumen

rdd2022-rfdetr-small es un modelo de deteccion de objetos especializado en danos en la carretera, obtenido por ajuste fino de RF-DETR Small (Roboflow) sobre el conjunto de datos RDD2022. Lo publica el usuario dronefreak en Hugging Face y esta pensado para detectar cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.

El modelo pertenece a una familia de detectores en tiempo real basados en arquitectura transformer (RF-DETR), con 32,1 millones de parametros y una latencia declarada de 1,64 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, lo que equivale a unos 611 FPS. Se evalua a 512 px de resolucion de entrada.

Su relevancia practica radica en que combina precision competitiva (64,71 de mAP@50 y 35,73 de mAP@50-95 en el split de test) con un coste computacional bajo, lo que permite desplegarlo en vehiculos, drones o sistemas de inspeccion de infraestructura con hardware modesto. La licencia Apache 2.0 facilita su uso comercial, aunque los datos de entrenamiento originales estan bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector transformer en tiempo real basado en DINOv2) |
| Parametros totales | 32,1 M (recuento no verificado segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | bf16 (TensorRT); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint_best_total.pth (PyTorch), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Small, un detector de objetos en tiempo real de tipo transformer desarrollado por Roboflow, que combina un backbone preentrenado con DINOv2 y un decoder DETR sin necesidad de NMS posterior (la model card indica explicitamente "no NMS needed"). El ajuste fino se realizo sobre el conjunto RDD2022, que contiene imagenes de carreteras de seis paises capturadas con distintos dispositivos (smartphone, camara de salpicadero y dron).

El entrenamiento se ejecuto durante 50 epocas configuradas, con parada temprana a las 30 (paciencia 10), batch de 6, resolucion de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto se divide 70/15/15 en entrenamiento, validacion y test sobre las imagenes con etiquetado publico. La taxonomia final tiene cuatro clases: longitudinal_crack (44,0 % de las cajas), transverse_crack, alligator_crack (17,9 %) y pothole (18,1 %); la quinta categoria "other" del dataset original (~6.500 cajas) fue descartada para alinearse con las cuatro clases evaluadas por el desafio CRDDC2022. No se documenta uso de RLHF ni DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.
- Inferencia en tiempo real: 1,64 ms por imagen en TensorRT bf16 (611 FPS) sobre RTX 4070 SUPER, solo red.
- Prediccion directa sin NMS posterior (arquitectura DETR).
- API de inferencia sencilla mediante la libreria rfdetr (`model.predict(..., threshold=0.25)`).
- No soporta generacion de texto, razonamiento linguistico, codigo, tool calling, agentes ni capacidades multilingues.
- Capacidad especial: salida de cajas delimitadoras y puntuaciones de confianza por clase para las cuatro categorias de dano.

## Casos de uso

- Inspeccion automatizada de carreteras con vehiculos equipados con camara: procesar fotogramas en tiempo real para marcar grietas y baches sobre un mapa SIG, aprovechando la latencia de 1,64 ms que permite procesar flujos de video de alta tasa de cuadros.
- Monitorizacion aerea con drones: detectar danos en pavimento desde imagenes aereas; la entrada a 512 px y el bajo coste computacional permiten ejecutar el modelo a bordo o en servidores modestos.
- Priorizacion de mantenimiento municipal: clasificar imagenes de inspeccion y generar listados de tramos con baches (mAP@50 de 74,86) para planificar reparaciones.
- Sistemas ADAS y conduccion autonoma: integracion como modulo de percepcion de deterioro del firme en vehiculos, con inferencia en GPU de consumo.
- Investigacion sobre RDD2022: modelo de referencia rapido para comparar recetas de ajuste fino (DetectionBench) dentro de la misma taxonomia de cuatro clases.
- Clasificacion de calidad de firmes en pipelines de analisis de imagenes masivas: procesar lotes de imagenes de varias fuentes (smartphone, salpicadero, dron) para inventariar el estado de la red viaria.
- Prototipado de servicios de inspeccion ciudadana: recibir imagenes de usuarios y devolver detecciones de baches y grietas con puntuacion de confianza, usando `threshold=0.25` como umbral por defecto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (512 px, Supervision mAP):

| Metrica | Valor |
|---|---|
| mAP@50 | 64,71 |
| mAP@50-95 | 35,73 |
| Precision (mejor F1, IoU 0.5) | 65,69 |
| Recall (mejor F1, IoU 0.5) | 59,41 |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) | 1,64 ms (611 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 58,38 | 30,83 |
| transverse_crack | 58,96 | 29,61 |
| alligator_crack | 66,66 | 35,23 |
| pothole | 74,86 | 47,24 |

Comparativa del Model Zoo del autor (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| **RF-DETR Small** | **64,71** | **35,73** | **65,69** | **59,41** | **1,64** |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Notas: las latencias son en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La latencia de YOLOv8 no incluye NMS. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 32,1 M de parametros y entrada a 512 px el modelo es ligero, pero no se declara una cifra de VRAM.
- GPU recomendada segun el autor: RTX 4070 SUPER para la latencia declarada de 1,64 ms.
- Cabe en GPU de consumo: no hay una lista explicita, pero el modelo esta disenado para inferencia en tiempo real con TensorRT bf16 en GPU de gama media.
- Opciones de despliegue: libreria rfdetr (PyTorch) y TensorRT bf16; no se documentan vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- Latencia y throughput declarados: 1,64 ms por imagen, 611 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red).

## Comparativa con modelos similares

Comparativa dentro del mismo conjunto RDD2022 y la misma receta (datos del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---|---|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 64,71 | 35,73 | 1,64 | Apache 2.0 |
| RF-DETR Medium | no disponible | 65,08 | 36,02 | 2,22 | no disponible |
| RF-DETR Nano | no disponible | 60,85 | 33,22 | 1,21 | no disponible |
| YOLOv8m | no disponible | 62,03 | 34,08 | 1,93 | no disponible |
| YOLOv8s | no disponible | 61,45 | 33,53 | 0,79 | no disponible |

RF-DETR Small se situa por encima de las variantes YOLOv8 y YOLO26 en mAP y a menos de un punto de mAP@50 de RF-DETR Medium, con latencia inferior a este ultimo. Las comparaciones solo son validas entre los modelos listados en el Model Zoo del autor.

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el split de test es un 15 % reservado de las imagenes con etiquetas publicas (division 70/15/15) fusionando paises.
- Solo cuatro clases: la categoria "other" del dataset original (grietas en bloque, reparaciones y codigos por pais, unas 6.500 cajas) se elimino, por lo que esos danos no se detectan.
- Desbalance de clases: longitudinal_crack supone el 44,0 % de las cajas frente al 17,9 % de alligator_crack y el 18,1 % de pothole; la precision por clase difiere notablemente.
- Objetivos finos y dispersos: aproximadamente un tercio de las imagenes no contiene dano dentro de la taxonomia, con 1,5 cajas por imagen de media; las grietas finas se pierden con facilidad al reducir imagenes de mas de 4000 px a la resolucion de entrada.
- Mezcla desigual de paises y dispositivos de captura (smartphone, camara de salpicadero, dron); la generalizacion a regiones o convenciones de dano no vistas no esta probada.
- Los datos RDD2022 estan bajo CC BY-SA 4.0 (share-alike): conviene revisar atribucion y terminos del dataset para uso derivado.
- Riesgo de falsos negativos en grietas longitudinales y transversales, que son las clases con menor mAP (~58 en mAP@50).
- No hay datos sobre sesgos por paises, condiciones de iluminacion o tipo de asfalto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-small
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
