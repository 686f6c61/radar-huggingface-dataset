# LibreYOLO/LibreYOLO26xl-pose

## Resumen

LibreYOLO26xl-pose es el modelo de la variante extra large de la familia LibreYOLO26, desarrollada por el proyecto LibreYOLO, especializado en estimacion de pose sobre imagenes de 640 x 640 pixeles. Detecta personas y localiza los 17 keypoints del esqueleto COCO para cada una de ellas, por lo que su tarea es la deteccion de puntos clave en tiempo real (pipeline `keypoint-detection`).

Parte del detector LibreYOLO26xl, afinado a su vez sobre COCO train2017 a partir de un backbone HGNetv2 preentrenado con Objects365 v2, y anade una etapa de ajuste fino especifica para pose. Con 59,99 millones de parametros y 175,3 GFLOPs, alcanza 72,38 de keypoint mAP 50:95 en COCO val2017 con una latencia de 14,09 ms en una GPU T4, segun los datos declarados por el autor.

Su relevancia ahora radica en que libera pesos y codigo bajo licencia Apache 2.0, frente a las restricciones de licencia de otras familias YOLO, y ofrece un escalado completo por tamano (n, s, m, l, xl) que permite elegir el punto de equilibrio entre precision y latencia en despliegues de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de la familia LibreYOLO26 con backbone HGNetv2 y cabeza de keypoint; entrada de 640 x 640 |
| Parametros totales | 59,99 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen fija de 640 x 640) |
| Tipos de cuantizacion | No disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | No disponible (no aplica; modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (242,8 MB, SHA-256 `3f24391fd8ea17a66fe6e4f92e0bf23c3120712445a69`) |
| FLOPs | 175,3 G |
| Latencia (T4) | 14,09 ms |
| Dataset de evaluacion | COCO val2017 |
| Libreria | `libreyolo` (a partir de la version 1.10.0) |

## Arquitectura y entrenamiento

LibreYOLO26xl-pose es un detector YOLO de una sola etapa para estimacion de pose, con un backbone HGNetv2 y una cabeza especifica que predice 17 keypoints COCO por persona, con deteccion de cajas y puntos clave en una sola pasada sobre imagenes de 640 x 640. El modelo base es LibreYOLO26xl, del que hereda la arquitectura de deteccion y se obtiene por ajuste fino.

La cadena de entrenamiento documentada por el autor consta de cuatro etapas: (1) el backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE (`dfine_x_obj365.pth`), que a su vez procede de pesos ImageNet de PaddleClas; (2) el detector completo se entrena sobre Objects365 v2, dando lugar a LibreYOLO26xl-obj365; (3) se afina sobre COCO train2017, generando LibreYOLO26xl; y (4) se afina ese detector para estimacion de pose sobre COCO train2017, produciendo este modelo. No se detalla en la informacion disponible el numero exacto de tokens, imagenes o epocas de cada etapa, ni el uso de tecnicas de alineacion como RLHF o DPO, que no aplican a un modelo de vision.

## Capacidades

- Deteccion de personas y localizacion de 17 keypoints COCO por persona en imagenes de 640 x 640.
- Inferencia en tiempo real: 14,09 ms por imagen en GPU T4 segun el autor.
- Deteccion de multiples personas en la misma escena con una sola pasada del modelo.
- Escalado por tamano dentro de la familia LibreYOLO26 (n, s, m, l, xl) para ajustar precision frente a latencia.
- Integracion sencilla mediante la libreria `libreyolo` con la clase `LibreYOLO` y pesos que se descargan al primer uso.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues, por ser un modelo de vision.
- Capacidades especiales: no disponible; no se documentan modos adicionales como thinking mode, vision extendida o audio.

## Casos de uso

- Analisis de postura deportiva: el modelo permite extraer los 17 keypoints por atleta en cada fotograma de un video a 640 x 640 y, con esa informacion geometrica, calcular angulos articulares y detectar tecnicas incorrectas en entrenamiento o rehabilitacion.
- Seguridad y prevencion en entornos laborales: con una latencia de 14,09 ms en T4, puede desplegarse sobre camaras de vigilancia para identificar posturas de riesgo, caidas de trabajadores o incumplimiento de ergonomia en tiempo real.
- Reconocimiento de gestos y control de interfaces: los keypoints de brazos y manos permiten construir interfaces sin contacto en museos, comercios o entornos sanitarios, procesando la camara en directo con un modelo de bajo coste computacional.
- Monitorizacion de personas dependientes: en residencias o domicilios, la deteccion de la postura y los keypoints ayuda a detectar caidas o inmovilidad prolongada combinando el detector en tiempo real con reglas sobre la posicion de la cabeza, el tronco y las extremidades.
- Generacion de animaciones y retargeting: los keypoints extraidos pueden alimentar pipelines de captura de movimiento sin marcadores que trasladan la pose de un actor a un avatar 3D, usando las predicciones del modelo sobre video de una sola camara.
- Analisis de aforo y comportamiento en comercio: combinando la deteccion de personas con los keypoints es posible medir orientacion y actividad de clientes (mirando, agachandose, caminando) para estudios de experiencia en tienda, con un modelo que cabe en GPU de gama media.
- Deporte de competicion y arbitraje asistido: sobre video de alta velocidad, el modelo sirve para revisar movimientos como saltos, golpeos o zancadas y extraer metricas biomecanicas por keypoint, aprovechando su precision de 72,4 mAP en COCO val2017.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (los valores `verified` figuran como `false` en el model-index):

| Modelo | Keypoint mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

La metodologia de medicion esta documentada en el repositorio del paper (`LibreYOLO/libreyolo26`). No se han publicado otros datos de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de vision) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Un modelo de 59,99 M de parametros en precision FP32 ocupa aproximadamente 240 MB solo en pesos, por lo que la carga completa cabe en cualquier GPU moderna; el consumo real depende del tamano de lote y de la resolucion de entrada (640 x 640).
- GPU recomendadas: el autor proporciona latencias medidas en NVIDIA T4 (14,09 ms por imagen), lo que indica que esta clase de GPU ya lo ejecuta en tiempo real. GPUs de mayor rendimiento (A100, H100, L40S) reducirian la latencia notablemente.
- Cabe en GPU de consumo: si, por el tamano reducido de los pesos (242,8 MB en disco); se espera que funcione en RTX 3060, RTX 4060, RTX 4070 o superiores, aunque la latencia exacta en estas tarjetas no esta publicada.
- Opciones de despliegue: inferencia directa con la libreria `libreyolo` (version 1.10.0 o superior); no se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: latencia de 14,09 ms por imagen en T4 segun el autor; el throughput equivalente seria del orden de decenas de imagenes por segundo, pero no se publica una cifra concreta de throughput.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros (M) | Keypoint mAP 50:95 | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| LibreYOLO26xl-pose | Pose (17 keypoints COCO) | 59,99 | 72,4 | 14,09 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26l-pose | Pose (17 keypoints COCO) | 36,28 | 71,1 | 8,82 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26m-pose | Pose (17 keypoints COCO) | 16,69 | 69,0 | 4,98 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26s-pose | Pose (17 keypoints COCO) | 11,72 | 66,3 | 4,03 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| LibreYOLO26n-pose | Pose (17 keypoints COCO) | 4,39 | 56,9 | 2,05 | Apache 2.0 | Hugging Face y libreria `libreyolo` |
| Modelos comparables de otras familias | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los productos de la propia familia LibreYOLO26 porque la informacion proporcionada no incluye resultados de modelos rivales de estimacion de pose.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo entrenado sobre COCO train2017 y Objects365 v2, hereda la distribucion de personas y escenas de esos datasets.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en falsos positivos de deteccion de personas o keypoints en escenas ambiguas, algo comun en detectores de una etapa.
- Contexto o idioma: el modelo no procesa texto ni lenguaje natural; la entrada es una imagen de 640 x 640. El rendimiento puede degradarse con personas pequenas, ocluidas o en posturas no representadas en COCO.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, por lo que permiten uso comercial; las atribuciones a los trabajos previos (D-FINE, PaddleClas, HGNetv2) figuran en el archivo `NOTICE` del repositorio y deben respetarse.
- Caveats para produccion: los resultados de benchmark figuran como `verified: false` en el model-index, es decir, no han sido verificados por un tercero; la latencia de 14,09 ms corresponde a una T4 y no se garantiza en otras GPUs; la libreria requiere `libreyolo` 1.10.0 o superior y descarga los pesos en el primer uso, lo que puede ralentizar el arranque inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint D-FINE de Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
- Modelo base LibreYOLO26xl: https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Variantes de la familia pose: [LibreYOLO26n-pose](https://huggingface.co/LibreYOLO/LibreYOLO26n-pose), [LibreYOLO26s-pose](https://huggingface.co/LibreYOLO/LibreYOLO26s-pose), [LibreYOLO26m-pose](https://huggingface.co/LibreYOLO/LibreYOLO26m-pose), [LibreYOLO26l-pose](https://huggingface.co/LibreYOLO/LibreYOLO26l-pose)
