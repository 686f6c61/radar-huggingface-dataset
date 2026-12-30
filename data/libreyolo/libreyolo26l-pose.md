# LibreYOLO/LibreYOLO26l-pose

## Resumen

LibreYOLO26l-pose es el modelo de tamano grande (variante "l") de la familia LibreYOLO26 de LibreYOLO, especializado en estimacion de pose: detecta personas y localiza los 17 keypoints de COCO sobre cada una en una unica pasada. Es un modelo de vision por computador en tiempo real que trabaja con entradas de 640 x 640 pixeles y esta disponible a traves de la libreria `libreyolo` (a partir de la version 1.10.0).

El modelo se construye mediante una cadena de ajuste fino: parte de un backbone HGNetv2 inicializado con pesos Objects365 de D-FINE (que a su vez partio de pesos ImageNet de PaddleClas), entrena un detector completo en Objects365 v2, lo ajusta en COCO train2017 y, finalmente, lo especializa para estimacion de pose sobre COCO train2017. Con 36,28 millones de parametros y 99,2 GFLOPs, alcanza un Keypoint mAP 50:95 de 71,1 en COCO val2017.

Su relevancia radica en que ofrece pesos abiertos bajo licencia Apache 2.0 con rendimiento competitivo y una latencia de 8,82 ms en una GPU T4, lo que lo hace adecuado para despliegues de analisis de movimiento, video vigilancia o interaccion persona-ordenador en produccion sin restricciones de licencia copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO con backbone HGNetv2 y cabeza de estimacion de keypoints (familia LibreYOLO26) |
| Parametros totales | 36,28 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640 x 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, 147,3 MB) |

## Arquitectura y entrenamiento

LibreYOLO26l-pose es un detector de un solo estadio de la familia LibreYOLO26 orientado a keypoint detection, con backbone HGNetv2 y una cabeza que predice, por cada persona detectada, los 17 keypoints del esqueleto COCO. Procesa imagenes de 640 x 640 pixeles y reporta 99,2 GFLOPs por inferencia. No se dispone de informacion sobre innovaciones adicionales de atencion, decodificacion especulativa u otros mecanismos en la documentacion proporcionada.

El entrenamiento sigue cuatro etapas encadenadas: (1) el backbone HGNetv2 parte del checkpoint Objects365 de D-FINE (`dfine_l_obj365.pth`), inicializado a su vez con pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2 para obtener `LibreYOLO26l-obj365`; (3) se ajusta sobre COCO train2017 para obtener `LibreYOLO26l`; y (4) se ajusta ese detector para estimacion de pose sobre COCO train2017, dando lugar a este modelo. No se especifican en la informacion disponible el numero total de tokens/imagenes, la composicion exacta del dataset mas alla de COCO y Objects365, ni el uso de tecnicas de RLHF/DPO (no aplicables a un modelo de vision).

## Capacidades

- Deteccion de personas y estimacion de pose con 17 keypoints COCO por persona.
- Inferencia en tiempo real sobre imagenes de 640 x 640 px (8,82 ms en T4).
- Pipeline de keypoint detection (`keypoint-detection`) listo para usar con la libreria `libreyolo`.
- Ajuste fino sobre un detector previamente entrenado en Objects365 v2 y COCO train2017.
- Integracion con el ecosistema LibreYOLO junto al resto de tareas de la familia (deteccion, segmentacion, OBB, clasificacion).
- Soporte de tool calling / function calling: no disponible (modelo de vision).
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de vision).
- Capacidades multilingues: no disponibles (modelo de vision, sin componente de lenguaje).

## Casos de uso

- Analisis de movimiento y ergonomia: el modelo estima los 17 keypoints de cada persona en imagenes de 640 x 640, lo que permite calcular angulos articulares en posturas de trabajo, rehabilitacion o deporte sin requerir hardware dedicado.
- Gimnasios y entrenamiento deportivo: con 8,82 ms por inferencia en una T4, se puede procesar video en tiempo real para contar repeticiones y detectar posturas incorrectas en una sesion de entrenamiento.
- Video vigilancia y seguridad: el detector identifica personas y su esqueleto, util para detectar caidas, aglomeraciones o comportamientos anomalos en espacios publicos con baja latencia.
- Interaccion persona-ordenador sin marcadores: los keypoints permiten controlar interfaces mediante gestos o seguimiento corporal en aplicaciones de accesibilidad o entretenimiento.
- Animacion y motion capture de bajo coste: la estimacion de pose 2D a partir de video permite extraer esqueletos para rigging o animacion sin trajes de captura.
- Robotica e interaccion humano-robot: la deteccion de personas y sus articulaciones proporciona al robot informacion sobre la postura y la intencion del usuario en tiempo real.
- Analisis de videos deportivos: el modelo puede procesar fotogramas para extraer trayectorias y poses de jugadores en partidos, con licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index y en la model card (Keypoint mAP 50:95 en COCO val2017):

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| **LibreYOLO26l-pose** | **71,1** | **36,28** | **99,2** | **8,82** |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

Los valores de `verified` aparecen como `false` en la model-index, por lo que son resultados declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 36,28 M de parametros y pesos en `.pt` de 147,3 MB, el modelo ocupa una fraccion pequena de VRAM en FP32/FP16, pero no se indica un valor concreto.
- GPU recomendadas: el autor reporta latencia de 8,82 ms en T4, lo que sugiere despliegue en GPU de gama media o centro de datos (T4, A10, L4, A100, H100).
- Cabe en GPU de consumo: no se indica explicitamente; por tamano de pesos (147,3 MB) es compatible con RTX 3060/4060/4090 en principio, aunque no hay latencias publicadas en esas tarjetas.
- Opciones de despliegue: libreria `libreyolo` (`pip install -U libreyolo`) con API `LibreYOLO("LibreYOLO26l-pose.pt")`; otras opciones (vLLM, llama.cpp, Ollama, TGI) no son aplicables a este modelo de vision.
- Latencia y throughput estimados: 8,82 ms por inferencia en GPU T4 segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Keypoint mAP 50:95 | T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26l-pose | 36,28 | 71,1 | 8,82 | Apache 2.0 | Hugging Face |
| LibreYOLO26m-pose | 16,69 | 69,0 | 4,98 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-pose | 59,99 | 72,4 | 14,09 | Apache 2.0 | Hugging Face |
| Otros modelos de estimacion de pose de la competencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables de otros desarrolladores en la informacion disponible, por lo que no se pueden contrastar metricas con alternativas como YOLO Pose u otros estimadores de pose.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre COCO train2017, caben sesgos derivados de la composicion del dataset.
- Riesgo de alucinacion: no aplica como en modelos de lenguaje, pero si existe riesgo de keypoints mal localizados en oclusiones, posturas atipicas o personas parcialmente visibles.
- Limitaciones de contexto o idioma: no aplica componente de lenguaje; la entrada se limita a imagenes de 640 x 640 px segun la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion manteniendo el aviso de licencia y los creditos de NOTICE.
- Caveats para produccion: los valores de benchmark estan marcados como no verificados (`verified: false`); el autor indica que los pesos requieren `libreyolo >= 1.10.0` y se descargan en el primer uso, por lo que hay que prever la gestion de dependencias y de cache en despliegues.
- Al ser un modelo de estimacion de pose 2D, no proporciona profundidad ni pose 3D; para aplicaciones que requieran reconstruccion 3D sera necesario combinarlo con otras tecnicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-pose
- Repositorio principal en GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Aviso de metodologia de resultados: https://github.com/LibreYOLO/libreyolo26#results
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Checkpoint de backbone D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Licencia: ./LICENSE (en el repositorio del modelo)
- Creditos: ./NOTICE (en el repositorio del modelo)
