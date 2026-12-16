# mobilint/YOLOv8x-pose-p6

## Resumen

YOLOv8x-pose-p6 es una version cuantizada y compilada del modelo de estimacion de poses Ultralytics YOLOv8x-pose, publicada por Mobilint bajo el identificador `mobilint/YOLOv8x-pose-p6`. El modelo original detecta personas y localiza sus puntos clave corporales (keypoints) en imagen, y esta variante se distribuye en formato MXQv7, el formato propietario de Mobilint para su runtime y aceleradores ARIES-RB, con modos de ejecucion `single`, `multi`, `global4` y `global8`.

El paquete incluye un artefacto de 109.753.972 bytes (aproximadamente 105 MB) con hash SHA-256 `5501b4297d05ea375d1343368ad7ab798379bf8c5e1551d4c44fb9fce5049457`, validado en una release check 1.5.1 sobre COCO val2017 (5.000 muestras) con un mAP50-95 de 0,70156 y una retencion del 98,85 % respecto al modelo de referencia. El repositorio completo ocupa 1,3 GB.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de despliegue para hardware y toolchain de Mobilint. Resulta util para desarrolladores que integren estimacion de pose en produccion sobre ARIES-RB, pero no es directamente ejecutable con ONNX Runtime, llama.cpp ni frameworks estandar, pese a la etiqueta `onnx` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8x-pose (variante P6, cabeza de deteccion de keypoints) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | cuantizacion propietaria Mobilint en formato MXQv7 (variante `c0923-nobc`); no se detalla el esquema numerico |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); etiqueta `onnx` en el repo |
| Tamano del artefacto | 109.753.972 bytes (MXQ); repo completo 1,3 GB |
| Modos de ejecucion | `single`, `multi`, `global4`, `global8` |
| Modelo base | Ultralytics/YOLOv8 |
| Toolchain de compilacion | hash `2ce0bc8a4676`, release check 1.5.1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ultralytics YOLOv8 en su variante `x` (la de mayor capacidad de la familia) con la configuracion `p6`, que anade un nivel adicional de escala en el cuello y la cabeza de deteccion para mejorar la localizacion de objetos grandes y de personas a distintas escalas. La tarea es de deteccion de keypoints: la red predice cajas delimitadoras de personas junto con un conjunto de puntos anatomicos (nariz, ojos, orejas, hombros, codos, munecas, caderas, rodillas y tobillos en el esquema COCO).

No se dispone de informacion sobre el numero de parametros, los datos de entrenamiento, el proceso de destilacion o las tecnicas de aumento aplicadas por Ultralytics. Lo que si documenta la model card es el proceso de compilacion y validacion por parte de Mobilint: el modelo se compila con su toolchain (hash `2ce0bc8a4676`) a MXQv7 con `inference_scheme: all`, y se evalua en COCO val2017 completo (5.000 muestras) bajo el protocolo `coco/coco-keypoint-map@1`, obteniendo un mAP50-95 de 0,70156 y una retencion del 98,85 % frente al modelo sin cuantizar.

## Capacidades

- Deteccion de personas con cajas delimitadoras y estimacion de keypoints corporales en imagenes (tarea `keypoint-detection`).
- Soporte de cuatro modos de ejecucion en el runtime ARIES-RB: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o batching.
- Ejecucion sobre el acelerador ARIES-RB de Mobilint mediante el formato MXQv7.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, multilingues ni vision generativa: es un modelo puramente discriminativo de vision.

## Casos de uso

- Analisis de movimiento deportivo: el modelo localiza keypoints corporales por fotograma, lo que permite calcular angulos articulares y trayectorias en videos de entrenamiento; la variante P6 mejora la deteccion de personas a distintas distancias en planos amplios.
- Control de aforo y distanciamiento en espacios publicos: la deteccion de personas con keypoints permite estimar orientacion y postura, util para sistemas de conteo y analitica de ocupacion en camaras fijas.
- Ergonomia y prevencion de riesgos laborales: el seguimiento de posturas (inclinacion de tronco, posicion de brazos) en puestos de trabajo permite generar alertas cuando se detectan posturas sostenidas de riesgo.
- Rehabilitacion y fisioterapia asistida: la estimacion de keypoints sirve para medir rangos de movimiento en ejercicios guiados y comparar la ejecucion del paciente con patrones de referencia.
- Animacion y captura de movimiento sin marcadores: los keypoints 2D extraidos por fotograma alimentan pipelines de rigging o retargeting para avatares y contenido digital.
- Interaccion persona-ordenador basada en gestos: la posicion de hombros, codos y munecas permite clasificar gestos simples en aplicaciones de control sin contacto.
- Vigilancia de caidas en entornos asistidos: la deteccion de cambios bruscos en la geometria de los keypoints (tronco horizontal, caderas a baja altura) se usa como senal de alarma en residencias o domicilios.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (keypoints) | 0,70156 | COCO val2017, 5.000 muestras | Protocolo `coco/coco-keypoint-map@1` |
| Retencion mAP50-95 | 98,85 % | COCO val2017 | Respecto al modelo de referencia sin cuantizar |
| Release check | 1.5.1 | Run `20261205T091501Z-ef61df9b` | Toolchain `2ce0bc8a4676` |

No se han publicado en la informacion disponible resultados de latencia, throughput ni comparativas con otros modelos de pose.

## Requisitos de hardware

- El artefacto MXQv7 esta compilado especificamente para el acelerador ARIES-RB de Mobilint; no se documenta ejecucion en GPU convencionales (NVIDIA, AMD) ni en CPU.
- No se dispone de datos de VRAM ni de memoria del acelerador necesaria para la inferencia.
- No hay informacion sobre si el modelo cabe en GPU de consumo; el formato propietario impide su uso directo en llama.cpp, Ollama, vLLM o TGI.
- El despliegue requiere el runtime y la libreria `mobilint` junto con el toolchain compatible (hash `2ce0bc8a4676` o superior).
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP50-95 keypoints | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8x-pose-p6 | no disponible | imagen | 0,70156 (COCO val2017) | AGPL-3.0 | MXQv7 para ARIES-RB |
| Ultralytics YOLOv8x-pose (base) | no disponible en la informacion | imagen | no disponible en la informacion | AGPL-3.0 | PyTorch / ONNX, ecosistema Ultralytics |
| Ultralytics YOLOv8x-pose-p6 (base) | no disponible en la informacion | imagen | no disponible en la informacion | AGPL-3.0 | PyTorch / ONNX, ecosistema Ultralytics |

La comparativa se limita al modelo base declarado por el autor, ya que no se han proporcionado datos de otras alternativas de estimacion de pose (por ejemplo, familias MMPose o MediaPipe) en la informacion disponible.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso en servicios en red obliga a liberar el codigo fuente de la aplicacion que lo integra, lo que puede ser incompatible con productos comerciales cerrados.
- El formato MXQv7 es propietario de Mobilint y solo es ejecutable con su runtime y su acelerador ARIES-RB; no hay portabilidad directa a ONNX Runtime, TensorRT ni otros backends.
- La cuantizacion reduce la precision en un 1,15 % de mAP50-95 respecto al modelo de referencia; en escenas con oclusiones severas o personas de muy pequeno tamano el impacto puede ser mayor.
- No se documenta el esquema de cuantizacion (por ejemplo, INT8 simetrico o asimetrico), lo que dificulta evaluar el impacto en dominios distintos de COCO.
- El modelo esta entrenado sobre COCO: el rendimiento en dominios muy alejados (imagenes termicas, vision nocturna, camaras cenitales extremas) no esta validado.
- No se proporcionan datos de sesgo demografico ni de rendimiento por subgrupos; la estimacion de pose puede degradarse con oclusiones, ropa holgada o posturas atipicas.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre parametros, datos de entrenamiento ni latencias.
- No se dispone de informacion sobre requisitos de memoria del acelerador ni sobre el maximo tamano de lote soportado en cada modo de ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8x-pose-p6
- Repositorio de artefactos de Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLOv8x_pose_p6
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: Ultralytics/YOLOv8
