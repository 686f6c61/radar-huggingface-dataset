# dronefreak/bdd100k-syscv-cascade-rcnn-convnext-s-fpn-fp16-3x

## Resumen

Cascade R-CNN ConvNeXt-S-FPN FP16 3x es un detector de objetos de dos etapas entrenado sobre BDD100K, el conjunto de escenas de conduccion a gran escala de la Universidad de Berkeley. Lo publica el autor de Hugging Face `dronefreak` como espejo del zoo de modelos de SysCV (ETH Zurich), cuyo servidor `dl.cv.ethz.ch` ya no esta operativo: los pesos se recuperaron de una captura de Wayback Machine de febrero de 2025 y se reempaquetaron con un entorno fijado y un script de inferencia propio.

El modelo sigue la receta Cascade R-CNN con cuello FPN y backbone ConvNeXt, y detecta las 10 clases de BDD100K (peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico). Aunque SysCV lo etiqueta como ConvNeXt-S, su configuracion declara `arch='tiny'` y el checkpoint contiene realmente un backbone ConvNeXt-T (bloques 3, 3, 9, 3 y 96 canales de stem), con 72.878.556 parametros totales. Es un checkpoint distinto del Cascade ConvNeXt-T 3x del mismo zoo (MD5 diferente; la config solo difiere en el decaimiento de learning rate por capa y en `num_layers` 12 frente a 6).

Su interes practico es doble: por un lado, conserva un baseline de deteccion para conduccion autonoma que de otro modo se habria perdido; por otro, sirve como referencia reproducible para pipelines de mmdetection 2.x, con pesos verificados por MD5 y predicciones de validacion archivadas que permiten comprobar la equivalencia numerica de una instalacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone ConvNeXt-T y cuello FPN (mmdetection 2.x) |
| Parametros totales | 72.878.556 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (checkpoint en FP16; el autor no documenta otras variantes) |
| Idiomas soportados | no aplica (deteccion de objetos, sin modulo linguistico) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original) y `.pth` en `original/` |
| Tamano del repositorio | 1,4 GB |
| Resolucion de entrada | 1280 x 720 (tamano nativo de BDD100K, sin redimensionado); RGB con media y desviacion tipica de ImageNet |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Umbral de score / NMS | 0,05 / IoU 0,5; maximo 100 cajas por imagen |
| Libreria | mmdetection 2.28.2, mmcv-full 1.7.2, mmcls 0.25.0, PyTorch 2.0.1, Python 3.10 |

## Arquitectura y entrenamiento

La arquitectura es un detector de dos etapas Cascade R-CNN, que encadena tres cabezas de clasificacion y regresion con umbrales de IoU crecientes para refinar progresivamente las propuestas. El backbone es un ConvNeXt-T inicializado con pesos de ImageNet (`convnext-tiny_3rdparty_32xb128-noema_in1k`) y el cuello es un FPN que alimenta las cabezas del cascade. La entrada se procesa a 1280 x 720, la resolucion nativa de BDD100K, sin reescalado.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (receta 3x), con AdamW, learning rate 0,0001, weight decay 0,05, batch de 32 (8 GPU x 4), decaimiento de learning rate en las epocas 27 y 33 y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). Se entreno en FP16. El autor no documenta el numero exacto de tokens ni una composicion de dataset mas alla del propio BDD100K; tampoco indica si hubo etapas de refinamiento posteriores al entrenamiento supervisado.

La innovacion destacable no esta en el modelo sino en el proceso de recuperacion: los pesos se validaron por MD5 (`53c23041305de0a8d4a582a65fa3cd6b`) contra el fichero de SysCV y se cargan de forma estricta en su configuracion original. El autor verifico ademas la equivalencia de predicciones: sobre 20 imagenes aleatorias de validacion, 694 de las 695 cajas coinciden con las predicciones archivadas de SysCV con IoU >= 0,5, y las puntuaciones difieren en menos de 0,02. La unica discrepancia conocida es un desplazamiento de 1 pixel en `x2`/`y2` en la exportacion de SysCV, que el espejo tiene en cuenta.

## Capacidades

- Deteccion de objetos en escenas de conduccion con 10 clases de BDD100K, incluidas categorias poco frecuentes como tren y motocicleta.
- Deteccion multi-escala gracias al FPN, con rendimiento declarado para objetos pequenos (APs 17,4 en validacion) y grandes (APl 59,9).
- Inferencia sobre imagenes sueltas, carpetas de imagenes, ficheros de video y webcam, mediante el script `infer.py` incluido.
- Salida en formato BDD100K mediante `--json`, lo que facilita la integracion con herramientas de evaluacion del propio dataset.
- Umbral de score configurable (`--score-thr`, por defecto 0,3) y limite de 100 cajas por imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de vision.
- No incluye modo thinking, vision adicional ni audio.

## Casos de uso

- Deteccion de peatones y ciclistas en sistemas ADAS: el modelo identifica las 10 clases de BDD100K a 1280 x 720, resolucion nativa del dataset, lo que permite integrarlo en pipelines de percepcion que ya trabajen con ese formato.
- Analisis forense de video de trafico: `infer.py` acepta ficheros de video y genera detecciones por fotograma, util para reconstruir incidentes o auditar grabaciones de camaras de vigilancia.
- Baseline reproducible para investigacion en deteccion: al conservar las predicciones de validacion de SysCV y verificar los pesos por MD5, sirve como referencia para comparar nuevas arquitecturas sobre BDD100K sin depender del servidor original.
- Etiquetado asistido de datasets de conduccion: las detecciones con score >= 0,3 pueden pre-anotar imagenes nuevas y reducir el coste de anotacion manual, con revision humana posterior.
- Prototipado de sistemas de conteo de trafico: la deteccion de coches, camiones, autobuses y motocicletas permite construir contadores por clase y carril en imagenes o secuencias.
- Educacion y demos de mmdetection 2.x: el repositorio incluye un entorno fijado con CUDA 11.8 y CPU, lo que facilita reproducir un pipeline completo de deteccion clasica en cursos y talleres.
- Deteccion de senales y semaforos en entornos urbanos: las clases traffic light (AP 26,8) y traffic sign (AP 42,1) permiten alimentar modulos de interpretacion de escena, siempre con las cautelas de precision indicadas abajo.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en porcentaje, segun los ficheros de puntuaciones de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 36,1 | 61,0 | 35,8 | 17,4 | 40,9 | 59,9 |
| test | 35,4 | 58,9 | 36,4 | 18,2 | 42,4 | 53,7 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 39,8 |
| rider | 30,4 |
| car | 54,1 |
| truck | 49,1 |
| bus | 52,3 |
| train | 7,3 |
| motorcycle | 29,2 |
| bicycle | 30,0 |
| traffic light | 26,8 |
| traffic sign | 42,1 |

Rendimiento de inferencia medido por el autor: 0,08 s por imagen en una RTX 4070 SUPER y 2,6 s por imagen con 8 hilos de CPU. No se han publicado en la informacion disponible comparaciones con otros detectores sobre el mismo split.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 72,9 M de parametros en FP16 (unos 146 MB de pesos) y entradas de 1280 x 720, el consumo dominante es el de las activaciones del backbone y el FPN, no el de los pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia a 1280 x 720; el autor valido el modelo en una RTX 4070 SUPER (12 GB) con CUDA 11.8 y TF32 desactivado.
- Cabe en GPU de consumo: si, en tarjetas de gama media-alta con 8 GB o mas; no hay datos publicados para GPUs de 4-6 GB.
- Despliegue: el repositorio esta pensado para mmdetection 2.x con mmcv-full 1.7.2 y PyTorch 2.0.1; se incluyen `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,08 s por imagen en RTX 4070 SUPER (unas 12,5 imagenes por segundo en inferencia secuencial) y 2,6 s por imagen con 8 hilos de CPU. El autor no publica throughput con batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN ConvNeXt-S-FPN FP16 3x (este) | 72,9 M | imagen 1280 x 720 | Box AP 36,1 en val de BDD100K | bdd100k (uso no comercial) | Hugging Face, espejo verificado |
| Cascade ConvNeXt-T 3x de SysCV | no disponible en la informacion | imagen 1280 x 720 | no disponible en la informacion | Apache-2.0 (config) | servidor de SysCV caido; no consta espejo |
| Otros detectores del zoo de SysCV (Faster R-CNN, etc.) | no disponible en la informacion | imagen 1280 x 720 | no disponible en la informacion | Apache-2.0 (config) | servidor de SysCV caido |

No se dispone de datos suficientes para comparar con detectores genericos como YOLO o DETR sobre BDD100K en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere revisar los terminos del dataset y del propietario de los derechos; la config de SysCV es Apache-2.0, pero los pesos derivan del dataset.
- El nombre del modelo induce a error: se etiqueta como ConvNeXt-S pero el backbone real es ConvNeXt-T. Cualquier comparacion basada en el nombre debe corregirse.
- Rendimiento muy desigual por clase: train obtiene AP 7,3 y traffic light 26,8, frente a car 54,1. No es adecuado para deteccion fiable de trenes o semaforos sin umbrales y revision especificos.
- Objetos pequenos: APs de 17,4 en validacion, lo que limita su uso en escenas con objetos lejanos o de baja resolucion.
- Dependencia de un stack antiguo: mmdetection 2.28.2, mmcv-full 1.7.2 y PyTorch 2.0.1 estan fijados; migrar a versiones modernas puede romper la carga de la configuracion.
- Verificacion parcial: la equivalencia con SysCV se comprobo sobre 20 imagenes; no es una garantia de reproduccion exacta en todo el split.
- Riesgo de falsos positivos y negativos en condiciones de noche o climatologia adversa: el autor incluye demos diurnas y nocturnas, pero no publica metricas desagregadas por condiciones.
- El modelo no genera texto ni razona: no debe presentarse como un modelo de lenguaje ni usarse para tareas fuera de la deteccion de objetos.
- El repositorio depende de una unica persona (`dronefreak`) para su mantenimiento; no hay garantia de actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-s-fpn-fp16-3x
- Repositorio de modelos de SysCV (BDD100K): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_convnext-s_fpn_fp16_3x_det_bdd100k.py
- Paper de ConvNeXt (A ConvNet for the 2020s, CVPR 2022): https://arxiv.org/abs/2201.03545
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-s-fpn-fp16-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
