# LibreYOLO/LibreYOLO26n

## Resumen

LibreYOLO26n es el modelo de detección de objetos de tamano nano de la familia LibreYOLO26, desarrollado por el proyecto LibreYOLO y publicado el 24 de diciembre de 2026. Se trata de un detector en tiempo real con 3,38 millones de parametros y 8,7 GFLOPs que opera sobre entradas de 640 x 640 pixeles y detecta las 80 clases del conjunto COCO. Su relevancia actual radica en que combina una huella computacional minima (1,80 ms por imagen en una NVIDIA T4) con un mAP 50:95 de 41,8 en COCO val2017, lo que lo situa como una opcion competitiva para despliegue en dispositivos con recursos limitados.

El modelo se distribuye bajo licencia Apache 2.0, lo que elimina las restricciones de uso comercial presentes en las versiones GPL de la familia YOLO original, y forma parte de un ecosistema coherente con variantes de segmentacion, pose, orientacion, clasificacion y preentrenamiento en Objects365365. La libreria `libreyolo` (a partir de la version 1.10.0) permite cargar los pesos y ejecutar inferencia en pocas lineas de codigo.

LibreYOLO26n se presenta como el punto de entrada de la familia: su reducido coste computacional lo hace adecuado para inferencia en tiempo real en bordes, moviles o flujos de video de alta velocidad, mientras que las variantes s, m, l y xl cubren escenarios que requieren mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector en tiempo real con backbone HGNetv2 y cabeza de deteccion propia de LibreYOLO26 (familia YOLO) |
| Parametros totales | 3,38 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 640 x 640 pixeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (tarea de vision; no disponible informacion sobre etiquetas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, cargado mediante la libreria `libreyolo`) |

Datos adicionales relevantes: 8,7 GFLOPs de coste computacional, 80 clases COCO, biblioteca `libreyolo` >= 1.10.0, 248 descargas y 5 likes en Hugging Face en el momento de la consulta.

## Arquitectura y entrenamiento

LibreYOLO26n es un detector de objetos de una sola etapa con backbone HGNetv2. Segun la model card, el backbone parte del checkpoint de D-FINE entrenado en Objects365 (`dfine_s_obj365.pth`), que a su vez partio de pesos ImageNet de PaddleClas; las primeras capas son propias del proyecto LibreYOLO y no proceden de ese archivo. El proceso de entrenamiento documentado consta de dos fases: primero se entrena el detector completo sobre Objects365 v2, dando lugar a `LibreYOLO26n-obj365`, y despues se ajusta (fine-tuning) sobre COCO para obtener el modelo final.

No se ha publicado en la informacion disponible el numero total de tokens o imagenes vistas durante el entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de post-entrenamiento como RLHF o DPO (que, en cualquier caso, no aplican de forma habitual a detectores de objetos). Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal; la card remite a un repositorio de paper separado (`github.com/LibreYOLO/libreyolo26`) para la metodologia completa. La card menciona ademas una evaluacion de capacidad de aprendizaje mediante RF100-VL, un benchmark de 100 conjuntos de datos del mundo real donde LibreYOLO26n obtiene 57,7 mAP.

## Capacidades

- Deteccion de objetos en tiempo real sobre 80 clases COCO, con entrada de 640 x 640 pixeles y predicciones de cajas delimitadoras.
- Inferencia de baja latencia: 1,80 ms por imagen en una NVIDIA T4, adecuada para video en streaming y sistemas embebidos.
- Ecosistema de tareas complementarias: la misma familia ofrece variantes para segmentacion (36,3 mask mAP en la version n), estimacion de pose (56,9 keypoint mAP), deteccion orientada (37,2 rotated mAP), clasificacion (73,4 top-1) y preentrenamiento en Objects365 (21,7 mAP).
- Ajuste fino (fine-tuning) sobre datos propios: la card reporta 57,7 mAP en RF100-VL, indicando buena transferencia a dominios personalizados.
- Integracion programatica sencilla mediante la libreria `libreyolo`, con API de alto nivel para cargar pesos y ejecutar inferencia con guardado de resultados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, modos de pensamiento ni capacidades de audio o lenguaje natural, al ser un modelo puramente de vision por computador.

## Casos de uso

- Videovigilancia y conteo de personas en tiempo real: con 1,80 ms por imagen en T4 y 3,38 M de parametros, el modelo puede procesar multiples flujos de camara simultaneamente en una sola GPU para deteccion de intrusiones, aforo o control de accesos.
- Sistemas de seguridad industrial (EPP): ajuste fino sobre imagenes propias para detectar cascos, chalecos o gafas de proteccion; la evaluacion RF100-VL (57,7 mAP) respalda la capacidad de adaptacion a dominios concretos con pocos datos.
- Automatizacion de inventario y retail: deteccion de productos en estanterias o en cintas transportadoras, donde el bajo coste computacional permite ejecucion en dispositivos de borde (Jetson, Raspberry Pi con acelerador) sin depender de la nube.
- Robotica y conduccion autonoma a escala reducida: percepcion de obstaculos y objetos cercanos en robots moviles o vehiculos de baja velocidad, con latencia inferior a 2 ms en hardware de servidor y adecuada para bucles de control reactivos.
- Analisis de imagenes agricolas o medioambientales: deteccion de plagas, frutos o residuos en imagenes capturadas por drones, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones copyleft.
- Procesamiento de imagenes medicas o cientificas con anotaciones personalizadas: fine-tuning sobre COCO o datos propios para localizar lesiones, celulas o elementos de interes en pipelines de investigacion reproducibles.
- Preprocesado para modelos multimodales: uso del detector como etapa de regiones de interes antes de pasar recortes a un modelo de vision-lenguaje, reduciendo el coste de inferencia del modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo | Box mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n | 41,8 | 3,38 | 8,7 | 1,80 |
| LibreYOLO26s | 50,7 | 9,18 | 27,5 | 3,78 |
| LibreYOLO26m | 52,4 | 12,37 | 38,7 | 4,70 |
| LibreYOLO26l | 56,0 | 31,39 | 95,1 | 8,54 |
| LibreYOLO26xl | 57,7 | 55,18 | 173,8 | 14,00 |

El model-index oficial declara un unico resultado para LibreYOLO26n: Box mAP 50:95 = 41,78 sobre COCO val2017, con el campo `verified` a `false`.

Resultados adicionales de la familia en tareas complementarias (variante n): segmentacion 36,3 mask mAP, pose 56,9 keypoint mAP, deteccion orientada 37,2 rotated mAP, clasificacion 73,4 top-1 y Objects365 21,7 mAP.

Fine-tuning: 57,7 mAP en el benchmark RF100-VL (100 conjuntos de datos del mundo real), segun la model card.

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,38 M de parametros en precision FP32 los pesos ocupan aproximadamente 13,5 MB, por lo que el modelo cabe holgadamente en cualquier GPU con mas de 1 GB de VRAM, incluyendo GPUs integradas.
- GPU recomendadas: NVIDIA T4 (referencia de latencia del autor: 1,80 ms por imagen), A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, y tambien en aceleradores de borde tipo Jetson Nano, Jetson Orin, Coral o Raspberry Pi con aceleracion, dado su reducido tamano.
- Opciones de despliegue: la libreria oficial `libreyolo` (>= 1.10.0) para inferencia en PyTorch; no se documentan en la informacion disponible exportaciones a ONNX, TensorRT, OpenVINO, GGUF ni soporte en vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput estimados: 1,80 ms por imagen en T4 segun el autor, equivalente a unos 555 FPS teoricos por proceso en ese hardware; no se publican cifras de throughput con procesamiento por lotes ni en otras GPUs.
- Entrada de imagen fija de 640 x 640 pixeles; el coste de memoria de activaciones es proporcional a la resolucion y al tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP COCO 50:95 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| LibreYOLO26n | 3,38 | 41,8 | Apache 2.0 | Hugging Face y libreria `libreyolo`; 248 descargas |
| LibreYOLO26s | 9,18 | 50,7 | Apache 2.0 | Hugging Face, misma familia |
| LibreYOLO26m | 12,37 | 52,4 | Apache 2.0 | Hugging Face, misma familia |
| Otras familias YOLO de tamano nano (p. ej. YOLOv8n, YOLO11n) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Referencia citada por la card como "otros YOLOs populares del mismo tamano", sin cifras concretas |

La model card afirma que LibreYOLO26n obtiene 57,7 mAP en RF100-VL, "superior a otros YOLOs populares del mismo tamano", pero no incluye en la informacion disponible los numeros exactos de esos modelos comparados, por lo que no se pueden tabular de forma cuantitativa. Tampoco se dispone de datos de modelos de deteccion no-YOLO (D-FINE, RT-DETR) para una comparacion directa. La ventaja diferencial verificable es la licencia Apache 2.0 y la familia completa de tareas bajo la misma libreria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Como todo detector entrenado sobre COCO y Objects365, hereda los sesgos de composicion de esos conjuntos (clases desequilibradas, predominancia de escenas cotidianas, posibles sesgos geograficos y de representacion de personas).
- Riesgo de alucinacion y falsos positivos: el modelo produce detecciones con puntuaciones de confianza; en escenas con oclusiones parciales, objetos pequenos o condiciones de iluminacion adversas pueden aparecer detecciones espurias o identificaciones erroneas de clase, habitual en detectores ligeros de tamano nano.
- Limitaciones de contexto e idioma: al ser un modelo de vision, no hay contexto de lenguaje ni idiomas; las 80 clases COCO estan en ingles en su definicion original y el modelo no genera descripciones textuales.
- Resolucion fija de 640 x 640: objetos muy pequenos en imagenes de alta resolucion pueden perderse si se reescala la imagen a esa dimension.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin obligacion de copyleft; es necesario conservar el aviso de licencia y el archivo NOTICE si existe.
- Caveat de produccion: los resultados del model-index estan marcados como no verificados (`verified: false`); se recomienda evaluar el modelo con el propio dataset antes de desplegarlo en un dominio concreto.
- El repositorio en Hugging Face ocupa 0,0 GB segun la ficha, lo que sugiere pesos muy ligeros; verificar la descarga completa antes de desplegar en entornos aislados.
- No se documentan tecnicas de cuantizacion, exportacion a formatos de despliegue alternativos (ONNX, TensorRT) ni soporte oficial en herramientas de inferencia distintas de `libreyolo`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Repositorio GitHub del proyecto: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (metodologia y resultados): https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook quickstart en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo de la misma familia (s): https://huggingface.co/LibreYOLO/LibreYOLO26s
- Modelo de la misma familia (m): https://huggingface.co/LibreYOLO/LibreYOLO26m
- Modelo de la misma familia (l): https://huggingface.co/LibreYOLO/LibreYOLO26l
- Modelo de la misma familia (xl): https://huggingface.co/LibreYOLO/LibreYOLO26xl
- Checkpoint base preentrenado en Objects365 v2: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365
- Checkpoint de D-FINE Objects365 utilizado para el backbone: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
- Benchmark de capacidad de fine-tuning RF100-VL: https://rf100-vl.org
- Dataset COCO (referencia de entrenamiento y evaluacion): https://huggingface.co/detection-datasets/coco
