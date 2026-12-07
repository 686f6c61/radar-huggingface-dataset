# dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-3x` es un detector de objetos de dos etapas (Faster R-CNN) con backbone HRNetV2p-W18 y cuello HRFPN, entrenado sobre el conjunto de datos BDD100K para deteccion de 10 clases de escenas de conduccion. No es un modelo de lenguaje ni un modelo fundacional generativo: es un checkpoint de vision por computador para la tarea de object detection en imagenes y video de trafico urbano. Lo publica el usuario `dronefreak` como espejo (mirror) del zoo de modelos de SysCV (ETH Zurich), ante la caida del host original `dl.cv.ethz.ch`.

La relevancia actual del checkpoint es practica: los pesos originales de SysCV ya no estaban disponibles por la caida del servidor, y este repositorio los recupera desde la Wayback Machine (captura del 19 de febrero de 2025), los empaqueta en un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) y anade un script `infer.py` para inferencia sobre imagen, carpeta, video o webcam. El peso del repositorio es de 0,2 GB y el checkpoint contiene 27.157.862 parametros en formato safetensors.

El modelo reporta un Box AP de 33,35 en el split de validacion de BDD100K (33,4 en la tabla detallada de la model card) y 32,6 en test, con un AP50 de 58,7 en validacion. Es, por tanto, una referencia util para reproducir la linea base de deteccion de BDD100K del zoo de SysCV, no un modelo de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone HRNetV2p-W18 y cuello HRFPN (HRNet, CVPR 2019 / TPAMI 2020) |
| Parametros totales | 27.157.862 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas de clase estan en ingles) |
| Licencia | BDD100K (`license: other`, `license_name: bdd100k`); uso educativo, de investigacion y sin animo de lucro. La config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mismo tensor que el `.pth` original; config en `config.py` / `original_config.py` y `config.json` |
| Framework | mmdetection 2.28.2 sobre PyTorch 2.0.1 y mmcv-full 1.7.2 |
| Entrada | RGB, 1280 x 720 (tamano nativo de BDD100K, sin redimensionado), media y desviacion tipica de ImageNet |
| Post-proceso | umbral de score 0,05, NMS con IoU 0,5, maximo 100 cajas por imagen (config de evaluacion); `infer.py` usa `--score-thr` 0,3 por defecto |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Tarea | object-detection (pipeline_tag) |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos y una cabeza de clasificacion y regresion refina cada propuesta. El backbone es HRNetV2p-W18, que mantiene representaciones de alta resolucion en paralelo a lo largo de toda la red mediante fusiones repetidas entre ramas de distinta escala, lo que resulta adecuado para objetos pequenos en escenas de conduccion. El cuello es HRFPN, una variante de FPN adaptada a las salidas multi-resolucion de HRNet.

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 36 epocas (protocolo 3x), con SGD de tasa de aprendizaje 0,02, weight decay 0,0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPUs x 2, segun el README de SysCV) y aumento de datos multi-escala con 6 escalas entre (1280, 600) y (1280, 720). La inicializacion del backbone usa pesos de ImageNet `open-mmlab://msra/hrnetv2_w18`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector supervisado.

La innovacion tecnica del repositorio no esta en el modelo sino en la cadena de preservacion: recuperacion de pesos desde la Wayback Machine, verificacion de MD5 (`ea17c0f000c1e93ab6f01ec182172059` coincide con el fichero MD5 de SysCV), carga estricta en la config de SysCV y empaquetado en un entorno reproducible. Los pesos se cargan con `torch.load(weights_only=True)`.

## Capacidades

- Deteccion de objetos en imagenes sueltas, carpetas de imagenes, ficheros de video y webcam (via `infer.py`).
- Deteccion de 10 clases de escenas de conduccion: peaton, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Salida en formato BDD100K mediante `--json out.json`.
- Regresion de cajas delimitadoras con puntuaciones de confianza y supresion de no maximos configurable.
- Funcionamiento en CPU y en GPU NVIDIA (entornos `requirements-cpu.txt` y `requirements-cu118.txt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues mas alla de las etiquetas de clase en ingles.
- No se documenta segmentacion de instancias, estimacion de profundidad ni tracking multi-objeto.

## Casos de uso

- Reproduccion de la linea base de deteccion de BDD100K: util para investigadores que necesitan comparar sus propios detectores contra el resultado de referencia de SysCV (AP 33,4 en val) sin depender del host caido de ETH Zurich.
- Analisis offline de video de trafico: `infer.py` acepta un fichero de video y genera detecciones por fotograma, lo que permite medir densidad de vehiculos y peatones en grabaciones de camara de salpicadero.
- Preetiquetado de datasets de conduccion: el modelo puede generar cajas candidatas sobre nuevas imagenes para revision humana, acelerando el etiquetado de clases como coche, camion o semaforo.
- Demostraciones y docencia en vision por computador: el entorno fijado y el script de inferencia permiten montar una demo funcional en CPU en pocos minutos, con soporte de webcam.
- Auditoria de escenas nocturnas y diurnas: la model card incluye una demo sobre dos clips de validacion (uno diurno y otro nocturno), lo que facilita evaluar el comportamiento del detector en condiciones de iluminacion distintas.
- Prototipado de sistemas ADAS de bajo coste computacional: con 27 millones de parametros y entrada 1280 x 720, el checkpoint es ligero frente a detectores mas grandes y puede servir como componente inicial en pipelines embebidos antes de sustituirlo por un modelo mas preciso.
- Verificacion de preservacion de artefactos cientificos: el repositorio documenta MD5, config original y predicciones archivadas, lo que lo convierte en un caso de uso de reproducibilidad para equipos que mantienen espejos de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de score de SysCV; el campo `verified` de la model-index es `false`).

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,4 | 58,7 | 32,0 | 16,6 | 38,3 | 53,8 |
| test | 32,6 | 56,3 | 32,4 | 17,4 | 39,3 | 47,8 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 36,9 | 28,2 | 52,6 | 47,9 | 49,9 | 0,0 | 26,3 | 26,6 | 25,3 | 40,0 |

El AP de la clase train es 0,0, lo que indica que el modelo no detecta correctamente esa clase en validacion. No se han publicado en la informacion disponible resultados de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,2 millones de parametros en FP32 el checkpoint ocupa aproximadamente 0,11 GB, por lo que la VRAM necesaria la determina sobre todo el grafo de computo a 1280 x 720 y el batch, no el peso de los parametros.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA 11.8 y el stack fijado (torch 2.0.1, mmcv-full 1.7.2). No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- GPU de consumo: el modelo es pequeno (27 millones de parametros) y deberia caber en GPUs de consumo con suficiente VRAM para la resolucion de entrada; no se confirma en la documentacion.
- CPU: el repositorio incluye `env/requirements-cpu.txt` y la demo banner se genero con `infer.py` en CPU, por lo que la inferencia en CPU esta soportada.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1; el script `infer.py` cubre imagen, carpeta, video y webcam. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no medidos segun la model card ("speed not measured").

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar de forma directa. La model card solo referencia el propio zoo de SysCV y el paper de HRNet. Como referencia cualitativa:

| Modelo | Parametros | Contexto / entrada | AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faster R-CNN HRNetV2p-W18-HRFPN 3x (este) | 27.157.862 | imagen 1280 x 720 | 33,4 | BDD100K (uso educativo/investigacion) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caido |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El AP global es moderado (33,4 en val) y muy bajo en clases minoritarias: train 0,0, traffic light 25,3, motorcycle 26,3 y bicycle 26,6. No es adecuado para produccion critica sin un detector complementario o reentrenamiento.
- El modelo solo detecta 10 clases de BDD100K; no reconoce otras categorias de objetos.
- No se verificaron las predicciones caja por caja: las predicciones de SysCV para este modelo no estaban archivadas, por lo que el AP reportado es el declarado por SysCV y no una reevaluacion independiente.
- La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- El checkpoint depende de un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1, Python 3.10); migrarlo a versiones actuales puede requerir cambios en la config.
- Riesgo de sesgo: BDD100K esta sesgado hacia escenas de conduccion en determinadas regiones y condiciones meteorologicas; el rendimiento puede degradarse en dominios distintos (camaras fijas, interiores, otras geografias).
- El modelo no genera texto ni ofrece explicaciones; no debe presentarse como un sistema de razonamiento o asistente.
- La demo de la model card se reviso fotograma a fotograma para evitar matriculas legibles y rostros identificables; en despliegues reales hay que aplicar medidas equivalentes de privacidad.
- No hay datos de latencia ni throughput, por lo que no se puede garantizar un SLA de inferencia sin medirlo en el hardware objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-3x
- Repositorio de modelos de SysCV (BDD100K): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_hrnetv2p_w18_3x_det_bdd100k.py
- Paper de HRNet: https://arxiv.org/abs/1908.07919
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
