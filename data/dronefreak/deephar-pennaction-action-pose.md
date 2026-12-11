# dronefreak/DeepHAR-PennAction-Action-Pose

## Resumen

DeepHAR-PennAction-Action-Pose es un espejo no oficial del checkpoint `weights_AR_merge_ep074_26-10-17` del proyecto DeepHAR, publicado originalmente por Diogo C. Luvizon, David Picard y Hedi Tabia en el articulo "2D/3D Pose Estimation and Action Recognition Using Multitask Deep Learning" (CVPR 2018). El modelo realiza reconocimiento de acciones sobre clips de video de 16 fotogramas y, de forma conjunta, estima la pose 2D de la persona, aprovechando la sinergia entre ambas tareas mediante aprendizaje multitarea.

Se trata de una red convolucional de 12,91 millones de parametros implementada en Keras/TensorFlow, con pesos convertidos a safetensors de forma bit-identica al `.h5` original. El checkpoint fue entrenado para la parte de pose sobre MPII Human Pose y afinado para la parte de accion sobre Penn Action, un conjunto de 15 clases de acciones humanas (por ejemplo, tenis, levantamiento de pesas o boxeo). El repositorio incluye un loader (`deephar_hub.py`) que reconstruye la red con el codigo de los autores y asigna cada tensor por nombre y forma, dado que Keras 2.2+ no puede cargar directamente los ficheros Keras 2.0/2.1.

Es relevante ahora como punto de partida reproducible para tareas de video-classification y pose estimation en entornos con recursos limitados: con 12,91M de parametros y 0,3 GB de repositorio, se puede ejecutar en CPU para validacion funcional y en GPU consumer para inferencia. No obstante, es un espejo de un modelo de 2018, no un modelo generativo de lenguaje, y sus pesos y datos de entrenamiento arrastran las condiciones de licencia de sus fuentes originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional multitarea (DeepHAR, CVPR 2018) para reconocimiento de acciones y estimacion de pose 2D |
| Parametros totales | 12.906.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de 16 fotogramas de video) |
| Tipos de cuantizacion | no disponible (pesos en float32 safetensors y `.h5`) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (pesos DeepHAR); datos de entrenamiento con terminos propios |
| Formato de pesos | safetensors (bit-identico al `.h5` original), `.h5` Keras 2.0/2.1 |

## Arquitectura y entrenamiento

DeepHAR es una red convolucional multitarea que combina la estimacion de pose 2D con el reconocimiento de acciones en un unico modelo. La entrada es un clip de 16 fotogramas; la red procesa la informacion espacial y temporal para producir, por un lado, mapas de calor de articulaciones (pose 2D) y, por otro, una distribucion de probabilidad sobre las clases de accion. El checkpoint incluido corresponde a la variante `AR_merge` (epoca 074), orientada a la rama de reconocimiento de acciones con soporte de pose.

El entrenamiento se realizo en dos fases segun la model card: la parte de pose se entreno sobre MPII Human Pose (Andriluka et al., CVPR 2014) y la parte de accion se entreno y afino exclusivamente sobre Penn Action (Zhang, Zhu y Derpanis, ICCV 2013). No se documentan en la informacion disponible el numero exacto de tokens o clips, la composicion detallada del dataset ni el uso de RLHF/DPO (no aplica a este tipo de modelo). La innovacion principal es el aprendizaje multitarea que explota la correlacion entre pose y accion para mejorar ambas tareas de forma conjunta.

## Capacidades

- Reconocimiento de acciones humanas en video sobre 15 clases de Penn Action (por ejemplo, tenis, boxeo, levantamiento de pesas, salto, ciclismo).
- Estimacion de pose 2D de la persona a partir del mismo clip de 16 fotogramas.
- Procesamiento de video con ventana fija de 16 fotogramas por inferencia.
- Aprendizaje multitarea: la rama de pose actua como representacion intermedia que informa la clasificacion de accion.
- Salida de probabilidades por clase de accion y mapas de calor de articulaciones.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades generativas.

## Casos de uso

- Clasificacion de acciones en clips cortos de videovigilancia: el modelo procesa 16 fotogramas y devuelve la accion probable, adecuado para monitorizar actividades concretas en entornos controlados con personas en primer plano.
- Analisis deportivo basico: permite etiquetar automaticamente secuencias de tenis, boxeo o levantamiento de pesas, y obtener de paso la pose 2D del deportista para estudiar la tecnica.
- Anotacion asistida de datasets de video: sirve como preetiquetador de acciones y poses para acelerar el etiquetado manual en nuevos conjuntos de datos, dado su bajo coste computacional.
- Prototipado de pipelines de video-classification: al ser un checkpoint pequeno (12,91M de parametros) y con loader reproducible, es util para validar infraestructura de inferencia en CPU o GPU consumer antes de escalar a modelos mayores.
- Investigacion en aprendizaje multitarea: permite reproducir y comparar el enfoque DeepHAR frente a modelos unimodales de accion o de pose por separado.
- Educacion y demos de vision por computador: el repositorio incluye un banner de demostracion con 18 clips de test de Penn Action, util para materiales docentes sobre reconocimiento de acciones y estimacion de pose.
- Analisis de ergonomia o movimiento en entornos acotados: la combinacion de pose 2D y accion permite detectar posturas y actividades concretas en grabaciones cortas.

## Benchmarks y rendimiento

| Comprobacion | Clips | Precision |
|---|---|---|
| Este espejo, test de Penn Action, 1 clip por video, caja GT, sin flip | 120 (semilla fija, 15 clases) | 98,3% |
| Misma red, sin entrenar (control negativo) | 120 | 5,0% |

Los datos anteriores son una comprobacion funcional medida en CPU por el autor del espejo, sobre un subconjunto, no el protocolo completo multi-clip del paper. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este modelo de vision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 12,91M de parametros en float32, los pesos ocupan aproximadamente 52 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU (el autor del espejo valido una pasada forward en CPU con TensorFlow 2.15).
- Opciones de despliegue: TensorFlow 2.15 con el codigo `cvpr18` de DeepHAR y el loader `deephar_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHAR-PennAction-Action-Pose (este) | 12,91M | clip de 16 fotogramas | Accion + pose 2D | MIT (pesos); datos con terminos propios | Hugging Face (espejo no oficial) |
| DeepHAR original (release v0.3) | 12,91M | clip de 16 fotogramas | Accion + pose 2D | MIT | GitHub dluvizon/deephar |
| Alternativas de accion/pose de la misma epoca (por ejemplo, redes unimodales) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de DeepHAR; los autores pueden solicitar cambios o retirada.
- Modelo de 2018, no un modelo generativo actual: no soporta lenguaje, tool calling, agentes ni razonamiento multi-paso.
- Entrada fija de 16 fotogramas: no maneja videos largos sin segmentacion previa.
- Entrenado solo sobre 15 clases de Penn Action; no generaliza a acciones fuera de ese vocabulario.
- La parte de pose se entreno sobre MPII y la de accion solo sobre Penn Action, lo que puede introducir sesgos de dominio y de composicion del dataset.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza en clips fuera de distribucion; el control negativo (5,0%) solo valida que los pesos aprenden algo, no la calibracion.
- Licencia MIT para los pesos, pero los datos de entrenamiento tienen terminos propios: MPII bajo licencia Simplified BSD con imagenes de sus propietarios y Penn Action sin licencia declarada para investigacion; conviene revisar esos terminos antes de cualquier uso comercial.
- Keras 2.2+ no carga directamente los `.h5` originales; es necesario usar el loader `deephar_hub.py` con el codigo `cvpr18`.
- El rendimiento reportado (98,3%) es una comprobacion funcional en CPU sobre un subconjunto, no el protocolo completo del paper.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/DeepHAR-PennAction-Action-Pose
- Repositorio DeepHAR (GitHub): https://github.com/dluvizon/deephar
- Release v0.3: https://github.com/dluvizon/deephar/releases/tag/v0.3
- Paper (arXiv): https://arxiv.org/abs/1802.09232
- Dataset Penn Action en Hugging Face: https://huggingface.co/datasets/dronefreak/Penn-Action
- MPII Human Pose: http://human-pose.mpi-inf.mpg.de
- Licencia MIT de DeepHAR: https://github.com/dluvizon/deephar/blob/master/LICENSE.md
