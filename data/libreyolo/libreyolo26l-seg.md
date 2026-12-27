# LibreYOLO/LibreYOLO26l-seg

## Resumen

LibreYOLO26l-seg es el modelo de segmentacion de instancias de tamano "large" dentro de la familia LibreYOLO26, desarrollada por LibreYOLO. Es un detector YOLO con cabeza de segmentacion entrenado para localizar y segmentar las 80 clases del conjunto COCO, con una resolucion de entrada fija de 640 x 640 pixeles.

El modelo parte del backbone HGNetv2 inicializado con pesos de Objects365 de D-FINE, se preentrena sobre Objects365 v2 y se ajusta primero en deteccion sobre COCO train2017 (LibreYOLO26l) y despues en segmentacion sobre COCO train2017, que da lugar a esta variante. Consta de 33,13 millones de parametros y 106,1 GFLOPs, y consigue un Mask mAP 50:95 de 47,99 en COCO val2017, con una latencia de 10,52 ms en GPU T4.

Su relevancia radica en que se distribuye bajo licencia Apache 2.0 con pesos abiertos, biblioteca propia (`libreyolo`, desde la version 1.10.0) y sin las restricciones AGPL habituales de las implementaciones de referencia de YOLO, lo que facilita su integracion en pipelines comerciales en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa con backbone HGNetv2 y cabeza de segmentacion de instancias (familia LibreYOLO26) |
| Parametros totales | 33,13 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 640 x 640 pixeles |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision; etiquetas de clase en las 80 clases de COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (`LibreYOLO26l-seg.pt`, 133,6 MB, SHA-256 `0e8d1685bd43c9c431da8e688188f8ede2a45f83184c1e33f65f9500bbc03b57`) |

## Arquitectura y entrenamiento

Arquitectura de deteccion en una sola etapa de la serie LibreYOLO26, con backbone HGNetv2 y una cabeza orientada a segmentacion de instancias que produce mascaras por objeto ademas de las cajas. El coste computacional indicado es de 106,1 GFLOPs para una entrada de 640 x 640, con 33,13 M de parametros entrenables. No se detalla en la informacion disponible la estructura exacta de la cabeza de mascaras ni el uso de modulos adicionales de asignacion o decodificacion.

El entrenamiento se ejecuta en cuatro fases documentadas: (1) el backbone HGNetv2 parte del checkpoint de Objects365 de D-FINE (`dfine_l_obj365.pth`), inicializado a su vez con pesos ImageNet de PaddleClas; (2) se entrena el detector completo sobre Objects365 v2, generando LibreYOLO26l-obj365; (3) se ajusta sobre COCO train2017, generando LibreYOLO26l; (4) se ajusta ese detector para segmentacion de instancias sobre COCO train2017, lo que produce este modelo. No se reportan en la informacion disponible el numero de tokens o imagenes vistas, la composicion exacta del dataset mas alla de Objects365 v2 y COCO, ni el uso de RLHF o DPO, que no aplican a un modelo de vision de este tipo.

## Capacidades

- Segmentacion de instancias en tiempo real: genera mascaras y cajas para las 80 clases de COCO a partir de imagenes de 640 x 640.
- Deteccion de objetos como tarea derivada del mismo backbone y cabeza (el modelo base LibreYOLO26l reporta 56,0 box mAP en COCO).
- Inferencia de baja latencia: 10,52 ms por imagen en GPU T4 segun la tabla del autor.
- Integracion directa con la biblioteca `libreyolo` mediante `LibreYOLO("LibreYOLO26l-seg.pt")`, con opcion de guardado de resultados (`save=True`) y descarga automatica de pesos en el primer uso.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingue; es un modelo puramente visual.
- No se documentan capacidades de vision-lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Analisis de trafico y conteo de vehiculos: el modelo puede procesar fotogramas de camaras de vigilancia a 640 x 640 segmentando coches, autobuses, peatones y senales con 48,0 Mask mAP, adecuado para pipelines de conteo y ocupacion en tiempo real sobre GPU de gama media.
- Control de calidad industrial: segmentacion de piezas y defectos sobre imagenes de linea de produccion, aprovechando la velocidad de 10,52 ms en T4 para inspeccionar varias decenas de imagenes por segundo y calcular areas o contornos de forma automatica.
- Segmentacion para imagen medica o agricultura de precision: separacion de instancias (plantas, frutos, lesiones visibles) en imagenes aereas o de campo, usando las mascaras para estimar superficies y densidades por region.
- Preprocesado para modelos generativos: extraccion de mascaras de objetos para edicion de imagen (inpainting, reemplazo de fondo) en herramientas creativas, donde la licencia Apache 2.0 permite uso comercial sin restricciones copyleft.
- Robotica y conduccion asistida: segmentacion de obstaculos y clases relevantes en el entorno cercano, con inferencia en tiempo real embebida en un bucle de percepcion que consume las mascaras para planificacion de trayectorias.
- Anotacion automatica de datasets: generacion de pseudoetiquetas de segmentacion sobre imagenes nuevas, revisables por humanos, para acelerar la creacion de datasets propios antes de un ajuste fino del modelo.
- Vigilancia y analitica de aforo: segmentacion de personas en escenas interiores o exteriores para estimar ocupacion y evitar aglomeraciones, integrable en flujos de video con bibliotecas como OpenCV o `libreyolo`.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`) y tabla comparativa de la familia LibreYOLO26-seg:

| Modelo | Mask mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,5 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| **LibreYOLO26l-seg** | **47,99 (48,0 en tabla)** | **33,13** | **106,1** | **10,52** |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

El model-index oficial registra 47,99 de Mask mAP 50:95 sobre COCO val2017, mientras que la tabla de la model card redondea a 48,0. No se han publicado resultados de benchmarks adicionales (por ejemplo, box mAP de esta variante, mAP 50 o mAP 75) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,13 M de parametros en precision completa el peso ronda los 133,6 MB en el archivo `.pt`, por lo que la huella de memoria en FP32 es de aproximadamente 0,13-0,2 GB mas el coste de activaciones a 640 x 640.
- GPU recomendadas: el autor reporta latencia en NVIDIA T4 (10,52 ms), lo que situa el objetivo en GPUs de centro de datos de gama baja-media; tambien cabe en A100, H100, L4 y RTX 4090 con margen sobrado.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 3060 en adelante) dado el tamano del modelo.
- Opciones de despliegue: biblioteca `libreyolo` (via `pip install -U libreyolo`, version 1.10.0 o superior) con la API `LibreYOLO("LibreYOLO26l-seg.pt")`. No se documentan en la informacion disponible exportaciones a ONNX, TensorRT, OpenVINO, TFLite, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de vision de este tipo.
- Latencia y throughput: 10,52 ms por imagen en T4 segun el autor, lo que equivale a unos 95 fotogramas por segundo en un solo dispositivo, sin contabilizar preprocesado ni postprocesado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Mask mAP 50:95 (COCO) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LibreYOLO26l-seg | 33,13 M | 640 x 640 | 47,99 | Apache 2.0 | Hugging Face, biblioteca `libreyolo` |
| LibreYOLO26m-seg | 13,41 M | 640 x 640 | 45,4 | Apache 2.0 | Hugging Face |
| LibreYOLO26xl-seg | 57,46 M | 640 x 640 | 49,5 | Apache 2.0 | Hugging Face |
| Alternativas externas (YOLO11-seg, YOLOv8-seg, RT-DETR-seg) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de otros proyectos no se ha incluido con cifras porque la informacion proporcionada no contiene sus resultados; la tabla se limita a las variantes de la misma familia documentadas por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgo en la informacion disponible; al entrenarse sobre Objects365 v2 y COCO, hereda la distribucion y los sesgos de anotacion de ambos conjuntos (predominio de categorias y escenas de paises occidentales, clases de COCO limitadas a 80).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos en deteccion y segmentacion, especialmente con objetos pequenos, oclusiones o clases infrarepresentadas; el mAP de 47,99 implica errores de localizacion y mascara significativos.
- Limitaciones de alcance: solo reconoce las 80 clases de COCO; para dominios especificos (medico, industrial, aereo) requiere ajuste fino. La entrada es fija a 640 x 640, lo que penaliza objetos muy pequenos o muy grandes en la imagen original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con obligacion de conservar avisos de copyright y el archivo NOTICE, que recoge las atribuciones a los trabajos previos (D-FINE, PaddleClas y otros).
- Caveats para produccion: los resultados de benchmark estan marcados como `verified: false` en el model-index, por lo que no han sido reproducidos de forma independiente. La latencia reportada (10,52 ms) es en T4 y no se desglosa por fase, por lo que en otros dispositivos o con preprocesado/postprocesado el rendimiento real puede variar. No hay datos publicados sobre cuantizacion ni exportacion a formatos de inferencia optimizados, lo que obliga a validar el despliegue en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-seg
- Repositorio GitHub principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper y resultados: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion completa de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Checkpoint base D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_l_obj365.pth
- Dataset COCO: https://huggingface.co/datasets/detection-datasets/coco
