# LibreYOLO/LibreYOLO26m

## Resumen

LibreYOLO26m es un detector de objetos en tiempo real de tamano medio desarrollado por LibreYOLO, entrenado para reconocer las 80 clases del conjunto COCO con entradas de 640 x 640 pixeles. Forma parte de la familia LibreYOLO26, que cubre las tareas de deteccion, segmentacion, pose, orientacion (OBB), clasificacion y un variante entrenada sobre Objects365, en cinco escalas (n, s, m, l y xl).

El modelo resuelve la deteccion de objetos en entornos donde la latencia importa: con 12,37 millones de parametros y 38,7 GFLOPs alcanza 52,4 mAP en COCO val2017 con unos 4,70 ms por imagen en una GPU T4. Se deriva por fine-tuning de LibreYOLO26m-obj365, que a su vez parte de un backbone HGNetv2 inicializado con pesos de D-FINE y PaddleClas.

Su relevancia actual reside en la combinacion de precision competitiva frente a YOLOs de tamano similar, una puntuacion de 60,2 mAP en el benchmark de fine-tuning RF100-VL y una licencia Apache 2.0, mas permisiva que la de otras implementaciones YOLO de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos en una sola etapa con backbone HGNetv2 (familia LibreYOLO26, derivada de D-FINE) |
| Parametros totales | 12,37 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision; sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos PyTorch (.pt) cargados mediante la libreria `libreyolo` |
| Tarea | Deteccion de objetos (object-detection) |
| Clases | 80 clases COCO |
| FLOPs | 38,7 G |
| Latencia en T4 | 4,70 ms por imagen |
| Modelo base | LibreYOLO/LibreYOLO26m-obj365 |

## Arquitectura y entrenamiento

LibreYOLO26m es un detector de una sola etapa con backbone HGNetv2, la arquitectura empleada por la familia D-FINE. El pipeline de entrenamiento documentado por el autor consta de tres pasos: el backbone parte del checkpoint de Objects365 de D-FINE (`dfine_m_obj365.pth`), inicializado a su vez con pesos de ImageNet de PaddleClas; a continuacion se entrena el detector completo sobre Objects365 v2, lo que produce LibreYOLO26m-obj365; finalmente se realiza un fine-tuning sobre COCO para obtener el modelo publicado aqui. La model card no detalla el numero de tokens (no aplica), la composicion exacta del dataset de fine-tuning ni si se emplearon tecnicas de alineacion como RLHF o DPO (no aplicables a un detector).

Entre las innovaciones destacables de la familia se encuentra la evaluacion de capacidad de aprendizaje con RF100-VL, un protocolo que entrena el modelo en 100 conjuntos de datos reales y promedia las puntuaciones; LibreYOLO26m obtiene 60,2 mAP en dicho benchmark, superior a otros YOLOs populares del mismo tamano segun la grafica de la model card. El modelo tambien demuestra transferencia desde el preentrenamiento en Objects365, lo que mejora la precision frente a entrenar directamente sobre COCO.

## Capacidades

- Deteccion de objetos en tiempo real sobre las 80 clases COCO con imagenes de entrada de 640 x 640 pixeles.
- Prediccion de cajas delimitadoras con 52,38 mAP (Box mAP 50:95) en COCO val2017.
- Fine-tuning sobre conjuntos de datos propios: 60,2 mAP en RF100-VL, con buena capacidad de aprendizaje con imagenes nuevas.
- Inferencia de baja latencia (4,70 ms en T4), apta para flujos de video en directo.
- Variantes hermanas de la misma familia para segmentacion (mask mAP 45,4), pose (keypoint mAP 69,0), orientacion (rotated mAP 41,2) y clasificacion (top-1 79,9), lo que facilita cubrir varias tareas con la misma API.
- API de inferencia sencilla mediante la libreria `libreyolo` (carga del modelo, inferencia y guardado de resultados con `save=True`).
- No dispone de capacidades de lenguaje, tool calling, agentes, vision-lenguaje ni audio.

## Casos de uso

- Videovigilancia y analisis de trafico en tiempo real: con 4,70 ms por imagen en T4, el modelo puede procesar multiples flujos de camara a 25-30 FPS por GPU, detectando personas, vehiculos y senales con la precision de 52,4 mAP.
- Automatizacion de inventario y logistica: deteccion de cajas y productos en cintas transportadoras o almacenes, donde la escala media (12,37 M de parametros) equilibra precision y coste de despliegue en GPUs de borde.
- Sistemas de conteo y control de aforo: seguimiento de personas en espacios publicos; la baja latencia permite integrarlo en pipelines de conteo en directo sin hardware de gama alta.
- Preetiquetado para construccion de datasets: el modelo puede generar anotaciones preliminares sobre imagenes nuevas y reducirlas a revision humana, aprovechando la buena transferencia demostrada en RF100-VL.
- Deteccion de defectos en lineas de fabricacion: fine-tuning sobre imagenes propias de la planta (el protocolo RF100-VL indica que el modelo aprende bien con conjuntos de datos pequenos y reales) para localizar piezas danadas en tiempo real.
- Robotica y vehiculos autonomos de baja velocidad: integracion de la salida de cajas en bucles de percepcion a 640 x 640, donde los 38,7 GFLOPs permiten ejecucion embarcada con GPU moderada.
- Analisis de imagenes medicas o agricolas como etapa inicial de cribado: deteccion de regiones de interes antes de un modelo mas pesado, aprovechando el bajo coste por imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en COCO val2017, junto con las cifras de la tabla comparativa de la model card para la familia LibreYOLO26:

| Modelo | Box mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| **LibreYOLO26m** | **52,4** | **12,37** | **38,7** | **4,70** |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

Otros resultados declarados para la variante m de la familia (misma arquitectura, otras cabezas): 45,4 mask mAP (segmentacion), 69,0 keypoint mAP (pose), 41,2 rotated mAP (OBB), 79,9 top-1 (clasificacion) y 32,9 mAP en Objects365. En el benchmark de fine-tuning RF100-VL, LibreYOLO26m obtiene 60,2 mAP. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc., no aplicables a un detector).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Con 12,37 M de parametros (unos 50 MB en FP32), el peso de los pesos es reducido; el consumo dominante es el de las activaciones a 640 x 640, que en la practica suele situarse en el rango de 1-2 GB, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: el autor reporta 4,70 ms por imagen en una NVIDIA T4, lo que indica que el modelo esta disenado para GPUs de inferencia economicas. GPUs superiores (A100, H100, L4, RTX 4090) reducirian aun mas la latencia, aunque no se publican cifras.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), dado el reducido tamano del modelo; no hay mediciones publicadas en estas tarjetas.
- Opciones de despliegue: la via oficial es la libreria `libreyolo` (`pip install -U libreyolo`); la model card no menciona exportacion a ONNX, TensorRT, OpenVINO ni integracion con vLLM, llama.cpp, Ollama o TGI (no aplicables a detectores).
- Latencia y throughput estimados: 4,70 ms por imagen en T4 segun el autor; el throughput maximo no se publica, pero a esa latencia el techo teorico es de unas 200 imagenes por segundo por GPU.

## Comparativa con modelos similares

La model card afirma que LibreYOLO26m supera a otros YOLOs populares del mismo tamano en el benchmark RF100-VL (60,2 mAP), aunque no incluye en la informacion disponible las cifras concretas de los modelos comparados. No se dispone de datos oficiales de modelos alternativos en la informacion proporcionada.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreYOLO26m | 12,37 M | 640 x 640 | 52,4 mAP COCO val2017; 60,2 mAP RF100-VL | Apache 2.0 | Hugging Face (LibreYOLO/LibreYOLO26m) |
| LibreYOLO26s | 9,18 M | 640 x 640 | 50,7 mAP COCO val2017 | Apache 2.0 | Hugging Face |
| LibreYOLO26l | 31,39 M | 640 x 640 | 56,0 mAP COCO val2017 | Apache 2.0 | Hugging Face |
| Otros YOLOs del mismo tamano | No disponible | No disponible | Superados segun el autor en RF100-VL (cifras no publicadas) | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado sobre COCO y Objects365, hereda los sesgos de dichos conjuntos (predominio de escenas cotidianas, posible peor rendimiento en clases poco representadas o contextos no occidentales).
- Riesgo de falsos positivos y negativos: como todo detector, puede fallar con objetos ocluidos, de pequeno tamano o con condiciones de iluminacion adversas; la metrica de 52,4 mAP implica un margen de error considerable frente a la deteccion perfecta.
- Limitaciones de entrada: el modelo esta fijado a 640 x 640 pixeles y 80 clases COCO; no cubre clases fuera de ese conjunto sin reentrenamiento.
- No dispone de capacidades de lenguaje ni de contexto textual; no es adecuado para tareas de VQA o generacion de descripciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion; no obstante, conviene revisar las condiciones de los datasets de entrenamiento (COCO y Objects365) y de los pesos preentrenados de terceros (D-FINE, PaddleClas) por si imponen requisitos adicionales.
- Caveat de produccion: los resultados de benchmark estan declarados por el autor y marcados como no verificados; el rendimiento real puede variar segun el hardware, la resolucion de las imagenes y el postprocesado (umbrales de confianza, NMS).
- La documentacion no detalla cuantizacion ni exportacion a formatos de despliegue; habra que validar el rendimiento tras optimizaciones (TensorRT, ONNX) antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m
- Coleccion LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Modelo base LibreYOLO26m-obj365: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Checkpoint de D-FINE para Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- Benchmark RF100-VL: https://rf100-vl.org
- Variantes de la familia: https://huggingface.co/LibreYOLO/LibreYOLO26n, https://huggingface.co/LibreYOLO/LibreYOLO26s, https://huggingface.co/LibreYOLO/LibreYOLO26l, https://huggingface.co/LibreYOLO/LibreYOLO26xl, https://huggingface.co/LibreYOLO/LibreYOLO26m-seg, https://huggingface.co/LibreYOLO/LibreYOLO26m-pose, https://huggingface.co/LibreYOLO/LibreYOLO26m-obb, https://huggingface.co/LibreYOLO/LibreYOLO26m-cls
