# 3cda2225/record-ChangeSize02_act_policy

## Resumen

`record-ChangeSize02_act_policy` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario 3cda2225 en Hugging Face y entrenada con la librería LeRobot. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica que mejora la estabilidad y la tasa de éxito en tareas de manipulación aprendidas a partir de datos de teleoperación.

Se trata de un checkpoint de aproximadamente 51,7 millones de parámetros almacenado en formato safetensors (0,2 GB de repositorio), asociado al dataset `3cda2225/record-ChangeSize02` y pensado para ejecutarse sobre brazos robóticos tipo SO-100 follower mediante los comandos `lerobot-train` y `lerobot-record`. Su relevancia es acotada: no es un modelo de lenguaje generalista, sino un artefacto de investigación reproducible para experimentos de aprendizaje por imitación con LeRobot.

La ficha se basa únicamente en los metadatos del Hub y en la model card; no se dispone de información detallada sobre hiperparámetros, composición del dataset ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ACT opera sobre ventanas de observaciones e historial de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | 3cda2225/record-ChangeSize02 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un backbone de visión (codificador de imágenes de las observaciones) con un transformer que actúa como decodificador de acciones, y un estilo de entrenamiento condicionado tipo CVAE con una variable latente que captura la variabilidad de las demostraciones. En lugar de predecir una única acción por paso, el modelo genera un chunk de K acciones futuras, lo que reduce el error de compounding y suaviza la ejecución en el robot.

El entrenamiento se realiza con LeRobot a partir de episodios teleoperados del dataset `record-ChangeSize02`, que por el nombre sugiere una tarea de cambio de tamaño de objeto, aunque la composición exacta (número de episodios, frecuencia de control, número de tokens o pasos de entrenamiento) no está disponible en la información proporcionada. No se documenta el uso de RLHF, DPO ni refuerzo; el paradigma es puramente supervisado sobre demostraciones.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Ejecución sobre robots SO-100 follower según los comandos de ejemplo de la model card.
- Soporte de entrenamiento en CUDA (`--policy.device=cuda`) y registro opcional en Weights & Biases.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni capacidades multilingües.

## Casos de uso

- Manipulación robótica de laboratorio: ejecutar la política sobre un brazo SO-100 follower para reproducir la tarea de cambio de tamaño aprendida del dataset `record-ChangeSize02`, usando `lerobot-record` con `--policy.path` apuntando a este checkpoint.
- Reproducción de experimentos de investigación: servir como referencia para comparar variantes de ACT entrenadas con distintos datasets o hiperparámetros dentro de LeRobot.
- Evaluación de políticas de imitación: recoger episodios de evaluación con el prefijo `eval_` en el repo del dataset para medir tasa de éxito de forma sistemática.
- Punto de partida para fine-tuning: reentrenar o adaptar la política a una tarea cercana cambiando `--dataset.repo_id` y manteniendo `--policy.type=act`.
- Integración en pipelines de robótica educativa: desplegar el checkpoint en entornos docentes con LeRobot para ilustrar el ciclo completo teleoperación-entrenamiento-evaluación.
- Base para comparativas de arquitecturas: contrastar ACT con políticas basadas en difusión o en transformers de acción dentro del mismo framework y el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en fp32 el peso ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU para evaluación puntual.
- GPU recomendadas: no se especifican; la model card emplea `--policy.device=cuda` para entrenamiento, lo que sugiere una GPU NVIDIA con CUDA. Para entrenamiento se recomienda al menos una RTX 3090/4090 o una A100/H100 si se escala el dataset o el batch.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con más de 4 GB de VRAM para inferencia; el cuello de botella real es el codificador visual y el tamaño del batch.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación, `lerobot-train` para entrenamiento); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| record-ChangeSize02_act_policy (ACT) | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face / LeRobot |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | no disponible | variable (habitualmente apache-2.0) | Hugging Face / LeRobot |
| Políticas de difusión para robótica en LeRobot | variable | no aplica | no disponible | variable | Hugging Face / LeRobot |
| Políticas tipo VLA (vision-language-action) | cientos de millones a miles de millones | variable | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para una tarea y un robot concretos (SO-100 follower y dataset `record-ChangeSize02`); no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts textuales ni razonamiento simbólico.
- Riesgo de sobreajuste al dataset de teleoperación; la tasa de éxito fuera de la distribución de entrenamiento no está documentada.
- Sin información sobre sesgos, pero al depender de demostraciones humanas hereda los sesgos de la teleoperación (velocidades, trayectorias, condiciones de iluminación).
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del dataset asociado y de los componentes de LeRobot.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan requisitos de seguridad física para la ejecución en un robot real; debe supervisarse en entornos de laboratorio.

## Enlaces

- Hugging Face: https://huggingface.co/3cda2225/record-ChangeSize02_act_policy
- Dataset asociado: https://huggingface.co/datasets/3cda2225/record-ChangeSize02
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
