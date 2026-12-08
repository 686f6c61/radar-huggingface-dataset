# dronefreak/bdd100k-syscv-atss-r101-fpn-dyhead-3x

## Resumen

ATSS R101-FPN DyHead 3x sobre BDD100K es un detector de objetos de dos etapas orientado a escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich). El checkpoint original vivia en el host `dl.cv.ethz.ch`, actualmente fuera de linea, y este repositorio recupera los pesos desde la captura del 19 de febrero de 2025 en la Wayback Machine, junto con la configuracion y los resultados publicados en el GitHub de SysCV. El autor del espejo, dronefreak, anade un entorno fijado y un script `infer.py` para facilitar la reproduccion.

Tecnicamente combina un backbone ResNet-101 inicializado con pesos de ImageNet, un cuello FPN y una cabeza ATSS con el modulo Dynamic Head (DyHead, CVPR 2021), que unifica atencion espacial, de escala y de tarea sobre las caracteristicas piramidales. Detecta las 10 clases del benchmark BDD100K (peatonal, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) a resolucion nativa de 1280 x 720, sin reescalado.

Su relevancia es practica: es una referencia reproducible y verificada (mismos pesos por MD5, mismas cajas que las predicciones oficiales de SysCV) para tareas de deteccion en conduccion autonoma. El modelo tiene 58 millones de parametros y alcanza 34,6 AP en validacion, con un rendimiento especialmente solido en clases grandes (coche 54,1 AP, camion 51,0 AP) y muy debil en clases raras como tren (0,1 AP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de dos etapas: ResNet-101 + FPN + ATSS con cabeza Dynamic Head (DyHead) |
| Parametros totales | 58.007.799 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth` original) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades de texto) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de deteccion de dos etapas de MMDetection. El backbone es un ResNet-101 con normalizacion por lotes congelada, inicializado desde `torchvision://resnet101`. Sobre el se monta una FPN que genera una piramide de caracteristicas multiescala, y la cabeza ATSS (Adaptive Training Sample Selection) realiza la asignacion adaptativa de muestras positivas y negativas. La innovacion principal es la incorporacion de Dynamic Head, que aplica tres tipos de atencion secuenciales (espacial, de escala y de tarea) sobre los mapas de caracteristicas antes de las cabezas de clasificacion y regresion, mejorando la representacion sin aumentar drasticamente el coste computacional.

El entrenamiento se realizo sobre las 70.000 imagenes del split de entrenamiento de BDD100K durante 36 epocas (esquema 3x), con SGD, learning rate 0,02, weight decay 0,0001, batch de 32 (8 GPU x 4) y decaimientos en las epocas 24 y 33. Se empleo entrenamiento multiescala con 6 escalas entre (1280, 600) y (1280, 720). La entrada de inferencia es de 1280 x 720 en RGB con media y desviacion estandar de ImageNet, umbral de score 0,05, NMS con IoU 0,6 y un maximo de 100 cajas por imagen. No se menciona RLHF ni DPO, al tratarse de un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases del benchmark BDD100K.
- Procesamiento de imagenes sueltas, carpetas de imagenes, archivos de video y flujo de webcam mediante el script `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`, con umbral de score configurable (por defecto 0,3).
- Inferencia en GPU (CUDA 11.8) y en CPU, con resultados identicos verificados en ambas rutas.
- Deteccion multiescala gracias a la FPN, con mejor rendimiento en objetos grandes (APl 56,3) que en pequenos (APs 16,1).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni generacion de texto: es exclusivamente un modelo de vision.

## Casos de uso

- Deteccion de peatones y vehiculos en sistemas ADAS: el modelo identifica las 10 clases de BDD100K a resolucion nativa 1280 x 720, adecuado para pipelines de percepcion en tiempo real sobre imagenes de camara frontal.
- Analisis offline de grabaciones de flota: procesando videos con `infer.py` y salida JSON en formato BDD100K, permite etiquetar automaticamente trayectos y generar estadisticas de trafico.
- Baseline de investigacion en deteccion para conduccion: al ser un espejo verificado de un modelo del zoo de SysCV, sirve como punto de comparacion reproducible con AP conocido (34,6 en val) para nuevas propuestas.
- Prototipado de sistemas de conteo de trafico: con un rendimiento de 54,1 AP en coche y 51,6 AP en autobus, es util para contar vehiculos en imagenes de camaras fijas.
- Evaluacion de robustez dia/noche: la demo del repositorio incluye clips diurnos y nocturnos, lo que permite estudiar el comportamiento del detector en condiciones de iluminacion adversas.
- Docencia y formacion en vision por computador: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y el script de inferencia facilitan reproducir un detector de dos etapas con DyHead en un curso practico.
- Verificacion de pipelines de despliegue: al estar los pesos en safetensors y cargarse con `torch.load(weights_only=True)`, es util para validar flujos de carga segura de checkpoints en produccion.

## Benchmarks y rendimiento

Resultados de deteccion (Box AP, %) en BDD100K segun SysCV, tal como declara el autor del espejo (metrica no verificada de forma independiente por el autor del espejo, aunque los pesos y predicciones coinciden con los originales):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,6 | 59,6 | 33,4 | 16,1 | 39,8 | 56,3 |
| test | 33,7 | 56,9 | 33,7 | 16,6 | 40,4 | 52,1 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 38,0 |
| rider | 26,8 |
| car | 54,1 |
| truck | 51,0 |
| bus | 51,6 |
| train | 0,1 |
| motorcycle | 25,8 |
| bicycle | 27,6 |
| traffic light | 29,0 |
| traffic sign | 42,2 |

Rendimiento de inferencia medido por el autor del espejo: 0,09 s/imagen en una RTX 4070 SUPER (TF32 desactivado) y 5,3 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 58 millones de parametros en fp32 el peso ronda los 232 MB, y la inferencia a 1280 x 720 requiere varios GB de VRAM por los mapas de activacion de la FPN y la cabeza DyHead.
- GPU recomendadas: el autor verifico en una RTX 4070 SUPER con CUDA 11.8; cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia.
- Cabe en GPU de consumo: si, segun la verificacion del autor en una RTX 4070 SUPER; no se han publicado pruebas en GPUs de gama baja.
- Opciones de despliegue: entorno MMDetection 2.28.2 fijado (torch 2.0.1, mmcv-full 1.7.2, Python 3.10) con los requisitos `env/requirements-cu118.txt` o `env/requirements-cpu.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,09 s/imagen en RTX 4070 SUPER y 5,3 s/imagen en CPU de 8 hilos; no se publican cifras de throughput por lotes.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K para establecer una comparativa rigurosa. Como referencia cualitativa, el zoo de SysCV incluye otros detectores sobre el mismo dataset (por ejemplo, variantes con Faster R-CNN, YOLO o Deformable DETR), pero sus cifras no se han facilitado en esta ficha.

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATSS R101-FPN DyHead 3x (este) | 58,0 M | 1280 x 720 | 34,6 | bdd100k (uso no comercial) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en clases raras: tren obtiene 0,1 AP y motocicleta 25,8 AP, lo que desaconseja su uso para esas categorias en produccion.
- Dificultad con objetos pequenos: APs de 16,1 en validacion, limitacion relevante en escenas con peatones o senales lejanas.
- Sesgo de dominio: entrenado exclusivamente con BDD100K (escenas de conduccion en entornos urbanos y de autopista de determinadas regiones); puede degradarse en otros paises, condiciones meteorologicas extremas o camaras con distinta calibracion.
- Licencia restrictiva: la licencia BDD100K permite uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere evaluacion legal adicional y no esta cubierto por la licencia del repositorio.
- Riesgo de falsos positivos y negativos: como todo detector, puede alucinar objetos en imagenes ambiguas; el umbral de score por defecto (0,3 en inferencia, 0,05 en evaluacion) condiciona fuertemente el equilibrio precision/recall.
- Dependencia de un stack antiguo: requiere MMDetection 2.x con mmcv-full 1.7.2 y torch 2.0.1, lo que puede complicar la integracion en entornos modernos.
- Modelo solo de vision: no procesa texto ni mantiene conversaciones; no debe presentarse como un modelo de lenguaje.
- Origen de los pesos: recuperados de la Wayback Machine al estar caido el host original; aunque el MD5 coincide con el de SysCV, conviene conservar esa verificacion en cualquier despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r101-fpn-dyhead-3x
- Configuracion original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/atss_r101_fpn_dyhead_3x_det_bdd100k.py
- Zoo de modelos de deteccion de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper de Dynamic Head (CVPR 2021): https://arxiv.org/abs/2106.08322
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r101-fpn-dyhead-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
