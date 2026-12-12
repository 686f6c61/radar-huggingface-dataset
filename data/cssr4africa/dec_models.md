# cssr4africa/dec_models

## Resumen

`cssr4africa/dec_models` no es un modelo de lenguaje, sino un repositorio de artefactos ONNX que empaqueta cinco modelos de vision y audio empleados por `pepper4dec`, la aplicacion ROS 2 de guia turistica para el robot Pepper en el Upanzi Digital Experience Center de Carnegie Mellon University Africa. El repositorio lo mantiene la organizacion cssr4africa y su funcion es servir como espejo de pesos con una estructura de rutas fija (`<package>/models/<file>`) que replica la del repositorio hermano `cssr4africa/cssr4africa_models`, de modo que cada paquete ROS 2 encuentre el fichero en la ruta exacta que espera.

Los modelos incluidos cubren deteccion de personas (YOLO11m de Ultralytics exportado a ONNX), deteccion de rostros (Gold-YOLO), estimacion de pose de cabeza (6DRepNet360), estimacion de edad y genero (MiVOLO v1) y deteccion de actividad vocal (Silero VAD). El repositorio pesa aproximadamente 0,3 GB y esta etiquetado con `onnx`, `robotics` y `ros2`, con pipeline declarado `robotics`. No contiene pesos de un transformer ni una arquitectura propia: es un contenedor de dependencias binarias para un sistema robotico.

Su relevancia es practica y acotada: cualquier despliegue de `pepper4dec` necesita estos ficheros, y el script `scripts/fetch_models.sh` del proyecto los descarga y verifica su SHA-256. La principal advertencia es la heterogeneidad de licencias (AGPL-3.0, GPL-3.0, MIT, Apache-2.0), que no coinciden con la licencia BSD-3-Clause de `pepper4dec` y condicionan el uso comercial del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo unico: incluye YOLO11m (detector CNN), Gold-YOLO (detector de rostros), 6DRepNet360 (regresion de pose de cabeza), MiVOLO v1 (red de edad/genero) y Silero VAD (VAD) |
| Parametros totales | no disponible (no se publica el recuento por fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision y audio, no generativos de texto) |
| Tipos de cuantizacion | no disponible; los artefactos se distribuyen como exportaciones ONNX, sin variantes cuantizadas documentadas |
| Idiomas soportados | no disponible (los modelos de vision no tienen idioma; no se documenta cobertura linguistica) |
| Licencia | Mixta por fichero: YOLO11m AGPL-3.0; Gold-YOLO GPL-3.0; 6DRepNet360 MIT; MiVOLO v1 Apache-2.0; Silero VAD MIT. El repositorio en si no declara licencia propia |
| Formato de pesos | ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco artefactos con arquitecturas y origenes independientes. `person_detection_yolov11m.onnx` es una exportacion ONNX de YOLO11m de Ultralytics, un detector de objetos de la familia YOLO entrenado sobre COCO. `face_detection_goldYOLO.onnx` es el detector de rostros Gold-YOLO del repositorio Efficient-Computing de Huawei Noah's Ark Lab. `face_detection_sixdrepnet360.onnx` es 6DRepNet360, un regresor de pose de cabeza que predice orientacion en seis dimensiones. `face_detection_mivolo_agegender.onnx` es MiVOLO v1 (`mivolo_d1`), que estima edad y genero combinando recortes de rostro y cuerpo a 224x224. `silero_vad.onnx` es el detector de actividad vocal de Silero.

No se documentan en la informacion disponible los volumenes de entrenamiento, la composicion de los datasets ni si hubo ajuste fino adicional por parte de cssr4africa. Los pesos parecen ser exportaciones directas de los proyectos upstream, sin modificacion declarada, y el valor anadido del repositorio es el empaquetado, la ruta canonica y la verificacion de integridad por SHA-256 mediante `fetch_models.sh`.

## Capacidades

- Deteccion de personas en imagen mediante YOLO11m sobre las clases de COCO.
- Deteccion de rostros con Gold-YOLO.
- Estimacion de pose de cabeza (orientacion 3D) con 6DRepNet360, util para saber si una persona mira al robot.
- Estimacion de edad y genero con MiVOLO v1, combinando rostro y cuerpo.
- Deteccion de actividad vocal con Silero VAD, para segmentar habla frente a silencio o ruido.
- Integracion nativa con nodos ROS 2 de `pepper4dec` (`person_detection`, `face_detection`, `speech_event`).
- Inferencia via ONNX Runtime, sin dependencia de frameworks de deep learning completos en tiempo de ejecucion.
- No ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Guia turistica robotico en el Upanzi Digital Experience Center: el robot Pepper usa YOLO11m para detectar visitantes y decidir cuando iniciar una interaccion, apoyandose en la ventana de percepcion del nodo `person_detection`.
- Recepcion y saludo personalizado: 6DRepNet360 permite estimar si la persona mira hacia el robot antes de dirigirse a ella, reduciendo interacciones no deseadas.
- Analitica de audiencia en espacios expositivos: MiVOLO v1 aporta estimaciones agregadas de edad y genero de los visitantes para metricas de publico, con las cautelas legales y eticas correspondientes.
- Segmentacion de voz para interaccion por turnos: Silero VAD en `speech_event` delimita cuando el visitante habla y cuando calla, habilitando dialogos por turnos con el robot.
- Deteccion de rostros para control de atencion: Gold-YOLO localiza caras en el campo de vision del robot y alimenta la logica de seguimiento o de enfoque de camara.
- Reproducibilidad de despliegues: `fetch_models.sh` descarga los cinco ficheros y verifica su SHA-256, lo que permite reconstruir un entorno de robot identico en laboratorio y en campo.
- Prototipado de percepcion en ROS 2: los ONNX pueden reutilizarse en otros nodos ROS 2 fuera de Pepper, ya que la estructura `<package>/models/<file>` es generica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Por el tipo de modelos (YOLO11m, Gold-YOLO, 6DRepNet360, MiVOLO v1, Silero VAD) el conjunto es ligero y cabe holgadamente en GPUs de consumo, pero no se publican cifras.
- GPU recomendadas: no disponible. Al ejecutarse via ONNX Runtime, puede correr en CPU o en GPU compatible con los execution providers de ONNX Runtime.
- GPU de consumo: probablemente viable en RTX 3060/4060 o superiores por el tamano de los modelos, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime dentro de los nodos ROS 2 de `pepper4dec`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cssr4africa/dec_models` (este repo) | Paquete ONNX de vision y audio para ROS 2 | no disponible | no aplica | Mixta por fichero (AGPL-3.0, GPL-3.0, MIT, Apache-2.0) | Hugging Face, 0 descargas |
| `cssr4africa/cssr4africa_models` | Repositorio hermano de modelos para ROS 2 | no disponible | no aplica | no disponible | Hugging Face |
| YOLO11m (Ultralytics) | Detector de objetos | no disponible en la informacion | no aplica | AGPL-3.0 | Upstream en GitHub y pesos oficiales |
| MiVOLO v2 | Edad y genero | no disponible en la informacion | no aplica | CC BY-NC 4.0 (no comercial) | Upstream en GitHub |

La comparativa relevante es con el repositorio hermano `cssr4africa/cssr4africa_models`, del que este reutiliza los ficheros de Gold-YOLO y 6DRepNet360, y con los proyectos upstream de cada modelo, que ofrecen los mismos pesos con su licencia original.

## Limitaciones y advertencias

- Licencias heterogeneas: YOLO11m es AGPL-3.0 y Gold-YOLO es GPL-3.0, licencias copyleft fuertes que pueden obligar a liberar el codigo que los integra; no coinciden con la BSD-3-Clause de `pepper4dec`.
- MiVOLO v1 se distribuye como Apache-2.0, pero sus datos de entrenamiento tienen sus propios terminos; hay que revisarlos antes de un uso comercial. La model card advierte explicitamente de que no es MiVOLO v2, que es CC BY-NC 4.0.
- La estimacion de edad y genero es una inferencia biometrica sujeta a sesgos de dataset y a normativa de proteccion de datos (RGPD); no debe usarse para decisiones individuales.
- Riesgo de falsos positivos y negativos propio de cada detector; no se publican metricas de precision o recall en la informacion disponible.
- Dependencia de la ruta canonica `<package>/models/<file>`: mover o renombrar ficheros rompe los nodos ROS 2 que los cargan.
- Sin garantia de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, y sin licencia propia declarada para el repositorio.
- No apto para tareas de lenguaje, razonamiento o generacion: es exclusivamente un paquete de percepcion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cssr4africa/dec_models
- Repositorio hermano: https://huggingface.co/cssr4africa/cssr4africa_models
- Proyecto pepper4dec: https://github.com/yohatad/pepper4dec
- Documentacion de modelos de pepper4dec: https://github.com/yohatad/pepper4dec/blob/devel/MODELS.md
- Ultralytics (YOLO11m): https://github.com/ultralytics/ultralytics
- Gold-YOLO (Huawei Noah's Ark Lab): https://github.com/huawei-noah/Efficient-Computing/tree/master/Detection/Gold-YOLO
- 6DRepNet360: https://github.com/thohemp/6DRepNet360
- MiVOLO: https://github.com/WildChlamydia/MiVOLO
- Silero VAD: https://github.com/snakers4/silero-vad
