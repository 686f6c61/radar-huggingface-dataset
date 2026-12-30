# LibreYOLO/LibreYOLO26l

## Resumen

LibreYOLO26l es un detector de objetos en tiempo real de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO y publicado bajo licencia Apache 2.0. Detecta las 80 clases de COCO a partir de imagenes de entrada de 640 x 640 pixeles, con 31,39 millones de parametros y 95,1 GFLOPs, y alcanza 55,97 de box mAP 50:95 en COCO val2017.

Se trata de la variante grande de la familia, que incluye los tamanos n, s, m, l y xl, ademas de variantes especializadas para segmentacion, pose, objetos orientados (OBB), clasificacion y un punto de partida preentrenado en Objects365. El modelo se deriva por fine-tuning desde LibreYOLO26l-obj365 y esta pensado para aplicaciones de vision por computador que requieren deteccion rapida en produccion.

Su relevancia actual radica en que combina precision competitiva con una licencia permisiva (Apache 2.0) y una libreria propia de codigo abierto, lo que facilita el despliegue comercial en pipelines de vision sin las restricciones habituales de otras familias YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa con backbone HGNetv2 (inicializado desde D-FINE Objects365) |
| Parametros totales | 31,39 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (vision); las 80 clases de COCO se expresan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint .pt de PyTorch (libreria libreyolo); tamano del repo 0,1 GB |
| Tarea | Object detection (box mAP) |
| FLOPs | 95,1 GFLOPs |
| Tiempo de inferencia en T4 | 8,54 ms |
| Dataset de entrenamiento | detection-datasets/coco; preentrenamiento en Objects365 v2 |
| Modelo base | LibreYOLO/LibreYOLO26l-obj365 (fine-tuning) |

## Arquitectura y entrenamiento

LibreYOLO26l es un detector de objetos de una sola etapa con backbone HGNetv2. Segun la model card, el backbone parte del checkpoint Objects365 de D-FINE (`dfine_l_obj365.pth`), que a su vez se inicializo con pesos ImageNet de PaddleClas. Posteriormente se entreno el detector completo sobre Objects365 v2, generando el modelo `LibreYOLO26l-obj365`, y el modelo aqui descrito se obtiene por fine-tuning sobre el dataset COCO (80 clases) con entradas de 640 x 640 pixeles.

La model card no detalla el numero exacto de tokens de imagen ni la composicion completa del dataset de fine-tuning, ni menciona el uso de RLHF o DPO, tecnicas que no aplican a este tipo de modelo. El methodology de evaluacion y fine-tuning se documenta en el repositorio de paper de LibreYOLO26. Una innovacion destacable es la evaluacion complementaria con RF100-VL, un benchmark de 100 datasets del mundo real que mide la capacidad de aprendizaje con datos propios; en esa prueba LibreYOLO26l obtiene 60,9 mAP.

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases de COCO, con salida de cajas delimitadoras y puntuaciones de confianza.
- Inferencia rapida: 8,54 ms por imagen en una GPU Tesla T4 con entrada de 640 x 640 pixeles.
- Buen rendimiento de fine-tuning: 60,9 mAP en RF100-VL, superior a otros YOLO populares de tamano similar segun el autor.
- Variantes de la misma familia para tareas relacionadas: segmentacion de instancias (48,0 mask mAP), pose (71,1 keypoint mAP), objetos orientados (42,0 rotated mAP) y clasificacion (82,4 top-1), lo que facilita reutilizar la arquitectura en distintos flujos.
- Punto de partida preentrenado en Objects365 v2 (37,5 mAP) para escenarios con clases fuera de COCO.
- Integracion mediante la libreria `libreyolo` (a partir de la version 1.10.0), con API de Python: `LibreYOLO("LibreYOLO26l.pt")` y llamada directa sobre imagenes.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo exclusivamente de vision.

## Casos de uso

- Vigilancia y seguridad en tiempo real: el modelo procesa fotogramas de 640 x 640 en 8,54 ms en una T4, lo que permite analizar flujos de video a varias decenas de FPS por GPU y detectar personas, vehiculos o equipos en escenas urbanas.
- Automatizacion de control de calidad industrial: con fine-tuning sobre imagenes propias (respaldado por los 60,9 mAP de RF100-VL), se puede entrenar para detectar defectos o piezas mal colocadas en cadenas de produccion.
- Conteo y analisis de trafico: la deteccion de clases COCO como coche, autobus, motocicleta o persona sirve para contar vehiculos y estimar ocupacion en carreteras o parkings.
- Sistemas de vision embebidos en edge: al ser un modelo compacto (31,39 M de parametros, repo de 0,1 GB), puede desplegarse en dispositivos con GPU modestas o en servidores con varias instancias en paralelo.
- Preprocesamiento para pipelines de analisis documental o retail: detectar objetos, productos o personas en imagenes antes de pasarlas a modelos de reconocimiento o clasificacion mas costosos.
- Investigacion en vision por computador: la licencia Apache 2.0 y la disponibilidad de toda la familia (deteccion, segmentacion, pose, OBB, clasificacion) permiten usarlo como linea base reproducible en experimentos academicos y comparativas de detectores en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Box mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| **LibreYOLO26l** | **55,97 (56,0)** | **31,39** | **95,1** | **8,54** |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Otros resultados de la familia para la variante l, segun la tabla de la model card:

| Tarea | Metrica | LibreYOLO26l | LibreYOLO26xl |
|---|---|---:|---:|
| Segmentacion | Mask mAP | 48,0 | 49,5 |
| Pose | Keypoint mAP | 71,1 | 72,4 |
| Objetos orientados | Rotated mAP | 42,0 | 43,3 |
| Clasificacion | Top-1 | 82,4 | 84,3 |
| Objects365 | mAP | 37,5 | 40,6 |

Fine-tuning: 60,9 mAP en RF100-VL (promedio de 100 datasets del mundo real), superior a otros YOLO populares de tamano similar segun el autor, sin datos numericos adicionales desglosados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 31,39 M de parametros en precision FP32 el peso del modelo ronda unos 125 MB, por lo que la memoria necesaria en inferencia es pequena (del orden de cientos de MB a 1-2 GB segun tamano de lote y resolucion).
- GPU recomendadas: segun el autor, 8,54 ms por imagen en una NVIDIA Tesla T4, lo que situa a la T4 y GPUs equivalentes o superiores (L4, A10G, A100, H100, RTX 4090) como opciones validas para produccion.
- GPU de consumo: por el bajo numero de parametros y FLOPs (95,1 GFLOPs), cabe con holgura en cualquier GPU de consumo con CUDA, incluidas RTX 3060, RTX 4060, RTX 4070 y RTX 4090; no se publican medidas especificas para estas tarjetas.
- Opciones de despliegue: la libreria oficial `libreyolo` (pip install -U libreyolo) es la via documentada. No se mencionan exportaciones a otros formatos (ONNX, TensorRT, GGUF) ni integraciones con vLLM, llama.cpp u Ollama, que en cualquier caso no aplican a un detector visual.
- Latencia y throughput: 8,54 ms por imagen en T4 a 640 x 640 (equivale a unos 117 FPS teoricos por GPU con lote 1, sin tener en cuenta el resto del pipeline).

## Comparativa con modelos similares

La model card no incluye una comparativa numerica frente a modelos externos concretos; solo afirma que en RF100-VL obtiene 60,9 mAP, "superior a otros YOLO populares de tamano similar". Por tanto, los datos comparativos frente a alternativas de la misma categoria no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto/Entrada | Box mAP (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26l | 31,39 M | 640 x 640 px | 55,97 | Apache 2.0 | Hugging Face, libreria libreyolo |
| LibreYOLO26m | 12,37 M | 640 x 640 px | 52,4 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl | 55,18 M | 640 x 640 px | 57,7 | Apache 2.0 | Hugging Face |
| Otros YOLO de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las metricas son declaradas por el autor y aparecen marcadas como `verified: false` en el model-index; conviene validarlas de forma independiente antes de decisiones criticas.
- Entrenado exclusivamente para las 80 clases de COCO: no detecta categorias fuera de ese conjunto salvo que se haga fine-tuning o se use el checkpoint preentrenado en Objects365.
- En escenas con objetos pequenos, oclusiones severas o condiciones de iluminacion adversas, el rendimiento de cualquier detector YOLO tiende a degradarse; no hay datos especificos de LibreYOLO26l para estos casos.
- Es un modelo de vision sin comprension del lenguaje ni capacidad de razonamiento; las etiquetas de salida son identificadores de clase COCO en ingles, sin traduccion ni descripcion contextual.
- No se detalla en la informacion disponible si los pesos se distribuyen en formatos adicionales al checkpoint `.pt` de PyTorch, lo que puede limitar el despliegue en entornos que no usen Python.
- El tamano del repo (0,1 GB) y los pesos descargados en el primer uso implican que el despliegue en dispositivos muy restringidos en almacenamiento requiere revisar el formato final.
- La licencia Apache 2.0 permite uso comercial, pero no se especifica informacion sobre datos de entrenamiento de terceros (D-FINE, PaddleClas, Objects365 v2) y sus condiciones; conviene revisar esas fuentes antes de un despliegue comercial.
- No se han documentado sesgos ni riesgos de alucinacion propios de modelos generativos, pero como sistema de deteccion puede producir falsos positivos y falsos negativos que deben gestionarse con umbrales de confianza adecuados.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l
- Repositorio GitHub de la libreria: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365
- Checkpoint D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- RF100-VL: https://rf100-vl.org
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
