# dronefreak/DeepHAR-NTU-Action-Pose

## Resumen

DeepHAR-NTU-Action-Pose es un espejo no oficial del checkpoint `weights_AR_merge_NTU_v2` del proyecto DeepHAR, publicado por Diogo C. Luvizon, David Picard y Hedi Tabia en CVPR 2018. No es un modelo de lenguaje: es una red neuronal convolucional multitarea que, a partir de un clip de 20 fotogramas, estima poses 2D/3D de las personas presentes y clasifica la accion que realizan entre las 60 clases del dataset NTU RGB+D. El espejo lo mantiene el usuario `dronefreak` y anade pesos en safetensors, un `config.json` con las etiquetas de accion y un cargador (`deephar_hub.py`) que reconstruye la red con el codigo original.

El modelo resuelve el problema de reconocimiento de acciones humanas en video combinando la senal de pose con caracteristicas visuales, en lugar de tratar la clasificacion como una mera agregacion de apariencia. Con 16,99 millones de parametros y una ventana de 20 fotogramas, es un modelo pequeno y ligero pensado para investigacion en vision por computador, no para generacion de texto ni para tareas de proposito general.

Su relevancia actual es la de un baseline clasico y reproducible: el codigo y los pesos originales estan bajo licencia MIT, y este espejo facilita la carga en TensorFlow 2.x moderno (el original es Keras 2.0/2.1 y no carga directamente en versiones recientes). Es util para quien quiera reproducir resultados de 2018 o usar la rama de pose como extractor de caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN multitarea (estimacion de pose 2D/3D + reconocimiento de accion), implementacion `cvpr18` en Keras/TensorFlow |
| Parametros totales | 16.988.568 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 20 fotogramas por clip |
| Tipos de cuantizacion | no disponible (pesos en float32; sin versiones GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (pesos y codigo); los datos de entrenamiento tienen terminos propios |
| Formato de pesos | safetensors (copia bit a bit del `.h5` original) y HDF5 (`weights_AR_merge_NTU_v2.h5`) |

## Arquitectura y entrenamiento

DeepHAR es una red convolucional multitarea que comparte un tronco de extraccion de caracteristicas y ramifica en dos cabezas: una de estimacion de pose (2D y 3D) y otra de clasificacion de accion. La rama de accion agrega las representaciones de pose a lo largo de los 20 fotogramas del clip para producir la prediccion final. La implementacion disponible corresponde a la version `cvpr18` del repositorio oficial, con un grafo de capas que incluye modelos anidados, lo que complica la carga directa en Keras moderno.

En cuanto a los datos, la rama de pose se entreno con MPII Human Pose, Human3.6M y NTU RGB+D; la rama de accion se entreno y ajusto exclusivamente con NTU RGB+D. No se documenta en la informacion disponible el numero exacto de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO (no aplica a este tipo de modelo). La innovacion tecnica principal del trabajo original es el entrenamiento multitarea que aprovecha la pose como representacion intermedia para la clasificacion de acciones.

## Capacidades

- Estimacion de pose 2D y 3D por fotograma a partir de un clip de 20 imagenes.
- Clasificacion de acciones humanas en las 60 clases de NTU RGB+D (por ejemplo, beber, sentarse, saludar, caminar).
- Procesamiento de video corto: la entrada es un clip fijo de 20 fotogramas, no una secuencia de longitud variable.
- Extraccion de caracteristicas de pose como senal auxiliar para otras tareas de vision.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento explicito ni de vision general mas alla de la pose humana.

## Casos de uso

- Analisis de video de vigilancia en entornos controlados: el modelo puede clasificar acciones de personas en clips de 20 fotogramas, util para deteccion de caidas o comportamientos anomalos en espacios acotados, siempre que el dominio se parezca al de NTU RGB+D.
- Investigacion en vision por computador: sirve como baseline reproducible para comparar nuevas arquitecturas de reconocimiento de acciones o de estimacion de pose 3D.
- Extraccion de pose para animacion o motion capture de bajo coste: la rama de pose puede alimentar pipelines de reconstruccion de movimiento a partir de video monocular, con la precision limitada que impone el modelo.
- Rehabilitacion y analisis biomecanico en laboratorio: la estimacion de pose 3D por fotograma permite medir angulos articulares en grabaciones controladas, aunque la precision en escenarios reales es menor.
- Docencia y formacion: el modelo y su codigo MIT son un ejemplo didactico de aprendizaje multitarea y de carga de pesos antiguos en TensorFlow 2.x.
- Preprocesado para modelos mayores: usar la salida de pose como caracteristica de entrada para clasificadores de accion mas potentes o para sistemas de analisis de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los autores no dan una puntuacion de NTU en el README y que el espejo no ha re-medido el rendimiento, ya que NTU RGB+D solo esta disponible bajo su acuerdo de uso.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32, dado el tamano de 16,99 M de parametros y la entrada de 20 fotogramas de baja resolucion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: TensorFlow 2.15 con `tensorflow-cpu` o `tensorflow` GPU, Keras, y el cargador `deephar_hub.py`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependeran del hardware y del tamano del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHAR-NTU-Action-Pose (este) | 16,99 M | 20 fotogramas | Pose 2D/3D + accion (60 clases NTU) | MIT | Hugging Face (espejo) |
| DeepHAR original (`weights_AR_merge_NTU_v2`) | 16,99 M | 20 fotogramas | Pose 2D/3D + accion | MIT | GitHub release v0.4 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Entrenado principalmente con video de laboratorio (NTU RGB+D); el rendimiento en video real o en dominios distintos puede degradarse notablemente. La propia model card advierte que la profundidad es la parte menos fiable en clips reales.
- Las 60 clases de accion son las de NTU RGB+D; no cubre acciones fuera de ese vocabulario.
- Los datos de entrenamiento tienen terminos propios: NTU RGB+D permite solo uso no comercial en investigacion, y Human3.6M tiene su propia licencia academica. Aunque los pesos sean MIT, el uso comercial puede estar restringido por los terminos de los datos.
- Riesgo de alucinacion en el sentido de predicciones erroneas de pose o accion cuando la escena no se parece a la distribucion de entrenamiento.
- Requiere reconstruir la red con el codigo original `cvpr18`; no carga directamente en Keras 2.2+ por el cambio en el orden de pesos de modelos anidados.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores originales.
- Sin mantenimiento ni actualizaciones documentadas; creado y actualizado en diciembre de 2026 segun los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/DeepHAR-NTU-Action-Pose
- Repositorio oficial DeepHAR: https://github.com/dluvizon/deephar
- Release v0.4 (pesos originales): https://github.com/dluvizon/deephar/releases/tag/v0.4
- Paper CVPR 2018: https://arxiv.org/abs/1802.09232
- Licencia MIT del proyecto: https://github.com/dluvizon/deephar/blob/master/LICENSE.md
- Dataset NTU RGB+D: https://rose1.ntu.edu.sg/dataset/actionRecognition/
- Dataset MPII Human Pose: http://human-pose.mpi-inf.mpg.de
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
