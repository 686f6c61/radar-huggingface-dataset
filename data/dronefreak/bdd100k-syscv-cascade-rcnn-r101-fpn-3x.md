# dronefreak/bdd100k-syscv-cascade-rcnn-r101-fpn-3x

## Resumen

Cascade R-CNN R101-FPN 3x sobre BDD100K es un detector de objetos para escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich). El checkpoint original estaba alojado en `dl.cv.ethz.ch`, un servidor que ya no esta operativo, por lo que `dronefreak` recupero los pesos desde la Wayback Machine (captura del 19 de febrero de 2025) y los redistribuye con un entorno fijado y un script de inferencia propio. Resuelve la deteccion de 10 clases de objetos viarios (vehiculo, camion, autobus, persona, moto, bicicleta, semaforo, senal de trafico, etc.) sobre imagenes de 1280 x 720 sin reescalado.

Tecnicamente es una arquitectura de dos etapas: backbone ResNet-101 con FPN, seguido de una cabeza Cascade R-CNN de tres etapas con umbrales de IoU crecientes. El modelo tiene 88.276.988 parametros y un peso en safetensors de aproximadamente 0,8 GB. Se entreno sobre las 70.000 imagenes de entrenamiento de BDD100K durante 36 epocas (schedule 3x), partiendo de pesos ImageNet de `torchvision://resnet101`.

Su relevancia actual es practica: es uno de los pocos espejos verificados de los detectores de referencia de BDD100K, con MD5 coincidente con el original y con predicciones identicas a las de SysCV en validacion. Para quien necesite una linea base reproducible de deteccion en conduccion autonoma sin depender de servidores caidos, este checkpoint evita tener que reconstruir el pipeline desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone ResNet-101 + FPN (tres etapas en cascada) |
| Parametros totales | 88.276.988 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original en `original/` |

## Arquitectura y entrenamiento

El modelo sigue el diseno de Cascade R-CNN (Cai y Vasconcelos, CVPR 2018): un detector de dos etapas en el que la cabeza de clasificacion y regresion se aplica en cascada sobre tres etapas sucesivas, cada una con un umbral de IoU mas exigente que la anterior. Esto mejora la calidad de las cajas en objetos pequenos y medianos, un punto critico en escenas de trafico. El backbone es ResNet-101 inicializado con pesos ImageNet y aumentado con una Feature Pyramid Network, lo que permite detectar objetos a multiples escalas. La entrada es la resolucion nativa de BDD100K, 1280 x 720, sin redimensionado, con normalizacion ImageNet (media y desviacion tipica).

El entrenamiento usa las 70.000 imagenes del split de train de BDD100K durante 36 epocas (schedule 3x), con SGD, learning rate 0,04, weight decay 0,0001, batch 32 (8 GPUs x 4) y decaimientos en las epocas 24 y 33. Se aplica multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En test se usa umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no es un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion, con 10 clases del dataset BDD100K.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K con la opcion `--json out.json`.
- Umbral de score configurable (por defecto 0,3 en el script de inferencia).
- Verificacion de reproducibilidad: mismos 659 boxes y scores que las predicciones de validacion de SysCV en 20 imagenes aleatorias.
- Inferencia en GPU (CUDA 11.8) y en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Linea base reproducible para investigacion en deteccion sobre BDD100K: permite comparar nuevos metodos contra un checkpoint verificado sin depender de servidores caidos, gracias al MD5 coincidente y a las predicciones archivadas.
- Analisis de video de trafico: `infer.py` acepta archivos de video y genera detecciones por fotograma, util para contar vehiculos, peatones o senales en grabaciones de camara de salpicadero.
- Prototipado de sistemas ADAS: el modelo detecta peatones, vehiculos y senales a 1280 x 720 nativo, lo que lo hace adecuado para validar pipelines de percepcion antes de invertir en modelos mas grandes.
- Evaluacion de robustez dia/noche: la model card incluye demos sobre clips diurnos y nocturnos de validacion, lo que permite estudiar el comportamiento del detector en condiciones de iluminacion adversas.
- Anotacion asistida: las detecciones con umbral bajo pueden servir como preanotaciones para acelerar el etiquetado de nuevos conjuntos de datos de conduccion.
- Despliegue en hardware modesto: con 0,08 s/imagen en una RTX 4070 SUPER y 3,0 s/imagen en 8 hilos de CPU, es viable en estaciones de trabajo sin GPU de datacenter o en entornos de prototipado en CPU.
- Docencia en vision por computador: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) simplifica la reproduccion en aulas y laboratorios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en BDD100K, segun SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,6 | no disponible | no disponible | no disponible | no disponible | no disponible |
| test | 32,9 | 55,3 | 33,6 | 16,8 | 39,5 | 49,1 |

El valor de val (33,57) figura en el model-index como no verificado; el autor indica que procede de la tabla del zoo de SysCV, ya que el archivo de scores de val no estaba archivado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 88 millones de parametros y entrada de 1280 x 720, el checkpoint en precision FP32 ocupa aproximadamente 0,35 GB, por lo que la VRAM necesaria la domina el coste de activaciones, no los pesos.
- GPU recomendadas: el autor verifica funcionamiento en una RTX 4070 SUPER con CUDA 11.8; cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente, aunque no se documenta el minimo.
- Cabe en GPU de consumo: si, segun la verificacion en RTX 4070 SUPER.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1; el repositorio incluye entornos para CUDA 11.8 y CPU (`env/requirements-cu118.txt`, `env/requirements-cpu.txt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 3,0 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Cascade R-CNN R101-FPN 3x) | 88,3 M | 1280 x 720 | 33,6 | BDD100K (no comercial) | Hugging Face, espejo verificado |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) | Servidor original caido; solo via Wayback Machine |
| Detectores YOLO genericos | no disponible | variable | no disponible | variable (AGPL o similar) | Amplia, pero no entrenados especificamente en BDD100K |

No se dispone de datos de benchmarks de alternativas directas en la informacion proporcionada, por lo que la comparacion cuantitativa con otros detectores sobre BDD100K queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- El modelo solo detecta las 10 clases de BDD100K; no cubre otras categorias de objetos.
- Alucinacion en sentido estricto no aplica, pero si falsos positivos y detecciones de baja confianza; el umbral por defecto de 0,3 en `infer.py` filtra parte de ellos.
- Rendimiento limitado en objetos pequenos: APs de 16,8 en test, muy por debajo de APm (39,5) y APl (49,1).
- Dependencia de un stack antiguo (mmdetection 2.x, torch 2.0.1, Python 3.10); la compatibilidad con versiones mas recientes no esta garantizada.
- El checkpoint original ya no esta disponible en el servidor de ETH Zurich; este espejo depende de una captura de Wayback Machine y de la verificacion MD5 realizada por el autor.
- No se documentan sesgos demograficos ni geograficos del dataset BDD100K en la informacion proporcionada, aunque BDD100K esta sesgado hacia escenas de conduccion en entornos urbanos y condiciones de camara de salpicadero.
- No hay soporte documentado de cuantizacion ni de despliegue en formatos como ONNX o TensorRT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-r101-fpn-3x
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_r101_fpn_3x_det_bdd100k.py
- Paper Cascade R-CNN: https://arxiv.org/abs/1712.00726
- Dataset BDD100K en Hugging Face: https://huggingface.co/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-r101-fpn-3x/blob/main/LICENSE.txt
