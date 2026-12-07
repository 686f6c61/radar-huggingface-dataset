# dronefreak/bdd100k-syscv-faster-rcnn-swin-s-fpn-fp16-3x

## Resumen

Este repositorio contiene un espejo del checkpoint Faster R-CNN con backbone Swin-Small y cuello FPN, entrenado en FP16 durante 36 epocas (esquema 3x) sobre el split de entrenamiento de BDD100K para deteccion de objetos en escenas de conduccion. El modelo original procede del zoo de modelos de SysCV (ETH Zurich) para BDD100K, con 10 clases de trafico. El autor del espejo, dronefreak, lo publica ante la caida del host original `dl.cv.ethz.ch`, recuperando los pesos desde la Wayback Machine y fijando un entorno reproducible con mmdetection 2.28.2.

No es un modelo de lenguaje: es un detector de objetos de vision por computador pensado para imagenes y video de conduccion autonoma. La relevancia actual reside en que preserva un baseline de referencia del zoo de SysCV con verificacion de pesos (MD5 coincidente) y de predicciones frente a los ficheros archivados, algo poco habitual en espejos de terceros.

El modelo tiene 66.168.100 parametros, entrada nativa de 1280 x 720 (sin reescalado), y reporta un Box AP de 34,21 en validacion de BDD100K segun SysCV. Se distribuye en safetensors y en el `.pth` original, con licencia BDD100K (uso educativo, de investigacion y sin animo de lucro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone Swin Transformer Small (patch 4, ventana 7) y FPN |
| Parametros totales | 66.168.100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en FP16; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (vision; etiquetas de clase en ingles) |
| Licencia | BDD100K (educational, research and not-for-profit use); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Entrada | 1280 x 720 RGB, media y desviacion estandar de ImageNet |
| Libreria | mmdetection 2.28.2 (mmcv-full 1.7.2, torch 2.0.1, Python 3.10) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

Faster R-CNN de dos etapas: el backbone es un Swin Transformer Small con atencion de ventanas desplazadas, que produce mapas de caracteristicas jerarquicos; sobre el se aplica un FPN multi-escala que alimenta la RPN y la cabeza de clasificacion y regresion de cajas. La entrada se procesa a resolucion nativa de BDD100K (1280 x 720) sin reescalado, con normalizacion ImageNet. El backbone se inicializa con pesos de ImageNet (`swin_small_patch4_window7_224.pth`).

El entrenamiento usa el split train de BDD100K (70.000 imagenes), 36 epocas (esquema 3x), optimizador AdamW con lr 0.0001 y weight decay 0.05, decaimiento de lr en las epocas 27 y 33, batch de 32 (8 GPUs x 2) y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720), en FP16. En inferencia se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. El espejo incluye `infer.py` para imagen, carpeta de imagenes, video y webcam, con salida opcional en formato JSON de BDD100K.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en las 10 clases de BDD100K.
- Deteccion sobre video frame a frame (el script de inferencia acepta ficheros de video).
- Deteccion en tiempo real desde webcam (modo `--show`).
- Salida estructurada en formato JSON compatible con BDD100K, con umbral de score configurable (por defecto 0.3).
- Deteccion multi-escala gracias al FPN, con mejor rendimiento en objetos grandes (APl 56,0 en val) que en pequenos (APs 16,4).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Baseline de investigacion en deteccion para conduccion autonoma: sirve como referencia reproducible del zoo de SysCV para comparar nuevos detectores sobre BDD100K, con pesos verificados por MD5 y predicciones archivadas para validacion.
- Preetiquetado de datasets de trafico: el modelo puede generar cajas candidatas sobre imagenes o video de nuevas grabaciones y exportarlas en JSON de BDD100K, reduciendo el trabajo de anotacion manual antes de la revision humana.
- Auditoria de espejos y reproducibilidad: al incluir `original/` con predicciones y scores de SysCV, permite comprobar la equivalencia numerica de un despliegue propio frente al original (621 de 622 cajas coinciden a IoU >= 0.5).
- Analisis de escenas diurnas y nocturnas: la model card demuestra detecciones sobre clips de val de dia y de noche, util para estudiar el comportamiento del detector en condiciones de iluminacion adversas.
- Prototipado de sistemas ADAS en laboratorio: con 0,09 s/imagen en una RTX 4070 SUPER, es viable para experimentos de percepcion en tiempo casi real sin infraestructura de datacenter.
- Deteccion de peatones y ciclistas para estudios de seguridad vial: las clases pedestrian, rider, bicycle y motorcycle permiten analizar interacciones en intersecciones y trayectos urbanos.
- Integracion en pipelines de mmdetection existentes: al conservar la config de SysCV, se puede cargar en proyectos que ya usan mmdetection 2.x sin reescribir el codigo de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en BDD100K, segun SysCV; metrica no verificada de forma independiente):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,2 | 60,6 | 33,0 | 16,4 | 39,2 | 56,0 |
| test | 33,3 | 58,0 | 32,9 | 16,7 | 39,3 | 51,5 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,4 |
| rider | 29,6 |
| car | 51,9 |
| truck | 46,5 |
| bus | 49,4 |
| train | 7,3 |
| motorcycle | 27,4 |
| bicycle | 28,9 |
| traffic light | 25,3 |
| traffic sign | 39,6 |

Rendimiento de inferencia declarado: 0,09 s/imagen en RTX 4070 SUPER y 2,4 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 66,2 M de parametros en FP16 y entrada de 1280 x 720, el consumo es moderado y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,09 s/imagen); cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia.
- Cabe en GPU de consumo: si, incluidas gamas medias con 8 GB o mas.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (CUDA 11.8 o CPU); el repo incluye `infer.py` y ficheros de requisitos para ambos entornos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia: 0,09 s/imagen en RTX 4070 SUPER; 2,4 s/imagen en CPU con 8 hilos. Throughput agregado no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con otros detectores sobre BDD100K (por ejemplo, variantes YOLO o DETR entrenadas en el mismo dataset). La model card solo aporta los resultados del propio checkpoint frente a las predicciones archivadas de SysCV, no frente a terceros.

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN Swin-S-FPN) | 66,2 M | 1280 x 720 | 34,2 | BDD100K | Hugging Face (espejo) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en la clase train (AP 7,3), probablemente por desequilibrio de clases en BDD100K; no es fiable para esa categoria.
- Rendimiento limitado en objetos pequenos (APs 16,4), relevante en escenas con senalizacion o peatones lejanos.
- El modelo solo cubre las 10 clases de BDD100K; no detecta otras categorias sin reentrenamiento.
- Licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro: el uso comercial requiere revisar los terminos del dataset y del checkpoint.
- La metrica AP 34,21 esta marcada como no verificada (`verified: false`) en el model-index; procede de los ficheros de score de SysCV, no de una evaluacion independiente.
- La verificacion del espejo muestra 621 de 622 cajas coincidentes a IoU >= 0.5 y 18 cajas identicas exactas; la causa de la discrepancia es desconocida segun el autor.
- Depende de un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1) que puede complicar la integracion en entornos modernos.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminacion, oclusion o climas adversos, no cuantificado en la informacion disponible.
- El espejo depende de la Wayback Machine para los pesos originales; la disponibilidad futura del host de SysCV no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-s-fpn-fp16-3x
- Repositorio de modelos de SysCV (BDD100K): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_swin-s_fpn_fp16_3x_det_bdd100k.py
- Paper de Swin Transformer: https://arxiv.org/abs/2103.14030
- Pesos de inicializacion ImageNet del backbone: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_small_patch4_window7_224.pth
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-s-fpn-fp16-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
