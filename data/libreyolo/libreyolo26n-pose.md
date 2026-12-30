# LibreYOLO/LibreYOLO26n-pose

## Resumen

LibreYOLO26n-pose es el modelo de tamano nano de la familia LibreYOLO26 especializado en estimacion de pose (keypoint detection). Desarrollado por el proyecto LibreYOLO, detecta personas y localiza los 17 keypoints del esqueleto COCO sobre una entrada fija de 640 x 640 pixeles. Su relevancia radica en que ofrece estimacion de pose en tiempo real con solo 4,39 M de parametros y 9,7 GFLOPs, lo que permite desplegarlo en dispositivos con recursos limitados.

El modelo parte de la arquitectura LibreYOLO26n (detector base entrenado sobre Objects365 v2 y afinado en COCO train2017) y se afina adicionalmente para la tarea de pose. Con 56,94 de keypoint mAP 50:95 en COCO val2017 y una latencia de 2,05 ms por inferencia en una GPU T4, se posiciona como una opcion muy ligera dentro de la familia, a costa de una precision inferior a las variantes s, m, l y xl.

Los pesos se publican bajo licencia Apache 2.0 en formato `.pt` (18,3 MB) y se consumen a traves de la libreria `libreyolo` (a partir de la version 1.10.0), lo que facilita su integracion en pipelines de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo YOLO (familia LibreYOLO26, backbone HGNetv2) |
| Parametros totales | 4,39 M |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, entrada 640 x 640 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (18,3 MB) |

## Arquitectura y entrenamiento

LibreYOLO26n-pose es un detector YOLO de una sola etapa orientado a keypoint detection. El backbone es HGNetv2 y hereda la inicializacion de los pesos Objects365 de D-FINE (`dfine_s_obj365.pth`), que a su vez partio de pesos ImageNet de PaddleClas; las primeras capas son propias del proyecto LibreYOLO. El modelo opera sobre imagenes de 640 x 640 pixeles y devuelve la localizacion de personas junto con sus 17 keypoints COCO.

El entrenamiento se realizo en cuatro fases: (1) inicializacion del backbone HGNetv2 desde el checkpoint Objects365 de D-FINE; (2) entrenamiento completo del detector sobre Objects365 v2, que da lugar a LibreYOLO26n-obj365; (3) afinado del detector en COCO train2017, origen de LibreYOLO26n; y (4) afinado especifico para estimacion de pose sobre COCO train2017, que produce este modelo. La model card no documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Estimacion de pose de personas con 17 keypoints COCO sobre imagenes de 640 x 640 pixeles.
- Deteccion conjunta de la persona (caja) y de sus keypoints.
- Inferencia en tiempo real: 2,05 ms por imagen en GPU T4.
- Despliegue muy ligero: 4,39 M de parametros y 9,7 GFLOPs.
- Integracion mediante la API `LibreYOLO` de la libreria `libreyolo` (descarga automatica de pesos).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Analisis de movimiento deportivo: procesar video a alta frecuencia para extraer esqueletos y calcular angulos articulares, aprovechando la latencia de 2,05 ms en T4 para trabajar a tiempo real.
- Monitorizacion de ergonomia en puestos de trabajo: detectar posturas de personas en camaras fijas y generar alertas cuando se superan umbrales de inclinacion o permanencia.
- Control de aforo y analisis de aglomeraciones en retail: combinar la deteccion de personas con los keypoints para estimar orientacion y direccion de movimiento en escenas con multiples individuos.
- Aplicaciones de fitness en dispositivos de borde: el reducido tamano (4,39 M de parametros) permite ejecutar la inferencia en equipos con GPU integrada o aceleradores de bajo consumo.
- Prototipado rapido de sistemas de interaccion gestual: usar los keypoints de brazos y manos como senal de entrada para interfaces sin contacto.
- Robotica y sistemas de seguimiento: integrar el modelo en bucles de control de baja latencia donde se necesita localizar personas y su postura en cada fotograma.
- Analisis forense y de seguridad en video: extraer esqueletos de grabaciones para busquedas posteriores por postura o movimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Modelo | Keypoint mAP 50:95 (COCO val2017) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4,39 M de parametros y 18,3 MB de pesos, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: T4, A100, H100, RTX 4090 y, en general, cualquier GPU moderna.
- Cabe en consumer GPU: si; el tamano de pesos (18,3 MB) permite incluso ejecucion en CPU o dispositivos de borde.
- Opciones de despliegue: libreria `libreyolo` (API `LibreYOLO`); no se documentan exportaciones a otros formatos (ONNX, TensorRT, etc.) ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision.
- Latencia y throughput: 2,05 ms por imagen en GPU T4 segun el autor; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Keypoint mAP 50:95 | Parametros (M) | FLOPs (G) | T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26n-pose | 56,9 | 4,39 | 9,7 | 2,05 | Apache 2.0 |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 | no disponible |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 | no disponible |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 | no disponible |

La comparativa se limita a variantes del mismo proyecto; no se dispone en la informacion proporcionada de datos de modelos de terceros (por ejemplo, otras familias YOLO-pose) para una comparacion cuantitativa.

## Limitaciones y advertencias

- Precision moderada: 56,9 de keypoint mAP 50:95, la mas baja de la familia LibreYOLO26-pose; para escenas dificiles o requisitos de precision alta conviene valorar las variantes s, m, l o xl.
- Entrada fija de 640 x 640 pixeles: las personas muy pequenas o muy grandes en el encuadre pueden perder precision.
- Solo 17 keypoints COCO: no cubre manos, pies detallados ni puntos faciales finos.
- Sesgos: al entrenarse sobre COCO train2017, hereda los sesgos de ese conjunto en cuanto a distribucion de poses, oclusiones, iluminacion y demografia de las personas.
- Riesgo de alucinacion: en deteccion, el equivalente son falsos positivos de personas o keypoints mal localizados en escenas con oclusiones o condiciones pobres; la model card no documenta umbrales de confianza recomendados.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el archivo NOTICE con las atribuciones correspondientes.
- Resultados no verificados: las metricas del model-index figuran con `verified: false`; conviene validarlas en el dominio propio antes de llevarlas a produccion.
- Tipos de cuantizacion no disponibles: no se documentan pesos cuantizados oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26n-pose
- Repositorio GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo base LibreYOLO26n: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Checkpoint de partida D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth
- Variantes de pose: https://huggingface.co/LibreYOLO/LibreYOLO26s-pose, https://huggingface.co/LibreYOLO/LibreYOLO26m-pose, https://huggingface.co/LibreYOLO/LibreYOLO26l-pose, https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
