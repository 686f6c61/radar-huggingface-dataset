# dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-1x

## Resumen

Faster R-CNN con backbone Swin Transformer Tiny y cuello FPN, entrenado para deteccion de objetos en escenas de conduccion sobre el dataset BDD100K. No es un modelo de lenguaje: es un detector de objetos de dos etapas (region proposal network mas cabecera de clasificacion y regresion de cajas) con 44,8 millones de parametros, publicado como espejo del zoo de modelos de SysCV (ETH Zurich) para la tarea de deteccion de 10 clases de trafico.

El modelo original lo entreno el grupo SysCV para su benchmark de deteccion en BDD100K, y este repositorio de Hugging Face lo replica porque el host original (`dl.cv.ethz.ch`) esta caido: los pesos se recuperaron de una captura de Wayback Machine de febrero de 2025 y se verificaron contra los MD5 publicados por SysCV. La relevancia practica es que ofrece un checkpoint reproducible y con entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2) para quien necesite un baseline de deteccion en conduccion autonoma sin depender de infraestructura desaparecida.

Arquitectura transformer jerarquica con ventanas desplazadas (Swin-T, 28,3 M de parametros de backbone) sobre Faster R-CNN, entrada nativa de 1280 x 720 sin redimensionado, y 12 epochs de entrenamiento (calendario 1x) sobre las 70.000 imagenes de entrenamiento de BDD100K. El rendimiento declarado es de 32,1 AP en validacion y 31,0 AP en test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone Swin Transformer Tiny (patch 4, ventana 7) y FPN |
| Parametros totales | 44.821.384 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (equivalente tensor a tensor al `.pth` original) |

## Arquitectura y entrenamiento

El detector sigue el paradigma Faster R-CNN: un backbone Swin Transformer Tiny extrae mapas de caracteristicas jerarquicos mediante atencion local con ventanas desplazadas, un FPN los combina a varias escalas y una region proposal network genera propuestas que una cabecera compartida clasifica y refina. La entrada es la resolucion nativa de BDD100K (1280 x 720) sin reescalado, con normalizacion ImageNet (media y desviacion estandar). El backbone se inicializa con pesos de ImageNet (`swin_tiny_patch4_window7_224.pth`).

El entrenamiento usa las 70.000 imagenes de train de BDD100K durante 12 epochs (calendario 1x), optimizador AdamW con learning rate 0,0001 y weight decay 0,05, decaimiento en los epochs 9 y 11, y batch de 32 repartido en 8 GPUs (2 imagenes por GPU). En inferencia se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo discriminativo de vision.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagen suelta, carpeta de imagenes, fichero de video y webcam en tiempo real mediante el script `infer.py`.
- Salida en formato BDD100K con la opcion `--json`, ademas de visualizacion con `--show`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3) y limite de 100 cajas por imagen.
- Ejecucion en GPU CUDA 11.8 o en CPU con entornos de dependencias separados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Baseline de investigacion en deteccion para conduccion autonoma: sirve como referencia reproducible de 32,1 AP en val para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre BDD100K, con pesos verificados por MD5 y entorno fijado.
- Preetiquetado de datasets de trafico: el modelo puede generar cajas candidatas sobre imagenes nuevas de camara de coche para revision humana posterior, reduciendo el coste de anotacion manual de las 10 clases de BDD100K.
- Analisis de video de trafico urbano: procesando clips con `infer.py drive.mov` se obtienen detecciones por fotograma utiles para contar vehiculos, peatones y ciclistas en estudios de movilidad o auditorias de seguridad vial.
- Prototipado rapido en GPU de consumo: con 0,09 s por imagen en una RTX 4070 SUPER, permite validar pipelines de deteccion en un portatil o estacion de trabajo sin acceso a cluster.
- Deteccion en tiempo real desde webcam: el modo `infer.py 0 --show` habilita demos interactivas de deteccion de trafico en directo para docencia o pruebas de concepto.
- Sistemas de alerta en vehiculo (nivel prototipo): la deteccion de peatones, senales y semaforos puede alimentar modulos de aviso en entornos controlados, aunque el AP por clase limita su uso en produccion.
- Reproduccion de resultados academicos: al incluir predicciones y scores de validacion archivados de SysCV, permite verificar experimentalmente articulos que citan este baseline sin depender del host original.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en BDD100K, segun SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,1 | 58,8 | 29,8 | 15,2 | 37,0 | 53,7 |
| test | 31,0 | 56,1 | 29,6 | 15,3 | 36,9 | 48,2 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 34,8 | 26,2 | 50,8 | 45,2 | 47,3 | 2,1 | 24,7 | 25,8 | 25,0 | 38,8 |

Rendimiento de inferencia medido en la model card: 0,09 s por imagen en una RTX 4070 SUPER y 1,8 s por imagen con 8 hilos de CPU. Verificacion: mismas 747 cajas y scores que las predicciones de validacion de SysCV en 20 imagenes aleatorias, tanto en GPU como en CPU, y MD5 de pesos coincidente con el fichero de SysCV.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 44,8 M de parametros (unos 180 MB en fp32) y entrada de 1280 x 720, el consumo es moderado y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; verificado en RTX 4070 SUPER. Para entrenamiento o lotes grandes se recomienda A100 o H100, aunque no se documentan cifras para estas.
- Cabe en GPU de consumo: si, incluidas RTX 4070 SUPER y gamas similares; tambien funciona en CPU (1,8 s por imagen con 8 hilos).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (Python 3.10), mediante el script `infer.py` incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,09 s por imagen en RTX 4070 SUPER (unas 11 imagenes por segundo); 1,8 s por imagen en CPU con 8 hilos. No se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN Swin-T-FPN 1x) | 44,8 M | 1280 x 720 | 32,1 | BDD100K (uso no comercial) | Hugging Face, pesos verificados |
| Otros detectores del zoo SysCV (p. ej. variantes con backbone mayor o calendarios 3x) | no disponible | 1280 x 720 | no disponible en la informacion proporcionada | BDD100K | host original caido; solo via Wayback Machine |
| Detectores genericos COCO (Faster R-CNN, YOLO) | variable | variable | no evaluados en BDD100K en esta ficha | variable | amplia |

No se dispone de datos comparativos verificados de otros detectores sobre BDD100K en la informacion proporcionada; la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y de sus anotaciones.
- Rendimiento muy desigual por clase: train obtiene solo 2,1 AP y las clases pequenas (traffic light, motorcycle, bicycle) rondan 25 AP, lo que desaconseja su uso directo en produccion para esas categorias.
- AP global de 32,1 en val es un baseline, no un estado del arte; modelos mas modernos superan ampliamente esta cifra.
- Sensibilidad a condiciones de dominio: aunque BDD100K incluye escenas nocturnas y diversas, no se documenta un desglose de rendimiento por condiciones meteorologicas o de iluminacion.
- Riesgo de falsos negativos y positivos en objetos pequenos (APs de 15,2), relevante para seguridad vial.
- Entorno de dependencias antiguo (mmdetection 2.x, PyTorch 2.0.1): puede requerir contenedores o entornos aislados en stacks modernos.
- El host original de pesos esta caido; la procedencia depende de una captura de Wayback Machine, aunque el MD5 esta verificado.
- No es un modelo generativo: no debe emplearse para tareas de texto, dialogo ni razonamiento.
- La model card indica que las demos se revisaron para evitar matriculas legibles y rostros identificables, lo que sugiere precaucion con datos personales en imagenes de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-t-fpn-1x/blob/main/LICENSE.txt
- Repositorio SysCV de modelos BDD100K: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_swin-t_fpn_1x_det_bdd100k.py
- Paper Swin Transformer: https://arxiv.org/abs/2103.14030
- Pesos ImageNet del backbone: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_tiny_patch4_window7_224.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
