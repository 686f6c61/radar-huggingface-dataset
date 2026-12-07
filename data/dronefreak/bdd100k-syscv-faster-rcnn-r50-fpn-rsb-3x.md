# dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-3x` es un detector de objetos de dos etapas basado en Faster R-CNN con backbone ResNet-50 y cuello FPN, entrenado sobre el conjunto de datos BDD100K para deteccion de 10 clases de escenas de conduccion. No es un modelo de lenguaje: es un checkpoint de vision por computador publicado en Hugging Face por el usuario dronefreak, que replica el modelo del zoo oficial de SysCV (ETH Zurich) para deteccion en BDD100K.

El checkpoint original de SysCV estaba alojado en `dl.cv.ethz.ch`, un servidor actualmente fuera de linea, por lo que este repositorio es un espejo reconstruido a partir de una captura de Wayback Machine (2025-02-19), con la configuracion y los resultados tomados del repositorio GitHub de SysCV. El autor verifica que los pesos coinciden por MD5 con los originales y que las predicciones reproducen las de SysCV tanto en GPU como en CPU.

La relevancia actual es practica: permite recuperar un baseline reproducible de deteccion en escenas de conduccion (dia y noche) con un stack fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) y un script `infer.py` listo para imagen, carpeta, video o webcam. El modelo tiene 41.447.426 parametros y un tamano de repositorio de 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 y FPN (two-stage detector) |
| Parametros totales | 41.447.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | bdd100k (educational, research and not-for-profit use); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original |

## Arquitectura y entrenamiento

Faster R-CNN de dos etapas con backbone ResNet-50 inicializado con pesos ImageNet de `timm` (ResNet Strikes Back, `resnet50_8xb256-rsb-a1-600e_in1k`), cuello FPN y cabezas de clasificacion y regresion de cajas. La entrada es la resolucion nativa de BDD100K, 1280 x 720, sin redimensionado, en RGB con media y desviacion tipica de ImageNet. En test se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

El entrenamiento usa el split de train de BDD100K (70k imagenes) durante 36 epocas (3x), optimizador AdamW con learning rate 0.0002 y weight decay 0.05, decaimiento de pasos en las epocas 24 y 33, batch de 32 (8 GPUs x 4) y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El procedimiento de entrenamiento sigue "ResNet strikes back: An improved training procedure in timm" (arXiv:2110.00476). No se menciona RLHF/DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo de texto.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video o webcam (`infer.py 0 --show`).
- Salida en formato BDD100K con `--json out.json` y umbral de score configurable (`--score-thr`, por defecto 0.3).
- Deteccion en condiciones de dia y noche (el banner de demo usa clips diurnos y nocturnos de validacion).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de objetos.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Percepcion en vehiculos autonomos de investigacion: el modelo detecta peatones, vehiculos, senales y semaforos en imagenes de 1280 x 720 a la resolucion nativa de BDD100K, lo que lo hace adecuado como baseline de percepcion en pipelines academicos que ya usan ese dataset.
- Reproduccion de resultados de SysCV: al coincidir los pesos por MD5 y las predicciones con las de SysCV, sirve para validar implementaciones propias o comparar contra el baseline oficial sin depender del servidor caido.
- Analisis de video de trafico: `infer.py drive.mov` procesa un video completo y permite extraer detecciones por fotograma para conteo de vehiculos o estudio de flujo en grabaciones de camaras de vigilancia.
- Prototipado rapido en CPU: con 1,7 s/imagen en 8 hilos de CPU, permite demos y pruebas sin GPU, util para entornos docentes o de validacion ligera.
- Anotacion asistida: generar cajas con score >= 0.3 para pre-anotar imagenes de escenas de conduccion y reducir el trabajo manual en la construccion de datasets propios.
- Deteccion nocturna en condiciones dificiles: el modelo esta entrenado con el split completo de BDD100K, que incluye escenas nocturnas, y el banner de demo valida explicitamente un clip nocturno, por lo que es util en estudios de robustez ante baja iluminacion.
- Benchmarking de detectores en escenas de conduccion: sirve como referencia concreta (32.5 AP en val) para comparar nuevos detectores sobre BDD100K con la misma configuracion de test.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32.5 | 58.1 | 30.7 | 15.6 | 37.2 | 53.6 |
| test | 31.4 | 55.5 | 30.8 | 16.0 | 37.4 | 48.5 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 35.5 |
| rider | 27.5 |
| car | 51.0 |
| truck | 45.1 |
| bus | 48.1 |
| train | 2.5 |
| motorcycle | 25.9 |
| bicycle | 25.7 |
| traffic light | 24.8 |
| traffic sign | 38.7 |

Rendimiento de inferencia declarado: 0,07 s/imagen en una RTX 4070 SUPER (TF32 desactivado) y 1,7 s/imagen en CPU con 8 hilos. La verificacion del autor reproduce 703 cajas y scores identicos a las predicciones de val de SysCV en GPU, y 702 de 703 identicas en CPU (703 coinciden a IoU >= 0.5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 41,4 M de parametros y entrada 1280 x 720, un detector de este tamano cabe holgadamente en GPUs de consumo, aunque el autor no publica una cifra de VRAM.
- GPU recomendadas: el autor valida en una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 y suficiente memoria para el entorno mmdetection 2.x deberia funcionar. No se publican requisitos para A100 o H100.
- Cabe en GPU de consumo: si, segun la validacion del autor en RTX 4070 SUPER.
- Opciones de despliegue: entorno fijado con `uv` y `env/requirements-cu118.txt` (GPU) o `env/requirements-cpu.txt` (CPU); PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10. Carga de pesos con `torch.load(weights_only=True)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (unos 14 img/s) y 1,7 s/imagen en CPU con 8 hilos (unos 0,6 img/s).

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores sobre BDD100K. Como referencia interna, el propio modelo se compara consigo mismo entre los splits val y test (32.5 frente a 31.4 AP). Para alternativas de la misma categoria (por ejemplo, otros detectores del zoo de SysCV o baselines YOLO sobre BDD100K) no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido segun la licencia del dataset. La config de SysCV es Apache-2.0, pero los pesos derivan del dataset con licencia restrictiva.
- Clases muy desequilibradas: `train` obtiene solo 2.5 AP y clases como `traffic light` (24.8), `motorcycle` (25.9) y `bicycle` (25.7) tienen rendimiento bajo, por lo que no es fiable para esas categorias en produccion.
- Rendimiento modesto en objetos pequenos: APs de 15.6 en val, lo que limita su uso en deteccion de objetos lejanos o de pequeno tamano.
- Resolucion de entrada fija a 1280 x 720: no se ha validado con otras resoluciones y el pipeline asume la resolucion nativa de BDD100K.
- Dependencia de un stack antiguo: mmdetection 2.x, mmcv-full 1.7.2 y PyTorch 2.0.1, lo que puede complicar la integracion con entornos modernos.
- Es un espejo no oficial: aunque el autor verifica MD5 y predicciones, el mantenimiento depende de un unico usuario y no del equipo de SysCV.
- Riesgo de sesgo del dataset: BDD100K esta sesgado geograficamente (principalmente Estados Unidos) y a condiciones de grabacion concretas, lo que puede degradar el rendimiento en otras regiones o condiciones meteorologicas.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento; cualquier uso como "modelo de IA" conversacional es inadecuado.
- Riesgo de falsos positivos y negativos con umbral bajo: el umbral por defecto de 0.05 en test y 0.3 en `infer.py` implica compensaciones que deben ajustarse segun la aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-3x
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r50_fpn_rsb_3x_det_bdd100k.py
- Paper del metodo (ResNet strikes back): https://arxiv.org/abs/2110.00476
- Pesos ImageNet del backbone: https://download.openmmlab.com/mmclassification/v0/resnet/resnet50_8xb256-rsb-a1-600e_in1k_20211228-20e21305.pth
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-3x/blob/main/LICENSE.txt
- Demo (poster): https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-3x/resolve/main/assets/demo_banner_poster.jpg
- Demo (video): https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-3x/resolve/main/assets/demo_banner.mp4
