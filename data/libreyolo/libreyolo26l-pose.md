# LibreYOLO/LibreYOLO26l-pose

## Resumen

LibreYOLO26l-pose es un modelo de estimacion de pose (deteccion de puntos clave) en tiempo real desarrollado por LibreYOLO, correspondiente a la variante grande ("l") de la familia LibreYOLO26. Detecta personas y localiza los 17 puntos clave del esqueleto definidos en COCO sobre imagenes de entrada de 640 x 640 pixeles, utilizando el pipeline `keypoint-detection`. Se distribuye como un checkpoint de 147,3 MB (formato `.pt`, compatible con la libreria `libreyolo` a partir de la version 1.10.0) bajo licencia Apache 2.0.

El modelo resuelve el problema de estimacion de pose multi-persona con requisitos de latencia compatibles con aplicaciones en tiempo real, ofreciendo 71,1 de Keypoint mAP 50:95 en COCO val2017 con 36,28 millones de parametros, 99,2 GFLOPs y 8,82 ms de latencia por inferencia en una GPU T4. Se posiciona como una alternativa abierta (Apache 2.0) dentro de la gama de detectores YOLO, con variantes desde "n" (4,39 M de parametros) hasta "xl" (59,99 M).

Es relevante ahora porque amplia el ecosistema LibreYOLO26 con una tarea especifica de pose estimation, manteniendo coherencia de arquitectura y licencia permisiva frente a otros modelos del mismo espacio, y porque el checkpoint deriva de un linaje de entrenamiento documentado (pretraining en Objects365 v2 seguido de fine-tuning en COCO train2017).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO con backbone HGNetv2 (familia LibreYOLO26) |
| Parametros totales | 36,28 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de entrada 640 x 640) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch, 147,3 MB, SHA-256 `47d8b6d8028870860a65e0d4b0807883fc0a4bf9ff55da54826cff1e716d3cfa`) |

Otros datos tecnicos: 99,2 GFLOPs, latencia de 8,82 ms en GPU T4, tarea `keypoint-detection`, libreria `libreyolo`, dataset de evaluacion COCO val2017, modelo base `LibreYOLO/LibreYOLO26l` (fine-tuning).

## Arquitectura y entrenamiento

LibreYOLO26l-pose emplea una arquitectura de detector de una etapa de la familia YOLO con backbone HGNetv2, segun se documenta en la model card. El modelo recibe imagenes de 640 x 640 pixeles y produce detecciones de persona junto con 17 puntos clave por persona segun el esquema COCO. No se detallan en la informacion disponible el modulo de cuello (neck/FPN) ni la cabeza especifica de keypoints, ni si emplea tecnicas como decodificacion especulativa o attention lineal (no aplicables a un detector convolucional de este tipo).

El proceso de entrenamiento documentado es en cuatro etapas: (1) el backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE (`dfine_l_obj365.pth`), que a su vez parte de pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, dando `LibreYOLO26l-obj365`; (3) se hace fine-tuning sobre COCO train2017, obteniendo `LibreYOLO26l`; (4) se hace fine-tuning de ese detector para estimacion de pose sobre COCO train2017, produciendo este modelo. No se indica en la informacion disponible el numero de tokens/epochs, la composicion detallada del dataset, ni si se empleo RLHF/DPO (no aplica a un modelo de vision).

## Capacidades

- Deteccion de personas y estimacion de pose multi-persona con 17 puntos clave COCO por persona.
- Estimacion de pose en tiempo real sobre imagenes de 640 x 640 pixeles.
- Inferencia de una sola pasada en imagenes estaticas mediante la API `LibreYOLO(...)` de la libreria `libreyolo`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general (VQA) ni audio, ya que es un modelo especializado en keypoint detection.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se documentan capacidades multilingues (modelo puramente visual).
- No se documentan modos especiales como thinking mode, vision general o audio.

## Casos de uso

- Videovigilancia y analitica de aforo: el modelo estima la pose de varias personas en 8,82 ms sobre T4 a 640 x 640, lo que permite procesar flujos de video en tiempo real para detectar caidas, aglomeraciones o posturas anomalas.
- Analisis de ergonomia y seguridad laboral: la deteccion de 17 puntos clave COCO permite inferir posturas de trabajadores en entornos industriales y alertar sobre movimientos de riesgo o levantamientos incorrectos.
- Deporte y biomecanica: la estimacion de esqueletos permite medir angulos articulares y trayectorias en video de entrenamiento, con la precision de 71,1 Keypoint mAP 50:95 y la latencia baja de la variante "l".
- Rehabilitacion y seguimiento fisioterapeutico: los 17 puntos clave y la deteccion de personas permiten comparar posturas del paciente frente a una referencia en sesiones grabadas o en directo.
- Interaccion persona-maquina y animacion: se puede usar como fuente de esqueletos para conduccion de avatares o control gestual en aplicaciones de realidad aumentada, gracias al formato estandar COCO de 17 keypoints.
- Control de calidad en procesos con presencia humana: en lineas de produccion, el modelo puede verificar la posicion y postura de operarios respecto a zonas de seguridad, integrusing detecciones en pipelines de inspeccion visual.
- Sistemas de vigilancia de caidas en residencias de mayores: la precision mAP 50:95 de 71,1 y la variante "l" con 36,28 M de parametros ofrecen un equilibrio entre exactitud y coste de despliegue para camaras fijas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por Hugging Face; *verified: false*):

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| **LibreYOLO26l-pose** | **71,1** | **36,28** | **99,2** | **8,82** |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

Dataset de evaluacion: COCO val2017. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, por tratarse de un modelo de vision especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica en la informacion disponible. Como referencia orientativa, un modelo de 36,28 M de parametros en FP32 ocupa aproximadamente 145 MB solo en pesos, por lo que en FP16 ocupa alrededor de 72 MB, mas el activaciones asociadas a entradas de 640 x 640; no hay dato oficial confirmado.
- GPU recomendadas: la model card reporta latencia en GPU T4 (8,82 ms). No se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabida en GPU de consumo: no se documenta explicitamente, pero el tamano de pesos (147,3 MB el checkpoint `.pt`) sugiere que cabria en GPUs de consumo actuales; no se confirma oficialmente.
- Opciones de despliegue: la via oficial es la libreria `libreyolo` (`pip install -U libreyolo`, API `LibreYOLO("LibreYOLO26l-pose.pt")`). No se documentan en la informacion disponible exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,82 ms por inferencia en GPU T4 segun la model card. No se reporta throughput (imagenes/segundo) oficial.

## Comparativa con modelos similares

Comparativa dentro de la propia familia LibreYOLO26-pose (mismos datos y licencia, variando solo tamano):

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 | Apache 2.0 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 | Apache 2.0 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 | Apache 2.0 |
| **LibreYOLO26l-pose** | **71,1** | **36,28** | **99,2** | **8,82** | Apache 2.0 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 | Apache 2.0 |

No se han incluido en la informacion disponible modelos de terceros (por ejemplo, otras familias de estimacion de pose) con cifras comparables; por tanto, la comparativa con alternativas externas queda como **no disponible**.

## Limitaciones y advertencias

- Los resultados del model-index estan marcados como `verified: false`: son datos declarados por el autor y no han sido comprobados de forma independiente.
- No se documentan sesgos conocidos del modelo en la informacion disponible; como modelo entrenado principalmente sobre COCO y Objects365, cabe esperar los sesgos inherentes a esos datasets (no confirmado por el autor).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la estimacion de puntos clave puede producir falsas detecciones o keypoints mal localizados en oclusiones extremas o imagenes de baja resolucion; no se cuantifica en la informacion disponible.
- Limitaciones de contexto o idioma: al ser un modelo de vision no tiene contexto textual ni capacidades linguisticas; no se documentan limitaciones de idioma.
- Restricciones de licencia: pesos bajo Apache 2.0, lo que permite uso comercial con atribucion y cumplimiento de la licencia; los creditos de trabajos previos estan en el archivo NOTICE.
- Caveats para produccion: la resolucion de entrada fija es 640 x 640; no se documentan optimizaciones de despliegue (exportacion a ONNX/TensorRT) ni cuantizacion disponible; la inferencia oficial depende de la libreria `libreyolo` a partir de la version 1.10.0; la latencia reportada es sobre GPU T4, no sobre hardware de consumo.
- El modelo no esta disenado para tareas generales de vision (clasificacion, segmentacion, deteccion de objetos sin persona) ni para dialogo o generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-pose
- Coleccion LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Repositorio principal en GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper / metodologia: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook quickstart (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Modelo Objects365 base: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Checkpoint D-FINE Objects365 (`dfine_l_obj365.pth`): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Variante small: https://huggingface.co/LibreYOLO/LibreYOLO26s-pose
- Variante medium: https://huggingface.co/LibreYOLO/LibreYOLO26m-pose
- Variante nano: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose
- Variante xl: https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
- Dataset COCO (referenciado): https://huggingface.co/datasets/detection-datasets/coco
- Activos graficos del modelo: https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets
