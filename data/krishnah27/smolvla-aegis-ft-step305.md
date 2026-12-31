# krishnah27/smolvla-aegis-ft-step305

## Resumen

SmolVLA Aegis FT step 305 es un checkpoint intermedio de un modelo de vision-language-action (VLA) basado en SmolVLA, publicado por el usuario krishnah27 en Hugging Face bajo la librería LeRobot. El modelo se ha entrenado sobre el dataset LIBERO de robótica y combina un backbone de visión-lenguaje con una cabeza de política de acciones para control robótico. Su relevancia no es de producción, sino de investigación: se distribuye explícitamente como un checkpoint de estudio para analizar cómo evoluciona la política a lo largo del entrenamiento.

El checkpoint corresponde al paso 305 de un entrenamiento con batch efectivo de 64, pico de memoria GPU de 4455 MB y 1962 segundos acumulados de entrenamiento. El autor advierte que existen versiones posteriores (en concreto, un checkpoint en el paso 10607) que son las adecuadas para ejecutar la política, y que este paso 305 no debe usarse para inferencia productiva.

Con 450.046.176 parámetros en pesos completos y un repositorio de 0,9 GB, el modelo es relativamente pequeño para un VLA, lo que permite entrenamiento e inferencia en GPUs de gama alta de consumo. No se ha publicado ninguna tasa de éxito ni validación en robot real, por lo que sus capacidades funcionales reales deben tratarse como no verificadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), basada en transformer con cabeza de política |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | lerobot/libero |
| Paso de entrenamiento | 305 |
| Batch efectivo | 64 |
| Pico de memoria GPU en entrenamiento | 4455 MB |
| Tiempo de entrenamiento acumulado | 1962 s |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, un pipeline de visión-lenguaje-acción integrado en LeRobot. Combina un módulo de percepción visual y comprensión de instrucciones lingüísticas con una cabeza de política que produce acciones motoras, entrenado de forma end-to-end sobre trayectorias del benchmark LIBERO. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

Los parámetros de entrenamiento registrados son: batch efectivo de 64, 305 pasos completados, 1962 segundos de tiempo de entrenamiento y un pico de memoria GPU de 4455 MB. Las últimas pérdidas registradas son 0.285, 0.219, 0.232, 0.400 y 0.691, valores que el autor considera solo indicativos del proceso de optimización y no como medida de calidad de la política. El autor añade que el entrenamiento se realizó con una sola semilla y nunca se probó en un robot real.

## Capacidades

- Control robótico de visión-acción (VLA) para tareas del benchmark LIBERO.
- Percepción visual asociada a instrucciones en lenguaje natural.
- Generación de acciones motóricas a partir de observaciones.
- No se documentan capacidades de generación de texto, razonamiento general, matemáticas, código ni multilingüismo.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta ningún modo especial (thinking, visión general, audio) más allá del pipeline robótico.
- El checkpoint es intermedio: no tiene tasa de éxito publicada ni validación funcional.

## Casos de uso

- Estudio de la dinámica de entrenamiento de políticas VLA: este checkpoint permite analizar cómo evolucionan las pérdidas y la calidad de las acciones en los primeros cientos de pasos de entrenamiento, comparándolo con checkpoints posteriores como el paso 10607 del mismo autor.
- Reproducción de experimentos con el dataset LIBERO: sirve como punto de partida para replicar entrenamientos o como baseline intermedio en comparaciones de convergencia.
- Análisis de sensibilidad de la política a la variación de pérdidas: las últimas pérdidas registradas (0.285 a 0.691) permiten estudiar la relación entre la pérdida y el comportamiento posterior de la política.
- Desarrollo de pipelines con LeRobot: permite validar la carga de safetensors, el formato de salida de acciones y la integración con el framework LeRobot antes de pasar a un checkpoint final.
- Evaluación de requisitos de hardware: con 450M parámetros y 4455 MB de pico en entrenamiento, el checkpoint sirve para medir latencias de inferencia en GPUs de consumo antes de desplegar el checkpoint final.
- Investigación comparativa de checkpoints: permite contrastar arquitecturas y trayectorias de entrenamiento con otros modelos SmolVLA o VLA de la misma familia en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay tasa de éxito publicada para este checkpoint, que una pérdida baja no demuestra que una política de robot funcione, y que el entrenamiento se realizó con una sola semilla y sin pruebas en robot real.

## Requisitos de hardware

- Pesis en formato safetensors: 0,9 GB en disco.
- Memoria de entrenamiento: 4455 MB de pico por configurar batch efectivo 64, lo que sugiere un requisito de entrenamiento moderado.
- VRAM de inferencia estimada: no disponible; por el tamaño de parámetros (450M) se espera inferior a 2-3 GB en precisión de entrenamiento, aunque no existe dato publicado.
- GPU recomendadas: no disponible; por tamaño de modelo cabe en GPUs de consumo (RTX 4090, 3090, 4080), aunque no se ha verificado.
- Opciones de despliegue: LeRobot es la librería declarada; no se describen opciones alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| krishnah27/smolvla-aegis-ft-step305 | 450.046.176 | no disponible | sin tasa de éxito publicada | no disponible | Hugging Face |
| krishnah27/smolvla-aegis-ft-step10607-full | no disponible | no disponible | no disponible | no disponible | Hugging Face (recomendado por el autor para inferencia) |
| Otros SmolVLA/VLA para LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos comparables de la misma categoría, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay tasa de éxito ni evaluación funcional del checkpoint; el autor declara que la pérdida baja no demuestra que la política funcione.
- Entrenado con una sola semilla y nunca probado en un robot real.
- El propio autor desaconseja usarlo para ejecutar políticas: recomienda usar smolvla-aegis-ft-step10607-full en su lugar.
- Licencia no disponible: implica que no hay garantías legales explícitas para uso comercial o redistribución.
- No se documentan idiomas soportados, longitud de contexto ni tipos de cuantización disponibles.
- No hay datos de sesgos ni sobre el origen y composición del dataset de entrenamiento más allá de la referencia a lerobot/libero.
- Es un checkpoint intermedio, con solo 305 pasos completados, lo que limita su utilidad como política final.

## Enlaces

- Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft-step305
- Checkpoint final recomendado por el autor: https://huggingface.co/krishnah27/smolvla-aegis-ft-step10607-full
- Dataset de entrenamiento: lerobot/libero (disponible en Hugging Face bajo el identificador del dataset)
- Librería LeRobot: https://github.com/huggingface/lerobot
