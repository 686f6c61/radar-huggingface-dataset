# dronefreak/brackish-yolo11x

## Resumen

Brackish-YOLO11x es un modelo de deteccion de objetos en imagenes submarinas y de agua salobre, desarrollado por el usuario dronefreak como un ajuste fino (finetune) de YOLO11x de Ultralytics sobre el dataset Brackish. Resuelve el problema de la deteccion automatica de fauna marina (cangrejos, peces, medusas, gambas, peces pequenos y estrellas de mar) en videos submarinos con visibilidad variable, un escenario donde los detectores genericos entrenados en imagenes terrestres rinden de forma deficiente.

El modelo parte de la arquitectura YOLO11x de Ultralytics (variante extra-large de la familia YOLO11) con 56.974.210 parametros y un coste computacional de 196,0 GFLOPs a 640 px. Se entrena con el framework DetectionBench del mismo autor, con un recetario estandarizado que permite comparar familias YOLO (YOLOv8, YOLO11, YOLO26) sobre el mismo split de test.

Su relevancia actual radica en que ofrece metricas muy altas en el dominio especifico (mAP@50 de 98,89 % y mAP@50-95 de 86,3 % en el split de test) y un tiempo de inferencia de 4,32 ms (unas 231 FPS) con TensorRT en bf16 sobre una RTX 4070 SUPER, lo que lo hace util para monitorizacion ecologica continua en tiempo real. Es, sin embargo, un modelo de nicho: entrenado con capturas de una unica camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca), por lo que su generalizacion a otros entornos no esta validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector de objetos de una etapa, Ultralytics) |
| Parametros totales | 56.974.210 (57,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada tipica 640 px) |
| Tipos de cuantizacion | No especificados en la informacion disponible; la model card reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt); tamano del repo 0,2 GB |
| Coste computacional | 196,0 GFLOPs a 640 px |
| Libreria y pipeline | ultralytics; pipeline_tag object-detection |
| Dataset de entrenamiento | dronefreak/Brackish (CC BY-SA 4.0) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11x de Ultralytics, un detector de objetos de una etapa basado en una red troncal (backbone) convolucional con modulos de atencion y agregacion de caracteristicas, cabeza de deteccion anclaje-libre y asignacion de etiquetas dinamica. No se trata de un transformer generative: es un detector puro que produce cajas delimitadoras y clases. Los detalles internos de la arquitectura no se describen en la model card; la referencia citada por el autor es el analisis independiente de Khanam y Hussain (arXiv:2410.17725).

El ajuste fino se realizo con el recetario DetectionBench sobre el dataset Brackish en formato YOLO, proveniente de una exportacion de terceros via Roboflow (provenance de dos saltos) con imagenes pre-redimensionadas a 1920x1080. La configuracion de entrenamiento reportada es: 500 epocas planificadas, detenidas en la 477, paciencia 100, batch 32, resolucion 640 px, learning rate 0,001, semilla 0 y modo de optimizador "auto". No se menciona RLHF, DPO ni tecnicas de alineacion (no aplican a un detector). Las clases son seis: crab, fish, jellyfish, shrimp, small_fish y starfish.

## Capacidades

- Deteccion de objetos en imagenes submarinas y de agua salobre con seis clases: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar.
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion.
- Inferencia rapida en tiempo real: 4,32 ms (231 FPS) por imagen a 640 px con TensorRT bf16 en red neuronal sola, sin NMS.
- Funciona con la API de Ultralytics (`YOLO(...).predict`), integrable en pipelines Python estandar.
- Capacidad de procesar fotogramas de video de forma secuencial (al ser un detector por imagen, se aplica frame a frame).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; no es un modelo de lenguaje.
- No hay soporte multilingue ni de audio; es exclusivamente vision por computador.

## Casos de uso

- Monitorizacion ecologica en tiempo real: el modelo puede procesar el flujo de una camara submarina fija y contabilizar avistamientos de las seis especies a 231 FPS, lo que permite alertas inmediatas o series temporales de abundancia.
- Analisis de video archivado de censos submarinos: la baja latencia permite reprocesar horas de grabacion en minutos y generar inventarios automatizados para estudios de biodiversidad.
- Automatizacion de conteo en acuicultura o seguimiento de poblaciones de peces y gambas: la precision reportada (98,84 %) y el recall (98,25 %) en el dominio de Brackish hacen viable un conteo con supervision humana minima.
- Investigacion sobre visibilidad variable: el dataset incluye aproximadamente un 15 % de fotogramas sin objetos (fondo solo), por lo que el modelo puede usarse para discriminar presencia real frente a falsos positivos en condiciones de baja visibilidad.
- Punto de partida para transfer learning: al tener recetario y metricas documentadas en DetectionBench, investigadores pueden reentrenar sobre otros datasets submarinos usando este modelo como inicializacion.
- Prototipado de sistemas de vigilancia ambiental de bajo coste: al caber en GPUs de consumo (ver seccion de hardware), puede desplegarse en estaciones de campo o edge con una GPU tipo RTX.
- Comparativa metodologica: como fila de referencia en estudios comparativos de familias YOLOv8/YOLO11/YOLO26 sobre datasets submarinos, dado que comparte receta y evaluacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el split de test del dataset Brackish (640 px, Ultralytics `val` con conf 0,001 e IoU 0,7; precision y recall al mejor F1; todos los valores marcados como `verified: false` en el model-index).

| Metrica | Valor | Contexto |
|---|---:|---|
| mAP@50 | 98,89 % | test split |
| mAP@50-95 | 86,3 % | test split |
| Precision | 98,84 % | test split, mejor F1 |
| Recall | 98,25 % | test split, mejor F1 |
| Parametros | 57,0 M | — |
| FLOPs | 196,0 B | @ 640 px |
| Latencia | 4,32 ms (231 FPS) | TensorRT bf16, batch 1, RTX 4070 SUPER, red sola sin NMS |

Rendimiento en el zoo Brackish Underwater (mismos datos y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Resultados por clase (YOLO11x):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 95,63 |
| fish | 99,48 | 89,23 |
| jellyfish | 96,4 | 74,85 |
| shrimp | 99,43 | 80,17 |
| small_fish | 99,04 | 78,51 |
| starfish | 99,5 | 99,4 |

Nota: la accuracy se midio en PyTorch, no sobre el motor TensorRT bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no proporcionada en la informacion disponible. Con 57 M de parametros y pesos en bf16 (aprox. 114 MB en pesos) mas activaciones y batching, es esperable que quepa con comodidad en GPUs de consumo, pero no hay cifra oficial de VRAM en la model card.
- GPU de referencia del autor: RTX 4070 SUPER para las mediciones de latencia con TensorRT bf16 a 640 px.
- GPUs recomendadas: no especificadas; dado el tamano (57 M de parametros, 196 GFLOPs) cualquier GPU moderna con soporte TensorRT o CUDA deberia poder ejecutarlo. NVIDIA A100/H100 no estan justificadas por el coste del modelo.
- GPU de consumo: si, cabe en GPUs de consumo; la RTX 4070 SUPER es el unico caso medido. No hay datos oficiales para gamas inferiores.
- Opciones de despliegue: Ultralytics (PyTorch) y TensorRT bf16 (medido). No se mencionan vLLM, llama.cpp, Ollama, ni TGI (no aplican a un detector).
- Latencia y throughput: 4,32 ms por imagen (231 FPS), TensorRT bf16, batch 1, red sola sin NMS.
- El repo de pesos ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (test) | mAP@50-95 (test) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Brackish YOLO11x (este) | 57,0 M | 98,89 | 86,3 | 4,32 | AGPL-3.0 | Hugging Face (dronefreak) |
| Brackish YOLOv8m | no disponible | 99,19 | 86,04 | 1,93 | AGPL-3.0 (por YOLOv8 base) | Hugging Face (dronefreak) |
| Brackish YOLO26m | no disponible | 98,74 | 85,93 | 1,73 | no disponible | Hugging Face (dronefreak) |
| Brackish YOLO11n | no disponible | 98,87 | 83,27 | 0,47 | AGPL-3.0 (por YOLO11 base) | Hugging Face (dronefreak) |

Posicionamiento: el autor reporta que YOLO11x obtiene el mayor mAP@50-95 del zoo (86,3) a costa de la mayor latencia (4,32 ms frente a 0,44-1,93 ms del resto). En mAP@50 otros modelos mas pequenos (YOLOv8s con 99,3) superan ligeramente a YOLO11x. Por clase, las clases minoritarias (jellyfish 74,85 y small_fish 78,51 en mAP@50-95) son las mas debiles dentro de este propio modelo.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos y codigo de Ultralytics: implica obligaciones de copyleft para servicios en red; el uso comercial estricto requiere evaluar la licencia comercial de Ultralytics. El dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike).
- Fuerte desequilibrio de clases en el entrenamiento: crab (34,6 %) y small_fish (30,4 %) suponen aproximadamente dos tercios de las cajas anotadas, mientras shrimp (1,46 %) y jellyfish (1,82 %) son raras; la precision por clase en las minoritarias se mide sobre un numero reducido de ejemplos.
- Aproximadamente un 15 % de las imagenes no tienen objetos anotados (fotogramas solo de fondo, por diseno del dataset), lo que puede afectar a la estimacion de falsos positivos segun el umbral.
- Captura de una unica ubicacion y camara fija: todo el material proviene de una camara fija a 9 metros de profundidad en el puente de Limfjord (Dinamarca). La generalizacion a otras camaras, ubicaciones o tipos de agua (salobre frente a marina o dulce) no esta testeada.
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow) con imagenes pre-redimensionadas a 1920x1080, no directamente de la publicacion original de video anotado.
- Riesgo de alucinacion/sobredeteccion: al ser un detector, los errores se manifiestan como falsos positivos y cajas mal localizadas, especialmente en condiciones de baja visibilidad o con especies minoritarias (jellyfish, small_fish), cuyas metricas mAP@50-95 son notablemente inferiores.
- Las metricas del model-index estan marcadas como `verified: false` (declaradas por el autor, no verificadas externamente).
- No hay resultados de benchmarks en dominios fuera de Brackish; no debe extrapolarse su rendimiento al ambito marino general.
- No es un modelo de lenguaje ni soporta texto, tool calling ni agentes; cualquier integracion debe realizarla un componente externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo11x
- Dataset Brackish: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Analisis arquitectonico de YOLO11 (arXiv): https://arxiv.org/abs/2410.17725
- Citacion original del dataset Brackish (Pedersen et al., CVPR Workshops 2019): referenciada en la model card, sin URL directa en la informacion disponible.
