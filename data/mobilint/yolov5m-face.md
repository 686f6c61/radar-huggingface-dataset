# mobilint/YOLOv5m-face

## Resumen

YOLOv5m-face es un modelo de deteccion de rostros basado en la arquitectura YOLOv5m, publicado por Mobilint como un artefacto cuantizado y empaquetado en formato MXQv7 para su despliegue en el acelerador ARIES-RB de la compania. El modelo deriva del proyecto open source yolov5-face de deepcam-cn y se distribuye con licencia GPL-3.0, etiquetado como `base_model_relation: quantized`, lo que indica que es una version transformada del modelo original para ejecucion en hardware especifico.

La relevancia de esta ficha radica en que no es un modelo de lenguaje, sino un detector de objetos especializado en caras, orientado a pipelines de vision por computador en produccion sobre hardware de borde o aceleradores dedicados. El repositorio ocupa 0,2 GB y el artefacto MXQ principal pesa 23.687.040 bytes (aproximadamente 22,6 MiB), con un unico punto de evaluacion publicado: 0,8519 de hard_ap sobre el conjunto de validacion WIDER FACE (3226 muestras).

Al tratarse de un modelo de vision cuantizado y empaquetado para un runtime propietario, la informacion publica disponible es limitada: no se detallan parametros, contexto, idiomas ni datos de entrenamiento, y la mayor parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5m (detector de objetos de una etapa, red convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Cuantizacion asimetrica (variante `c0923-asym`); formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin entrada de texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (artefacto propietario de Mobilint); el modelo base es ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv5m, un detector de objetos de una sola etapa basado en redes convolucionales, adaptado para deteccion de rostros mediante el proyecto yolov5-face de deepcam-cn. La variante publicada por Mobilint es una version cuantizada (`c0923-asym`) empaquetada en formato MXQv7, con soporte para los modos de nucleo `single`, `multi`, `global4` y `global8` en el acelerador ARIES-RB.

No se dispone de informacion sobre el numero de parametros del modelo, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o destilacion. La unica referencia de entrenamiento es el proyecto base yolov5-face, cuyo detalle completo no se incluye en la model card. El artefacto se genero mediante el release check 1.5.1 (run `20261205T102320Z-1e2dd908`, toolchain `2ce0bc8a4676`), con un SHA-256 verificable de 23.687.040 bytes.

## Capacidades

- Deteccion de rostros en imagenes, con salida de cajas delimitadoras y puntuaciones de confianza.
- Evaluado sobre el conjunto de validacion WIDER FACE (3226 muestras) con un hard_ap de 0,8519.
- Soporte de inferencia en cuatro modos de nucleo: `single`, `multi`, `global4` y `global8`.
- Capacidad de ejecucion en el acelerador ARIES-RB mediante el runtime de Mobilint.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue, al ser un modelo puramente de vision.
- No se documentan capacidades de vision adicionales (segmentacion, keypoints, reconocimiento facial) mas alla de la deteccion de cajas.

## Casos de uso

- Control de acceso y presencia en entornos de borde: el modelo detecta rostros en flujo de camara y puede ejecutarse en el acelerador ARIES-RB con latencia baja al ser un artefacto cuantizado de 22,6 MiB, adecuado para dispositivos con recursos limitados.
- Anonimizacion de video en tiempo real: al localizar caras con hard_ap de 0,8519 en WIDER FACE, se puede integrar en un pipeline que aplique desenfoque o pixelado antes de almacenar o transmitir grabaciones.
- Analisis de aforo y conteo de personas: combinado con un tracker sencillo, las detecciones por fotograma permiten estimar ocupacion en espacios publicos sin depender de la nube.
- Preprocesado para reconocimiento facial: como etapa de deteccion previa a un modelo de embeddings, recortando las regiones de interes para el siguiente modulo del pipeline.
- Automatizacion de galerias y organizacion de fotos: deteccion de caras para indexar imagenes por presencia de rostros y priorizar el etiquetado manual posterior.
- Sistemas de videovigilancia con alertas: integracion en un flujo que dispare eventos cuando se detecten caras en zonas restringidas, con el modelo ejecutandose localmente para reducir el envio de video a servidores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| WIDER FACE | hard_ap | 0,8519 | widerface/val/all-3226 | 3226 |
| WIDER FACE | retention_percent (hard_ap) | 99,58 % | widerface/val/all-3226 | 3226 |

No se han publicado resultados de benchmarks adicionales (easy_ap, medium_ap, latencia o throughput) en la informacion disponible. Tampoco se ofrecen comparaciones con otros detectores de rostros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQ pesa 22,6 MiB, por lo que el consumo de memoria deberia ser reducido, pero no se publican cifras.
- GPU recomendadas: no disponible. El modelo esta empaquetado para el acelerador ARIES-RB de Mobilint, no para GPU generica.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime de Mobilint con soporte de los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5m-face (Mobilint, MXQv7) | no disponible | no aplica (vision) | hard_ap 0,8519 en WIDER FACE val | GPL-3.0 | Hugging Face (mobilint/YOLOv5m-face) |
| yolov5-face (deepcam-cn, base) | no disponible | no aplica (vision) | no disponible en esta ficha | GPL-3.0 (proyecto base) | GitHub |
| Otros detectores de rostros (p. ej. RetinaFace, SCRFD) | no disponible | no aplica (vision) | no disponible en esta ficha | variable | variable |

La comparativa se limita al modelo base declarado (yolov5-face) y a detectores de rostros genericos, ya que no se han proporcionado datos de rendimiento de alternativas en la informacion disponible.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: el uso comercial en productos distribuidos puede obligar a liberar el codigo derivado bajo la misma licencia; conviene revisar la compatibilidad legal antes de integrarlo en produccion.
- El modelo esta empaquetado en formato MXQv7 y orientado al acelerador ARIES-RB; su portabilidad a GPU generica o CPU no esta documentada.
- No se publican datos sobre sesgos, robustez ante oclusiones, iluminacion adversa, resoluciones bajas o rostros parciales; el unico punto de evaluacion es hard_ap en WIDER FACE.
- El hard_ap de 0,8519 en WIDER FACE hard indica margen de mejora en escenarios dificiles (caras pequenas, oclusiones), por lo que no es adecuado como unico detector en aplicaciones criticas de seguridad.
- Al ser un modelo de vision, no soporta texto, contexto largo ni capacidades multilingues; cualquier uso que requiera comprension semantica debe combinarse con otro modelo.
- No se documenta el proceso de cuantizacion ni la perdida de precision asociada; el `retention_percent` de 99,58 % sugiere una degradacion minima frente al modelo de referencia, pero no se detalla la referencia exacta.
- El repositorio tiene 5 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5m-face
- Proyecto base yolov5-face: https://github.com/deepcam-cn/yolov5-face
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/YOLOv5m_face
