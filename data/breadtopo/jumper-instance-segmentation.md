# BreadTopo/jumper-instance-segmentation

## Resumen

Jumper Instance Segmentation es un modelo de segmentacion de instancias desarrollado por BreadTopo para detectar y delimitar cada cable de puente (jumper wire) individual en imagenes de placas de prototipado (breadboards). Se trata de un YOLO11s de Ultralytics adaptado a una unica clase (`wire`), con 10.082.675 parametros, que devuelve una caja de deteccion, una confianza y una mascara de instancia por cada cable predicho. Su funcion dentro del ecosistema BreadTopo es alimentar la ruta de emparejamiento de agujeros (Seg) y la ruta de trazado por clonacion de comportamiento (BC), pero el modelo por si solo no determina que agujeros de la placa estan conectados electricamente.

La relevancia del modelo es acotada y muy especifica: resuelve el problema de separar visualmente cables individuales en imagenes de breadboard, una tarea previa necesaria para reconstruir automaticamente el netlist de un circuito fisico. No es un modelo de lenguaje ni un modelo multimodal generalista; es un segmentador de vision por computador entrenado sobre un dataset sintetico con etiquetas poligonales en formato YOLO, con divisiones train/validation/test agrupadas por escena.

El checkpoint publicado (`model.pt`, release 1.0, SHA-256 `f3017c5214ec299c2c1f35923d555fc2c05491cac004267d747f117e217e232a`) pesa aproximadamente 0,1 GB y se distribuye bajo licencia GNU AGPL-3.0. La model card advierte que el modelo se entreno con imagenes sinteticas y que las fotos reales pueden diferir en iluminacion, angulo de camara, color de cable, oclusion y apariencia de la placa, por lo que los resultados en produccion requieren inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s de segmentacion de instancias (bloques Conv, C3k2, SPPF y C2PSA; cabeza de segmentacion sobre tres niveles de feature) |
| Parametros totales | 10.082.675 (contados desde el checkpoint publicado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye checkpoint `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | `model.pt` (PyTorch, cargable con Ultralytics YOLO) |
| Entrada | Imagen de breadboard; la evaluacion sintetica registrada uso `imgsz=1280` |
| Salida | Caja de deteccion, confianza y mascara de instancia por cable predicho |
| Clases | Una unica clase: `wire` |
| Tamano del repositorio | 0,1 GB |
| Version | release 1.0 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11s de segmentacion de instancias de Ultralytics. La red de features combina bloques Conv y C3k2, seguidos de modulos SPPF y C2PSA; el upsampling y la concatenacion fusionan caracteristicas a multiples escalas, y la cabeza de segmentacion recibe tres niveles de feature para producir mascaras por instancia junto con las detecciones. La salida es una caja, una puntuacion de confianza y una mascara poligonal por cada cable detectado.

El entrenamiento registrado partio de `yolo11s-seg.pt` con tamano de imagen 1280, batch de 16, semilla 0 y un objetivo de 100 epocas; la model card indica que el numero final de epocas historicas no esta confirmado. El dataset de segmentacion (BreadTopo/jumper-segmentation) contiene imagenes sinteticas con etiquetas poligonales YOLO y divisiones train/validation/test agrupadas por escena. Las etiquetas describen mascaras de cable visible con puenteo por linea central a traves de huecos y simplificacion poligonal. La model card senala que la ejecucion historica no conservo un manifiesto de hashes por fichero ni un SHA de Git de origen, por lo que los bytes exactos de entrada de entrenamiento no pueden establecerse de forma independiente a partir del registro superviviente. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Segmentacion de instancias de cables de puente individuales en imagenes de breadboard, con una unica clase `wire`.
- Produccion de cajas de deteccion, confianza y mascaras de instancia por cable.
- Alimentacion de la ruta Seg de BreadTopo: las mascaras se combinan con un modelo de pose de extremos (jumper-endpoint-pose) y un modulo de mapeo de agujeros para estimar pares de agujeros conectados.
- Alimentacion de la ruta BC de BreadTopo: las mascaras se usan como senales de identidad de cable para una politica de trazado separada.
- Capacidad de ejecucion en CPU (la evaluacion registrada se realizo en CPU con `imgsz=1280` y `conf=0.25`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No soporta vision general mas alla de la segmentacion de cables; no detecta resistencias ni otros componentes.

## Casos de uso

- Reconstruccion automatica de netlists de breadboard: el modelo segmenta cada cable y, combinado con el modelo de pose de extremos y el mapeo de agujeros, permite estimar que agujeros quedan conectados por cada puente.
- Asistencia a la documentacion de circuitos fisicos: a partir de una foto de la placa, generar un registro de los cables presentes y sus posibles conexiones para su posterior revision manual.
- Verificacion de montajes en entornos educativos: comparar el cableado detectado en una foto con el esquema esperado para detectar errores de conexion, siempre con inspeccion humana del resultado.
- Integracion en la GUI de BreadTopo: ejecutar la ruta Seg desde la interfaz local con `--public-models`, descargando pesos fijados y verificando su SHA-256.
- Preprocesado para pipelines de vision en prototipado electronico: usar las mascaras como entrada de un modulo de trazado (ruta BC) que siga la identidad de cada cable a lo largo de la imagen.
- Analisis de imagenes sinteticas de breadboard en investigacion: emplear el modelo como baseline de segmentacion de cables en datasets generados, dado que fue entrenado sobre imagenes sinteticas con etiquetas poligonales.
- Prototipado rapido en CPU: desplegar el modelo en equipos sin GPU para pruebas de segmentacion a 1280 px, gracias a sus 10 millones de parametros y a la inferencia en CPU documentada.

## Benchmarks y rendimiento

La model card presenta resultados de la ruta completa de emparejamiento Seg (con detecciones de extremos predichas y posiciones de agujeros de referencia), no puntuaciones aisladas de AP de mascaras.

Test sintetico congelado (94 imagenes sinteticas de test; CPU, `imgsz=1280`, confianza 0.25, radio de asignacion de extremos 25 px; ID `seg-pairs-83236eb4c2852991`, metrica `strict-hole-pairs-v2`):

| Metrica | Resultado |
|---|---:|
| Precision estricta de pares de agujeros | 0,8081 |
| Recall estricto de pares de agujeros | 0,6434 |
| F1 estricto de pares de agujeros | 0,7164 |
| Imagenes con conjunto exacto de pares | 51/94 (54,26%) |

Validacion con fotos reales (30 fotos de validacion con mapeo automatico de placa y modelo de pose de extremos; ID `photo-real-val-v1-current-b1-pairs`, metrica `strict-hole-pairs-v2`; 22 fotos con cableado y 8 de placa vacia):

| Metrica | Resultado |
|---|---:|
| F1 estricto de pares de agujeros | 0,6483 |
| Imagenes con conjunto exacto de pares | 14/30 |

La model card advierte que este conjunto de validacion es pequeno, proviene de un unico grupo de escenas, se ha usado para comparaciones repetidas de desarrollo y no constituye un test final independiente; ademas, sus ajustes difieren del test sintetico. No se publican resultados de benchmarks estandar de segmentacion (AP de mascaras, mAP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 10,08 millones de parametros el checkpoint ocupa aproximadamente 0,1 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 o cualquier GPU consumer con varios GB de VRAM es suficiente. La evaluacion registrada se ejecuto en CPU.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros y el tamano del repositorio (0,1 GB).
- Opciones de despliegue: Ultralytics YOLO (carga directa de `model.pt` con `YOLO(weights)`), GUI local de BreadTopo con `--public-models`, y descarga de pesos via `huggingface_hub.hf_hub_download` con revision fijada.
- Latencia y throughput: no disponibles; la model card solo documenta ejecucion en CPU a `imgsz=1280`, `conf=0.25` e `iou=0.7`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentacion en la informacion proporcionada. Como referencia de categoria, el modelo se basa en YOLO11s-seg de Ultralytics, pero no se publican metricas de este checkpoint frente a otros segmentadores (por ejemplo, variantes YOLOv8-seg o YOLO11 de mayor tamano) en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumper Instance Segmentation (BreadTopo) | 10.082.675 | no aplica | F1 estricto de pares 0,7164 en test sintetico | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo segmenta cables de puente; no detecta resistencias ni otros componentes.
- Se entreno con imagenes sinteticas; las fotos reales pueden diferir en iluminacion, angulo de camara, color de cable, oclusion, apariencia de la placa y cruces.
- Las mascaras predichas pueden solaparse o fusionarse cerca de los cruces de cables.
- Una mascara por si sola no establece una conexion electrica ni garantiza un par de agujeros correcto; los errores de placa y de extremos tambien afectan al resultado de pares.
- El modelo no determina por si mismo que agujeros estan conectados; requiere el modelo de pose de extremos y el mapeo de agujeros.
- La validacion con fotos reales es un conjunto pequeno de un unico grupo de escenas, usado en comparaciones repetidas y no independiente.
- No se conservo un manifiesto de hashes por fichero ni un SHA de Git de origen del entrenamiento, por lo que la procedencia exacta de los datos de entrenamiento no es verificable de forma independiente.
- Licencia GNU AGPL-3.0: impone obligaciones de copyleft sobre el codigo y el modelo; conviene revisar su compatibilidad antes de un uso comercial o de integrarlo en productos propietarios.
- No dispone de capacidades linguisticas, de tool calling ni de agentes; no es adecuado para tareas de texto.
- Se recomienda inspeccionar las salidas antes de usarlas para analisis de circuitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BreadTopo/jumper-instance-segmentation
- Dataset de segmentacion: https://huggingface.co/datasets/BreadTopo/jumper-segmentation
- Modelo de pose de extremos: https://huggingface.co/BreadTopo/jumper-endpoint-pose
- Codigo y GUI de BreadTopo: https://github.com/ikuika/BreadTopo
- Licencia GNU AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
