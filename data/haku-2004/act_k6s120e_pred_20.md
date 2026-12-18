# Haku-2004/act_k6s120e_pred_20

## Resumen
`Haku-2004/act_k6s120e_pred_20` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice fragmentos cortos de acciones (action chunks), lo que reduce el error de composición acumulado y suele mejorar las tasas de éxito en tareas manipulativas aprendidas de datos de teleoperación. Lo publica el usuario Haku-2004 en Hugging Face dentro del ecosistema LeRobot.

El modelo se ha entrenado y subido con LeRobot, la librería de robótica de Hugging Face, sobre el dataset `Haku-2004/k6_4seg`. Tiene 51.672.714 parámetros totales, un tamaño de repositorio de 0,2 GB y licencia Apache 2.0. Su relevancia ahora es práctica: permite reproducir un pipeline completo de entrenamiento y evaluación de políticas robóticas con comandos de LeRobot, sin depender de infraestructura propietaria.

Se trata de un modelo especializado en control robótico, no de un modelo de lenguaje general: no tiene capacidades de generación de texto, visión conversacional ni tool calling. Su utilidad se limita a la tarea concreta para la que fue entrenado y al robot o entorno asociado al dataset.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación que predice chunks de acciones |
| Parametros totales | 51.672.714 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que combina un codificador visual, un transformer que fusiona observaciones y estado, y una cabeza de predicción que emite un chunk de acciones de longitud fija en lugar de una sola acción. El modelo se entrena con datos de teleoperación, típicamente pares de observaciones (imágenes y estado del robot) y acciones demostradas, y se evalúa ejecutando la política sobre el robot real o en simulación.

En esta ficha concreta, el entrenamiento se realizó con LeRobot sobre el dataset `Haku-2004/k6_4seg`, con el tipo de política `act`. No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición exacta del dataset, el robot objetivo ni si se aplicaron técnicas adicionales como aumento de datos o regularización específica. El nombre del repositorio (`k6s120e_pred_20`) sugiere una configuración concreta de episodios y pasos de predicción, pero no se documenta en la model card.

## Capacidades
- Control robótico por imitación: predice chunks de acciones a partir de observaciones visuales y de estado.
- Ejecución de políticas entrenadas con LeRobot mediante `lerobot-record`.
- Aprendizaje a partir de datasets de teleoperación en formato LeRobot.
- Integración con el pipeline de entrenamiento de LeRobot (`lerobot-train`).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas ni visión conversacional.
- No dispone de tool calling, function calling ni capacidades de agentes multi-paso.
- No dispone de capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso
- Manipulación robótica aprendida por imitación: el modelo ejecuta tareas como recoger, colocar o empujar objetos a partir de demostraciones teleoperadas, aprovechando la predicción por chunks para reducir el error acumulado.
- Evaluación reproducible de políticas: con `lerobot-record` y `--policy.path` apuntando a este checkpoint se pueden grabar episodios de evaluación sobre un robot SO-100 follower y medir la tasa de éxito.
- Prototipado de pipelines de aprendizaje por imitación: sirve como referencia para validar el flujo completo de LeRobot (dataset, entrenamiento, checkpoint, evaluación) antes de escalar a tareas propias.
- Investigación en robótica de bajo coste: al estar entrenado sobre un dataset pequeño (`k6_4seg`) y con 51,7 M de parámetros, es adecuado para experimentos académicos con robots de bajo presupuesto.
- Base para fine-tuning en tareas relacionadas: el checkpoint puede reentrenarse con `lerobot-train` sobre nuevos datasets del mismo robot o de tareas similares.
- Comparación de métodos de imitación: permite contrastar ACT frente a otras políticas disponibles en LeRobot (diffusion policy, etc.) sobre el mismo dataset y entorno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, la inferencia en precisión completa debería caber holgadamente en GPUs de consumo, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) y, por extensión, el ecosistema Hugging Face. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de este checkpoint ni de comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría dentro de LeRobot se pueden considerar otras políticas de imitación (por ejemplo, diffusion policy), pero no hay métricas comparativas disponibles en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haku-2004/act_k6s120e_pred_20 | 51.672.714 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | variable | Hugging Face |
| Diffusion policy en LeRobot | no disponible | no disponible | no disponible | variable | Hugging Face |

## Limitaciones y advertencias
- Modelo especializado en una tarea y un dataset concretos (`Haku-2004/k6_4seg`); no generaliza a otros robots o entornos sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- No se documentan sesgos, pero al aprender de teleoperación hereda las limitaciones y sesgos de las demostraciones.
- Riesgo de fallo por distribución fuera del dataset de entrenamiento; no hay datos de robustez.
- La model card no detalla el robot objetivo, la frecuencia de control ni la longitud del chunk de acciones, lo que dificulta reproducir la evaluación.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el uso en producción exige validar el comportamiento en el entorno real.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Haku-2004/act_k6s120e_pred_20
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: Haku-2004/k6_4seg (referenciado en la model card)
