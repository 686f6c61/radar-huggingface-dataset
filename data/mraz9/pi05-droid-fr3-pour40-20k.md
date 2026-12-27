# Mraz9/pi05-droid-fr3-pour40-20k

## Resumen

Checkpoint de inferencia derivado de π0.5 DROID, el modelo de vision-language-action (VLA) de Physical Intelligence para manipulacion robotica. Mraz9 ha realizado un fine-tuning completo sobre el checkpoint `pi05_droid` para una tarea concreta: agarrar una tetera, levantarla, acercarla a una taza e inclinarla para verter agua, en un brazo Franka FR3 con camara externa y camara de muneca.

El modelo combina observaciones visuales (224x224 RGB), posicion articular en radianes y estado del gripper, y predice chunks de 16x8 acciones a 15 Hz. El entrenamiento uso 40 demostraciones grabadas en ocho configuraciones iniciales, batch global de 32, 20.000 pasos de optimizacion y decaimiento EMA de 0,99, siguiendo la receta OpenPI DROID.

Es relevante como ejemplo reproducible de fine-tuning de un VLA de ~3.350 millones de parametros para una tarea industrial de manipulacion diestra. No obstante, la model card advierte de que el rendimiento en bucle cerrado sobre hardware y la transferencia real de liquido no se han establecido: solo hay una comprobacion de inferencia en CPU sobre una observacion grabada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, derivado de un backbone tipo Gemma) |
| Parametros totales | 3.353.433.872 valores en el arbol EMA de pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (observaciones por paso: imagen externa, imagen de muneca, 7 articulaciones, gripper) |
| Tipos de cuantizacion | no disponible (la carga en OpenPI castea a BF16 para inferencia en JAX) |
| Idiomas soportados | en |
| Licencia | no disponible en el repo; los pesos derivados de Gemma estan sujetos a los Gemma Terms of Use (seccion 3.2) |
| Formato de pesos | JAX Orbax/OCDBT (`params/`), con `assets/droid/norm_stats.json` y `fr3_policy.json` |

## Arquitectura y entrenamiento

El modelo es un VLA del linaje π0.5 de Physical Intelligence, adaptado mediante fine-tuning completo del checkpoint `pi05_droid` preentrenado con el dataset DROID. El prompt de entrenamiento fue "Pour water from the teapot into the cup." La entrada combina `observation/exterior_image_1_left`, `observation/wrist_image_left`, `observation/joint_position` (siete angulos en radianes) y `observation/gripper_position` (registro dividido por 255), con imagenes RGB uint8 redimensionadas con relleno a 224x224.

La salida es un chunk de 16x8 acciones a 15 Hz. Los siete primeros valores son el offset de consigna articular `(q_target[t+1] - q_measured[t]) / 0.2`; el ultimo es el registro objetivo del gripper dividido por 255. Se usaron las estadisticas de normalizacion originales de DROID. El dataset de fine-tuning consta de 40 demostraciones FR3 en ocho layouts iniciales; no se indica el numero de tokens ni si hubo RLHF/DPO, y la model card no describe innovaciones tecnicas adicionales del checkpoint.

## Capacidades

- Control de manipulacion robotica: genera trayectorias articulares de 7 grados de libertad mas gripper en chunks de 16 pasos a 15 Hz.
- Fusion multimodal: procesa imagen externa e imagen de muneca junto con estado propioceptivo (articulaciones y gripper).
- Condicionamiento por prompt textual en ingles ("Pour water from the teapot into the cup.").
- Prediccion de offsets relativos de consigna articular, apta para bucles de control con correccion incremental.
- Fine-tuning especifico para la tarea de verter con tetera en Franka FR3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general ni audio.
- Soporte multilingue no disponible (solo en).

## Casos de uso

- Reproduccion de la tarea de vertido en laboratorio: cargar el checkpoint con `create_trained_policy` de OpenPI y ejecutar el bucle de inferencia sobre observaciones reales de un FR3 con las mismas camaras.
- Banchmarking interno de fine-tuning VLA: usar este checkpoint como linea base de 20.000 pasos EMA para comparar recetas de ajuste sobre el mismo dataset DROID.
- Prototipado de politicas de manipulacion diestra: servir como punto de partida para tareas de agarre, elevacion e inclinacion con un solo brazo de 7 DoF.
- Investigacion en imitation learning: analizar el comportamiento de offsets articulares frente a consignas absolutas y el efecto de la acumulacion de error.
- Evaluacion de pipelines de inferencia en JAX/Orbax: validar carga, casteo a BF16 y latencia sobre hardware CPU o GPU antes de desplegar en robot.
- Generacion de datos sinteticos o de replay offline: usar los chunks de accion predichos para estudiar estabilidad y comparar con las demostraciones grabadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que una comprobacion de inferencia en CPU sobre una observacion grabada produjo un chunk de accion 16x8 finito, y que el rendimiento en bucle cerrado sobre hardware y la transferencia de liquido no se han establecido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~3.353 millones de parametros, el arbol en BF16 ocupa aproximadamente 6,7 GB, mas memoria para activaciones y buffers de JAX.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos ~8-12 GB de VRAM es candidata para BF16, aunque los requisitos reales de JAX/OpenPI no se documentan.
- Consumer GPU: probablemente cabe en GPU consumer con 12-16 GB o mas, aunque no hay datos confirmados de latencia ni de compatibilidad.
- Opciones de despliegue: el autor indica OpenPI (version especifica de entrenamiento) mas `huggingface_hub` para descargar el snapshot; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 15 Hz pero no se reporta tiempo de inferencia por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mraz9/pi05-droid-fr3-pour40-20k | 3.353.433.872 valores EMA | imagenes 224x224 + estado articular + prompt | Fine-tune tarea vertido FR3 | no disponible / Gemma Terms | HF, 0 descargas |
| π0.5 DROID (upstream, `gs://openpi-assets/checkpoints/pi05_droid`) | no disponible | observaciones DROID | Base VLA para DROID | terminos upstream | Assets de OpenPI |
| Otros checkpoints OpenPI DROID | no disponible | observaciones DROID | Tareas robotica general | segun upstream | Repositorio OpenPI |

## Limitaciones y advertencias

- Rendimiento en bucle cerrado sobre hardware no establecido; la transferencia de liquido no se ha verificado.
- La model card advierte de que sumar los offsets de consigna predichos a lo largo de una trayectoria puede acumular error de seguimiento.
- Dataset de entrenamiento muy reducido (40 demostraciones, 8 layouts iniciales): riesgo alto de sobreajuste a condiciones de iluminacion, camaras y configuracion concretas.
- El export omite estado del optimizador, checkpoints previos, videos de entrenamiento y logs de demostraciones, lo que limita la reproduccion completa.
- Licencia no disponible en el repo; los pesos derivados de Gemma estan sujetos a los Gemma Terms of Use, incluida la seccion 3.2 de restricciones de uso.
- Idioma soportado solo ingles; el prompt debe coincidir con el formato de entrenamiento.
- Requiere una version concreta de OpenPI y sus assets de tokenizer; no es un checkpoint autonomo con formatos GGUF o safetensors.
- Riesgo de alucinacion aplicable en el sentido de predicciones de accion no fisicamente validas; no hay datos de seguridad fisica ni de parada de emergencia.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/Mraz9/pi05-droid-fr3-pour40-20k
- OpenPI (repositorio): https://github.com/Physical-Intelligence/openpi
- OpenPI (version de entrenamiento): https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479
- Receta DROID de OpenPI: https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/training/config.py#L899-L918
- Cargador de politicas de OpenPI: https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/src/openpi/policies/policy_config.py
- Archivos de licencia y aviso citados en el repo: `LICENSE_OPENPI.txt`, `LICENSE_GEMMA.txt`, `Notice` (en el directorio descargado)
