# dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-1x

## Resumen

Este repositorio contiene un detector de objetos ATSS con backbone ResNet-50, cuello FPN y cabeza de deteccion DyHead, entrenado sobre el conjunto de datos BDD100K (10 clases de escenas de conduccion). No es un modelo de lenguaje: es un checkpoint de vision por computador para deteccion de objetos en imagenes y video de trafico, empaquetado para la libreria MMDetection. Lo publica el usuario dronefreak como espejo (mirror) del zoo de modelos de SysCV (ETH Zurich), cuyo servidor de descargas `dl.cv.ethz.ch` esta fuera de linea; los pesos se recuperaron del Internet Archive (captura del 21 de febrero de 2025).

El modelo resuelve la deteccion de participantes del trafico (vehiculos, peatones, senales, semaforos) en imagenes de 1280 x 720, la resolucion nativa de BDD100K, sin reescalado. La cabeza DyHead (Dynamic Head, CVPR 2021) unifica atencion sobre escala, espacio y tarea, lo que mejora la deteccion de objetos de distinto tamano en escenas de conduccion. Cuenta con 38.963.447 parametros y un tamano de repositorio de 1.0 GB (incluye pesos, configuracion, predicciones de validacion y entorno fijado).

Su relevancia actual es practica: ofrece un checkpoint reproducible con entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, MMDetection 2.28.2, Python 3.10) y verificado contra las predicciones originales de SysCV, lo que permite reproducir resultados cuando la fuente original ya no esta disponible. La licencia es la de BDD100K, restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector ATSS con backbone ResNet-50, cuello FPN y cabeza DyHead (Dynamic Head) |
| Parametros totales | 38.963.447 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (educational, research and not-for-profit use); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente a `.pth` original; incluye `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

El modelo sigue la receta ATSS (Adaptive Training Sample Selection) sobre un backbone ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`), un cuello Feature Pyramid Network y una cabeza de deteccion DyHead. DyHead aplica mecanismos de atencion sobre las dimensiones de escala, espacio y tarea, lo que permite unificar la prediccion entre niveles del FPN. La entrada es de 1280 x 720 en RGB con media y desviacion tipica de ImageNet, sin reescalado respecto al tamano nativo de BDD100K.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con SGD de tasa de aprendizaje 0.02, weight decay 0.0001, decaimiento de la tasa en las epocas 8 y 11, y tamano de lote 32 (8 GPU x 4, segun el README de SysCV). En inferencia se aplica un umbral de puntuacion de 0.05, NMS con IoU 0.6 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un detector y no de un modelo generativo.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion (10 clases de BDD100K).
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0.3).
- Verificacion de reproducibilidad: mismas cajas y puntuaciones que las predicciones de validacion de SysCV (1.974 cajas en 20 imagenes aleatorias).
- Carga de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en deteccion de objetos para conduccion autonoma: sirve como linea base reproducible para comparar variantes de cabeza (DyHead frente a cabezas clasicas) sobre BDD100K, con configuracion y pesos fijados.
- Reproduccion de resultados de SysCV: al estar el servidor original fuera de linea, este espejo permite repetir las predicciones de validacion y verificar el MD5 de los pesos.
- Analisis de video de trafico: `infer.py` acepta archivos de video y detecta frame a frame, util para conteo de vehiculos o peatones en grabaciones de camara de salpicadero.
- Prototipado de sistemas ADAS en laboratorio: integracion en pipelines de MMDetection 2.x para experimentar con umbrales de confianza y NMS sin reentrenar.
- Docencia en vision por computador: ejemplo completo de configuracion MMDetection con entorno fijado y script de inferencia para CPU y GPU.
- Evaluacion de robustez dia/noche: el checkpoint se ha validado sobre clips diurnos y nocturnos de BDD100K, lo que permite estudiar el rendimiento en condiciones de iluminacion adversas.
- Generacion de anotaciones preliminares: las detecciones con umbral bajo pueden servir como preetiquetado para revision humana en tareas de anotacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32.8 | no disponible | no disponible | no disponible | no disponible | no disponible |
| test | 31.6 | 54.2 | 31.2 | 14.8 | 38.4 | 49.8 |

Nota: el valor de validacion (32.84) procede de la tabla del zoo de SysCV, ya que el archivo de puntuaciones de validacion no se archivo. El autor marca la metrica como no verificada en el model-index.

Rendimiento de inferencia medido por el autor: 0,09 s/imagen en una RTX 4070 SUPER y 5,1 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 38,9 M de parametros y entrada de 1280 x 720, el consumo es moderado y cabe holgadamente en GPU de consumo.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado); cualquier GPU NVIDIA con suficiente VRAM para MMDetection 2.x es valida.
- Cabe en GPU de consumo: si; se ha probado en RTX 4070 SUPER y funciona tambien en CPU.
- Opciones de despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` o `env/requirements-cpu.txt`); script `infer.py` incluido. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,09 s/imagen en RTX 4070 SUPER; 5,1 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATSS R50-FPN DyHead 1x (este) | 38,9 M | 1280 x 720 | 32,8 val / 31,6 test | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros modelos del zoo SysCV BDD100K | no disponible | no disponible | no disponible | no disponible | fuente original fuera de linea |
| Alternativas de deteccion en BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de la misma categoria para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial esta restringido.
- Es un detector de vision, no un modelo de lenguaje: no genera texto ni soporta conversacion, tool calling ni agentes.
- El valor de AP en validacion (32,84) no esta verificado por el autor y procede de la tabla del zoo de SysCV, no de un archivo de puntuaciones archivado.
- Depende de un stack antiguo (MMDetection 2.x, mmcv-full 1.7.2, PyTorch 2.0.1); la compatibilidad con versiones mas recientes no esta garantizada.
- Entrenado exclusivamente sobre BDD100K (escenas de conduccion); el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de falsos positivos y negativos en condiciones adversas (noche, lluvia, oclusiones); el AP para objetos pequenos (APs 14,8) es bajo.
- El espejo depende del Internet Archive para los pesos originales; la trazabilidad se apoya en la comprobacion del MD5.
- No se documentan sesgos especificos ni evaluaciones de equidad; al tratarse de un dataset de conduccion, puede heredar sesgos geograficos y de composicion del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-1x
- Repositorio SysCV BDD100K models (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/atss_r50_fpn_dyhead_1x_det_bdd100k.py
- Paper DyHead (Dynamic Head, CVPR 2021): https://arxiv.org/abs/2106.08322
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-1x/blob/main/LICENSE.txt
