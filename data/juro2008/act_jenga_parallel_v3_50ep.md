# Juro2008/act_jenga_parallel_v3_50ep

## Resumen

`Juro2008/act_jenga_parallel_v3_50ep` es una política de imitación basada en Action Chunking with Transformers (ACT), el método presentado en el artículo arXiv:2304.13705 y entrenado con la librería LeRobot de Hugging Face. El modelo predice bloques de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación robótica de horizonte corto y medio. Está entrenado sobre el dataset `Juro2008/jenga_parallel_v3`, orientado a una tarea de manipulación tipo Jenga con configuración paralela.

El checkpoint tiene 51.668.614 parámetros y ocupa 0,2 GB en el repositorio, con pesos en formato safetensors. Se publica bajo licencia Apache 2.0 y está pensado para ejecutarse con el pipeline de robótica de LeRobot, tanto en entrenamiento desde cero como en evaluación mediante el robot de referencia `so100_follower`. Es relevante ahora porque LeRobot se ha consolidado como el stack abierto de referencia para políticas de imitación en robótica, y este tipo de checkpoints permite reproducir experimentos de manipulación con hardware de bajo coste.

No se dispone de información sobre idiomas soportados ni de resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador visual, un transformer y un decodificador que genera un bloque de acciones futuras en cada paso de inferencia. El artículo original (arXiv:2304.13705) describe el entrenamiento sobre datos de teleoperación y reporta tasas de éxito altas en tareas de manipulación fina, como la inserción de piezas, gracias a la predicción de chunks que mitiga el error compounding típico de las políticas paso a paso.

En este caso concreto, el modelo se ha entrenado con LeRobot sobre el dataset `Juro2008/jenga_parallel_v3`, con un nombre de checkpoint que indica 50 épocas (`50ep`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable en este tipo de política) ni innovaciones técnicas adicionales más allá de las propias de ACT.

## Capacidades

- Predicción de bloques de acciones (action chunks) para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el stack LeRobot (`lerobot-train` y `lerobot-record`).
- Ejecución en robots de referencia como `so100_follower`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión generalista.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingües.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Manipulación de bloques tipo Jenga en laboratorio: el modelo predice chunks de acciones para apilar o extraer piezas, reduciendo el error acumulado frente a políticas paso a paso.
- Reproducción de experimentos de imitación con LeRobot: sirve como checkpoint de referencia para comparar configuraciones de entrenamiento (número de épocas, dataset, hiperparámetros) en el mismo pipeline.
- Evaluación en robot de bajo coste `so100_follower`: permite validar políticas ACT en hardware accesible mediante `lerobot-record` con `--policy.path` apuntando a este checkpoint.
- Base para fine-tuning en tareas de manipulación paralela: al estar entrenado sobre `jenga_parallel_v3`, puede servir como inicialización para variantes de la misma tarea con nuevos datos.
- Docencia y formación en robótica de imitación: ejemplo reproducible de un pipeline completo LeRobot (dataset, entrenamiento, evaluación) con licencia permisiva.
- Integración en pipelines de investigación de aprendizaje por imitación: punto de partida para comparar ACT frente a otras políticas disponibles en LeRobot.
- Prototipado de control de precisión en entornos controlados: útil para medir latencia y throughput de inferencia en GPU consumer antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos en safetensors, el checkpoint ocupa 0,2 GB en disco, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible; el autor no especifica GPU de referencia. El comando de entrenamiento de LeRobot usa `--policy.device=cuda`.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño reducido del modelo (0,2 GB de pesos), aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_parallel_v3_50ep | 51,7 M | no disponible | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Otros checkpoints ACT en LeRobot | no disponible | no disponible | no disponible | variable | Hugging Face |
| Políticas de imitación alternativas en LeRobot (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo está especializado en una tarea concreta (Jenga paralelo) y no generaliza a otras tareas de manipulación sin fine-tuning.
- Riesgo de alucinación: no aplicable en el sentido de generación de texto; el riesgo relevante es el fallo de la política ante distribuciones de estado no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación; el nombre indica 50 épocas, pero no se documenta la tasa de éxito ni el protocolo de evaluación; el despliegue requiere el stack LeRobot y un robot compatible (por ejemplo, `so100_follower`).

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_v3_50ep
- Dataset: https://huggingface.co/datasets/Juro2008/jenga_parallel_v3
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
