# dronefreak/bdd100k-mmdet-faster-rcnn-x101-32x4d-fpn-1x

## Resumen

Faster R-CNN X101-32x4d-FPN 1x sobre BDD100K es un detector de objetos de dos etapas publicado originalmente por el equipo de BDD100K (Berkeley DeepDrive) en 2020 como baseline oficial de deteccion sobre el conjunto de datos de conduccion BDD100K. El repositorio `dronefreak/bdd100k-mmdet-faster-rcnn-x101-32x4d-fpn-1x` es un espejo del checkpoint original, que se distribuia sin documentacion en el servidor de Berkeley, acompanado de un entorno con versiones fijadas, un script de inferencia (`infer.py`) y una model card que documenta el modelo a partir del propio checkpoint y de pruebas de verificacion.

Se trata de un modelo puramente de vision por computador: un Faster R-CNN con backbone ResNeXt-101 32x4d y FPN, implementado sobre MMDetection. No es un modelo de lenguaje ni un modelo generativo; su funcion es localizar y clasificar objetos en escenas de conduccion (10 clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train) en imagenes y video.

Es relevante ahora por dos motivos: por un lado, rescata un checkpoint historico que ya no se sirve de forma documentada desde el servidor original, con un entorno reproducible que funciona en GPUs actuales; por otro, sirve como referencia de linea base para comparar detectores modernos sobre BDD100K. El modelo tiene 60.152.834 parametros y ocupa 0,9 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNeXt-101 32x4d + FPN, RoIAlign, cabeza de cajas con 2 FC compartidas |
| Parametros totales | 60.152.834 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; pesos en safetensors y `.pth`) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | BDD100K (uso educativo, de investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original; configuracion en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

La arquitectura es un detector de dos etapas Faster R-CNN. El backbone es un ResNeXt-101 con cardinalidad 32 y ancho 4d, inicializado con los pesos de ImageNet de OpenMMLab, sobre el que se anade una Feature Pyramid Network (FPN). La cabeza de clasificacion y regresion de cajas usa RoIAlign y dos capas fully connected compartidas. La entrada se ajusta a 1333 x 800 manteniendo la relacion de aspecto (una imagen de 1280 x 720 pasa a 1333 x 750).

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes), con 12 epocas (el esquema "1x"), SGD con learning rate 0,02, decaimiento en los pasos 8 y 11, y batch de 8 (4 GPUs x 2 imagenes), totalizando 104.796 iteraciones. Se ejecuto el 2020-10-18 sobre GPUs Tesla P100-PCIE-16GB. En test se aplica un umbral de score de 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de refinamiento posteriores, algo esperable en un detector de objetos de 2020.

## Capacidades

- Deteccion de objetos en imagenes en escenas de conduccion, con 10 clases propias de BDD100K.
- Deteccion sobre video: el script `infer.py` acepta ficheros de video y webcam.
- Salida en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3) y maximo de 100 cajas por imagen.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues ni de generacion de texto.
- Sin modo thinking, vision multimodal generativa ni audio; es exclusivamente vision por computador discriminativa.

## Casos de uso

- Deteccion de vehiculos y peatones en video de trafico: el modelo procesa fotogramas de video a traves de `infer.py` y devuelve cajas con clase y score, util para analitica de trafico o conteo de objetos en grabaciones.
- Linea base de investigacion en deteccion sobre BDD100K: sirve como referencia reproducible para comparar nuevos detectores con las mismas metricas AP/AP50/AP75 sobre el split de validacion.
- Preetiquetado de datos de conduccion: generar cajas candidatas sobre imagenes nuevas para revision humana, acelerando la anotacion de datasets propios.
- Prototipado de sistemas ADAS en laboratorio: al ser un modelo pequeno (60 M de parametros) y rapido (0,07 s/imagen en una RTX 4070 SUPER), permite iterar rapidamente en pruebas de percepcion.
- Analisis de escenas diurnas y nocturnas: la model card incluye una demo con clips de dia y de noche, lo que lo hace adecuado para estudiar el comportamiento del detector en condiciones de iluminacion variables.
- Despliegue en pipelines de MMDetection: al cargar con la API de mmdetection, se integra en flujos existentes de entrenamiento, evaluacion y exportacion de modelos.
- Educacion y docencia: ejemplo completo y verificado de un detector de dos etapas con backbone ResNeXt y FPN, con entorno fijado y pesos comprobados por hash.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre BDD100K val (no verificados de forma independiente por el autor de esta ficha; el espejo si verifico que las predicciones coinciden con las originales):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 30,8 |
| AP50 | 56,2 |
| AP75 | 28,9 |
| APs (objetos pequenos) | 14,1 |
| APm (objetos medianos) | 36,4 |
| APl (objetos grandes) | 51,8 |

AP por clase:

| Clase | AP |
|---|---|
| person | 33,4 |
| rider | 24,9 |
| car | 48,4 |
| bus | 47,0 |
| truck | 45,3 |
| bike | 25,8 |
| motor | 23,0 |
| traffic light | 23,1 |
| traffic sign | 36,9 |
| train | 0,0 |

Rendimiento de inferencia documentado: 0,07 s/imagen en una RTX 4070 SUPER y 2,4 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 60 M de parametros y entrada de 1333 x 800, el modelo cabe holgadamente en GPUs de consumo. El autor lo ejecuta en una RTX 4070 SUPER.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8 y suficiente memoria; el autor probo con RTX 4070 SUPER. El entrenamiento original uso Tesla P100-PCIE-16GB.
- Cabe en GPU de consumo: si, incluidas RTX 4070 SUPER y previsiblemente modelos inferiores con memoria suficiente.
- Opciones de despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2, PyTorch 2.0.1, Python 3.10, CUDA 11.8 (o entorno CPU); script `infer.py` incluido para imagen, carpeta, video y webcam.
- Latencia: 0,07 s/imagen en RTX 4070 SUPER; 2,4 s/imagen en CPU con 8 hilos.
- Nota: el entorno original (PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.3, mmdetection 2.4.0) no tiene kernels para GPUs actuales; el espejo fija una pila mas moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faster R-CNN X101-32x4d-FPN 1x (este) | 60,2 M | 1333 x 800 | AP 30,8 / AP50 56,2 | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros baselines BDD100K de MMDetection (p. ej. RetinaNet, FCOS) | no disponible | no disponible | no disponible | BDD100K | no disponible |
| Detectores modernos tipo YOLO sobre BDD100K | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone en la informacion proporcionada de resultados numericos de modelos alternativos sobre BDD100K, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion.
- Clase `train` con AP 0,0: el modelo no detecta trenes de forma util en la validacion.
- Rendimiento bajo en objetos pequenos (APs 14,1) y en clases minoritarias como motor (23,0) y traffic light (23,1).
- Es un baseline de 2020; los detectores modernos superan ampliamente estas cifras.
- Riesgo de falsos positivos y negativos en condiciones adversas (noche, lluvia, oclusiones), no cuantificado en la informacion disponible.
- Sesgos del dataset BDD100K (composicion geografica y de condiciones) que se trasladan al modelo; no documentados en detalle.
- Entorno original obsoleto: requiere la pila fijada del espejo para ejecutarse en GPUs actuales.
- Los resultados de benchmark son declarados por el autor y no estan verificados de forma independiente (el espejo verifico la coincidencia de predicciones, no la metrica en si).
- Sin capacidades de texto, agentes ni tool calling; no debe presentarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-x101-32x4d-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-x101-32x4d-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- MMDetection: https://github.com/open-mmlab/mmdetection
