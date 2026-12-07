# dronefreak/DeepHAR-Human3.6M-3D-Pose

## Resumen

DeepHAR-Human3.6M-3D-Pose es un espejo no oficial del checkpoint `weights_3DPE_H36M_cvpr18_Nov-2017` publicado en la release v0.2 del repositorio DeepHAR, desarrollado originalmente por Diogo C. Luvizon, David Picard y Hedi Tabia en el articulo "2D/3D Pose Estimation and Action Recognition Using Multitask Deep Learning" (CVPR 2018). El modelo resuelve la estimacion de pose 3D de una persona a partir de una unica imagen RGB de 256x256, devolviendo coordenadas de keypoints y visibilidad.

Se trata de una red convolucional multitarea de 16,72 millones de parametros implementada en Keras/TensorFlow, entrenada sobre los conjuntos MPII Human Pose y Human3.6M. Es relevante para quien necesite reproducir los resultados del paper original sin depender de los ficheros H5 antiguos de Keras 2.0/2.1, ya que este repo proporciona una conversion bit-identica a safetensors y un cargador que reconstruye la red con el codigo de los autores.

Al ser un modelo de vision pequeno y ligero (repo de 0,3 GB), no compite con los grandes modelos multimodales actuales: su interes es historico y practico para pipelines clasicos de analisis de movimiento humano, con la advertencia de que la licencia del dataset de entrenamiento puede restringir el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN multitarea (DeepHAR, Keras/TensorFlow) |
| Parametros totales | 16.721.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: una imagen RGB de 256x256) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | MIT (pesos); datos de entrenamiento con sus propias condiciones |
| Formato de pesos | safetensors y HDF5 (.h5) |

## Arquitectura y entrenamiento

DeepHAR emplea una red convolucional multitarea que combina la estimacion de pose 2D y 3D con el reconocimiento de acciones. La entrada es una imagen RGB de 256x256 y la salida, por bloque, incluye pose y visibilidad; el bloque final proporciona los keypoints 3D. El checkpoint incluido corresponde a la variante 3DPE entrenada sobre Human3.6M.

El entrenamiento utilizo MPII Human Pose (anotaciones bajo licencia Simplified BSD) y Human3.6M (licencia academica tras registro). No se documenta en la informacion disponible el numero exacto de tokens o imagenes, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El autor del espejo declara que los tensores son bit-identicos al H5 original y que la carga estricta se verifico con TensorFlow 2.15 y una pasada forward en CPU.

## Capacidades

- Estimacion de pose 3D de una persona a partir de una unica imagen RGB de 256x256.
- Prediccion de keypoints y puntuaciones de visibilidad por bloque.
- Estimacion de pose 2D implicita (la red es multitarea en su concepcion original).
- Base para reconocimiento de acciones (el modelo original aborda esta tarea de forma conjunta).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: no se documentan modos de pensamiento, vision adicional ni audio.

## Casos de uso

- Analisis de movimiento en video: procesar fotograma a fotograma con el modelo para reconstruir la trayectoria 3D de keypoints en clips de actividad fisica, util para evaluar posturas en grabaciones controladas.
- Rehabilitacion y fisioterapia: estimar angulos articulares a partir de imagenes de ejercicios para generar informes objetivos de progreso, aprovechando la salida de visibilidad para descartar keypoints ocluidos.
- Animacion y motion capture de bajo coste: extraer esqueletos 3D de imagenes individuales como punto de partida para rigging o previsualizacion, con la advertencia de que la profundidad es la parte menos fiable.
- Investigacion en vision por computador: reproducir la linea base del paper CVPR 2018 para comparar con metodos modernos de pose 3D, beneficiandose del cargador safetensors que evita problemas de compatibilidad de Keras.
- Deporte y biomecanica: analizar la tecnica de un gesto (salto, lanzamiento) en fotogramas clave y medir desplazamientos articulares en el espacio 3D.
- Docencia y prototipado: integrar el modelo en notebooks o demos educativas sobre estimacion de pose, dado su tamano reducido y su licencia MIT para los pesos.

## Benchmarks y rendimiento

| Split | Metrica | Resultado |
|---|---|---|
| Human3.6M validation, single crop | MPJPE | 55,1 mm |

El dato lo reportan los autores en el README de DeepHAR y no ha sido re-medido por el autor del espejo (Human3.6M no es redistribuible). No se dispone de comparaciones adicionales en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (16,72 M de parametros, unos 67 MB de pesos, mas activaciones de una imagen de 256x256).
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en GTX 1060, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM; tambien funciona en CPU (el autor verifico una pasada forward en CPU con TensorFlow 2.15).
- Opciones de despliegue: TensorFlow/Keras 2.15 con el cargador `deephar_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Metrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHAR 3DPE (este) | 16,72 M | imagen 256x256 | MPJPE 55,1 mm (H36M val) | MIT (pesos) | Hugging Face + GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos de pose 3D para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado con imagenes de laboratorio (Human3.6M) y MPII; en clips reales la profundidad es la parte menos fiable, segun advierte el propio autor del espejo.
- Dependencia de una unica persona por imagen y de una resolucion de entrada fija de 256x256.
- Riesgo de error en keypoints ocluidos; conviene usar las puntuaciones de visibilidad para filtrar.
- Licencia de los pesos MIT, pero los datos de entrenamiento (Human3.6M con licencia academica y MPII) pueden restringir usos comerciales; revisar sus terminos antes de produccion.
- Es un espejo no oficial: no hay soporte de los autores originales y las actualizaciones dependen del mantenedor del repo.
- Requiere Keras 2.0/2.1 originales o el cargador proporcionado; Keras 2.2+ no carga los ficheros directamente.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/DeepHAR-Human3.6M-3D-Pose
- Paper (arXiv): https://arxiv.org/abs/1802.09232
- Repositorio DeepHAR: https://github.com/dluvizon/deephar
- Release v0.2: https://github.com/dluvizon/deephar/releases/tag/v0.2
- Licencia DeepHAR: https://github.com/dluvizon/deephar/blob/master/LICENSE.md
- MPII Human Pose: http://human-pose.mpi-inf.mpg.de
- Human3.6M: http://vision.imar.ro/human3.6m
