# LibreYOLO/LibreYOLO26s-pose

## Resumen

LibreYOLO26s-pose es el modelo de tamano small de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO, especializado en estimacion de pose (keypoint detection) en tiempo real. Detecta personas en imagenes y localiza los 17 keypoints del esqueleto COCO para cada una, tomando como entrada imagenes de 640 x 640 pixeles.

Se trata de un fine-tuning del detector LibreYOLO26s sobre COCO train2017 para la tarea de pose, con 11,72 millones de parametros y 30,0 GFLOPs, lo que lo situa en la gama de modelos ligeros desplegables en hardware modesto. Alcanza un mAP de keypoints 50:95 de 66,33 sobre COCO val2017, con una latencia de 4,03 ms en una GPU NVIDIA T4.

Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0 en un ecosistema donde la mayoria de detectores YOLO de referencia publican bajo licencias restrictivas. Es una alternativa practica para pipelines de vision por computador que necesiten estimacion de pose con requisitos de latencia bajos y sin ataduras de licencia para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO con backbone HGNetv2 y cabeza de estimacion de keypoints (LibreYOLO26) |
| Parametros totales | 11,72 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje); resolucion de entrada 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; etiquetas de clase y keypoints segun convencion COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, libreria `libreyolo`); 48,1 MB |

## Arquitectura y entrenamiento

LibreYOLO26s-pose emplea una arquitectura de deteccion YOLO de una etapa con backbone HGNetv2, adaptada a la prediccion de 17 keypoints por persona (formato COCO). La entrada es de 640 x 640 pixeles y el modelo reporta 11,72 M de parametros y 30,0 GFLOPs, con una latencia de inferencia de 4,03 ms en T4.

El entrenamiento es un proceso de fine-tuning en cascada documentado en la model card: el backbone HGNetv2 parte del checkpoint de D-FINE entrenado sobre Objects365 (`dfine_m_obj365.pth`), que a su vez parte de pesos de PaddleClas sobre ImageNet. Sobre esa base se entreno el detector completo en Objects365 v2 (LibreYOLO26s-obj365), despues se afinó sobre COCO train2017 para obtener LibreYOLO26s y, finalmente, se afinó ese detector sobre COCO train2017 para la tarea de estimacion de pose, dando lugar a este modelo. No se indica en la informacion disponible si hubo etapas de RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens o imagenes procesadas.

## Capacidades

- Deteccion de personas y localizacion de los 17 keypoints COCO por instancia (pose estimation de esqueleto).
- Inferencia en tiempo real sobre imagenes de 640 x 640 pixeles, con 4,03 ms por imagen en GPU T4.
- Procesamiento de imagenes individuales con la API de la libreria `libreyolo` (`model("image.jpg", save=True)`).
- Soporte de guardado de resultados visuales (`save=True`).
- Pertenencia a la familia LibreYOLO26, que cubre tareas de deteccion, segmentacion, pose, orientacion (OBB), clasificacion y Objects365, lo que permite cambiar de tarea manteniendo el mismo ecosistema de libreria.
- No dispone de tool calling, agentes, capacidades multilingues de lenguaje natural, vision generativa ni audio: es un modelo puramente discriminativo de vision.

## Casos de uso

- Analisis de ejercicio y rehabilitacion: el modelo extrae los 17 keypoints por persona a 640 x 640, lo que permite calcular angulos articulares y contar repeticiones en tiempo real con hardware modesto (por ejemplo, una T4 o una GPU de consumo).
- Control de acceso y presencia en espacios: deteccion de personas y posturas basicas en camaras fijas para activar alarmas o registrar ocupacion sin necesidad de modelos de reconocimiento facial.
- Deportes y biomecanica de bajo coste: seguimiento de esqueletos en video para analizar tecnica de carrera, salto o tiro, aprovechando la latencia de 4,03 ms en T4 para procesar flujos a alta cadencia de fotogramas.
- Robotica e interaccion hombre-maquina: percepcion de postura humana para brazos robotizados, drones de seguimiento o sistemas de teleoperacion que necesitan estimaciones de pose rapidas y con licencia permisiva.
- Preprocesado para modelos generativos o de animacion: extraer poses de video como condicionamiento para pipelines de generacion de video o retargeting de animacion, donde la licencia Apache 2.0 evita restricciones de redistribucion.
- Vigilancia de seguridad industrial: deteccion de posturas de riesgo (caidas, agachamientos prolongados) en lineas de produccion, desplegando el modelo en GPU de borde con cuantizacion no especificada pero con margen de 30 GFLOPs.
- Investigacion academica en vision: linea base reproducible de pose estimation en tiempo real con pesos abiertos y metodo documentado en el repositorio de paper.

## Benchmarks y rendimiento

| Modelo | Keypoint mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

Los resultados proceden del model-index declarado por el autor (metrica `Keypoint mAP 50:95`, valor 66,33, marcada como `verified: false`). No se han publicado en la informacion disponible otros benchmarks (por ejemplo, AP por tamano de objeto o por tipo de keypoint).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Con 11,72 M de parametros y 30,0 GFLOPs, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: el autor reporta latencia en NVIDIA T4 (4,03 ms). Por su tamano, cabe en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc., sin cuantizacion.
- Si cabe en consumer GPU: si; cualquier GPU NVIDIA con al menos unos pocos GB de VRAM, e incluso inferencia en CPU es viable en muchos casos, aunque el autor no da cifras de CPU.
- Opciones de despliegue: libreria oficial `libreyolo` (a partir de la version 1.10.0), que descarga los pesos en el primer uso. No se mencionan en la informacion otras opciones como llama.cpp, vLLM u Ollama (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: 4,03 ms por imagen en T4 segun la model card. El throughput exacto (imagenes por segundo con batching) no esta disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parametros (M) | Keypoint mAP 50:95 | Licencia | Entrada |
|---|---|---:|---:|---|---|
| LibreYOLO26s-pose | LibreYOLO26 | 11,72 | 66,3 | Apache 2.0 | 640 x 640 |
| LibreYOLO26n-pose | LibreYOLO26 | 4,39 | 56,9 | Apache 2.0 | 640 x 640 |
| LibreYOLO26m-pose | LibreYOLO26 | 16,69 | 69,0 | Apache 2.0 | 640 x 640 |
| Otros detectores pose tipo YOLO (por ejemplo, Ultralytics YOLO pose) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de otras familias no puede completarse con los datos disponibles; dentro de la propia familia, LibreYOLO26s-pose ocupa el punto intermedio entre n (4,39 M, 56,9 mAP) y m (16,69 M, 69,0 mAP), con un incremento de 9,4 puntos de mAP respecto a n a cambio de aproximadamente 2,7 veces mas parametros y casi el doble de latencia en T4.

## Limitaciones y advertencias

- El resultado de benchmark (66,33 mAP) esta marcado como `verified: false` en el model-index; proviene del autor y no ha sido verificado de forma independiente.
- Es un modelo de vision especializado en pose humana con convencion COCO de 17 keypoints; no soporta otras categorias de keypoint ni texto.
- No se proporciona informacion sobre sesgos del dataset COCO (por ejemplo, sesgos de genero, edad o etnia asociados a la deteccion de personas) ni sobre su comportamiento en grupos diversos.
- El riesgo de alucinacion en el sentido de lenguaje no aplica, pero si existe el riesgo clasico de falsos positivos y keypoints mal localizados en escenas con oclusiones u ocupacion densa.
- La resolucion de entrada esta fijada en 640 x 640 en la documentacion disponible; no se indica soporte para resoluciones variables ni para inferencia sobre video con seguimiento integrado.
- La licencia Apache 2.0 permite uso comercial y redistribucion con atribucion; las atribuciones a trabajos previos (D-FINE, Objects365, PaddleClas) figuran en el archivo NOTICE del repositorio y deben conservarse.
- No hay datos sobre cuantizacion (INT8, FP16, etc.) ni sobre requisitos de memoria, por lo que el despliegue en entornos con restricciones debera validarse experimentalmente.
- El repositorio en Hugging Face figura con tamano 0.0 GB y solo 200 descargas y 1 "like" en el momento de redactar la ficha; el ecosistema de la libreria `libreyolo` es joven y su soporte a largo plazo no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-pose
- Repositorio principal de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base deteccion: https://huggingface.co/LibreYOLO/LibreYOLO26s
- Modelo Objects365: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Modelos hermanos de pose: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose , https://huggingface.co/LibreYOLO/LibreYOLO26m-pose , https://huggingface.co/LibreYOLO/LibreYOLO26l-pose , https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
- Checkpoint inicial del backbone (D-FINE Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
