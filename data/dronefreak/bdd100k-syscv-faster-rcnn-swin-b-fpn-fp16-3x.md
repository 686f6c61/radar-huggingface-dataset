# dronefreak/bdd100k-syscv-faster-rcnn-swin-b-fpn-fp16-3x

## Resumen

Faster R-CNN con backbone Swin-B y cuello FPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo de lenguaje: es un detector de objetos de dos etapas (region proposal + clasificacion/regresion de cajas) empaquetado para `mmdetection` 2.x. Lo publica el usuario `dronefreak` como espejo del zoo de modelos de SysCV (ETH Zurich), cuyo host `dl.cv.ethz.ch` esta caido; los pesos se recuperaron de una captura de Wayback Machine del 19 de febrero de 2025 y se verificaron por MD5 contra el fichero original de SysCV.

El modelo cubre las 10 clases de deteccion de BDD100K (peatonal, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) sobre imagenes de 1280 x 720, el tamano nativo del dataset. Con 104.197.394 parametros y 1,8 GB de repositorio, es un checkpoint de tamano medio pensado para investigacion en percepcion para conduccion autonoma, no para despliegue comercial.

Su relevancia actual es practica: preserva un baseline reproducible de SysCV con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10), pesos en `safetensors`, un script `infer.py` para imagen, video y webcam, y una verificacion numerica contra las predicciones originales de SysCV (604 de 605 cajas coinciden a IoU >= 0.5 en 20 imagenes de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone Swin Transformer Base (Swin-B, patch 4, ventana 7, preentrenado en ImageNet-22k) y FPN multi-escala |
| Parametros totales | 104.197.394 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720 px) |
| Tipos de cuantizacion | FP16 (entrenamiento e inferencia); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (`license: other`): uso educativo, de investigacion y sin animo de lucro; la config de SysCV es Apache-2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`, mismos tensores que el `.pth` original) + `config.json` |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Entrada | 1280 x 720 RGB, media y desviacion tipica de ImageNet, sin redimensionado |
| Postproceso | Umbral de score 0.05, NMS con IoU 0.5, maximo 100 cajas por imagen |
| Libreria | mmdetection 2.28.2 (mmcv-full 1.7.2, PyTorch 2.0.1) |
| Tamano del repo | 1,8 GB |

## Arquitectura y entrenamiento

Faster R-CNN clasico con dos etapas: una RPN genera propuestas de region y una cabeza RoI las refina y clasifica. El backbone es Swin-B, un transformer jerarquico con atencion por ventanas desplazadas (shifted windows) que produce mapas de caracteristicas a varias resoluciones; el FPN los combina para detectar objetos de distinto tamano. La entrada se procesa a 1280 x 720 nativa, sin reescalado, lo que preserva la relacion de aspecto original de BDD100K.

El entrenamiento usa el split de train de BDD100K (70.000 imagenes) durante 36 epocas (schedule 3x), con AdamW, learning rate 0.0001, weight decay 0.05, decaimiento de learning rate en las epocas 27 y 33, batch de 32 (8 GPUs x 2 segun el README de SysCV), precision FP16 y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El backbone parte de pesos ImageNet-22k (`swin_base_patch4_window7_224_22k.pth`). No se documenta RLHF, DPO ni tecnicas de alineacion, logicamente, al no ser un modelo generativo de texto.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases de BDD100K.
- Deteccion multi-escala gracias al FPN, con rendimiento declarado distinto para objetos pequenos (APs 15,8), medianos (APm 38,5) y grandes (APl 55,9) en validacion.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video y webcam mediante `infer.py`.
- Exportacion de detecciones en formato BDD100K con `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3) y NMS con IoU 0.5.
- Ejecucion en GPU (CUDA 11.8) y en CPU (requisitos separados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Baseline de investigacion en deteccion para conduccion autonoma: sirve como referencia reproducible para comparar nuevos detectores sobre BDD100K, con pesos verificados por MD5 y configuracion fijada.
- Reproduccion de resultados de SysCV: el espejo permite volver a ejecutar el modelo cuando el host original de ETH Zurich no esta disponible, manteniendo la paridad numerica documentada.
- Prototipado de sistemas ADAS: deteccion de peatones, vehiculos y senalizacion en video de camara frontal para validar pipelines de percepcion antes de invertir en modelos propietarios.
- Analisis offline de grabaciones de trafico: procesar videos con `infer.py` y exportar detecciones en JSON para estudios de flujo vehicular o auditoria de escenas.
- Generacion de pseudo-etiquetas: usar las detecciones como preetiquetado de un dataset propio de conduccion y refinar despues con anotacion humana.
- Docencia en vision por computador: ejemplo completo de un detector de dos etapas con backbone transformer, entorno reproducible y demo en webcam.
- Pruebas de integracion con mmdetection 2.x: validar entornos legacy (PyTorch 2.0.1, mmcv-full 1.7.2) antes de migrar a mmdetection 3.x.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV; el valor de la model-index, 34,46 mAP, no coincide exactamente con la tabla del README, que reporta 33,5 en validacion):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,5 | 59,2 | 32,1 | 15,8 | 38,5 | 55,9 |
| test | 32,7 | 57,3 | 32,2 | 16,4 | 38,1 | 50,7 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,2 |
| rider | 28,9 |
| car | 51,4 |
| truck | 44,2 |
| bus | 48,7 |
| train | 7,1 |
| motorcycle | 27,7 |
| bicycle | 27,0 |
| traffic light | 25,1 |
| traffic sign | 39,0 |

Rendimiento de inferencia declarado: 0,12 s/imagen en una RTX 4070 SUPER y 3,4 s/imagen en 8 hilos de CPU. No se han publicado en la informacion disponible comparaciones con otros detectores sobre el mismo split.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 104 M de parametros en FP16 (unos 0,2 GB de pesos) mas activaciones a 1280 x 720, se espera un consumo moderado, pero no hay cifra publicada.
- GPU recomendadas: el autor valida en una RTX 4070 SUPER (12 GB); cualquier GPU con CUDA 11.8 y al menos 8 GB deberia ser suficiente, aunque no se confirma.
- Cabe en GPU de consumo: si, segun la validacion en RTX 4070 SUPER.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno CUDA 11.8 o CPU); script `infer.py` incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia: 0,12 s/imagen en RTX 4070 SUPER; 3,4 s/imagen en 8 hilos de CPU.
- Carga de pesos: `torch.load(weights_only=True)` sobre `model.safetensors` / `.pth`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros detectores sobre BDD100K. Como referencia de categoria, este checkpoint compite con otros modelos del zoo de SysCV (por ejemplo, variantes con backbone ResNet o Swin-L y configuraciones 1x/3x) y con detectores de una etapa como YOLO entrenados sobre el mismo dataset, pero no se dispone de sus cifras en la informacion proporcionada para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia |
|---|---|---|---|---|
| Este modelo (Faster R-CNN Swin-B-FPN FP16 3x) | 104,2 M | 1280 x 720 | 33,5 | BDD100K (no comercial) |
| Otros del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) |
| Detectores de una etapa (YOLO) | no disponible | no disponible | no disponible | variable |

## Limitaciones y advertencias

- Licencia BDD100K: solo uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion.
- Rendimiento muy bajo en la clase `train` (AP 7,1) y flojo en objetos pequenos (APs 15,8): no es fiable para senalizacion lejana o elementos de pequeno tamano.
- Entrenado exclusivamente con datos de BDD100K (escenas de conduccion de determinadas regiones y condiciones); puede generalizar mal a otras camaras, paises o condiciones meteorologicas no representadas.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja iluminacion no cubiertas por el umbral por defecto; el autor revisa el demo a score >= 0.3.
- Entorno legacy: depende de mmdetection 2.x y PyTorch 2.0.1, sin soporte de versiones modernas del stack; la migracion a mmdetection 3.x requiere conversion de configuracion.
- Discrepancia menor no explicada: 1 de 605 cajas no coincide exactamente con las predicciones de SysCV (604 coinciden a IoU >= 0.5); el autor desconoce la causa.
- El valor de mAP de la model-index (34,46) difiere del reportado en la tabla del README (33,5 en val); conviene citar la tabla por clase y split.
- No procesa texto ni mantiene conversacion: no debe evaluarse como modelo de lenguaje ni usarse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-b-fpn-fp16-3x
- Repositorio de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_swin-b_fpn_fp16_3x_det_bdd100k.py
- Paper de Swin Transformer (ICCV 2021): https://arxiv.org/abs/2103.14030
- Pesos ImageNet del backbone: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_base_patch4_window7_224_22k.pth
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-b-fpn-fp16-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
