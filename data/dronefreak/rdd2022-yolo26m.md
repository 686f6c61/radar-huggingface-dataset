# dronefreak/rdd2022-yolo26m

## Resumen
`dronefreak/rdd2022-yolo26m` es un modelo de deteccion de objetos derivado de Ultralytics YOLO26m y ajustado (fine-tuning) sobre el conjunto de datos RDD2022 de danos en la carretera. Lo publica el usuario `dronefreak` en Hugging Face y forma parte de una coleccion ("model zoo") de modelos de deteccion de danos viales evaluados con la receta y el arnes de evaluacion de DetectionBench.

El modelo resuelve un problema concreto de vision por computador aplicada a infraestructura: localizar cuatro tipos de deterioro del firme (grieta longitudinal, grieta transversal, grieta de cocodrilo y bache) en imagenes de carretera. Tiene 21,8 millones de parametros y un coste de calculo de 75,4 GFLOPs a 640 px, lo que lo situa en el rango de modelos en tiempo real desplegables en GPU de consumo.

Su relevancia radica en que proporciona pesos listos para usar con la libreria `ultralytics`, con metricas publicadas sobre un split de test reservado y comparativa directa con YOLOv8m, YOLOv8s, YOLO26s y la familia RF-DETR (Nano, Small y Medium). La licencia es AGPL-3.0, un punto critico para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de Ultralytics; pesos base Ultralytics/YOLO26) |
| Parametros totales | 21.835.248 (21,9 M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: modelo de vision, entrada de imagen a 640 px |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la model card reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision; no hay datos de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub) y `best.pt` de Ultralytics/PyTorch segun el ejemplo de uso |

Datos adicionales del repo: coste de 75,4 GFLOPs a 640 px, tamano del repositorio de 0,1 GB, libreria `ultralytics`, pipeline `object-detection`, 438 descargas y 0 likes en el momento de la consulta. Creado el 2026-09-20 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Ultralytics YOLO26, un detector de objetos de la familia YOLO orientado a inferencia en tiempo real. No se proporciona en la informacion disponible el detalle interno de sus bloques, funciones de perdida ni innovaciones concretas de YOLO26 mas alla de la referencia al articulo arXiv:2606.03748 ("Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models"). Tampoco se indica si el entrenamiento incluyo tecnicas como RLHF o DPO, que en cualquier caso no aplican a un detector de imagenes.

El ajuste fino se realizo sobre el dataset RDD2022 (referencia arXiv:2209.08538), con una receta de 50 epocas, paciencia de 10, batch 16, resolucion de 640 px, optimizador Adam con learning rate 0,001 y semilla 0. La taxonomia es de cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`. El bucket original "other" del dataset se elimino para alinearse con las cuatro clases que puntua el reto CRDDC2022.

Los datos se dividen en un split 70/15/15 sobre las imagenes con etiquetas publicas, fusionadas entre paises. El reparto de clases es desequilibrado: `longitudinal_crack` supone el 44,0% de las anotaciones, frente al 18,1% de `pothole` y el 17,9% de `alligator_crack`. La card indica aproximadamente un tercio de imagenes sin dano dentro de la taxonomia, con una media de 1,5 cajas por imagen y algunas imagenes de origen de mas de 4000 px de ancho, reescaladas a la entrada del modelo.

## Capacidades
- Deteccion de objetos en imagenes de carretera en cuatro clases de dano del firme: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia en tiempo real: 1,73 ms por imagen (578 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS).
- Integracion directa con la libreria `ultralytics` mediante `YOLO(hf_hub_download(...))` y `model.predict(..., conf=0.25)`.
- Salida estandar de Ultralytics: cajas, clases y puntuaciones de confianza, con matriz de confusion normalizada publicada.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling; es exclusivamente un detector de imagenes.
- No hay informacion sobre soporte multilingue ni sobre modo "thinking": no aplica.

## Casos de uso
- Inspeccion automatizada de carreteras con camara a bordo: el modelo procesa fotogramas a 640 px y detecta baches y grietas en tiempo real; con 1,73 ms por inferencia en RTX 4070 SUPER es viable procesar video a 30 FPS o mas sin cuello de botella de red.
- Analisis de imagenes de dron para mantenimiento vial: la taxonomia incluye cuatro tipos de deterioro del firme y la card menciona capturas con dron entre los origenes de RDD2022, por lo que encaja en pipelines de inspeccion aerea de tramos de carretera.
- Priorizacion de reparaciones municipales: agregando las detecciones por clase y ubicacion se pueden ordenar tramos por severidad; el rendimiento por clase publicado (`pothole` con 73,94 mAP@50 frente a `transverse_crack` con 53,1) permite ponderar la criticidad de cada tipo de dano.
- Integracion en sistemas de mapas de infraestructura: el modelo genera cajas y etiquetas que se pueden geoetiquetar y volcar a bases de datos de activos viales, usando la API de Ultralytics sobre lotes de imagenes.
- Evaluacion comparativa de detectores en investigacion: la card publica una tabla de rendimiento frente a RF-DETR y YOLOv8, lo que convierte estos pesos en una linea base reproducible para estudiar danos viales con un split de test reservado.
- Prototipos de conduccion autonoma o ADAS: la deteccion de baches y grietas puede alimentar modulos de alerta y ajuste de suspension o trayectoria, aunque la limitacion de taxonomia (solo cuatro clases) y la licencia AGPL-3.0 restringen su uso en producto.
- Auditoria de calidad de la via tras obras: al estar entrenado sobre imagenes de seis paises y varios dispositivos de captura, sirve para pruebas iniciales de deteccion de deterioro en tramos recien pavimentados, siempre que se valide localmente el sesgo por pais.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test a 640 px, evaluacion `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall al mejor F1:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 61,24 |
| mAP@50-95 (%) | 33,38 |
| Precision (%) | 63,7 |
| Recall (%) | 57,27 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| `longitudinal_crack` | 56,38 | 30,43 |
| `transverse_crack` | 53,1 | 25,71 |
| `alligator_crack` | 61,55 | 32,2 |
| `pothole` | 73,94 | 45,18 |

Comparativa del "model zoo" de la card (test split, misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 | 0,85 |
| **YOLO26m** | **61,24** | **33,38** | **63,7** | **57,27** | **1,73** |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

Nota de la card: la latencia se midio con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red (sin NMS); los YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px; la exactitud se midio en PyTorch, no sobre el motor bf16. Las metricas estan marcadas como no verificadas (`verified: false`) en el model-index.

## Requisitos de hardware
- VRAM estimada: no disponible en la informacion proporcionada. Con 21,9 M de parametros, el peso de los pesos en FP16 ronda los 44 MB (0,1 GB de repo), pero no se publica una cifra de VRAM de inferencia.
- GPU de referencia usada por el autor: RTX 4070 SUPER, donde la latencia de red es de 1,73 ms (578 FPS) con TensorRT bf16, batch 1.
- Encaje en GPU de consumo: el tamano del modelo (0,1 GB de repositorio) y la latencia reportada en una RTX 4070 SUPER indican que es desplegable en tarjetas consumer de gama media; no hay mediciones publicadas para otras GPU concretas.
- Opciones de despliegue: la model card muestra el flujo con `ultralytics` y `huggingface_hub`; tambien se reporta exportacion a TensorRT bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Throughput: 578 FPS en RTX 4070 SUPER (TensorRT bf16, batch 1, sin NMS). No se indica latencia en PyTorch ni en CPU.

## Comparativa con modelos similares
Comparativa con alternativas de la misma tarea y dataset, segun los datos de la propia model card:

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | 640 px | 61,24 | 33,38 | AGPL-3.0 | Hugging Face (dronefreak/rdd2022-yolo26m) |
| YOLO26s | No disponible | 640 px | 61,27 | 33,3 | No disponible en la informacion | En el model zoo de la card |
| YOLOv8m | No disponible | 640 px | 62,03 | 34,08 | No disponible en la informacion | En el model zoo de la card |
| RF-DETR Medium | No disponible | 576 px | 65,08 | 36,02 | No disponible en la informacion | En el model zoo de la card |

Observaciones: RF-DETR Medium obtiene el mejor mAP@50 y mAP@50-95 de la comparativa, pero con mayor latencia (2,22 ms frente a 1,73 ms). YOLOv8m supera ligeramente a YOLO26m en ambas metricas de mAP con latencia similar (1,93 frente a 1,73 ms). YOLO26s iguala el mAP@50 con menos latencia (0,85 ms), pero la card no detalla su numero de parametros. No hay datos de parametros, licencia ni disponibilidad de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias
- No comparable con el leaderboard oficial de CRDDC2022: el test set del reto no tiene etiquetas publicas, por lo que el split `test` es un 15% reservado de las imagenes con etiquetas publicas (reparto 70/15/15) fusionado entre paises; las puntuaciones solo son comparables entre los modelos del model zoo de la card.
- Taxonomia limitada a cuatro clases: el bucket "other" original (grietas en bloque, reparaciones y codigos especificos de pais, unos 6,5k cajas) se elimino, de modo que esos danos no se detectan.
- Desequilibrio de clases: `longitudinal_crack` concentra el 44,0% de las anotaciones frente al 18,1% de `pothole` y el 17,9% de `alligator_crack`; el rendimiento por clase difiere notablemente (`transverse_crack` 53,1 mAP@50 frente a `pothole` 73,94).
- Objetos dispersos y finos: alrededor de un tercio de las imagenes no contienen danos dentro de la taxonomia, hay una media de 1,5 cajas por imagen y las grietas son estructuras finas que se pierden al reducir fotogramas de mas de 4000 px a la entrada del modelo.
- Mezcla desigual de paises y dispositivos: imagenes de seis paises y varios sistemas de captura (smartphone, camara de salpicadero, dron) en proporciones muy distintas; el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones o convenciones de dano no vistas no se ha probado.
- Licencia AGPL-3.0: impone obligaciones de comparticion de codigo derivado en red; cualquier uso comercial debe revisarse con cuidado.
- Datos con share-alike: las imagenes de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y comparticion que afectan al uso del modelo y de los derivados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede haber falsos positivos y falsos negativos, especialmente en grietas finas y clases minoritarias; la precision reportada es del 63,7% y el recall del 57,27%.
- Metricas no verificadas: el model-index marca los resultados como `verified: false` y la exactitud se midio en PyTorch, no sobre el motor TensorRT bf16 usado para medir latencia.
- Sesgos conocidos: el desequilibrio de paises, dispositivos de captura y clases puede inducir sesgos de deteccion no cuantificados en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26m
- Dataset: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio de evaluacion (DetectionBench): https://github.com/dronefreak/DetectionBench
- Articulo del dataset RDD2022: https://arxiv.org/abs/2209.08538
- Articulo de Ultralytics YOLO26: https://arxiv.org/abs/2606.03748
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
