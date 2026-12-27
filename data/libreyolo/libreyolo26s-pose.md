# LibreYOLO/LibreYOLO26s-pose

## Resumen

LibreYOLO26s-pose es un modelo de estimacion de pose (keypoint detection) en tiempo real desarrollado por LibreYOLO, publicado el 24 de diciembre de 2026. Detecta personas y localiza los 17 puntos clave del esqueleto COCO de cada una a partir de entradas de 640 x 640 pixeles. Pertenece a la familia LibreYOLO26, una linea de modelos de vision por computador con variantes para deteccion, segmentacion, pose, orientacion, clasificacion y Objects365.

Se trata de la variante «small» de la familia en la tarea de pose: 11,72 M de parametros, 30,0 GFLOPs y una latencia de 4,03 ms en una GPU T4, con un Keypoint mAP 50:95 de 66,33 en COCO val2017. Se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch (`.pt`, 48,1 MB) y se integra mediante la libreria `libreyolo` a partir de la version 1.10.0.

Su relevancia ahora radica en que ofrece una alternativa de pesos abiertos y permisivos para estimacion de pose en produccion, con una progresion clara de cinco tamanos (n, s, m, l, xl) que permite ajustar el equilibrio entre precision y coste computacional sin salir del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de una etapa tipo YOLO con backbone HGNetv2 y cabeza de keypoints (la model card no detalla mas) |
| Parametros totales | 11,72 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 x 640 pixeles) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, 48,1 MB) |
| Coste computacional | 30,0 GFLOPs |
| Latencia de referencia | 4,03 ms en GPU T4 |
| Puntos clave | 17 keypoints COCO por persona |
| Libreria | `libreyolo` >= 1.10.0 |
| Modelo base | LibreYOLO/LibreYOLO26s (finetune) |
| Dataset de entrenamiento | COCO train2017 (con procedencia Objects365 v2 en el detector base) |

## Arquitectura y entrenamiento

El modelo es una especializacion de estimacion de pose derivada del detector LibreYOLO26s. El backbone es HGNetv2, inicializado desde el checkpoint `dfine_m_obj365.pth` de D-FINE (Objects365), que a su vez partio de pesos de PaddleClas entrenados en ImageNet. La model card no detalla la cabeza de keypoints ni el numero de capas o bloques, por lo que esa informacion se considera no disponible.

La cadena de entrenamiento documentada tiene cuatro etapas: (1) backbone HGNetv2 desde el checkpoint de D-FINE, (2) entrenamiento completo del detector sobre Objects365 v2, lo que produce LibreYOLO26s-obj365, (3) ajuste fino sobre COCO train2017, lo que produce LibreYOLO26s, y (4) ajuste fino de ese detector para estimacion de pose sobre COCO train2017, lo que da lugar a este LibreYOLO26s-pose. No se documentan en la model card el numero de tokens de imagen, el esquema de aumento de datos ni el uso de tecnicas como RLHF o DPO (no aplicables a un modelo de vision de este tipo). Tampoco se mencionan innovaciones tecnicas especificas de decodificacion o atencion.

## Capacidades

- Deteccion de personas y estimacion de 17 keypoints COCO por persona en una sola pasada.
- Inferencia en tiempo real a 640 x 640 pixeles (4,03 ms en T4).
- API sencilla en Python: `LibreYOLO("LibreYOLO26s-pose.pt")` con descarga automatica de pesos y opcion `save=True` para guardar la salida anotada.
- Integracion con la familia LibreYOLO26 (deteccion, segmentacion, pose, orientacion, clasificacion, Objects365) bajo una misma libreria.
- Soporte de GPU y latencia medida sobre hardware T4 declarada por el autor.
- Tool calling, function calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponibles (no es un modelo de lenguaje).
- Vision de proposito general (VQA, descripcion de imagenes): no disponible; el modelo esta especializado en pose.

## Casos de uso

- Analisis deportivo y biomecanico: estimacion de poses por fotograma en video para calcular angulos articulares, cadencia de zancada o tecnica de movimiento, aprovechando la latencia de 4 ms en T4 para procesar video en tiempo real.
- Control de calidad ergonomico en entornos industriales: deteccion de posturas de riesgo (carga manual, flexion lumbar) con la variante small, que a 30 GFLOPs puede desplegarse en equipos de borde junto a la camara.
- Reconocimiento de gestos y accion en interaccion persona-maquina: seguimiento de keypoints de brazos y manos como entrada a heuristicas de gesto o a un clasificador ligero posterior.
- Monitorizacion de seguridad y caidas en residencias o espacios publicos: deteccion de personas y analisis de la alineacion del esqueleto para alertar de caidas, con la ventaja de una licencia Apache 2.0 sin restricciones de uso comercial.
- Animacion y avatares en tiempo real: extraccion de esqueletos de video webcam para retargeting a personajes virtuales, donde el tamano de 11,72 M de parametros y los 48,1 MB de pesos facilitan la ejecucion en cliente.
- Preprocesado para modelos de accion o reidentificacion: generar keypoints como caracteristica intermedia en pipelines de analisis de video mas complejos, reduciendo la carga de modelos posteriores.
- Prototipado y evaluacion comparativa: como linea base de pose en proyectos de investigacion que necesitan licencia permisiva y una familia completa de tamanos (n a xl) para estudiar el compromiso precision-latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index, no verificados):

| Modelo | Keypoint mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

El model-index registra para este modelo un Keypoint mAP 50:95 de 66,33 en COCO val2017 con el campo `verified: false`. La metodologia de medida se remite al repositorio del paper. No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; con 11,72 M de parametros y 48,1 MB de pesos en `.pt`, la huella de pesos es inferior a 50 MB y la memoria dominante sera la de activaciones a 640 x 640, que el autor no cuantifica.
- GPU de referencia del autor: NVIDIA T4 (4,03 ms por inferencia).
- Cabe en GPU de consumo: si, por el tamano de pesos y los 30,0 GFLOPs; la model card no enumera modelos concretos como RTX 4090, RTX 3060 o Jetson.
- Opciones de despliegue: la via documentada es la libreria `libreyolo` >= 1.10.0; no se mencionan exportaciones a ONNX, TensorRT, OpenVINO, vLLM, llama.cpp u Ollama.
- Latencia: 4,03 ms en T4 segun el autor; el throughput (imagenes por segundo) no esta declarado.

## Comparativa con modelos similares

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 | no indicada en la informacion disponible | Hugging Face |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 | no indicada en la informacion disponible | Hugging Face |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 | no indicada en la informacion disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros autores (por ejemplo, otras familias de estimacion de pose), por lo que la comparativa se limita a las variantes de la misma familia. La variante s se situa entre la n (9,8 puntos menos de mAP, 2 ms mas rapida) y la m (+2,7 puntos de mAP, 0,95 ms mas lenta).

## Limitaciones y advertencias

- Entrenado y evaluado sobre COCO: el dominio cubierto son personas y los 17 keypoints COCO; el rendimiento fuera de ese dominio (poses extremas, oclusiones severas, vision nocturna, multitudes) no esta documentado.
- Metrica no verificada: el resultado de 66,33 mAP figura con `verified: false` en el model-index, es decir, es una cifra declarada por el autor.
- Resolucion fija de 640 x 640: objetos pequenos o personas lejanas pueden degradar la precision; no se documenta el comportamiento a otras resoluciones.
- Sesgos: no se documentan analisis de sesgo por genero, edad, tono de piel ni sesgos geograficos o culturales derivados de COCO y Objects365.
- Licencia: Apache 2.0 permite uso comercial, pero el archivo NOTICE recoge creditos de trabajos previos (HGNetv2, D-FINE, PaddleClas, Objects365) cuyas condiciones deben revisarse en produccion.
- Documentacion escasa: no hay datos de cuantizacion, exportacion a ONNX/TensorRT, throughput, ni requisitos minimos de hardware verificados.
- Repo de tamano 0.0 GB y 0 descargas en el momento de la consulta: senal de un modelo recien publicado (creado el 24 de diciembre de 2026), sin historial de uso en produccion que lo respalde.
- No es un modelo multimodal ni linguistico: no admite prompts de texto, tool calling ni razonamiento; cualquier tarea semantica debe ir en un modelo posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-pose
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Metodologia de resultados: https://github.com/LibreYOLO/libreyolo26#results
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Checkpoint de D-FINE usado para iniciar el backbone: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Variantes de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose , https://huggingface.co/LibreYOLO/LibreYOLO26m-pose , https://huggingface.co/LibreYOLO/LibreYOLO26l-pose , https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
