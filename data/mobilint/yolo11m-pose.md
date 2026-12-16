# mobilint/YOLO11m-pose

## Resumen

YOLO11m-pose es la variante de estimacion de pose (deteccion de keypoints) de tamano medio de la familia YOLO11 de Ultralytics, publicada en Hugging Face por mobilint como modelo cuantizado y compilado para su toolchain propietaria (formato MXQv7) y su hardware Aries-RB. El modelo toma una imagen y devuelve las coordenadas de los puntos clave de las personas detectadas, con 17 keypoints por instancia segun el esquema de COCO.

El repositorio no contiene los pesos originales en PyTorch ni en ONNX estandar, sino un artefacto MXQ de 24.313.097 bytes (aproximadamente 0,2 GB de repositorio) validado mediante un release check interno de mobilint (version 1.5.1, run 20261205T091500Z-9142d8cc) sobre las 5000 imagenes de validacion de COCO, con un mAP50-95 de 0,64223 y una retencion del 99,87 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de despliegue de YOLO11m-pose en el stack de mobilint (modos single, multi, global4 y global8) y como punto de comparacion de precision tras la cuantizacion. No es un modelo de proposito general ni un modelo de lenguaje: es un detector de keypoints puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de un solo paso con cabeza de keypoints), variante "m" (medium); variante interna c0923-nobc-kpt16 |
| Parametros totales | no disponible (la model card no declara el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | modelo ya cuantizado y compilado en formato MXQv7; no se detallan los esquemas de cuantizacion (por ejemplo INT8) en la informacion disponible |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQ (MXQv7) en el directorio `aries-rb/`; la etiqueta del repo menciona ONNX, pero el artefacto descrito es MXQ |

## Arquitectura y entrenamiento

YOLO11m-pose es un detector de un solo paso de la familia YOLO11 de Ultralytics, con backbone y cuello convolucionales y una cabeza que predice simultaneamente cajas de persona y 17 keypoints por instancia (esquema COCO). El sufijo "nobc" de la variante interna sugiere la ausencia de la rama de clasificacion de bounding box en la cabeza, pero la model card no lo documenta de forma explicita, por lo que debe tratarse como una inferencia a partir del nombre de variante y no como un dato confirmado.

No se publican en la informacion disponible el numero de tokens ni de imagenes de entrenamiento, la composicion del dataset, ni si hubo fases de ajuste fino o aumentacion especifica mas alla del pipeline estandar de Ultralytics. Lo que si se documenta es el proceso de compilacion y validacion: el modelo se compila con el toolchain de mobilint (hash 2ce0bc8a4676) con `inference_scheme: all` y se evalua con el protocolo `coco/coco-keypoint-map@1` sobre `coco/val2017/all` (5000 muestras), con hashes SHA-256 de anotaciones y de la lista de muestras para garantizar reproducibilidad. La retencion de precision tras la cuantizacion es del 99,866 % en mAP50-95.

## Capacidades

- Deteccion de personas y estimacion de pose: devuelve 17 keypoints por instancia sobre imagenes RGB.
- Deteccion multi-persona en una misma imagen (modo `multi`), ademas de los modos `single`, `global4` y `global8` del runtime de mobilint.
- Ejecucion compilada para el acelerador Aries-RB de mobilint, con artefacto listo para despliegue (no requiere conversion adicional en ese stack).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni dialogo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo de vision general, audio ni modos de pensamiento: la unica tarea es keypoint detection.

## Casos de uso

- Analisis de biomecanica deportiva: el modelo extrae las 17 articulaciones por atleta en cada fotograma, lo que permite calcular angulos de rodilla, cadera y hombro y detectar compensaciones posturales en video grabado a 30 fps; el modo `multi` cubre varios deportistas en el mismo plano.
- Control de ergonomia en puesto de trabajo: integrado en una camara fija, estima la postura del operario y dispara alertas cuando la inclinacion de tronco o la posicion de brazos supera umbrales configurados, sin enviar video a la nube si se ejecuta sobre Aries-RB en el borde.
- Seguridad industrial y deteccion de caidas: la combinacion de caja de persona y keypoints permite distinguir una persona agachada de una persona caida mediante la altura relativa de hombros y caderas, con latencia de un solo paso convolucional.
- Animacion y captura de movimiento de bajo coste: a partir de video monoculo, los keypoints alimentan un rig 2D o un pipeline de retargeting a un esqueleto 3D; el modelo es lo bastante ligero para procesar secuencias completas en una GPU de consumo.
- Analisis de interaccion persona-objeto en retail: combinando los keypoints de mano y muneca con detectores de producto se estima si un cliente coge o devuelve un articulo, lo que permite metricas de conversion en tienda fisica.
- Preprocesado para modelos de accion: los keypoints por fotograma se serializan como secuencia y se usan como entrada de un clasificador temporal (por ejemplo, GRU o Transformer pequeno) para reconocimiento de gestos o actividades, reduciendo la dimensionalidad frente a procesar el video completo.
- Validacion de pipelines de cuantizacion: al publicar el mAP exacto y los hashes de evaluacion, el artefacto sirve como caso de prueba reproducible para verificar que una nueva version del toolchain de mobilint mantiene la precision (retencion del 99,87 %).

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del release check 1.5.1 sobre COCO val2017 (5000 muestras), protocolo `coco/coco-keypoint-map@1`:

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (keypoints) | 0,64223 | COCO val2017, 5000 muestras | Release check 1.5.1, run 20261205T091500Z-9142d8cc |
| Retencion de mAP50-95 | 99,866 % | COCO val2017 | Respecto al modelo de referencia antes de la compilacion/cuantizacion |

No se han publicado en la informacion disponible resultados de mAP50, mAP75, AR, latencia ni throughput, ni comparativas con otras variantes de YOLO11-pose.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa 24.313.097 bytes (unos 23,2 MiB), por lo que el peso en memoria es muy reducido y el consumo dominante sera el de los mapas de activacion, que dependen de la resolucion de entrada (no especificada en la model card).
- GPU recomendadas: el artefacto esta compilado para el acelerador Aries-RB de mobilint; no se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: no se puede confirmar; el formato MXQv7 es propietario y no hay constancia de que el runtime de mobilint lo ejecute sobre GPUs NVIDIA o AMD convencionales.
- Opciones de despliegue: runtime de mobilint con libreria `mobilint` y modos `single`, `multi`, `global4` y `global8`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (ninguno aplica a un detector de pose).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11m-pose (este) | no disponible | no aplica | mAP50-95 0,64223 en COCO val2017 (5000 muestras) | AGPL-3.0 | Hugging Face, formato MXQ para Aries-RB |
| Ultralytics/YOLO11 (modelo base) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Repositorio de Ultralytics y Hugging Face |
| Otras variantes YOLO11-pose (n, s, l, x) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Repositorio de Ultralytics |

La comparativa se limita al modelo base declarado, ya que la informacion proporcionada no incluye resultados de terceros ni de otras variantes de la familia. Cualquier comparacion numerica con alternativas como MediaPipe Pose o RTMPose requeriria datos que no estan en la fuente.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en un servicio de red obliga a liberar el codigo fuente derivado bajo la misma licencia; para uso comercial cerrado es necesario obtener una licencia alternativa de Ultralytics.
- El artefacto es un MXQv7 propietario para Aries-RB; no es portable a otros runtimes sin volver a compilar desde los pesos originales de Ultralytics/YOLO11.
- La model card no detalla el esquema de cuantizacion (bits, granularidad, calibracion), lo que dificulta evaluar el impacto en escenas con oclusion o baja iluminacion.
- No se documenta el numero de parametros ni la resolucion de entrada esperada, datos necesarios para planificar capacidad y latencia.
- Riesgo de fallo en poses extremas, oclusiones severas y multitudes densas, comun en modelos de keypoints de un solo paso; no hay metricas de AR publicadas que permitan acotarlo.
- Sesgos de dominio: el modelo se evalua solo en COCO, por lo que el rendimiento en dominios como deporte, cirugia o vigilancia nocturna no esta caracterizado.
- El repositorio tiene 21 descargas y 0 likes, y la fecha de creacion indicada es 2026-02-04; se trata de un artefacto de publicacion reciente con validacion externa limitada.
- No apto para decisiones medicas o de seguridad critica sin validacion propia y sin un estudio de falsos positivos y falsos negativos en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/YOLO11m-pose
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Carpeta del artefacto en el archivo de modelos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO11m_pose
- Modelo base declarado: Ultralytics/YOLO11 (en Hugging Face y en el repositorio de Ultralytics)
