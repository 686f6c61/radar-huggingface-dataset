# dronefreak/bdd100k-mmdet-cornernet-hourglass104-210e

## Resumen

CornerNet Hourglass-104 sobre BDD100K es un detector de objetos de una sola etapa basado en puntos clave (keypoints), publicado en 2020 como baseline oficial de deteccion del dataset BDD100K. Lo desarrolla el equipo de BDD100K (Fisher Yu et al., Berkeley DeepDrive) y esta implementado sobre mmdetection 2.5.0. El checkpoint original se publico sin documentacion en el servidor de Berkeley; esta ficha corresponde a un espejo (mirror) realizado por el usuario dronefreak, que anade un entorno reproducible, un script `infer.py` y documentacion tecnica derivada del propio checkpoint y de pruebas sobre la copia.

El modelo resuelve la deteccion de 10 clases de escenas de conduccion (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren) sobre imagenes de BDD100K. Arquitectura CornerNet con backbone Hourglass-104 y corner pooling, sin anchors: predice las esquinas superior-izquierda e inferior-derecha de cada caja y las agrupa mediante embeddings. Cuenta con 201.088.948 parametros y un repositorio de 3,7 GB.

Su relevancia actual es fundamentalmente historica y de referencia: permite reproducir un baseline de 2020 con un stack moderno (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) sobre GPUs actuales, algo imposible con el entorno original (PyTorch 1.6.0, CUDA 10.2), que carece de kernels para hardware reciente. No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CornerNet con backbone Hourglass-104 y corner pooling (deteccion por puntos clave, sin anchors) |
| Parametros totales | 201.088.948 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no procesa texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original); configuracion en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

CornerNet detecta objetos localizando dos esquinas (superior-izquierda e inferior-derecha) mediante mapas de calor y los empareja con embeddings de grupo; el backbone es una red Hourglass-104 con modulos de corner pooling que agregan informacion horizontal y vertical en las esquinas. No usa anchors ni propuestas regionales, lo que simplifica el diseno pero penaliza objetos muy pequenos (APs de 10,2 frente a APl de 40,6).

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 210 epochs, con optimizador Adam a learning rate 0,00025, decaimiento en el step 180, batch de 24 (4 GPUs x 6 imagenes) y 611.310 iteraciones totales. Se ejecuto el 2020-11-12 sobre GPUs Tesla P100-PCIE-16GB. No consta inicializacion del backbone desde otro checkpoint (entrenado desde cero o inicializado dentro de la configuracion). En inferencia se aplica umbral de score 0,05 y un maximo de 100 cajas por imagen. El espejo incluye verificacion de pesos mediante SHA-256 (`9e7e5350...`), cuyos primeros 8 caracteres coinciden con el hash del nombre de fichero original.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases de BDD100K: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Procesamiento de imagen individual, carpetas de imagenes, ficheros de video y flujo de webcam mediante `infer.py`.
- Exportacion de resultados en formato BDD100K JSON (`--json out.json`).
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Reproduccion de baselines academicos: sirve como referencia fija de 2020 para comparar nuevos detectores sobre BDD100K val con las mismas metricas (AP, AP50, AP75, APs/APm/APl) y el mismo protocolo de evaluacion.
- Analisis de escenas de conduccion en investigacion: deteccion de peatones, vehiculos y senalizacion en clips diurnos y nocturnos, util para estudios de robustez ante cambios de iluminacion.
- Prototipado de pipelines de vision para automocion: integracion en mmdetection 2.28.2 para validar preprocesado, postprocesado y formatos de anotacion antes de migrar a detectores mas modernos.
- Docencia y formacion: ejemplo didactico de deteccion sin anchors basada en keypoints, con entorno reproducible y script de inferencia listo para usar.
- Verificacion de entornos y hardware: el propio autor lo emplea para comprobar la equivalencia GPU/CPU de predicciones (1.907 de 2.000 cajas identicas en GPU, 1.906 en CPU), util como test de regresion de un stack mmdetection.
- Extraccion de detecciones para datasets derivados: generar etiquetas o cajas candidatas en formato BDD100K sobre imagenes propias de conduccion para tareas de pseudo-etiquetado o analisis estadistico de trafico.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BDD100K val (box AP, %), sin verificacion independiente:

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 24,5 |
| AP50 | 44,7 |
| AP75 | 23,0 |
| APs (objetos pequenos) | 10,2 |
| APm (objetos medianos) | 29,8 |
| APl (objetos grandes) | 40,6 |

AP por clase (%): person 25,7; rider 24,6; car 29,7; bus 39,9; truck 36,8; bike 20,6; motor 20,4; traffic light 18,0; traffic sign 29,3; train 0,0.

Rendimiento de inferencia medido por el autor del espejo: 0,42 s/imagen en una RTX 4070 SUPER y 17,3 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 201 millones de parametros en FP32 los pesos ocupan aproximadamente 0,8 GB, por lo que el modelo cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el autor verifica en RTX 4070 SUPER. El entrenamiento original uso Tesla P100 de 16 GB.
- Cabe en GPU de consumo: si, incluidas RTX 3060/4060 y superiores; tambien puede ejecutarse en CPU (17,3 s/imagen con 8 hilos).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`), mediante `infer.py` o el propio framework. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia estimada: 0,42 s/imagen en RTX 4070 SUPER (TF32 desactivado); throughput no documentado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con el mismo protocolo, por lo que la comparacion cuantitativa con alternativas (por ejemplo, Faster R-CNN o RetinaNet sobre BDD100K) no esta disponible. Cualitativamente:

| Modelo | Parametros | Contexto | AP BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CornerNet Hourglass-104 (este) | 201.088.948 | no aplica | 24,5 | BDD100K (solo investigacion) | Hugging Face (espejo) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- Rendimiento bajo en objetos pequenos (APs 10,2) y nulo en la clase train (AP 0,0), probablemente por escasez de ejemplos; no es adecuado para deteccion fiable de trenes.
- AP global de 24,5, muy por debajo de los detectores modernos; no recomendado como solucion de produccion, sino como baseline o referencia historica.
- Riesgo de falsos positivos y negativos con umbrales bajos (0,05 en la evaluacion original); el umbral por defecto de `infer.py` (0,3) reduce detecciones.
- El checkpoint original carecia de documentacion y el autor del espejo no pudo determinar la inicializacion del backbone; la reproducibilidad exacta no esta garantizada.
- Diferencias menores entre predicciones GPU y originales (93 de 2.000 cajas no coinciden en GPU, 94 en CPU); la causa es desconocida segun el autor.
- Requiere un stack antiguo de mmdetection (configs 2.x) y no funciona con el entorno original en GPUs actuales.
- Sin capacidades de texto, contexto linguistico ni multilingues: no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-cornernet-hourglass104-210e
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmdet-cornernet-hourglass104-210e/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original de modelos BDD100K (deprecated): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Paper CornerNet (ECCV 2018): https://arxiv.org/abs/1808.01244
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
