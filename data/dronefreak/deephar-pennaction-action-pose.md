# dronefreak/DeepHAR-PennAction-Action-Pose

## Resumen

DeepHAR-PennAction-Action-Pose es un espejo no oficial del checkpoint `weights_AR_merge_ep074_26-10-17` publicado en la release v0.3 del repositorio DeepHAR, desarrollado originalmente por Diogo C. Luvizon, David Picard y Hedi Tabia en el articulo "2D/3D Pose Estimation and Action Recognition Using Multitask Deep Learning" (CVPR 2018). El modelo resuelve dos tareas de forma conjunta: estimacion de pose 2D y reconocimiento de acciones en video, a partir de clips de 16 fotogramas.

Se trata de una red multitarea con 12,91 millones de parametros, implementada en Keras/TensorFlow, que combina un backbone convolucional con modulos especificos para la prediccion de mapas de calor de pose y la clasificacion de acciones. El espejo anade un fichero `model.safetensors` con tensores identicos bit a bit al `.h5` original, un `config.json` con las etiquetas de accion y un cargador (`deephar_hub.py`) que reconstruye la red con el codigo original, dado que Keras 2.2+ no puede cargar directamente estos ficheros de Keras 2.0/2.1.

Es relevante para quienes necesitan un modelo ligero y reproducible de reconocimiento de acciones sobre el dataset Penn Action (15 clases) con pose asociada, sin depender de frameworks modernos pesados. Su licencia MIT y su tamano contenido (0,1 GB de repositorio) lo hacen adecuado para experimentacion y validacion, aunque su entrenamiento se limita a Penn Action para la parte de accion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multitarea convolucional (Keras/TensorFlow), pose 2D + clasificacion de acciones |
| Parametros totales | 12.906.496 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 16 fotogramas por clip |
| Tipos de cuantizacion | no disponible (pesos en safetensors y h5, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT (pesos originales de DeepHAR, Copyright 2020 Diogo Carbonera Luvizon) |
| Formato de pesos | safetensors y h5 (Keras) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno del paper CVPR 2018: una red multitarea que comparte representacion entre la estimacion de pose 2D y el reconocimiento de acciones. La parte de pose se entrena sobre MPII Human Pose (Andriluka et al., CVPR 2014) y la parte de accion se entrena y afina exclusivamente sobre Penn Action (Zhang, Zhu y Derpanis, ICCV 2013). La entrada es un clip de 16 fotogramas y la salida incluye mapas de calor de pose y probabilidades sobre las 15 clases de accion de Penn Action.

El checkpoint corresponde al release v0.3 del repositorio oficial (`weights_AR_merge_ep074_26-10-17`). El espejo anade un `config.json` con las etiquetas de accion, un cargador `deephar_hub.py` que reconstruye la red con el codigo `cvpr18` y asigna cada tensor por nombre y forma, y un banner de demostracion. Se verifico que el MD5 coincide con el del script de evaluacion de los autores, que el round trip a safetensors es bit-exacto y que la carga estricta en TensorFlow 2.15 con forward en CPU funciona, rechazando tensores ausentes o con forma incorrecta.

## Capacidades

- Reconocimiento de acciones en video sobre 15 clases de Penn Action a partir de clips de 16 fotogramas.
- Estimacion de pose 2D (mapas de calor de articulaciones) de forma conjunta con la accion.
- Clasificacion de video corto con caja de persona proporcionada (protocolo con GT box).
- Inferencia en CPU viable (verificado en TensorFlow 2.15 con forward en CPU).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto: es un modelo puramente visual.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Analisis de ejercicio y deporte: clasificar acciones de Penn Action (por ejemplo, sentadillas, tenis, levantamiento de pesas) en clips cortos y obtener la pose 2D asociada para analisis biomecanico basico.
- Prototipado de reconocimiento de acciones: usar el modelo como linea base ligera (12,91M parametros) antes de invertir en modelos de video mas grandes.
- Validacion de pipelines de video: comprobar la integridad de un pipeline de preprocesado (extraccion de 16 fotogramas, normalizacion, caja de persona) con un modelo reproducible y de licencia permisiva.
- Docencia e investigacion: reproducir el experimento del paper CVPR 2018 con pesos verificados bit a bit y un cargador que evita problemas de compatibilidad de Keras.
- Anotacion asistida: preetiquetar clips de video con accion y pose para revision humana en conjuntos de datos pequenos.
- Demostraciones en CPU: desplegar una demo de clasificacion de acciones sin GPU, gracias a su tamano reducido y a la verificacion de forward en CPU.
- Comparativa de metodos: servir como referencia multitarea frente a modelos unimodales de accion o de pose en experimentos controlados.

## Benchmarks y rendimiento

| Comprobacion | Clips | Precision |
|:-:|:-:|:-:|
| Este espejo, test de Penn Action, 1 clip por video, GT box, sin flip | 120 (semilla fija, las 15 clases) | 98,3% |
| Misma red, sin entrenar (control negativo) | 120 | 5,0% |

Medido en CPU como comprobacion funcional de los pesos espejados; es un subconjunto, no el protocolo completo multi-clip del paper (`penn_pred_bboxes_16f.json` contiene las cajas de ese protocolo). No se han publicado en la informacion disponible resultados completos de benchmarks del paper (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,91M parametros en float32 el modelo ocupa aproximadamente 50 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: TensorFlow 2.15 con el codigo `cvpr18` de DeepHAR y el cargador `deephar_hub.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput estimados: no disponibles de forma numerica; la model card solo confirma un forward en CPU funcional.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepHAR-PennAction-Action-Pose (este) | 12,91M | 16 fotogramas | Pose 2D + accion (15 clases) | MIT | Hugging Face + GitHub |
| DeepHAR original (release v0.3) | 12,91M | 16 fotogramas | Pose 2D + accion | MIT | GitHub (h5) |
| Otros modelos de accion en video de gran tamano (p. ej. basados en transformers de video) | cientos de millones a miles de millones | clips variables | Accion / video | variable | variable |

No se dispone en la informacion proporcionada de resultados comparativos numericos con alternativas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Entrenado para la parte de accion exclusivamente sobre Penn Action (15 clases); no generaliza a acciones fuera de ese vocabulario.
- Requiere una caja de persona (GT box en la evaluacion); el rendimiento con deteccion automatica de persona no esta documentado.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de DeepHAR.
- Compatibilidad fragil: Keras 2.2+ no carga directamente los ficheros Keras 2.0/2.1; es necesario usar el cargador y el codigo `cvpr18` con TensorFlow 2.15 y `numpy<2`.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas fuera de la distribucion de Penn Action; no hay datos de calibracion publicados.
- Restricciones de datos: MPII Human Pose tiene anotaciones bajo licencia Simplified BSD y las imagenes pertenecen a sus propietarios; Penn Action se publico sin licencia declarada para investigacion. Conviene revisar esos terminos antes de cualquier uso comercial, aunque los pesos sean MIT.
- Sin soporte de texto, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Sin variantes cuantizadas publicadas (GGUF, etc.); el despliegue se limita a TensorFlow/Keras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/DeepHAR-PennAction-Action-Pose
- Repositorio oficial DeepHAR: https://github.com/dluvizon/deephar
- Release v0.3: https://github.com/dluvizon/deephar/releases/tag/v0.3
- Paper CVPR 2018: https://arxiv.org/abs/1802.09232
- Licencia MIT de DeepHAR: https://github.com/dluvizon/deephar/blob/master/LICENSE.md
- Dataset Penn Action en Hugging Face: https://huggingface.co/datasets/dronefreak/Penn-Action
- MPII Human Pose: http://human-pose.mpi-inf.mpg.de
