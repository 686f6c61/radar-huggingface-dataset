# dronefreak/pklot-yolo26s

## Resumen

`dronefreak/pklot-yolo26s` es un modelo de deteccion de objetos obtenido por ajuste fino (*fine-tuning*) de Ultralytics YOLO26s sobre el conjunto de datos PKLot, un corpus de imagenes de aparcamientos etiquetadas a nivel de plaza. El modelo trata cada plaza marcada como una caja a detectar y clasificar en una de dos categorias, `vacant` u `occupied`, resolviendo el problema de estimacion de ocupacion de aparcamientos en camaras fijas. Lo publica el usuario `dronefreak` dentro de su zoo de modelos PKLot, evaluado de forma homogenea con la herramienta DetectionBench.

Arquitectonicamente es un detector YOLO26 de escala "small" con 9.987.396 parametros, entrenado a resolucion de 960 px. Es relevante porque sirve como referencia reproducible de un pipeline de deteccion densa (unas 56 cajas por imagen de media, hasta 100) y porque documenta de forma explicita las limitaciones de generalizacion del dataset, algo poco habitual en adaptadores de vision.

El modelo tiene licencia AGPL-3.0, lo que condiciona su uso en productos propietarios. Sus resultados declarados en el split de test son mAP@50 de 99,31 y mAP@50-95 de 94,32, aunque el propio autor advierte que estas cifras reflejan una tarea facilitada por la memorizacion de las posiciones fijas de las plazas en las tres camaras del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector one-stage de la familia YOLO |
| Parametros totales | 9.987.396 (~10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 960 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se distribuyen en safetensors y `best.pt` de PyTorch, sin variantes GGUF u ONNX publicadas) |
| Idiomas soportados | No disponible (no aplica: tarea de vision; clases textuales en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (metadatos del Hub) y `best.pt` (checkpoint PyTorch usado en el ejemplo de inferencia) |

## Arquitectura y entrenamiento

Se trata de un ajuste fino de `Ultralytics/YOLO26`, un detector de objetos de una sola etapa. El modelo hereda la arquitectura YOLO26 en variante small, con 9,99 M de parametros y un coste computacional declarado de 51,3 GFLOPs a 960 px. La salida son cajas de deteccion con dos clases: `vacant` y `occupied`. El repositorio ocupa 0,0 GB segun los metadatos del Hub.

El entrenamiento se realizo sobre el dataset PKLot en su version de `dronefreak` con la receta de DetectionBench: 60 epocas configuradas con parada anticipada en la epoca 35, paciencia de 15, batch automatico, resolucion de entrada de 960 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. Los splits estan agrupados por (aparcamiento, dia de captura), de modo que la validacion y el test miden la generalizacion a dias no vistos dentro de las mismas camaras, no a nuevos aparcamientos. No se menciona en la informacion disponible el uso de tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal, que ademas no aplican a este tipo de modelo.

## Capacidades

- Deteccion y clasificacion binaria de plazas de aparcamiento (`vacant` / `occupied`) en imagenes de camara fija.
- Deteccion densa: maneja escenas con una media de 56 cajas por imagen, mediana de 40 y hasta 100 cajas.
- Inferencia en una sola pasada con la libreria `ultralytics` y resolucion nativa de evaluacion de 960 px.
- Integracion con el ecosistema Ultralytics (prediccion, validacion, exportacion a formatos soportados por la libreria).
- Visualizacion de resultados y matrices de confusion incluidas en el repositorio.
- Capacidades multimodales, de razonamiento textual, codigo, matematicas, audio, tool calling y agentes: no disponibles en este modelo (es un detector de imagenes puro).

## Casos de uso

- Gestion de ocupacion en tiempo real de un aparcamiento con camara fija: el modelo detecta cada plaza marcada y la clasifica como libre u ocupada, permitiendo calcular el porcentaje de ocupacion por zona cada pocos segundos.
- Guiado de conductores hacia plazas libres: combinando las cajas detectadas con la posicion de la plaza en el plano del aparcamiento se puede emitir un mapa de plazas disponibles para paneles o aplicaciones moviles.
- Monitorizacion de rotacion de plazas: el registro temporal de transiciones `vacant` a `occupied` y viceversa permite estimar tiempos medios de estancia y detectar plazas con ocupacion anomala.
- Control de cumplimiento en zonas reservadas: al etiquetar subconjuntos de plazas como reservadas, las detecciones en esas cajas indican uso indebido y pueden disparar alertas.
- Analitica historica de utilizacion: procesando las 12.417 imagenes del dataset o grabaciones propias de camaras equivalentes se pueden construir series temporales de ocupacion por dia y franja horaria.
- Validacion de infraestructura de vision: el modelo sirve como linea base reproducible (misma receta DetectionBench) para comparar detectores YOLO y modelos tipo DETR en tareas de deteccion densa antes de desplegar uno propio.
- Prototipado de sistemas de vigilancia urbana: por su tamano reducido (unos 10 M de parametros), es adecuado para ejecutar inferencia en dispositivos de borde junto a la camara, siempre que se respete la licencia AGPL-3.0.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de PKLot a 960 px, con la validacion de Ultralytics (`conf 0.001`, `IoU 0.7`); precision y recall se reportan con la confianza de mejor F1. La metrica mAP@50-95 es la mas discriminante segun el propio autor.

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,31 |
| mAP@50-95 | 94,32 |
| Precision | 99,52 |
| Recall | 92,31 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 99,44 | 96,76 |
| occupied | 99,17 | 91,87 |

Comparativa del zoo PKLot publicado por el autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 |
| **YOLO26s (este modelo)** | **99,31** | **94,32** | **99,52** | **92,31** |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 9,99 M de parametros y 51,3 GFLOPs a 960 px, el modelo es muy ligero y cabe con holgura en GPU de consumo (del orden de pocos GB incluyendo activaciones a esa resolucion).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer de gama media o superior es suficiente.
- Cabe en GPU consumer: si, aunque no se detallan modelos concretos en la documentacion publicada.
- Opciones de despliegue: inferencia con la libreria `ultralytics` (ejemplo oficial con `YOLO(hf_hub_download(...))`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). La exportacion a otros formatos depende de lo que soporte Ultralytics, pero no se especifica en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Alternativas dentro del mismo zoo PKLot (misma tarea, mismo dataset y misma receta):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precision | Recall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| YOLO26s (este modelo) | 10,0 M | 99,31 | 94,32 | 99,52 | 92,31 | AGPL-3.0 | Hub (dronefreak/pklot-yolo26s) |
| YOLO26n | no disponible | 99,42 | 94,60 | 99,66 | 99,37 | no disponible | zoo PKLot del autor |
| YOLO11n | no disponible | 99,42 | 94,99 | 99,78 | 99,92 | no disponible | zoo PKLot del autor |
| YOLOv8s | no disponible | 99,33 | 95,33 | 99,50 | 96,18 | no disponible | zoo PKLot del autor |
| RF-DETR Nano | no disponible | 98,93 | 91,63 | 99,66 | 99,81 | no disponible | zoo PKLot del autor |

En esta comparativa YOLO26s queda por detras de las variantes nano de YOLO11 y YOLO26 en mAP@50 y mAP@50-95, y muy por detras en recall (92,31 frente a 99,37 y 99,92). La diferencia de parametros entre las variantes del zoo no esta publicada en la informacion disponible.

## Limitaciones y advertencias

- No es deteccion libre de coches: la tarea original de PKLot es clasificar plazas en ubicaciones fijas y especificas de cada camara. El adaptador trata cada plaza marcada como una caja a detectar y clasificar, de modo que las metricas reflejan esa tarea facilitada y no son comparables con la literatura de deteccion general de vehiculos.
- Memorizacion por camara fija: todas las imagenes provienen de tres camaras estacionarias (PUCPR, UFPR04 y UFPR05) y cada plaza ocupa una posicion en pixeles casi identica en las 12.417 imagenes. Los splits estan agrupados por (aparcamiento, dia de captura), por lo que el test mide generalizacion a dias no vistos en camaras ya vistas, no a nuevos aparcamientos ni a nuevas colocaciones de camara.
- mAP@50 saturado: el autor advierte que mAP@50 es muy alto y satura rapidamente; recomienda usar mAP@50-95 para discriminar entre modelos.
- Escenas muy densas: media de 56 cajas por imagen, mediana de 40 y hasta 100; el aparcamiento PUCPR tiene mas de 100 plazas marcadas, por lo que alrededor de un tercio de las imagenes alcanzan ese techo.
- Cajas relajadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de poligono de contorno en la publicacion y solo tienen un rectangulo rotado, con un IoU medio de aproximadamente 0,85 frente a las cajas derivadas de contorno.
- Clima poco representado: los dias soleados y nublados dominan el periodo de captura; las imagenes de lluvia son comparativamente escasas, por lo que el rendimiento bajo lluvia se mide sobre menos ejemplos.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; en deteccion de objetos el riesgo equivalente es de falsos positivos en condiciones de iluminacion o climatologia no representadas.
- Licencia: AGPL-3.0, con obligaciones de copyleft que afectan al uso comercial en productos propietarios y a la distribucion de servicios en red; conviene revisarla antes de integrar el modelo en produccion.
- Caveat de metricas: mAP@50-95 muy alto (94,32) derivado de la memorizacion de la disposicion de plazas en camaras fijas; no debe extrapolarse a aparcamientos nuevos sin reentrenamiento o validacion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26s
- Dataset PKLot (version del autor): https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper de PKLot: de Almeida et al. (2015), *PKLot -- A robust dataset for parking lot classification*, Expert Systems with Applications 42(11):4937-4949, doi:10.1016/j.eswa.2015.02.009
- Paper de YOLO26: Jocher et al. (2026), *Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models*, arXiv:2606.03748 (https://arxiv.org/abs/2606.03748)
