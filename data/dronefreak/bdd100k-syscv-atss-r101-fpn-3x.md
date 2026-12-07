# dronefreak/bdd100k-syscv-atss-r101-fpn-3x

## Resumen

ATSS R101-FPN 3x sobre BDD100K es un detector de objetos de dos etapas (metodo ATSS, *Adaptive Training Sample Selection*) con backbone ResNet-101 y cuello FPN, entrenado sobre el split de entrenamiento del dataset de conduccion autonoma BDD100K (70.000 imagenes) para 10 clases de trafico. El checkpoint no es un modelo de lenguaje: es un modelo de vision por computador empaquetado para la libreria mmdetection, con pesos en formato safetensors y un script de inferencia listo para imagen, video y webcam.

La publicacion es un espejo (mirror) del zoo de modelos oficial de SysCV (ETH Zurich): el host original `dl.cv.ethz.ch` esta fuera de linea, de modo que los pesos se recuperaron de la Wayback Machine (captura de 2025-02-19) y se verificaron contra el MD5 publicado por SysCV. El autor del espejo, `dronefreak`, fija un entorno reproducible (Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y confirma que las predicciones sobre 20 imagenes de validacion coinciden exactamente con las de referencia.

Su relevancia es practica: recupera un baseline de deteccion para BDD100K que de otro modo seria inaccesible, con verificacion bit a bit de los pesos y de las predicciones. El modelo reporta 33,8 AP en validacion y 32,6 AP en test, y esta pensado para investigacion y uso no comercial bajo la licencia de BDD100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ATSS (anchor-based, dos etapas) con backbone ResNet-101 y FPN |
| Parametros totales | 51.231.439 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico; las etiquetas de clase estan en ingles) |
| Licencia | bdd100k (educational, research and not-for-profit use); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mismo tensor que el `.pth` original; incluye `config.py` y `original_config.py` |
| Libreria | mmdetection 2.28.2 |
| Tarea | object-detection |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

ATSS es un detector anchor-based de dos etapas que adapta la seleccion de muestras positivas y negativas por nivel de la FPN en funcion de la estadistica de distancias de los objetos, lo que reduce la brecha entre detectores anchor-based y anchor-free (paper CVPR 2020, arXiv:1912.02424). El backbone es un ResNet-101 inicializado con pesos de ImageNet (`torchvision://resnet101`), seguido de un cuello FPN y las cabezas de clasificacion y regresion de cajas.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD de learning rate 0.02, weight decay 0.0001, decaimiento del learning rate en las epocas 24 y 33, batch de 32 (8 GPUs x 4) y aumento de datos multi-escala con 6 escalas entre (1280, 600) y (1280, 720). La entrada en inferencia es 1280 x 720, el tamano nativo de BDD100K sin redimensionado, en RGB con media y desviacion tipica de ImageNet. En test se aplica umbral de score 0.05, NMS con IoU 0.6 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas y puntuaciones para las 10 clases de trafico de BDD100K.
- Deteccion sobre video: el script `infer.py` acepta un fichero de video y procesa los fotogramas de forma secuencial.
- Captura en directo: modo webcam mediante `python infer.py 0 --show`.
- Salida en formato BDD100K: la opcion `--json out.json` genera predicciones en el esquema JSON del dataset.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU (CUDA 11.8) y en CPU, con resultados identicos verificados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente perceptivo.

## Casos de uso

- Deteccion de trafico en videos de dashcam: el modelo procesa un `.mov` o `.mp4` fotograma a fotograma y devuelve cajas por clase, adecuado para analisis offline de grabaciones de conduccion gracias a su entrada nativa 1280 x 720.
- Preetiquetado de datasets de conduccion: generar cajas candidatas sobre imagenes nuevas y revisarlas manualmente, reduciendo el coste de anotacion en proyectos con las 10 clases de BDD100K.
- Baseline de investigacion en deteccion: punto de partida reproducible (pesos y predicciones verificados por MD5) para comparar nuevas arquitecturas sobre el mismo split de validacion.
- Analisis de escenas nocturnas y diurnas: el modelo se entreno con la diversidad de BDD100K, que incluye condiciones de iluminacion variadas; la demo del autor muestra clips de dia y de noche.
- Prototipos de asistencia a la conduccion en laboratorio: deteccion de peatones, vehiculos y senales de trafico en tiempo casi real (0,07 s/imagen en una RTX 4070 SUPER) para validar pipelines antes de pasar a modelos mas ligeros.
- Docencia y reproduccion de resultados: el entorno fijado en `env/requirements-*.txt` permite reproducir exactamente las cifras publicadas en maquinas con GPU o solo CPU.
- Monitorizacion de aforos en video: conteo de vehiculos y bicicletas por clase en grabaciones de camara fija, filtrando por umbral de score.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en %, segun los ficheros de score de SysCV; no verificados de forma independiente en esta ficha):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,8 | 58,5 | 32,7 | 15,5 | 39,6 | 56,2 |
| test | 32,6 | 55,6 | 32,4 | 15,7 | 39,5 | 50,0 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,4 |
| rider | 26,8 |
| car | 53,4 |
| truck | 49,4 |
| bus | 50,3 |
| train | 0,8 |
| motorcycle | 24,2 |
| bicycle | 26,6 |
| traffic light | 28,5 |
| traffic sign | 41,5 |

Rendimiento de inferencia medido por el autor: 0,07 s/imagen en una RTX 4070 SUPER y 1,6 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no publicada; por el tamano del checkpoint (51,2 M parametros, repo de 1,1 GB) cabe con holgura en GPUs de consumo, aunque el autor no indica una cifra concreta.
- GPU verificada por el autor: RTX 4070 SUPER (CUDA 11.8, TF32 desactivado).
- CPU: funciona con 8 hilos a 1,6 s/imagen; requiere el fichero `env/requirements-cpu.txt`.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, torch 2.0.1 y Python 3.10; no se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp (no aplicables a este tipo de modelo).
- Carga de pesos: `torch.load(weights_only=True)` sobre `model.safetensors`; carga estricta en la config de SysCV.
- Latencia: 0,07 s/imagen en GPU y 1,6 s/imagen en CPU (8 hilos), segun el autor.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables (por ejemplo, otros detectores del zoo de BDD100K como Faster R-CNN o YOLO entrenados sobre el mismo dataset con metricas verificables). Por tanto, la comparativa se declara no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del modelo.
- Clase `train` practicamente inutil: 0,8 AP en validacion, muy por debajo del resto de clases.
- Rendimiento bajo en objetos pequenos: APs de 15,5 en validacion, lo que limita su uso en escenas con objetos lejanos o de baja resolucion.
- Sin datos de sesgo: no se documenta un analisis de sesgos por condicion meteorologica, hora del dia o geografia, aunque el dataset BDD100K esta sesgado hacia escenas de Estados Unidos.
- Riesgo de falsos positivos y negativos: como todo detector, depende del umbral de score; el valor por defecto (0.3) es una eleccion del autor y no un optimo universal.
- Sin soporte de texto ni de instrucciones: no puede usarse como modelo generativo ni como agente.
- Entorno antiguo: mmdetection 2.x y torch 2.0.1 estan descatalogados frente a las versiones actuales; la integracion en stacks modernos puede requerir trabajo adicional.
- Verificacion limitada: la equivalencia con SysCV se comprobo sobre 20 imagenes de validacion, no sobre el conjunto completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r101-fpn-3x
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r101-fpn-3x/blob/main/LICENSE.txt
- Zoo de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config de SysCV usada: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/atss_r101_fpn_3x_det_bdd100k.py
- Paper de ATSS (CVPR 2020): https://arxiv.org/abs/1912.02424
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
