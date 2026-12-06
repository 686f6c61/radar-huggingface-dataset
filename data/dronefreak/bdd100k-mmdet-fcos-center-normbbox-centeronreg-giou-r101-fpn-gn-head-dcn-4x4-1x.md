# dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r101-fpn-gn-head-dcn-4x4-1x

## Resumen

Este repositorio contiene un checkpoint de deteccion de objetos FCOS entrenado sobre BDD100K, el conjunto de datos de conduccion autonoma de Berkeley. No es un modelo de lenguaje ni un transformer generativo: es un detector denso de una etapa (FCOS) con backbone ResNet-101 con convoluciones deformables, FPN, cabeza con Group Normalization, muestreo por centro, cajas normalizadas y centerness en la rama de regresion, con perdida GIoU. Lo publica el usuario dronefreak como espejo (mirror) de un baseline oficial de 2020 que Berkeley distribuyo sin documentacion en su servidor.

El checkpoint fue entrenado sobre las 70.000 imagenes de entrenamiento de BDD100K para 10 clases de trafico (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren). Se guardo tras la epoca 9 de las 12 configuradas, con SGD a lr 0.01, batch 16 y 39.303 iteraciones sobre GPUs Tesla P100. El valor practico del repositorio esta en la reproducibilidad: incluye un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) que permite cargar los pesos en GPUs actuales, algo imposible con el stack original de 2020 (PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.3, mmdetection 2.4.0).

El modelo tiene 53.287.215 parametros y ocupa 1,1 GB en el repositorio. Es relevante como referencia historica y como baseline reproducible para deteccion en escenas de conduccion, no como modelo de produccion de ultima generacion: sus cifras de mAP son modestas frente a detectores modernos y su licencia restringe el uso a fines educativos, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCOS (one-stage, anchor-free), backbone ResNet-101 con convoluciones deformables + FPN, cabeza GN, center sampling, cajas normalizadas, centerness en rama de regresion, perdida GIoU |
| Parametros totales | 53.287.215 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (`model.safetensors`), mismo tensor que el `.pth` original; `config.json` y `original_config.py` incluidos |

## Arquitectura y entrenamiento

FCOS es un detector de una etapa y libre de anclas (anchor-free) que predice directamente las cajas por pixel sobre los mapas de caracteristicas del FPN, evitando el conjunto de anclas y la asignacion de IoU tipica de los detectores de dos etapas. Este checkpoint concreto usa un backbone ResNet-101 inicializado desde los pesos ImageNet de OpenMMLab (detectron/resnet101_caffe), con convoluciones deformables (DCN) en la etapa final, FPN para piramide de caracteristicas, cabeza con Group Normalization, muestreo por centro (center sampling) para reducir ambiguedad en la asignacion de positivos, cajas normalizadas y una rama de centerness que pondera la puntuacion de regresion; la perdida de regresion es GIoU.

El entrenamiento se realizo sobre las 70.000 imagenes de train de BDD100K con SGD a learning rate 0.01, batch de 16 (4 GPUs x 4 imagenes), 39.303 iteraciones y pasos de decaimiento en las iteraciones 8 y 11 (esquema 1x). El checkpoint se guardo tras la epoca 9 de las 12 configuradas, el 13 de octubre de 2020, sobre GPUs Tesla P100-PCIE-16GB. En inferencia se aplica un umbral de puntuacion de 0.05, NMS con IoU 0.6 y un maximo de 100 cajas por imagen. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, logicamente por el tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en 10 clases: persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren.
- Procesamiento de imagenes individuales, carpetas de imagenes, ficheros de video y flujo de webcam mediante `infer.py`.
- Exportacion de detecciones en formato BDD100K con `--json out.json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0.3).
- Inferencia en GPU y en CPU (mismo resultado verificado en ambos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Baseline reproducible para investigacion en deteccion sobre BDD100K: sirve como punto de partida y comparacion para nuevos detectores, ya que el repositorio incluye las predicciones y metricas originales del autor en `original/`.
- Validacion de pipelines de mmdetection: el entorno fijado permite comprobar que una instalacion moderna (mmdetection 2.28.2) reproduce exactamente las 2.000 cajas y puntuaciones de las predicciones originales en 20 imagenes de test, util para verificar integraciones.
- Prototipado de sistemas de asistencia a la conduccion: deteccion de peatones, vehiculos y senales en video de camara frontal, con latencia de 0,07 s/imagen en una RTX 4070 SUPER.
- Etiquetado asistido (pre-anotacion): generar cajas candidatas sobre fotogramas de video para que anotadores humanos las revisen, reduciendo el coste de crear nuevos conjuntos de datos de trafico.
- Analisis de escenas diurnas y nocturnas: el autor incluye una demo sobre clips de validacion de dia y de noche, lo que permite evaluar el comportamiento del detector en condiciones de iluminacion variables.
- Educacion y docencia: ejemplo completo de un detector one-stage clasico con backbone CNN, util para explicar FPN, centerness y perdida GIoU en cursos de vision por computador.
- Despliegue en CPU para entornos sin GPU: con 5,3 s/imagen en 8 hilos de CPU, es viable para procesamiento por lotes no interactivo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de BDD100K (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50:95 (AP) | 29.8 |
| mAP@50 (AP50) | 54.5 |
| mAP@75 (AP75) | 27.8 |
| AP pequenos (APs) | 12.8 |
| AP medianos (APm) | 35.2 |
| AP grandes (APl) | 52.1 |

AP por clase (%), mismo split de validacion:

| person | rider | car | bus | truck | bike | motor | traffic light | traffic sign | train |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 | 21.2 | 48.4 | 46.5 | 45.5 | 22.9 | 20.2 | 24.5 | 37.0 | 0.0 |

Rendimiento de inferencia medido por el autor de la copia: 0,07 s/imagen en una RTX 4070 SUPER y 5,3 s/imagen en 8 hilos de CPU. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 53,3 M de parametros el peso de los pesos es de aproximadamente 0,2 GB en FP32, y el consumo dominante es el de las activaciones a resolucion 1333 x 800, que en la practica requiere varios GB en GPU.
- GPUs verificadas: RTX 4070 SUPER (16 GB) y, en el entrenamiento original, Tesla P100-PCIE-16GB.
- Cabe en GPU de consumo: si, el autor verifica inferencia en una RTX 4070 SUPER; no se documenta el limite minimo de VRAM.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`), script `infer.py` incluido; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (aproximadamente 14 imagenes/s) y 5,3 s/imagen en CPU de 8 hilos, con umbral 0.05, NMS IoU 0.6 y maximo 100 cajas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar de forma rigurosa, por lo que la comparativa cuantitativa se marca como no disponible. A nivel cualitativo:

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| FCOS R101-FPN DCN 1x (este) | 53,3 M | One-stage anchor-free, CNN | BDD100K (solo investigacion y sin animo de lucro) | Hugging Face, mmdetection |
| Detectores modernos tipo DETR/DINO o YOLO de ultima generacion | no disponible | Transformer o CNN one-stage | variable | no disponible en esta informacion |

## Limitaciones y advertencias

- Licencia BDD100K: uso permitido solo educativo, de investigacion y sin animo de lucro; el uso comercial esta restringido.
- Checkpoint incompleto respecto al esquema de entrenamiento: se guardo tras la epoca 9 de 12, por lo que no es el modelo final de la configuracion.
- Rendimiento bajo en clases minoritarias: AP de 0.0 en tren, 20.2 en moto y 21.2 en ciclista; el modelo falla practicamente por completo en la clase tren.
- Objetos pequenos: APs de 12.8, muy inferior al AP de objetos grandes (52.1), lo que limita su uso en deteccion de objetos lejanos.
- Riesgo de falsos positivos y negativos en condiciones adversas (noche, lluvia, deslumbramiento); la demo del autor incluye un clip nocturno, pero no se documentan metricas desagregadas por condicion.
- Sesgos del conjunto de datos: BDD100K procede de grabaciones en entornos urbanos y de autopista de determinadas regiones, por lo que el modelo puede generalizar mal a otras geografias, tipos de vehiculo o condiciones de trafico.
- Sin soporte de texto, agentes ni tool calling: no es adecuado para tareas de lenguaje.
- Stack de dependencias antiguo: el entorno original de 2020 no funciona en GPUs actuales; es necesario usar el entorno fijado del repositorio.
- Pesos cargados con `torch.load(weights_only=True)`; se recomienda verificar el SHA-256 documentado (`9167d88978f893db37e944e516650bb55f1dbcd047969b23484186208992c5ed`) antes de desplegar.
- No se documentan cuantizaciones ni exportaciones a formatos de inferencia optimizados, lo que limita el despliegue en produccion de baja latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r101-fpn-gn-head-dcn-4x4-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r101-fpn-gn-head-dcn-4x4-1x/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original de Berkeley (checkpoints de 2020, sin documentacion): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Demo en video (clips de validacion de dia y noche): https://huggingface.co/dronefreak/bdd100k-mmdet-fcos-center-normbbox-centeronreg-giou-r101-fpn-gn-head-dcn-4x4-1x/resolve/main/assets/demo_banner.mp4
- Paper de BDD100K (Yu et al., CVPR 2020): no disponible como enlace directo en la informacion proporcionada
