# LibreYOLO/LibreYOLO26xl-seg

## Resumen

LibreYOLO26xl-seg es el modelo de segmentacion de instancias de mayor tamano de la familia LibreYOLO26, desarrollada por el proyecto LibreYOLO. Se trata de un modelo de vision por computador en tiempo real que predice mascaras de instancia para las 80 clases del conjunto COCO a partir de entradas de 640 x 640 pixeles, con 57,46 millones de parametros y 189,0 GFLOPs por imagen.

El modelo se obtiene mediante un ajuste fino (finetune) a partir del detector LibreYOLO/LibreYOLO26xl, que a su vez deriva de una cascada de entrenamiento sobre Objects365 v2 y COCO train2017 partiendo del backbone HGNetv2 de D-FINE. Alcanza un Mask mAP 50:95 de 49,5 en COCO val2017, lo que lo situa en la gama alta de la serie, por encima de las variantes n, s, m y l.

Su relevancia reside en que ofrece un modelo de segmentacion de instancias con licencia Apache 2.0, libreria propia (`libreyolo`, a partir de la version 1.10.0) y pesos de 231,4 MB, lo que facilita su integracion en pipelines de produccion sin las restricciones de licencia de otras familias YOLO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (LibreYOLO26) con cabeza de segmentacion; backbone HGNetv2 |
| Parametros totales | 57,46 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (LibreYOLO26xl-seg.pt, 231,4 MB, SHA-256 a0d9b15c2a89565f05b30e854354a18e1b4bbde3ccd6be143403295349a1cf9b) |

Otros datos tecnicos: coste computacional de 189,0 GFLOPs; latencia de 16,13 ms en GPU T4; tarea `image-segmentation`; 80 clases COCO.

## Arquitectura y entrenamiento

LibreYOLO26xl-seg es un modelo de segmentacion de instancias de la familia YOLO, con backbone HGNetv2 y una cabeza de segmentacion que produce mascaras por instancia ademas de las cajas. La entrada estandar es de 640 x 640 pixeles y la salida cubre las 80 clases de COCO. La model card no detalla la composicion interna de la cabeza ni detalles de la decodificacion, por lo que estos datos quedan como no disponibles.

El proceso de entrenamiento se documenta en cuatro etapas: (1) el backbone HGNetv2 parte del checkpoint de D-FINE sobre Objects365 (`dfine_x_obj365.pth`), que a su vez inicio desde pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, lo que da lugar a LibreYOLO26xl-obj365; (3) se ajusta sobre COCO train2017, obteniendo LibreYOLO26xl; y (4) se ajusta ese detector para segmentacion de instancias sobre COCO train2017, generando este modelo. No se indica en la informacion disponible el numero de tokens, el uso de RLHF/DPO (no aplica a vision) ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Segmentacion de instancias en tiempo real: predice mascaras por objeto para las 80 clases de COCO.
- Deteccion de objetos: hereda la capacidad de deteccion del detector base LibreYOLO26xl (box mAP de 57,7 en COCO segun la tabla de la familia).
- Entrada de imagen fija de 640 x 640 pixeles.
- Inferencia de baja latencia: 16,13 ms por imagen en GPU T4.
- Integracion con la libreria `libreyolo` (version 1.10.0 o superior) mediante la clase `LibreYOLO`.
- Soporte de guardado de resultados visuales (`save=True` en la API de ejemplo).
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Analisis de trafico y conteo de vehiculos: el modelo segmenta coches, autobuses, motocicletas y personas con mascaras por instancia, lo que permite contar y medir areas ocupadas en flujos de video con latencia de ~16 ms en T4.
- Control de calidad en linea de produccion: la segmentacion de instancias permite delimitar piezas y detectar defectos o huecos en imagenes industriales, integrándose en un pipeline que procesa frames de camara con `libreyolo`.
- Robotica y navegacion autonoma: la mascara por objeto aporta contornos utiles para planificacion de trayectorias y evitacion de obstaculos en robots moviles, con modelos de 231,4 MB desplegables en hardware de borde.
- Moda y comercio electronico: segmentacion de prendas y productos para recorte automatico de fondos, generacion de catalogos y pruebas virtuales, aprovechando las mascaras de instancia de las clases COCO (persona, mochila, bolso, etc.).
- Videovigilancia y analisis de escenas: deteccion y segmentacion de personas y objetos en camaras con entrada 640 x 640, usando la latencia baja para procesar multiples flujos por GPU.
- Agricultura de precision: segmentacion de plantas, animales y equipos en imagenes de campo para estimar cobertura foliar o contar individuos, con ajuste fino posterior sobre el modelo Apache 2.0.
- Investigacion en vision por computador: uso como baseline de segmentacion de instancias con licencia permisiva para comparar arquitecturas YOLO y reproducir resultados.

## Benchmarks y rendimiento

Resultados declarados por el autor en COCO val2017 (metricas no verificadas, `verified: false`):

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| **LibreYOLO26xl-seg** | **49,5** | **57,46** | **189,0** | **16,13** |

No se han publicado en la informacion disponible resultados de benchmarks frente a modelos de otras familias (por ejemplo, YOLO de Ultralytics o Mask R-CNN).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 57,46 M de parametros en precision FP32 los pesos ocupan aproximadamente 230 MB, y la memoria total dependera del tamano de lote y de las activaciones a 640 x 640.
- GPU de referencia del autor: NVIDIA T4, con 16,13 ms por imagen.
- GPU recomendadas: T4 (perfil de latencia declarado), asi como A100, H100 o RTX 4090 para mayor throughput; no se publican mediciones en esas GPU.
- Cabe en GPU de consumo: si, el modelo de 231,4 MB es compatible con GPU de consumo con suficiente VRAM, aunque no se especifican modelos concretos ni valores de VRAM.
- Opciones de despliegue: libreria `libreyolo` (instalacion `pip install -U libreyolo`, version 1.10.0 o superior); no se mencionan exports a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,13 ms por imagen en T4 (unos 62 FPS teoricos por flujo); no se publica throughput en otros aceleradores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26xl-seg | 57,46 M | 640 x 640 px | Mask mAP 49,5 (COCO val2017) | Apache 2.0 | Hugging Face, libreria libreyolo |
| LibreYOLO26l-seg | 33,13 M | 640 x 640 px | Mask mAP 48,0 | Apache 2.0 | Hugging Face, libreria libreyolo |
| LibreYOLO26xl (deteccion) | No disponible en la informacion | 640 x 640 px | Box mAP 57,7 | Apache 2.0 | Hugging Face, libreria libreyolo |
| LibrasYOLO26xl-pose | No disponible en la informacion | 640 x 640 px | Keypoint mAP 72,4 | Apache 2.0 | Hugging Face, libreria libreyolo |

No se dispone en la informacion proporcionada de comparativas frente a modelos de segmentacion de instancias de otras familias (Ultralytics, Mask R-CNN, DETR), por lo que no se incluyen datos de esas alternativas.

## Limitaciones y advertencias

- Las metricas de benchmark estan marcadas como no verificadas (`verified: false`) en el model-index del autor; conviene reproducirlas antes de usarlas como referencia contractual.
- El modelo esta entrenado sobre las 80 clases de COCO; los objetos fuera de ese vocabulario no se segmentaran correctamente.
- Entrada fija de 640 x 640 pixeles: objetos muy pequenos o escenas de alta resolucion pueden requerir redimensionado y perder detalle.
- Riesgo de alucinacion visual: como cualquier detector, puede producir mascaras o cajas espurias en escenas con oclusiones, baja iluminacion o clases poco representadas en COCO.
- No se documentan sesgos demograficos ni de escena; COCO tiene una distribucion sesgada hacia ciertas categorias y contextos.
- Licencia Apache 2.0 en los pesos; el archivo NOTICE incluye creditos a trabajos previos (D-FINE, PaddleClas, Objects365) que deben respetarse en redistribuciones.
- La libreria `libreyolo` requiere la version 1.10.0 o superior; versiones anteriores no cargaran estos pesos.
- No se detallan requisitos de VRAM ni soporte de cuantizacion, por lo que el despliegue en hardware muy limitado requiere validacion propia.
- El modelo no procesa texto ni lenguaje natural; no debe usarse para tareas de VLM, descripcion de imagenes ni comandos en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-seg
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Documentacion de modelos LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base (deteccion): https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Checkpoint D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_x_obj365.pth
