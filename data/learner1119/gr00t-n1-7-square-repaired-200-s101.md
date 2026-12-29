# learner1119/gr00t-n1.7-square-repaired-200-s101

## Resumen

`learner1119/gr00t-n1.7-square-repaired-200-s101` es un checkpoint de investigación publicado por el usuario `learner1119` en Hugging Face. Se trata de un fine-tuning del modelo base `nvidia/GR00T-N1.7-3B` (3.000 millones de parámetros) sobre la tarea Square de robomimic, una tarea de manipulación robótica de un solo brazo en simulación que consiste en insertar un cuadrado en un receptáculo.

El ajuste emplea 200 demostraciones generadas mediante código de recolección "repaired" (corregido), sin ruido añadido, con dos cámaras (outside y wrist), pose de la mano y apertura de dedos como estado, la etiqueta de embodiment `LIBERO_PANDA`, horizonte de 16 acciones a 20 Hz, batch 64 y tasa de aprendizaje 1e-4. El modelo está destinado a evaluación experimental de políticas de imitación en entornos tipo robomimic.

Su relevancia es limitada fuera del ámbito de experimentación: el repositorio no incluye licencia, idiomas, pipeline declarados, descargas ni likes, y la model card únicamente documenta la configuración de entrenamiento. Es un artefacto de uso interno o académico, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de `nvidia/GR00T-N1.7-3B` (modelo base de NVIDIA para robótica; el detalle arquitectónico no está documentado en la model card) |
| Parametros totales | 3B (según el nombre del modelo base `GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el checkpoint opera con horizonte de 16 acciones a 20 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a políticas robóticas, no a texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El checkpoint parte de `nvidia/GR00T-N1.7-3B`, un modelo base de NVIDIA diseñado para control robótico que, según el nombre del repositorio, tiene 3.000 millones de parámetros. La model card disponible no detalla la arquitectura interna (tipo de transformer, mecanismo de atención o encoders de visión/estado), por lo que no es posible confirmar más allá de su procedencia.

El entrenamiento consistió en un fine-tuning supervisado sobre la tarea robomimic Square (brazo único en simulación) con 200 demostraciones generadas por código de recolección corregido y sin perturbación ruidosa. Las entradas incluyen dos vistas de cámara (outside y wrist), pose de la mano y apertura de dedos del estado, con etiqueta de embodiment `LIBERO_PANDA`. La salida predice 16 acciones a 20 Hz. Hiperparámetros documentados: batch 64 y learning rate 1e-4. No se menciona el uso de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Predicción de acciones robóticas para manipulación de un solo brazo en simulación (tarea Square de robomimic).
- Consumo de observaciones multimodales: dos cámaras (outside y wrist), pose de la mano y apertura de dedos.
- Generación de secuencias de 16 acciones a 20 Hz condicionadas al estado.
- Compatibilidad declarada con la etiqueta de embodiment `LIBERO_PANDA`.
- No hay soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No hay capacidades multilingües documentadas.
- No se documenta modo de razonamiento ("thinking"), visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Evaluación de políticas de imitación en robomimic Square: el modelo reproduce acciones insertando el cuadrado en el receptáculo en simulación, útil para comparar recetas de recolección de datos (original frente a "repaired").
- Ablación de número de demostraciones: con 200 episodios sin ruido, sirve como punto de referencia frente a checkpoints entrenados con más datos o con ruido para medir impacto en tasa de éxito.
- Reproducción de experimentos de fine-tuning: los hiperparámetros documentados (batch 64, lr 1e-4, 16 acciones a 20 Hz) permiten replicar el pipeline sobre otros conjuntos de robomimic.
- Estudio de sensibilidad a los sensores de entrada: el uso conjunto de cámara outside, cámara wrist, pose de la mano y apertura de dedos permite analizar contribuciones de cada modalidad.
- Transferencia entre embodiments: al fijar la etiqueta `LIBERO_PANDA`, el checkpoint sirve de base para experimentar con la reutilización de políticas entre plataformas.
- Investigación sobre generación sintética de datos: la referencia a código de recolección "repaired" lo hace relevante para estudios de calidad de datos en demostraciones simuladas.
- Prototipado académico: como artefacto de laboratorio, permite reproducir curvas de aprendizaje sin necesidad de reentrenar el modelo base de 3B desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, un modelo de 3B en precisión FP16 requiere del orden de 6 GB solo para pesos, y más para activaciones y búferes de inferencia.
- GPU recomendadas: no especificadas; por tamaño, el modelo base de 3B es ejecutable en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB), aunque no hay confirmación en la model card.
- Cabida en GPU de consumo: probable para el modelo base de 3B, no verificado para este checkpoint.
- Opciones de despliegue: no disponibles (la model card no indica vLLM, llama.cpp, Ollama, TGI ni otro runtime).
- Latencia y throughput: no disponibles (solo se conoce el horizonte de 16 acciones a 20 Hz).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| learner1119/gr00t-n1.7-square-repaired-200-s101 | 3B (modelo base) | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | no disponible en esta búsqueda | no disponible en esta búsqueda | Hugging Face (modelo base del que deriva) |
| Políticas robomimic entrenadas desde cero | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de comparativas con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se especifica licencia, lo que impide confirmar condiciones de uso comercial y de redistribución. En la práctica, debe tratarse como artefacto sin garantías hasta que el autor aclare la licencia del modelo base (NVIDIA GR00T) y de este checkpoint.
- El modelo está entrenado exclusivamente para una tarea específica de simulación (robomimic Square, brazo único). Su comportamiento fuera de ese entorno no está documentado.
- La etiqueta de embodiment `LIBERO_PANDA` fija el modelo a esa convención; emplear otra plataforma o esquema de observaciones no está soportado.
- No hay datos de benchmarking ni de tasa de éxito, por lo que no puede afirmarse su calidad operativa.
- No se documenta ningún control sobre sesgos, robustez ante perturbaciones o ruido de observación; particularmente relevante dado que el entrenamiento se hizo sin ruido.
- Al tratarse de un modelo de robótica, no existe garantía de seguridad física si se trasladase a hardware real; debe usarse en simulación.
- La información del repositorio es mínima (0 descargas, 0 likes, pipeline no disponible), lo que reduce la fiabilidad de la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired-200-s101
- Modelo base citado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B (referencia por nombre; enlace no verificado en esta búsqueda)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
