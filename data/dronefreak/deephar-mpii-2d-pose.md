# dronefreak/DeepHAR-MPII-2D-Pose

## Resumen

DeepHAR-MPII-2D-Pose es un checkpoint de estimación de pose humana 2D en imágenes, publicado como espejo no oficial en Hugging Face por el usuario dronefreak. El modelo original, DeepHAR (Deep Human Activity Recognition), fue desarrollado por Diogo C. Luvizon, David Picard y Hedi Tabia y presentado en CVPR 2018 en el artículo "2D/3D Pose Estimation and Action Recognition Using Multitask Deep Learning". Este checkpoint concreto corresponde a los pesos `weights_PE_MPII_cvpr18_19-09-2017` de la release v0.1 del repositorio oficial de GitHub.

El modelo resuelve la detección de keypoints (puntos clave del cuerpo humano) sobre una única imagen RGB de 256x256 píxeles, devolviendo por cada bloque de la red un mapa de pose y otro de visibilidad. Cuenta con 14,85 millones de parámetros y está implementado en Keras/TensorFlow, por lo que se distribuye como pesos en formato safetensors (copia bit a bit del `.h5` original) más un cargador propio.

Es relevante porque permite reproducir el estado del arte de 2018 en estimación de pose 2D sobre el benchmark MPII sin depender de la release original, con licencia MIT y pesos verificados por MD5. No es un modelo de lenguaje: es un modelo de visión por computador de tipo keypoint-detection, y su uso previsto es la inferencia sobre imágenes, no la generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional multitarea (DeepHAR, variante cvpr18) para pose 2D |
| Parametros totales | 14.847.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de una imagen 256x256 RGB) |
| Tipos de cuantizacion | no disponible (pesos float32 en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | MIT |
| Formato de pesos | safetensors y HDF5 (.h5) |

## Arquitectura y entrenamiento

DeepHAR es una red convolucional multitarea que combina estimación de pose 2D y reconocimiento de acciones en un mismo backbone. En esta variante (checkpoint `cvpr18` para MPII) la tarea entrenada es la estimación de pose 2D: la red procesa una imagen de 256x256 y produce, por cada bloque, una salida de pose y otra de visibilidad. La implementación de referencia está en Keras sobre TensorFlow y el cargador `deephar_hub.py` reconstruye la red con el código de los autores y asigna cada tensor por nombre y forma, ya que Keras 2.2+ no puede cargar directamente estos ficheros de Keras 2.0/2.1 por el cambio en el orden de pesos de modelos anidados.

El entrenamiento se realizó sobre el dataset MPII Human Pose (Andriluka et al., CVPR 2014). No se detallan en la información disponible el número exacto de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de refinamiento posteriores más allá de lo descrito en el paper original. La innovación técnica principal del trabajo es el enfoque multitarea que comparte representación entre pose y acción, aunque en este checkpoint concreto solo se explota la cabeza de pose 2D.

## Capacidades

- Estimación de pose humana 2D: detecta keypoints del cuerpo sobre una imagen RGB de 256x256.
- Salida de visibilidad: además de las coordenadas de pose, devuelve una estimación de visibilidad por punto.
- Salida por bloques: la red produce pares (pose, visibilidad) en cada bloque; la predicción final se toma del último bloque.
- Inferencia sobre imagen única: no procesa vídeo de forma nativa, aunque puede aplicarse fotograma a fotograma.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo de texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Análisis de movimiento en vídeo: aplicar el modelo fotograma a fotograma sobre clips (como demuestra el banner con Penn Action) para extraer esqueletos 2D y estudiar la cinemática de una persona.
- Preprocesado para reconocimiento de acciones: usar los keypoints 2D como entrada a un clasificador de acciones, aprovechando que DeepHAR fue diseñado para la tarea conjunta de pose y acción.
- Monitorización deportiva: estimar la postura de un atleta en imágenes fijas para corregir técnica, dado que el modelo está entrenado en poses humanas variadas de MPII.
- Rehabilitación y fisioterapia: comparar la pose estimada con una pose de referencia para detectar desviaciones posturales en ejercicios guiados.
- Investigación en visión por computador: reproducir el baseline de 2018 sobre MPII con pesos verificados y licencia MIT, útil para experimentos comparativos.
- Anotación asistida de datasets: generar keypoints preliminares sobre imágenes nuevas para que un anotador humano los revise, reduciendo el coste de etiquetado.
- Aplicaciones de realidad aumentada: superponer elementos gráficos sobre el cuerpo detectado en una imagen, usando las coordenadas de pose y la visibilidad para decidir qué puntos son fiables.

## Benchmarks y rendimiento

| Split | Metrica | Resultado |
|---|---|---|
| MPII test, multi-crop + flip | PCKh@0.5 | 91,2% |
| MPII validation, single crop | PCKh@0.5 | 89,1% |

Datos reportados por los autores en el README de DeepHAR; no han sido re-medidos en este repositorio (MPII no está almacenado localmente).

## Requisitos de hardware

- VRAM estimada: muy baja; con 14,85M de parámetros en float32 los pesos ocupan aproximadamente 59 MB, por lo que la inferencia cabe en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se pueden usar A100, H100 o RTX 4090, pero no son necesarias.
- Cabe en GPU consumer: sí, en prácticamente todas (GTX 1050, RTX 3050, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: TensorFlow/Keras 2.15 (probado en CPU), con `tensorflow-cpu==2.15.1`, `numpy<2`, `h5py`, `safetensors`, `scipy`, `pillow`, `opencv-python-headless` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo verifica un forward pass en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHAR-MPII-2D-Pose | 14,85M | imagen 256x256 RGB | PCKh@0.5 91,2% (MPII test) | MIT | Hugging Face (espejo no oficial) |
| Otros modelos de pose 2D de la misma época | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparables de otros modelos de estimación de pose 2D (por ejemplo, Stacked Hourglass, Simple Baselines o HRNet) que permitan una comparación rigurosa de parámetros, contexto y rendimiento bajo las mismas condiciones. Se indica "no disponible".

## Limitaciones y advertencias

- Es un espejo no oficial: no está afiliado ni respaldado por los autores de DeepHAR; cambios o retirada pueden solicitarse mediante discusión en el repositorio.
- Entrenado exclusivamente sobre MPII Human Pose: puede generalizar mal a dominios muy distintos (poses extremas, oclusiones severas, imágenes de baja calidad).
- Los términos de la licencia MIT cubren los pesos, pero los datos de entrenamiento (MPII) tienen sus propias condiciones (anotaciones bajo Simplified BSD; las imágenes pertenecen a sus dueños), lo que puede restringir usos comerciales.
- Riesgo de alucinación en el sentido de keypoints plausibles pero incorrectos en personas parcialmente visibles u ocluidas; la salida de visibilidad ayuda pero no elimina el problema.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni conversación.
- Requiere reconstruir la red con el código de los autores (`cvpr18`) y un cargador específico; no se carga directamente con Keras moderno.
- Solo entrada de una imagen 256x256; no hay soporte nativo de vídeo ni de resolución variable.
- Sin datos publicados de latencia ni throughput en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/DeepHAR-MPII-2D-Pose
- Repositorio oficial DeepHAR: https://github.com/dluvizon/deephar
- Release v0.1 (pesos originales): https://github.com/dluvizon/deephar/releases/tag/v0.1
- Paper CVPR 2018 (arXiv): https://arxiv.org/abs/1802.09232
- Dataset MPII Human Pose: http://human-pose.mpi-inf.mpg.de
- Licencia MIT de DeepHAR: https://github.com/dluvizon/deephar/blob/master/LICENSE.md
