# dronefreak/bdd100k-syscv-retinanet-pvtv2-b1-fpn-3x

## Resumen

RetinaNet con backbone Pyramid Vision Transformer v2 (PVTv2-B1) y cuello FPN, entrenado para deteccion de objetos en escenas de conduccion sobre el dataset BDD100K. Lo desarrolla originalmente SysCV (grupo de vision por computador de ETH Zurich) como parte de su model zoo publico de BDD100K; este repositorio concreto es un espejo mantenido por el usuario dronefreak, ya que el host original `dl.cv.ethz.ch` esta fuera de linea y los pesos se recuperaron de una captura de Wayback Machine de febrero de 2025.

El modelo resuelve deteccion de 10 clases de trafico (peatonal, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) sobre imagenes de 1280x720, el tamano nativo de BDD100K. Con 22,3 millones de parametros totales es un detector ligero, pensado para inferencia rapida (0,05 s/imagen en una RTX 4070 SUPER, 1,5 s/imagen en 8 hilos de CPU) mas que para maximizar precision.

Es relevante ahora porque el espejo incluye un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10), un script `infer.py` para imagen, carpeta, video o webcam, y verificacion de que los pesos cargan de forma estricta en la configuracion de SysCV con MD5 coincidente. Para cualquiera que quiera reproducir resultados de BDD100K sin depender de infraestructura caida, es una pieza practica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (detector one-stage con focal loss) + backbone PVTv2-B1 + FPN |
| Parametros totales | 22.293.822 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1280x720) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (tambien `.pth` original) |

## Arquitectura y entrenamiento

RetinaNet es un detector de una sola etapa que usa una red troncal convolucional o transformer para extraer caracteristicas multi-escala, un FPN para fusionarlas y dos cabezas densas (clasificacion y regresion de cajas) evaluadas con focal loss para mitigar el desbalance entre anclas positivas y negativas. En este caso el backbone es PVTv2-B1, un transformer piramidal con atencion lineal y convoluciones por etapas que reduce el coste computacional frente a ViT clasicos manteniendo representaciones multi-escala utiles para deteccion.

El entrenamiento se hizo sobre el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW, learning rate 0,0001, weight decay 0,0001, batch 32 (8 GPUs x 2) y decaimiento en las epocas 24 y 33. Se uso entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720), y el backbone se inicializo con pesos de ImageNet (`pvt_v2_b1.pth`). En test se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa (no aplican a deteccion).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagen individual, carpetas de imagenes, archivos de video y stream de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante `--json out.json`, con umbral de score configurable (`--score-thr`, por defecto 0,3).
- Inferencia en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No tiene modo thinking, vision generativa, audio ni ninguna capacidad conversacional.

## Casos de uso

- Investigacion academica en deteccion sobre BDD100K: sirve como baseline reproducible para comparar nuevas arquitecturas o tecnicas de aumento de datos, gracias a que los pesos cargan de forma estricta en la configuracion de SysCV y a que el MD5 esta verificado.
- Prototipado de sistemas ADAS en laboratorio: el modelo detecta peatones, vehiculos y senalizacion en imagenes de 1280x720 con latencia de 0,05 s en una RTX 4070 SUPER, adecuado para validar pipelines de percepcion antes de pasar a modelos mayores.
- Analisis offline de grabaciones de trafico: `infer.py` acepta archivos de video y carpetas, de modo que se puede procesar un lote de clips de dashcam y exportar las detecciones a JSON en formato BDD100K para su posterior analisis estadistico.
- Etiquetado asistido (pre-anotacion): las detecciones con umbral bajo (por ejemplo 0,05–0,3) pueden servir como propuestas iniciales que un anotador humano revise, reduciendo el coste de crear nuevos datasets de conduccion.
- Demos y visualizaciones en webcam: el modo `python infer.py 0 --show` permite mostrar detecciones en tiempo real desde una camara conectada, util para talleres, docencia o validacion rapida de escenas.
- Benchmarking de hardware y entornos: al tener latencias documentadas en GPU y CPU, es un candidato comodo para medir el rendimiento de nuevas GPUs, contenedores o stacks de mmdetection sin necesidad de entrenar nada.

## Benchmarks y rendimiento

Resultados declarados por el autor (SysCV) sobre BDD100K, en Box AP (%):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,6 | 58,9 | 30,8 | 14,5 | 38,8 | 53,8 |
| test | 31,8 | 56,2 | 30,7 | 15,4 | 38,1 | 49,7 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 35,3 | 26,1 | 51,3 | 45,0 | 48,6 | 2,8 | 24,8 | 26,4 | 25,5 | 40,0 |

Nota: el valor del model-index (mAP 32,57 en validacion) coincide con el AP global de la tabla anterior. El rendimiento en la clase `train` es muy bajo (2,8 AP), probablemente por la escasez de instancias en el dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 22,3 M de parametros en fp32, lo que supone aproximadamente 90 MB de pesos; con activaciones y buffers de mmdetection a 1280x720 el consumo real es de pocos GB, aunque el autor no publica una cifra exacta de VRAM.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (0,05 s/imagen). Cualquier GPU consumer con al menos 8 GB de VRAM deberia ser suficiente; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna con CUDA 11.8 y suficiente memoria para el grafo de mmdetection.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entorno fijado en el repo); el script `infer.py` cubre imagen, carpeta, video y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (TF32 off) y 1,5 s/imagen en 8 hilos de CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet PVTv2-B1-FPN 3x (este) | 22,3 M | 1280x720 | 32,6 (val) / 31,8 (test) | bdd100k (uso no comercial) | espejo en HF, verificado |
| Otros detectores del zoo SysCV BDD100K | no disponible en la informacion | no disponible | no disponible | bdd100k | host original caido |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de otros detectores comparables sobre BDD100K, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro. El uso comercial no esta permitido sin autorizacion adicional; conviene revisar `LICENSE.txt` antes de cualquier despliegue en produccion.
- El modelo solo detecta 10 clases de trafico; cualquier objeto fuera de esa lista se ignorara o se confundira con una clase conocida.
- Rendimiento muy desigual por clase: `train` obtiene 2,8 AP y las clases pequenas (APs 14,5) son debiles, lo que limita su uso en escenas con objetos lejanos o de tamano reducido.
- Entrenado sobre BDD100K, con la distribucion geografica y de iluminacion del dataset; puede degradarse en condiciones no representadas (clima extremo, camaras distintas, paises con senalizacion diferente).
- El umbral de score por defecto (0,3) y el maximo de 100 cajas por imagen pueden producir falsos positivos o perdidas en escenas densas; requiere ajuste por caso de uso.
- Riesgo de alucinacion en sentido amplio: el detector puede generar cajas espurias con alta confianza en texturas ambiguas, algo comun en modelos one-stage.
- El espejo depende de una captura de Wayback Machine; aunque el MD5 y la carga estricta estan verificados, no hay garantia de que el host original vuelva a estar disponible.
- No hay datos publicados sobre sesgos demograficos ni sobre el impacto de la anonimizacion de caras y matricula en las detecciones.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b1-fpn-3x
- Dataset en HF: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvtv2-b1_fpn_3x_det_bdd100k.py
- Paper PVTv2: https://arxiv.org/abs/2106.13797
- Pesos ImageNet del backbone: https://github.com/whai362/PVT/releases/download/v2/pvt_v2_b1.pth
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b1-fpn-3x/blob/main/LICENSE.txt
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
