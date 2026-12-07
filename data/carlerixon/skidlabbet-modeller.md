# CarlErixon/skidlabbet-modeller

## Resumen

Skidlabbet – modeller es un repositorio de modelos ONNX publicado por el usuario CarlErixon en Hugging Face, pensado para alimentar una aplicación web (Skidlabbet) que mide esquiadores directamente en el navegador. No se trata de un modelo de lenguaje ni de un modelo generativo: es un paquete de dos redes neuronales de visión por computador orientadas a la estimación de pose y la detección de personas, redistribuidas sin modificaciones desde OpenMMLab MMPose.

El repositorio contiene dos artefactos: RTMPose-s, un estimador de pose de 26 puntos corporales basado en el esquema Halpe26, y YOLOX-m, un detector de personas entrenado sobre el conjunto Human-Art. Ambos se distribuyen en formato ONNX, lo que permite ejecutarlos con runtimes ligeros en el navegador (por ejemplo, ONNX Runtime Web) o en entornos de servidor sin depender de PyTorch.

La relevancia de este repositorio es acotada y muy específica: no aporta pesos nuevos ni entrenamiento propio, sino un empaquetado conveniente de modelos de MMPose en las versiones ONNX que utiliza la librería rtmlib. Resulta útil para quien quiera reproducir el pipeline de medición de esquiadores o reutilizar el par detector de personas + estimador de pose en una aplicación web, pero no debe confundirse con un modelo original ni con un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: RTMPose-s (estimación de pose, familia RTMPose con cabeza SimCC) y YOLOX-m (detección de objetos/personas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelos de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

RTMPose-s es un estimador de pose de la familia RTMPose, que emplea una cabeza de decodificación SimCC (coordenadas discretizadas por eje) sobre un backbone ligero. El modelo incluido estima 26 puntos corporales según el esquema Halpe26 y trabaja con una resolución de entrada de 256x192 píxeles, según se deduce del nombre del fichero (`...700e-256x192...`). YOLOX-m es un detector de una etapa de la familia YOLOX, en su variante mediana, entrenado sobre el conjunto Human-Art según el nombre del fichero.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición exacta de los datasets ni procesos de ajuste fino posteriores. El autor indica explícitamente que ambos modelos proceden de OpenMMLab MMPose (RTMPose / RTMDet / YOLOX) y se redistribuyen sin cambios en las versiones ONNX empleadas por rtmlib, por lo que el entrenamiento y las innovaciones técnicas son las de los modelos originales de MMPose, no las de este repositorio.

## Capacidades

- Detección de personas en imágenes: YOLOX-m localiza personas (y otras categorías de objeto según su entrenamiento en Human-Art).
- Estimación de pose corporal con 26 puntos clave (esquema Halpe26): RTMPose-s predice las coordenadas de articulaciones y puntos corporales.
- Ejecución en navegador: al estar en ONNX, los modelos pueden ejecutarse con ONNX Runtime Web u otros runtimes compatibles sin backend de Python.
- Integración en pipelines de visión: el par detector + estimador permite recortar personas y estimar su pose de forma secuencial.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Medición de esquiadores en el navegador: es el caso original de Skidlabbet; el detector localiza al esquiador y RTMPose-s estima sus puntos corporales para calcular ángulos y posturas en tiempo real en el cliente.
- Análisis deportivo de postura: a partir de los 26 puntos de Halpe26 se pueden calcular ángulos de rodilla, cadera y tronco para evaluar la técnica en esquí, ciclismo o carrera.
- Aplicaciones web de fitness sin backend: al ejecutarse en ONNX Runtime Web, permite ofrecer corrección postural en el navegador sin enviar vídeo a un servidor, reduciendo latencia y coste de infraestructura.
- Detección y seguimiento de personas en vídeo: YOLOX-m como etapa de detección en pipelines de analítica de multitudes o videovigilancia con procesamiento local.
- Prototipado rápido de pose estimation: útil para investigadores que quieran un par detector + estimador listo para usar en ONNX sin convertir pesos desde PyTorch.
- Preprocesado para otras tareas de visión: los recortes de persona y los keypoints pueden alimentar clasificadores de acción o modelos de reconocimiento de gestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,4 GB) y la naturaleza de los modelos (RTMPose-s ligero y YOLOX-m), la huella de memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU moderna es suficiente; para despliegue en servidor, tarjetas como A100 o H100 no son necesarias para estos modelos, y una RTX 4090 o incluso GPUs de gama media bastan.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador), rtmlib, y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos clave | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skidlabbet – modeller (este repo) | RTMPose-s + YOLOX-m | 26 (Halpe26) | ONNX | Apache 2.0 | Hugging Face |
| MMPose RTMPose (original) | Estimador de pose | Variable según configuración | PyTorch | Apache 2.0 | GitHub OpenMMLab |
| rtmlib | Conjunto de modelos ONNX | Variable | ONNX | Apache 2.0 | GitHub Tau-J/rtmlib |
| MediaPipe Pose | Estimador de pose | 33 | TFLite / otros | Apache 2.0 | Google |

La comparación se limita a nivel cualitativo porque no se dispone de métricas de rendimiento (AP, PCK, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- No aporta entrenamiento propio: son pesos redistribuidos de MMPose; las limitaciones y sesgos son los de los modelos originales y sus datasets (Human-Art para el detector).
- Sesgos potenciales: los datasets de pose y detección pueden infrarrepresentar ciertos tipos de cuerpo, ropa, condiciones de iluminación o entornos; el rendimiento en dominios distintos al de entrenamiento puede degradarse.
- Riesgo de fallo en oclusiones: la estimación de pose con 26 puntos puede ser imprecisa en posturas extremas, oclusiones parciales o personas muy pequeñas en la imagen.
- Sin información sobre cuantización ni variantes optimizadas: el despliegue en navegador debe validarse empíricamente.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución correspondientes a MMPose y a los autores originales.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/CarlErixon/skidlabbet-modeller
- OpenMMLab MMPose: https://github.com/open-mmlab/mmpose
- rtmlib: https://github.com/Tau-J/rtmlib
