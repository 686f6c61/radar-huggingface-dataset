# Juro2008/act_jenga_parallel_50

## Resumen

`Juro2008/act_jenga_parallel_50` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. Lo publica el usuario Juro2008 en Hugging Face Hub utilizando la librería LeRobot de Hugging Face, y está entrenado sobre el dataset `Juro2008/so101_jenga_parallel`, presumiblemente con datos de teleoperación de un robot SO-101 en una tarea de manipulación tipo Jenga en configuración paralela.

El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y facilita el control continuo en tareas de manipulación. Cuenta con 51.668.614 parámetros en pesos safetensors y un tamaño de repositorio de 0,2 GB, lo que lo hace ligero y desplegable en hardware modesto.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de un pipeline completo de imitación robótica con LeRobot, útil para quienes quieran clonar el flujo de entrenamiento, evaluar políticas ACT en robots de bajo coste (SO-100/SO-101) o reutilizar el checkpoint como base para fine-tuning en tareas de ensamblaje y apilamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo opera sobre observaciones y horizonte de chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de predicción por chunks: en lugar de emitir una acción por paso, el modelo genera una secuencia corta de acciones futuras a partir de la observación actual (imágenes de cámara y estado de las articulaciones). Esto mitiga el problema de la acumulación de errores en tareas de manipulación de precisión, como apilar o insertar piezas.

El entrenamiento se realiza con datos de teleoperación recogidos en el dataset `Juro2008/so101_jenga_parallel`, que según la nomenclatura corresponde a un robot SO-101 ejecutando una tarea de Jenga en configuración paralela. La model card no detalla el número de episodios, la composición del dataset ni si hubo etapas de refinamiento posteriores. El entrenamiento se ha llevado a cabo con LeRobot mediante el comando `lerobot-train` con `--policy.type=act`.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Control de robots de la familia SO-100/SO-101 (brazos de bajo coste).
- Inferencia en tiempo real mediante `lerobot-record`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No dispone de capacidades de generación de texto, visión general, código ni razonamiento simbólico.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Manipulación de piezas tipo Jenga: el checkpoint puede ejecutar la política entrenada para apilar o extraer bloques en un entorno controlado con el robot SO-101, aprovechando la predicción por chunks para mantener estabilidad en contactos.
- Base para fine-tuning en tareas de ensamblaje: al ser un ACT preentrenado sobre una tarea de precisión, sirve como inicialización para nuevas tareas de inserción o apilado con pocos episodios adicionales.
- Evaluación reproducible de pipelines LeRobot: permite reproducir el flujo `lerobot-train` y `lerobot-record` con un checkpoint público y verificar la infraestructura antes de entrenar políticas propias.
- Benchmark interno de políticas de imitación: útil como referencia para comparar variantes de ACT, cambios de backbone o aumentos de datos en el mismo robot y tarea.
- Docencia e investigación en robótica de bajo coste: sirve para ilustrar el ciclo completo teleoperación-dataset-entrenamiento-despliegue con hardware asequible (SO-101).
- Prototipado de control en laboratorio: para validar sensores, cámaras y calibración del robot antes de invertir en datasets mayores.
- Automatización de tareas repetitivas de laboratorio con piezas pequeñas: la política puede ejecutar ciclos de manipulación supervisada mientras se recogen métricas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en safetensors; con activaciones y buffers de imagen, la inferencia cabe holgadamente en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 6 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia de baja frecuencia.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-eval`), con soporte de inferencia en CUDA o CPU; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_parallel_50 | 51.668.614 | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no aplica | éxito reportado en tareas de manipulación del paper | no disponible en la información | Paper y código de referencia |
| Políticas LeRobot ACT genéricas | variable | no aplica | dependiente del dataset | apache-2.0 en la mayoría | Hugging Face Hub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (Jenga paralelo con SO-101); no generaliza a otras tareas sin fine-tuning.
- No se han publicado métricas de éxito, por lo que el rendimiento real en el robot es desconocido.
- Depende de la calibración del robot, la iluminación y la configuración de cámaras del dataset original; cambios en el entorno pueden degradar el comportamiento.
- No es un modelo de lenguaje: no procesa texto ni instrucciones en lenguaje natural.
- Riesgo de alucinación en el sentido de acciones no válidas fuera de la distribución de entrenamiento; conviene supervisión humana.
- La licencia apache-2.0 permite uso comercial, pero el dataset de entrenamiento puede tener condiciones propias no detalladas en la model card.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se especifica el número de episodios del dataset ni la duración del entrenamiento, lo que dificulta evaluar la robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_50
- Dataset: https://huggingface.co/datasets/Juro2008/so101_jenga_parallel
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
