# dronefreak/bdd100k-syscv-faster-rcnn-convnext-b-fpn-fp16-3x

## Resumen

Faster R-CNN con backbone ConvNeXt-B y cuello FPN, entrenado en FP16 durante 36 épocas (esquema 3x) sobre el conjunto de entrenamiento de BDD100K (70.000 imágenes) para detección de objetos en escenas de conducción. Es un espejo del checkpoint publicado por el model zoo de SysCV (ETH Zurich) para BDD100K, con 10 clases de interés vial: peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico. El autor del espejo es el usuario dronefreak, que lo redistribuye ante la caída del host original `dl.cv.ethz.ch`, recuperando los pesos desde la Wayback Machine (captura de 2025-02-21) y verificando su integridad por MD5.

El modelo es relevante porque el zoo original de SysCV ha quedado inaccesible y este espejo fija una pila de dependencias concreta (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, mmcls 0.25.0, Python 3.10) junto con un script `infer.py` para imagen, carpeta de imágenes, vídeo y webcam. No es un modelo generativo ni un LLM: es un detector de objetos de dos etapas (propuestas regionales + clasificación/regresión de cajas) de 104,96 millones de parámetros, con entrada nativa de 1280x720 y un tamaño de repositorio de 1,8 GB.

El checkpoint declara un Box AP de 33,92 en validación de BDD100K según los ficheros de puntuaciones de SysCV, con un AP50 de 60,2. La verificación del espejo reporta que 597 de las 598 cajas de las predicciones de validación de SysCV coinciden con IoU >= 0,5, con 14 cajas idénticas y puntuaciones dentro de 0,05; el autor indica que la causa de esa discrepancia es desconocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ConvNeXt-B y FPN (mmdetection 2.x) |
| Parametros totales | 104.963.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1280x720 px) |
| Tipos de cuantizacion | no disponible (pesos en FP16; safetensors) |
| Idiomas soportados | no aplica (detección de objetos; etiquetas en inglés) |
| Licencia | bdd100k (educational, research and not-for-profit use); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config.json, config.py |

## Arquitectura y entrenamiento

Faster R-CNN de dos etapas: una red de propuestas regionales (RPN) genera candidatos y una cabeza RoI los clasifica y refina. El backbone es ConvNeXt-Base (paper *A ConvNet for the 2020s*, CVPR 2022), inicializado con pesos ImageNet de OpenMMLab (`convnext-base_3rdparty_32xb128-noema_in1k`), y el cuello es un FPN. La entrada es la resolución nativa de BDD100K, 1280x720, sin redimensionado, con normalización media y desviación estándar de ImageNet en RGB.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imágenes) durante 36 épocas (esquema 3x), con AdamW, learning rate 0,0001, weight decay 0,05, decaimiento de pasos en las épocas 27 y 33, batch 32 (8 GPUs x 4) y precisión FP16. Se emplea entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En test se aplica umbral de puntuación 0,05, NMS con IoU 0,5 y un máximo de 100 cajas por imagen. No se documenta RLHF, DPO ni ninguna innovación de decodificación especulativa; es un detector convolucional clásico.

## Capacidades

- Detección de objetos en imágenes y vídeo de escenas de conducción con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen suelta, carpeta de imágenes, fichero de vídeo y webcam mediante `infer.py`.
- Exportación de resultados en formato BDD100K con `--json out.json` y umbral de puntuación configurable (`--score-thr`, por defecto 0,3).
- Cajas delimitadoras con puntuación por clase; NMS integrado en el pipeline de test.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión por computador.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode); las etiquetas de clase están en inglés.

## Casos de uso

- Análisis de vídeo de tráfico: procesar grabaciones de cámaras de vigilancia o drones con `infer.py drive.mov` para extraer detecciones por fotograma en formato BDD100K y alimentar pipelines de conteo de vehículos y peatones.
- Etiquetado asistido de datasets de conducción: usar el modelo como preanotador sobre imágenes nuevas y revisar las cajas con umbral bajo (0,05-0,3) para acelerar el etiquetado humano en proyectos de percepción.
- Evaluación comparativa de detectores: servir como línea base reproducible del zoo de SysCV para comparar arquitecturas (YOLO, DETR, otros backbones) sobre el mismo split de validación de BDD100K con métricas AP, AP50, AP75, APs, APm y APl.
- Detección de señalización y semáforos: las clases traffic light (AP 25,4) y traffic sign (AP 39,9) permiten prototipos de inventario de infraestructura vial a partir de imágenes georreferenciadas.
- Vigilancia de peatones y ciclistas: las clases pedestrian (AP 37,1), rider (30,3) y bicycle (28,6) sirven para estudios de seguridad vial o análisis de flujos no motorizados en intersecciones.
- Reproducción de investigación: el espejo fija versiones exactas del stack (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y verifica MD5, lo que permite reproducir resultados del paper o del zoo de SysCV en entornos aislados.
- Docencia y experimentación con mmdetection: al incluir `original_config.py` y `config.py` heredado, es útil para aprender a cargar configuraciones de mmdetection 2.x con `torch.load(weights_only=True)`.

## Benchmarks y rendimiento

Resultados declarados por el autor (ficheros de puntuaciones de SysCV), Box AP en porcentaje sobre BDD100K:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,9 | 60,2 | 32,6 | 16,8 | 37,7 | 56,4 |
| test | 33,3 | 58,3 | 33,0 | 17,3 | 38,9 | 51,7 |

AP por clase en validación:

| Clase | AP |
|---|---|
| pedestrian | 37,1 |
| rider | 30,3 |
| car | 51,8 |
| truck | 44,5 |
| bus | 48,6 |
| train | 4,9 |
| motorcycle | 28,1 |
| bicycle | 28,6 |
| traffic light | 25,4 |
| traffic sign | 39,9 |

El model-index del repositorio declara un Box AP de 33,92 en validación, marcado como no verificado (`verified: false`). No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 104,96 M de parámetros en FP16 los pesos ocupan aproximadamente 210 MB, y el consumo real depende de las activaciones a 1280x720 y del tamaño de batch.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado) con 0,11 s/imagen; GPUs de gama alta (A100, H100) reducirían la latencia, aunque no se aportan cifras.
- Cabe en GPU de consumo: sí, al menos en RTX 4070 SUPER según la verificación del autor; no se documentan requisitos mínimos para GPUs de gama baja.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y mmcls 0.25.0 sobre PyTorch 2.0.1 y Python 3.10; se ofrecen `env/requirements-cu118.txt` (GPU) y `env/requirements-cpu.txt` (CPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,11 s/imagen en RTX 4070 SUPER y 3,1 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de otros detectores sobre el mismo split de BDD100K con los que comparar de forma rigurosa. La comparativa cualitativa con alternativas del ecosistema mmdetection queda así:

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN ConvNeXt-B-FPN) | 104,96 M | 1280x720 | 33,9 | bdd100k (solo investigación) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV (p. ej. variantes con otros backbones) | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caído |
| Detectores YOLO de una etapa | no disponible | variable | no disponible | variable (AGPL en algunas versiones) | múltiples repositorios |

No se han publicado en la información disponible datos comparativos adicionales.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial no está permitido sin autorización. La configuración de SysCV es Apache-2.0, pero los pesos heredan la restricción del dataset.
- El modelo solo detecta 10 clases viales; cualquier objeto fuera de esas categorías no se reconoce.
- Rendimiento muy bajo en la clase train (AP 4,9) y moderado en traffic light (25,4) y motorcycle (28,1); no es fiable para esas categorías en producción.
- Riesgo de falsos positivos y negativos en condiciones nocturnas, de lluvia o de oclusión; el autor solo aporta una verificación cualitativa en dos clips (día y noche) sin métricas desglosadas por condición.
- La verificación del espejo detecta discrepancias menores: 14 de 598 cajas idénticas y 597 coincidentes a IoU >= 0,5, con puntuaciones dentro de 0,05; la causa es desconocida según el autor.
- El host original de SysCV está caído; la procedencia de los pesos es la Wayback Machine, aunque el MD5 coincide con el fichero oficial.
- La pila de dependencias está congelada en versiones antiguas (mmdetection 2.x, torch 2.0.1); la migración a mmdetection 3.x requeriría conversión de configuración y pesos.
- No es un modelo generativo: no admite prompts de texto, tool calling ni razonamiento; no debe evaluarse con benchmarks de lenguaje.
- Solo se ha validado en BDD100K; el rendimiento en otros dominios (ciudades, países, sensores) no está documentado y probablemente requiera ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-b-fpn-fp16-3x
- Repositorio del zoo de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_convnext-b_fpn_fp16_3x_det_bdd100k.py
- Paper de ConvNeXt (arXiv 2201.03545): https://arxiv.org/abs/2201.03545
- Pesos ImageNet del backbone: https://download.openmmlab.com/mmclassification/v0/convnext/downstream/convnext-base_3rdparty_32xb128-noema_in1k_20220301-2a0ee547.pth
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-b-fpn-fp16-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
