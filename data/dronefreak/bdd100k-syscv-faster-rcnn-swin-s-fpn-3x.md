# dronefreak/bdd100k-syscv-faster-rcnn-swin-s-fpn-3x

## Resumen

Faster R-CNN con backbone Swin-Small y cuello FPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo de lenguaje: es un detector de objetos de dos etapas (region proposal network mas cabecera de clasificacion y regresion de cajas) construido con MMDetection 2.x. Lo publica el usuario `dronefreak` como espejo del zoo de modelos de SysCV (ETH Zurich), ya que el host original `dl.cv.ethz.ch` esta fuera de linea y los pesos se recuperaron de una captura de Wayback Machine del 19 de febrero de 2025.

El modelo detecta diez clases del dataset BDD100K: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico. Con 66,17 millones de parametros y un peso de repositorio de 1,2 GB, esta pensado para investigacion en percepcion para conduccion autonoma, no para despliegue comercial.

Su relevancia actual es principalmente de reproducibilidad: el espejo fija un entorno exacto (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10), verifica el MD5 de los pesos contra el original y reproduce exactamente las mismas 614 cajas y puntuaciones que las predicciones de validacion de SysCV en 20 imagenes aleatorias, tanto en GPU como en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone Swin Transformer Small (patch 4, ventana 7) y FPN |
| Parametros totales | 66.168.100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y config en JSON; el `.pth` original esta en `original/` |

## Arquitectura y entrenamiento

Detector de dos etapas Faster R-CNN cuyo backbone es un Swin Transformer Small, un transformer jerarquico con atencion de ventana desplazada (shifted windows) que produce mapas de caracteristicas multiescala. Sobre el backbone se aplica un FPN y despues la RPN y la cabecera de deteccion estandar de Faster R-CNN. La entrada es de 1280 x 720, el tamano nativo de BDD100K, sin redimensionado, en RGB con media y desviacion tipica de ImageNet.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW, learning rate 0,0001, weight decay 0,05, decaimiento del learning rate en las epocas 27 y 33, batch de 32 (8 GPUs x 2) y aumento de escala multiple con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializa con pesos de ImageNet (`swin_small_patch4_window7_224.pth`). En inferencia se aplica umbral de puntuacion 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en las diez clases de BDD100K.
- Deteccion sobre video: el script `infer.py` acepta ficheros de video y webcam, ademas de imagenes sueltas o carpetas.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3).
- Ejecucion en GPU (CUDA 11.8) y en CPU, con resultados identicos verificados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Investigacion en percepcion para conduccion autonoma: sirve como linea base reproducible para comparar detectores sobre BDD100K, ya que las predicciones coinciden exactamente con las del zoo de SysCV.
- Deteccion en escenas nocturnas y diurnas: la model card incluye una demo sobre dos clips de validacion (uno de dia y otro de noche), lo que permite evaluar el comportamiento en condiciones de iluminacion distintas.
- Analisis offline de video de trafico: `infer.py` procesa ficheros de video y exporta detecciones en JSON para su postproceso estadistico (conteo de vehiculos, peatones, etc.).
- Prototipado en CPU: con 2,4 s por imagen en 8 hilos de CPU, permite validar pipelines sin GPU dedicada.
- Pruebas de integracion en MMDetection: el repositorio incluye `config.py` y `original_config.py`, utiles para reentrenar o hacer fine-tuning sobre otra configuracion de MMDetection 2.x.
- Demostracion en webcam: el modo `infer.py 0 --show` permite visualizar detecciones en tiempo real, adecuado para demos y docencia.
- Auditoria de modelos: al conservar MD5, predicciones de validacion y puntuaciones archivadas en `original/`, sirve para verificar la cadena de custodia de pesos en estudios de reproducibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun los ficheros de puntuacion de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,2 | 60,7 | 32,8 | 16,2 | 39,0 | 56,1 |
| test | 33,2 | 58,0 | 32,7 | 16,6 | 38,8 | 51,6 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,5 |
| rider | 28,9 |
| car | 51,9 |
| truck | 45,9 |
| bus | 50,0 |
| train | 8,1 |
| motorcycle | 27,7 |
| bicycle | 28,1 |
| traffic light | 25,4 |
| traffic sign | 39,5 |

Rendimiento de inferencia medido en la model card: 0,09 s por imagen en una RTX 4070 SUPER y 2,4 s por imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 66 millones de parametros y entrada de 1280 x 720, el peso de los pesos es de aproximadamente 265 MB en FP32, mas activaciones y memoria del FPN.
- GPU recomendadas: la model card verifica funcionamiento en RTX 4070 SUPER; cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, segun la verificacion en RTX 4070 SUPER.
- Opciones de despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1; el repositorio incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia: 0,09 s por imagen en RTX 4070 SUPER (TF32 desactivado) y 2,4 s por imagen en 8 hilos de CPU. Throughput no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia dentro del mismo zoo de SysCV, la model card no incluye resultados de otras variantes (por ejemplo, otros backbones o metodos) que permitan una tabla comparativa fiable.

## Limitaciones y advertencias

- Licencia BDD100K: solo permite uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere atencion a los terminos del dataset.
- El modelo solo detecta las diez clases de BDD100K; no reconoce otras categorias de objetos.
- AP muy bajo en la clase `train` (8,1), lo que limita su utilidad en escenarios ferroviarios.
- APs (objetos pequenos) es de 16,2, lo que indica dificultad con objetos de pequeno tamano.
- No es un modelo generativo: no admite instrucciones en lenguaje natural, tool calling ni razonamiento.
- El host original de SysCV esta fuera de linea; los pesos proceden de una captura de Wayback Machine, aunque el MD5 esta verificado contra el original.
- El repositorio depende de versiones antiguas (PyTorch 2.0.1, mmdetection 2.28.2), lo que puede complicar la integracion con stacks modernos.
- La demo incluida se reviso para evitar matriculas legibles y caras identificables; en despliegues reales hay que aplicar las consideraciones de privacidad oportunas.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-s-fpn-3x
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-swin-s-fpn-3x/blob/main/LICENSE.txt
- Repositorio SysCV BDD100K models (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_swin-s_fpn_3x_det_bdd100k.py
- Paper de Swin Transformer: https://arxiv.org/abs/2103.14030
- Pesos de inicializacion del backbone Swin-Small (ImageNet): https://github.com/SwinTransformer/storage/releases/download/v1.0.0/swin_small_patch4_window7_224.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
