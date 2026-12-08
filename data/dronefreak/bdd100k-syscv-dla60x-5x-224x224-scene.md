# dronefreak/bdd100k-syscv-dla60x-5x-224x224-scene

## Resumen

El modelo `bdd100k-syscv-dla60x-5x-224x224-scene` es un clasificador de imagenes de escenas de conduccion, publicado por el usuario `dronefreak` como espejo del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich). A partir de una imagen de una camara a bordo de un vehiculo, asigna una unica etiqueta de escena entre siete posibles: `tunnel`, `residential`, `parking lot`, `undefined`, `city street`, `gas stations` y `highway`. No es un modelo generativo ni un modelo de lenguaje: es un clasificador de vision por computador puro, empaquetado con la libreria `mmcls` de OpenMMLab.

El checkpoint usa la arquitectura DLA-X-60 (Deep Layer Aggregation, CVPR 2018) con una cabeza de clasificacion `ClsHead`. Cuenta con 16.690.487 parametros, lo que lo situa en la gama ligera: cabe holgadamente en cualquier GPU de consumo e incluso corre en CPU a velocidad razonable. Se entreno sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 60 epocas, con recortes aleatorios de 224x224 y volteo horizontal.

Su relevancia practica es doble. Por un lado, el host original de SysCV (`dl.cv.ethz.ch`) esta caido, de modo que este repositorio recupera los pesos desde una captura de Wayback Machine del 29 de enero de 2025 y los republica con un entorno fijado y un script de inferencia. Por otro, sirve como modulo de etiquetado de contexto barato y rapido (0,005 s/imagen en una RTX 4070 SUPER) para pipelines de conduccion autonoma que necesiten condicionar otros modelos segun el tipo de escena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA-X-60 (Deep Layer Aggregation) con ClsHead, libreria mmcls |
| Parametros totales | 16.690.487 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagen; entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | BDD100K (educational, research and not-for-profit use); codigo de config y backbone Apache-2.0 |
| Formato de pesos | safetensors (equivalente al `.pth` original), config.json |

## Arquitectura y entrenamiento

DLA-X-60 es una red convolucional pura con agregacion profunda de capas: combina conexiones residuales y de agregacion jerarquica para fusionar caracteristicas de distintas profundidades sin necesidad de mecanismos de atencion. El backbone se inicializa sin pesos preentrenados segun la configuracion original de SysCV. La cabeza es una `ClsHead` estandar de mmcls con siete salidas, una por etiqueta de escena.

El entrenamiento se realizo sobre las 70.000 imagenes del split de entrenamiento de BDD100K, durante 60 epocas (esquema 5x), con SGD de learning rate 0,1, momento 0,9 y weight decay 0,0001, decaimiento en las epocas 30 y 45, y batch de 128 (4 GPUs x 32). La aumentacion se limita a recortes aleatorios redimensionados a 224x224 y volteo horizontal. En inferencia, el lado corto se lleva a 256 (una imagen 1280x720 pasa a 455x256) y se aplica un recorte central de 224x224 con media y desviacion tipica de ImageNet. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion: es un clasificador supervisado convencional.

## Capacidades

- Clasificacion de escena de conduccion en siete categorias: tunel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Etiquetado por imagen individual o por fotograma de video (el script `infer.py` acepta imagen, carpeta, video o webcam).
- Salida de la etiqueta ganadora y de las puntuaciones de todas las clases, exportable a JSON con `--json`.
- Inferencia en GPU (CUDA 11.8) y en CPU, con resultados equivalentes verificados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general mas alla de la clasificacion de escena, audio ni modo thinking.
- No tiene capacidades multilingues: no procesa texto.

## Casos de uso

- Etiquetado previo de datasets de conduccion: procesar lotes de imagenes de camaras a bordo para anotar automaticamente el tipo de escena antes de entrenar modelos de deteccion o segmentacion especificos por dominio.
- Enrutado de modelos en pipelines autonomos: usar la etiqueta de escena para decidir que detector o politica activar (por ejemplo, un modulo distinto para autopista que para aparcamiento), dado el bajo coste de 0,005 s/imagen.
- Filtrado y curaduria de datos: descartar o agrupar imagenes por contexto en un corpus de gran tamano, aprovechando que el modelo corre en CPU a 0,03 s/imagen con 8 hilos.
- Analisis de video de flotas: procesar grabaciones continuas fotograma a fotograma para generar un histograma temporal de tipos de escena recorridos por un vehiculo.
- Demo interactiva o prototipado rapido: el script `infer.py` permite probar con webcam (`python infer.py 0 --show`) para validar el comportamiento antes de integrarlo en un sistema mayor.
- Verificacion de reproducibilidad: al incluir las predicciones y puntuaciones originales de SysCV en `original/`, sirve como referencia para comprobar que un entorno de despliegue reproduce exactamente los resultados publicados.
- Moderacion o auditoria de contenido de imagenes de trafico: clasificar escenas para etiquetar automaticamente archivos de video y facilitar busquedas por contexto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV), en porcentaje, con precision, recall y F1 como medias macro sobre las siete clases:

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 75,80 | 50,76 | 39,59 | 42,37 |
| test | 75,69 | 55,35 | 38,04 | 41,04 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en MMLU, HumanEval, GSM8K ni tareas similares, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para 16,7 millones de parametros; el repo completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; verificado en una RTX 4070 SUPER a 0,005 s/imagen incluyendo decodificacion JPEG. A100 y H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en cualquier GPU de consumo, incluidas gamas bajas y GPUs integradas con suficiente memoria compartida; tambien corre en CPU.
- Opciones de despliegue: el entorno fijado usa torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0 sobre Python 3.10, con requirements separados para CUDA 11.8 y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (unos 200 img/s) y 0,03 s/imagen en CPU con 8 hilos (unos 33 img/s).

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros clasificadores de escena de BDD100K (por ejemplo, variantes ResNet o Swin del mismo zoo de SysCV). La unica referencia cuantitativa es el propio resultado de 75,80 % de top-1 en validacion.

| Modelo | Parametros | Contexto/entrada | Top-1 val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLA-X-60 scene (este) | 16,7 M | 224x224 px | 75,80 % | BDD100K (no comercial) | Hugging Face |
| Alternativas del zoo SysCV | no disponible | no disponible | no disponible | no disponible | host original caido |

## Limitaciones y advertencias

- Licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del fichero `LICENSE.txt`.
- Es un clasificador de una sola etiqueta por imagen: no detecta objetos, no segmenta y no describe la escena en lenguaje natural.
- El rendimiento por clase es muy desigual: con precision macro de 50,76 y recall macro de 39,59, algunas clases (probablemente las minoritarias como `gas stations` o `tunnel`) se confunden con frecuencia con `undefined` o `city street`.
- Riesgo de sesgo por el dataset: BDD100K se grabo en entornos urbanos y de autopista de determinadas regiones; el modelo puede fallar en paisajes, climatologias o paises poco representados.
- La etiqueta `undefined` absorbe casos ambiguos, lo que reduce la utilidad practica en produccion cuando se necesita una decision clara.
- Los pesos proceden de una captura de Wayback Machine; aunque el autor verifica el MD5 contra el original de SysCV, conviene auditar la cadena de custodia en entornos criticos.
- No se documentan tecnicas de calibracion de probabilidades, por lo que las puntuaciones de clase no deben interpretarse como confianzas calibradas sin validacion adicional.
- El repositorio tiene muy pocas descargas y ningun like, sin comunidad que haya validado su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-dla60x-5x-224x224-scene
- Repositorio de modelos BDD100K de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/dla60x_5x_224x224_scene_tag_bdd100k.py
- Paper de Deep Layer Aggregation: https://arxiv.org/abs/1707.06484
- Dataset BDD100K en Hugging Face: https://huggingface.co/dronefreak/BDD100K
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-dla60x-5x-224x224-scene/blob/main/LICENSE.txt
