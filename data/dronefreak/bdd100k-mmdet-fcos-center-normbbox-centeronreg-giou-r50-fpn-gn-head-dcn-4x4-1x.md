# dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r50-fpn-gn-head-dcn-4x4-1x

## Resumen

FCOS R50-FPN DCN 1x sobre BDD100K es un detector de objetos de una sola etapa (single-stage) para escenas de conduccion, publicado originalmente en 2020 como baseline oficial del conjunto de datos BDD100K. Lo desarrolla el equipo de Berkeley ligado al propio dataset, y esta ficha corresponde a un espejo (mirror) mantenido por el usuario dronefreak que documenta el checkpoint, fija un entorno reproducible y anade un script de inferencia. El modelo detecta diez clases de trafico: persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren.

Tecnicamente es un FCOS con backbone ResNet-50 con convoluciones deformables, cuello FPN, cabeza con Group Normalization, muestreo centrado, cajas normalizadas, rama de centerness sobre la regresion y perdida GIoU. Cuenta con 33,2 millones de parametros y una resolucion de entrada ajustada a 1333 x 800 manteniendo la relacion de aspecto. Su relevancia actual es como referencia historica y como baseline ligero y bien verificado para tareas de deteccion en conduccion autonoma, no como modelo de proposito general.

El checkpoint se distribuye en safetensors con los mismos tensores que el `.pth` original, acompana metricas de validacion del autor y predicciones de test sin modificar, y ha sido verificado bit a bit (mismas 2000 cajas y puntuaciones) tanto en GPU como en CPU. Su licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCOS (single-stage, anchor-free), ResNet-50 con convoluciones deformables + FPN, cabeza GN, muestreo centrado, cajas normalizadas, centerness en rama de regresion, perdida GIoU |
| Parametros totales | 33.184.868 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1333 x 800) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | bdd100k (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

FCOS es un detector anchor-free que predice directamente cajas por pixel en los mapas de caracteristicas del FPN, evitando las anchors y los hiperparametros asociados. En esta variante, el backbone ResNet-50 incorpora convoluciones deformables (DCN) para adaptarse a deformaciones geometricas de objetos en escenas de conduccion; el cuello FPN combina niveles multi-escala y la cabeza usa Group Normalization. Se anaden muestreo centrado, cajas normalizadas, una rama de centerness que pondera la regresion y perdida GIoU para el ajuste de cajas.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con SGD y learning rate 0,01, decaimientos en las iteraciones 8 y 11, batch de 16 (4 GPU x 4 imagenes) y un total de 52.404 iteraciones, el 10 de octubre de 2020 sobre GPU Tesla P100-PCIE-16GB. La inicializacion del backbone procede del ResNet-50 de ImageNet de OpenMMLab (Caffe). En test se aplica umbral de puntuacion 0,05, NMS con IoU 0,6 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion.
- Diez clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Prediccion de cajas con puntuaciones de confianza y clase, exportables en formato BDD100K mediante `infer.py --json`.
- Inferencia sobre imagen individual, carpeta de imagenes, fichero de video y webcam.
- No dispone de tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No incorpora modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la vision por deteccion.

## Casos de uso

- Baseline de investigacion en deteccion para conduccion autonoma: sirve como referencia reproducible para comparar nuevos detectores sobre BDD100K, con metricas de validacion del autor y predicciones de test disponibles para contraste.
- Preetiquetado de datos de trafico: el modelo puede generar cajas candidatas sobre imagenes nuevas y acelerar el etiquetado humano, filtrando por umbral de puntuacion (`--score-thr`, por defecto 0,3).
- Prototipado rapido de sistemas ADAS: al ejecutarse a 0,05 s/imagen en una RTX 4070 SUPER, permite iterar sobre pipelines de percepcion en tiempo casi real en hardware de consumo.
- Analisis de video de trafico: `infer.py` acepta ficheros de video y produce detecciones por fotograma, util para conteo de vehiculos, auditoria de escenas o extraccion de estadisticas de trafico.
- Educacion y docencia en vision por computador: el entorno fijado (Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) facilita reproducir un detector clasico en cursos y practicas.
- Validacion de infraestructura de despliegue: al ser un modelo pequeno (33,2 M de parametros, repo de 0,9 GB), sirve para probar cadenas de inferencia en CPU o GPU antes de escalar a modelos mayores.
- Deteccion en escenas nocturnas y diurnas: la demo del autor cubre clips de dia y de noche, lo que permite evaluar el comportamiento del modelo en condiciones de iluminacion variadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de BDD100K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 30,1 |
| AP50 | 54,9 |
| AP75 | 27,9 |
| APs (objetos pequenos) | 12,8 |
| APm (objetos medianos) | 35,3 |
| APl (objetos grandes) | 53,0 |

AP por clase:

| Clase | AP |
|---|---|
| person | 32,0 |
| rider | 21,2 |
| car | 48,3 |
| bus | 46,9 |
| truck | 45,2 |
| bike | 23,4 |
| motor | 21,8 |
| traffic light | 24,5 |
| traffic sign | 37,2 |
| train | 0,0 |

Rendimiento de inferencia declarado: 0,05 s/imagen en una RTX 4070 SUPER y 3,6 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,2 M de parametros en precision FP32 el peso ocupa aproximadamente 133 MB, por lo que la VRAM necesaria es modesta y dominada por las activaciones a 1333 x 800.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifico en una RTX 4070 SUPER. El entrenamiento original uso Tesla P100-PCIE-16GB.
- Cabe en GPU de consumo: si, incluidas gamas medias con suficiente memoria para la resolucion de entrada.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1; el repo incluye `infer.py` para imagen, carpeta, video y webcam, y entornos `requirements-cu118.txt` y `requirements-cpu.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (aproximadamente 20 imagenes/s) y 3,6 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP@50:95 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCOS R50-FPN DCN 1x (este) | 33,2 M | 1333 x 800 | 30,1 | bdd100k (solo investigacion/educacion) | Hugging Face (mirror) |
| Otros baselines BDD100K de 2020 | no disponible | no disponible | no disponible | bdd100k | servidor de Berkeley (deprecated) |
| Detectores anchor-based contemporaneos | no disponible | no disponible | no disponible | variable | variable |

No se dispone en la informacion proporcionada de resultados comparables de otros detectores sobre BDD100K val para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido segun los terminos citados.
- El modelo original se publico sin documentacion en el servidor de Berkeley (ruta `deprecated`); esta ficha se basa en el espejo y en las comprobaciones del autor del mirror.
- La clase train obtiene AP 0,0 en validacion, por lo que no es fiable para esa categoria.
- Rendimiento bajo en objetos pequenos (APs 12,8) y en clases minoritarias como rider, motor y bike (AP en torno a 21-23).
- El entorno original (PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.3, mmdetection 2.4.0) no tiene kernels para GPUs actuales; es necesario usar el entorno fijado del mirror.
- No se documentan sesgos especificos, pero al entrenarse solo con BDD100K hereda la distribucion geografica y de condiciones de ese dataset.
- Riesgo de falsos positivos y negativos segun el umbral de puntuacion; el valor por defecto en `infer.py` es 0,3, distinto del 0,05 usado en la evaluacion.
- No apto para tareas linguisticas, de razonamiento, agentes ni tool calling.
- Las metricas declaradas por el autor no han sido verificadas de forma independiente (campo `verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r50-fpn-gn-head-dcn-4x4-1x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r50-fpn-gn-head-dcn-4x4-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): no disponible como enlace directo en la informacion proporcionada
- Servidor original de modelos BDD100K (deprecated): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Repositorio mmdetection: no disponible como enlace directo en la informacion proporcionada
