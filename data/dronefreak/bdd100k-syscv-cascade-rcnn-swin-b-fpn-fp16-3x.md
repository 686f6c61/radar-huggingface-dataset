# dronefreak/bdd100k-syscv-cascade-rcnn-swin-b-fpn-fp16-3x

## Resumen

Cascade R-CNN con backbone Swin-B y FPN es un detector de objetos de dos etapas entrenado sobre BDD100K, el conjunto de escenas de conducción de la Universidad de Berkeley. El checkpoint procede del model zoo de SysCV (ETH Zurich), que publicó configuraciones y resultados de referencia para detección en BDD100K con diez clases de tráfico. El autor de este repositorio (dronefreak) lo replica como espejo, ya que el host original de SysCV (`dl.cv.ethz.ch`) está fuera de servicio, y recupera los pesos desde una captura de Wayback Machine del 19 de febrero de 2025.

El modelo detecta peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semáforos y señales de tráfico sobre imágenes de 1280 x 720, el tamaño nativo de BDD100K, sin reescalado. Con 131.982.604 parámetros y pesos en safetensors, está pensado para investigación en percepción para conducción autónoma, no para despliegue comercial.

Su relevancia actual es doble: por un lado, ofrece un baseline reproducible y verificado numéricamente contra las predicciones originales de SysCV (605 cajas idénticas en GPU sobre 20 imágenes de validación); por otro, documenta un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) que permite ejecutar configuraciones de mmdetection 2.x en la actualidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN de dos etapas con backbone Swin Transformer Base (Swin-B), cuello FPN y tres cabeceras de detección en cascada |
| Parametros totales | 131.982.604 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en FP16 |
| Idiomas soportados | no aplica (detección de objetos; las etiquetas del dataset están en inglés) |
| Licencia | bdd100k (uso educativo, de investigación y sin ánimo de lucro); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente tensorial al `.pth` original; también `config.json` y `original_config.py` |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Entrada | RGB 1280 x 720, media y desviación típica de ImageNet |
| Post-proceso | umbral de score 0.05, NMS con IoU 0.5, máximo 100 cajas por imagen |
| Librería | mmdetection 2.28.2 |
| Tamaño del repo | 2.3 GB |

## Arquitectura y entrenamiento

Cascade R-CNN es un detector de dos etapas que encadena varias cabeceras de clasificación y regresión con umbrales de IoU crecientes, de forma que cada etapa refina las propuestas de la anterior. En este caso el extractor de características es Swin-B, un transformer jerárquico con atención por ventanas desplazadas (shifted windows) que produce mapas de características multiescala; sobre ellos se aplica una FPN que alimenta las tres cabeceras en cascada. La configuración sigue el paper de Swin Transformer (ICCV 2021, arXiv:2103.14030) y la receta de SysCV para BDD100K.

El entrenamiento usa las 70.000 imágenes de entrenamiento de BDD100K durante 36 épocas (receta 3x), con AdamW, learning rate 0.0001, weight decay 0.05 y decaimiento del learning rate en las épocas 27 y 33. El batch es de 32 (8 GPUs x 2) y se emplea entrenamiento multiescala con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializa con pesos de ImageNet (`swin_base_patch4_window7_224.pth`) y el entrenamiento se realiza en FP16. No se documenta en la información disponible ninguna fase de RLHF, DPO ni ajuste por preferencias, algo esperable en un detector.

La innovación práctica de este repositorio no está en el modelo sino en la reproducibilidad: el autor verifica que los pesos cargan de forma estricta en la configuración de SysCV, que el MD5 (`69557076f88f7a11edf03ecfeca4243d`) coincide con el archivo original y que las predicciones sobre 20 imágenes de validación reproducen exactamente las 605 cajas y scores de SysCV en GPU (en CPU, 598 idénticas y 605 con IoU >= 0.5). También incluye un `infer.py` que acepta imagen, carpeta, vídeo o webcam y exporta en formato BDD100K con `--json`.

## Capacidades

- Detección de objetos en escenas de conducción con diez clases de tráfico (peatones, vehículos, señales y semáforos).
- Localización con cajas delimitadoras y scores de confianza; salida en formato BDD100K vía `--json`.
- Inferencia sobre imagen suelta, carpeta de imágenes, archivo de vídeo o webcam en tiempo real.
- Funcionamiento en CPU y GPU; en CPU usa 8 hilos y en GPU requiere CUDA 11.8.
- Robusto a condiciones de día y noche: el vídeo de demostración incluye clips diurnos y nocturnos de validación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Investigación en percepción para conducción autónoma: sirve como baseline reproducible para comparar detectores sobre BDD100K con la métrica Box AP y el protocolo de SysCV, gracias a la verificación numérica incluida.
- Anotación asistida de datasets de tráfico: el script `infer.py` con `--json` genera predicciones en formato BDD100K que pueden usarse como pre-etiquetado para revisión humana, reduciendo el coste de anotación de nuevas grabaciones.
- Análisis de vídeo de tráfico urbano: procesa archivos de vídeo completos y permite contar vehículos, peatones o ciclistas por fotograma para estudios de movilidad.
- Prototipos de sistemas ADAS en laboratorio: detección de peatones, vehículos y señales en secuencias de cámara para validar lógicas de alerta antes de pasar a modelos con licencia comercial.
- Docencia y cursos de visión por computador: el entorno fijado y el `infer.py` permiten a estudiantes ejecutar un detector de dos etapas con Swin en CPU o en una GPU de consumo sin pelearse con dependencias.
- Evaluación comparativa de backbones: al ser un checkpoint de referencia del model zoo de SysCV, permite medir el impacto de cambios en aumentación, resolución o post-proceso manteniendo constante la arquitectura.
- Demostraciones en webcam: el modo `python infer.py 0 --show` habilita demos en vivo de detección de tráfico con una GPU de consumo, útil para presentaciones y validación cualitativa.

## Benchmarks y rendimiento

Resultados declarados por el autor a partir de los ficheros de scores de SysCV. Box AP en porcentaje sobre BDD100K:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 35.0 | 59.4 | 35.0 | 16.9 | 40.0 | 58.4 |
| test | 34.1 | 57.1 | 34.8 | 17.3 | 39.4 | 53.0 |

AP por clase en validación:

| Clase | AP |
|---|---|
| pedestrian | 38.6 |
| rider | 29.3 |
| car | 53.3 |
| truck | 45.4 |
| bus | 49.9 |
| train | 8.8 |
| motorcycle | 28.2 |
| bicycle | 29.2 |
| traffic light | 26.5 |
| traffic sign | 40.9 |

Rendimiento de inferencia declarado: 0,12 s por imagen en una RTX 4070 SUPER y 4,1 s por imagen en CPU con 8 hilos. El valor de mAP de 35,03 en validación figura en el model-index como no verificado (`verified: false`), aunque el apartado de verificación del repositorio confirma la coincidencia de cajas con las predicciones originales de SysCV.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 132 M de parámetros en FP16, el peso de los tensores ronda los 264 MB, y el consumo real vendrá dominado por las activaciones a 1280 x 720 y el batch. Una GPU con 8 GB o más debería ser suficiente para inferencia a batch 1.
- GPU recomendadas: RTX 4070 SUPER (medida por el autor, 0,12 s/imagen), A100, H100, RTX 4090, RTX 3090 y, en general, cualquier GPU con CUDA 11.8 y al menos 8 GB.
- Cabe en GPU de consumo: sí, el autor lo ejecuta en una RTX 4070 SUPER; también hay requisitos para CPU (`env/requirements-cpu.txt`).
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 sobre Python 3.10; el repositorio incluye `infer.py` para imagen, carpeta, vídeo y webcam. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,12 s/imagen en RTX 4070 SUPER (aproximadamente 8 FPS a batch 1) y 4,1 s/imagen en CPU con 8 hilos (aproximadamente 0,24 FPS).
- Entorno: CUDA 11.8 con `env/requirements-cu118.txt`, o CPU con `env/requirements-cpu.txt`; los pesos se cargan con `torch.load(weights_only=True)`.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de otros detectores comparables sobre BDD100K con la misma receta y protocolo, por lo que no es posible ofrecer una tabla comparativa con cifras verificables. Como referencia cualitativa de la misma familia:

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | Cascade R-CNN + Swin-B + FPN | 131.982.604 | 1280 x 720 | bdd100k (solo investigación) | Hugging Face, espejo verificado |
| Otros detectores del model zoo de SysCV | Faster R-CNN, YOLO, etc. sobre BDD100K | no disponible | 1280 x 720 | según configuración (Apache-2.0) | GitHub de SysCV (host de pesos caído) |
| Detectores genéricos COCO (p. ej. variantes YOLO) | one-stage | no disponible | variable | varía (AGPL, GPL o Apache-2.0) | múltiples repositorios |

La comparación cuantitativa con alternativas queda pendiente de disponer de resultados homogéneos sobre el mismo split y protocolo de evaluación.

## Limitaciones y advertencias

- Licencia restrictiva: BDD100K permite uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere licencia aparte. La configuración de SysCV es Apache-2.0, pero los pesos derivados del dataset heredan la restricción.
- El modelo solo detecta las diez clases de BDD100K; cualquier objeto fuera de esa taxonomía se ignora o se confunde con una clase cercana.
- Rendimiento muy desigual por clase: `train` obtiene 8,8 AP y `traffic light` 26,5 AP, frente a `car` con 53,3 AP. Los objetos pequeños (APs 16,9 en validación) son el punto débil.
- Entrenado exclusivamente con datos de BDD100K (escenas de conducción de EE. UU. y otras regiones), por lo que puede generalizar mal a otras geografías, condiciones meteorológicas extremas o dominios de cámara distintos.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminación, oclusión o movimiento; la verificación del autor solo cubre 20 imágenes de validación.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural; cualquier flujo agéntico requiere un modelo adicional que consuma sus detecciones.
- Dependencia de un stack antiguo (mmdetection 2.x, PyTorch 2.0.1, CUDA 11.8): la integración con versiones modernas de PyTorch o con mmdetection 3.x no está soportada y puede requerir adaptaciones.
- El modelo-index marca el resultado de 35,03 mAP como no verificado; conviene tratar las cifras como reportadas por el autor, aunque la verificación de cajas respalda la fidelidad del checkpoint.
- El repositorio incluye material de demostración con clips de BDD100K; el autor afirma haber revisado fotograma a fotograma que no haya matrículas legibles ni caras identificables, pero el uso de imágenes de personas sigue sujeto a la licencia del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-swin-b-fpn-fp16-3x
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-swin-b-fpn-fp16-3x/blob/main/LICENSE.txt
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_swin-b_fpn_fp16_3x_det_bdd100k.py
- Model zoo de detección de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper de Swin Transformer (ICCV 2021): https://arxiv.org/abs/2103.14030
- Pesos de inicialización ImageNet de Swin-B: https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_base_patch4_window7_224.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
