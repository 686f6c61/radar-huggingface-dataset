# loic-mmt/ppo-from-scratch

## Resumen

`loic-mmt/ppo-from-scratch` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) para el entorno `LunarLander-v2` de Gymnasium. Lo publica el usuario de Hugging Face `loic-mmt` como implementación propia ("custom-implementation") en el contexto del curso de deep reinforcement learning (etiqueta `deep-rl-course`, proyecto `cleanRL` en los hiperparámetros). No es un modelo de lenguaje: el repositorio contiene los pesos entrenados de una política neuronal para control continuo en un entorno de simulación 2D.

El entrenamiento se ha realizado durante 100 000 pasos de entorno con 4 entornos en paralelo, `learning_rate` de 0,00025, `gamma` 0,99 y `gae_lambda` 0,95, con normalización de ventajas y clipping de la función de pérdida (clip_coef 0,2). El resultado declarado por el autor es una recompensa media de -117,13 ± 72,86 en `LunarLander-v2`, una cifra modesta para este entorno (la recompensa de referencia para considerar el problema resuelto suele situarse en torno a 200).

La relevancia de este tipo de repositorio es fundamentalmente educativa y reproducible: sirve como referencia de hiperparámetros y de estructura de entrenamiento PPO, no como componente desplegable en producción. No se proporciona licencia, idiomas ni formato de pesos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y función de valor para PPO (detalles de capas no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de control, observaciones de LunarLander-v2) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el tamano del repo es 0,0 GB) |

Hiperparámetros declarados en la model card:

| Hiperparametro | Valor |
|---|---|
| Entorno | LunarLander-v2 |
| Total timesteps | 100 000 |
| Learning rate | 0,00025 |
| Num envs | 4 |
| Num steps | 128 |
| Anneal lr | True |
| GAE | True (gamma 0,99, lambda 0,95) |
| Num minibatches | 4 |
| Update epochs | 4 |
| Norm adv | True |
| Clip coef | 0,2 |
| Clip vloss | True |
| Ent coef | 0,01 |
| VF coef | 0,5 |
| Max grad norm | 0,5 |
| Batch size | 512 |
| Minibatch size | 128 |
| Seed | 1 |
| CUDA | True |

## Arquitectura y entrenamiento

Se trata de un agente PPO con implementación propia, según las etiquetas del repositorio, y con hiperparámetros compatibles con un flujo tipo CleanRL (los campos `wandb_project_name: cleanRL` y `wandb_entity` aparecen en la configuración). El entrenamiento usa 4 entornos paralelos, rollouts de 128 pasos, 4 minibatches y 4 épocas de actualización por rollout, con ventajas normalizadas (`norm_adv`), clipping de la política (`clip_coef` 0,2) y clipping de la pérdida de valor (`clip_vloss`). Se activa el annealing del learning rate y GAE con `gamma` 0,99 y `gae_lambda` 0,95. La ejecución se realizó con `torch_deterministic: True` y semilla 1.

No se detalla la composición de la red neuronal (número de capas, tamaños ocultos, funciones de activación), ni si el entrenamiento usó observaciones normalizadas, recompensas conformadas o técnicas auxiliares adicionales. Tampoco se especifica el número de ejecuciones o la varianza entre semillas más allá de la desviación declarada junto a la recompensa media. No hay información sobre RLHF, DPO ni otros métodos de ajuste (no aplican a un agente de refuerzo de este tipo).

## Capacidades

- Control de política continua en el entorno `LunarLander-v2` de Gymnasium (empuje, orientación y aceleración del módulo lunar).
- Implementación PPO desde cero con soporte de GAE, ventajas normalizadas y clipping de política y de valor.
- Registro opcional con TensorBoard (`track: False` en la configuración declarada) y compatibilidad con el ecosistema Weights & Biases (`wandb_project_name: cleanRL`).
- Reproducibilidad con `torch_deterministic: True` y semilla fija.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes conversacionales ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reproducción educativa de PPO: utilizar el repo como referencia de hiperparámetros y de flujo de entrenamiento para el curso de deep reinforcement learning, ejecutando el script con la configuración declarada.
- Evaluación de la implementación desde cero: comprobar si la lógica de GAE, clipping y actualización de minibatches reproduce el comportamiento esperado a partir de la semilla 1.
- Punto de partida para *fine-tuning* o reentrenamiento: cargar la política como inicialización y continuar el entrenamiento con más timesteps para intentar superar la recompensa de -117,13.
- Comparación de algoritmos en el mismo entorno: contrastar PPO con otras implementaciones (A2C, DQN, SAC) usando la misma semilla y métricas en `LunarLander-v2`.
- Análisis de sensibilidad de hiperparámetros: el conjunto de valores (learning rate 0,00025, batch 512, clip 0,2, ent_coef 0,01) sirve como línea base para barrer parámetros y medir el impacto en la recompensa media y su desviación.
- Docencia y demostración: ilustrar en un aula o tutorial cómo se estructura una model card de un agente de refuerzo con `model-index` y métricas declaradas.
- Verificación de pipelines de evaluación: probar el flujo de evaluación con entornos Gymnasium y el registro de resultados en TensorBoard antes de escalar a entornos más costosos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| PPO | reinforcement-learning | LunarLander-v2 | mean_reward | -117,13 +/- 72,86 | No |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo es 0,0 GB y la configuración declara `cuda: True`, lo que implica que el autor entrenó con GPU, pero no se reporta el modelo de GPU ni el consumo.
- Una red de política para LunarLander-v2 suele ser pequeña (MLP sobre observaciones de 8 dimensiones) y es previsible que quepa en cualquier GPU consumer e incluso en CPU, pero esta afirmación no está confirmada por datos del repo.
- GPU recomendadas: no disponible.
- Despliegue: no se ofrecen instrucciones de inferencia en la información disponible; al ser un agente de RL, la inferencia se realiza ejecutando la política sobre el entorno Gymnasium, no mediante servidores de inferencia como vLLM, llama.cpp, Ollama o TGI (no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loic-mmt/ppo-from-scratch | PPO desde cero | LunarLander-v2 | mean_reward -117,13 +/- 72,86 | No disponible | Hugging Face (0 descargas, 0 likes) |
| Otros agentes PPO de la comunidad | PPO | LunarLander-v2 | No disponible en la información proporcionada | No disponible | No disponible |
| Algoritmos alternativos (A2C, DQN, SAC) | RL | LunarLander-v2 | No disponible en la información proporcionada | No disponible | No disponible |

No se dispone de datos comparables verificados en la información proporcionada; la comparativa se limita a señalar la ausencia de referencias.

## Limitaciones y advertencias

- La recompensa media declarada (-117,13 ± 72,86) es baja para `LunarLander-v2`: la varianza elevada (desviación de 72,86) sugiere comportamiento inestable y un rendimiento lejos de la recompensa de referencia habitual del entorno (en torno a 200 para considerarlo resuelto).
- El entrenamiento se limita a 100 000 timesteps, lo que puede ser insuficiente para converger en este entorno.
- Solo hay una semilla declarada (seed 1); no se reporta la varianza entre semillas.
- No hay licencia especificada: no está claro si se permite uso comercial, redistribución o modificación.
- No se detalla la arquitectura de la red ni el formato de los pesos; el tamaño del repo (0,0 GB) sugiere que los ficheros pueden no estar subidos o son muy pequeños.
- El modelo solo es aplicable al entorno `LunarLander-v2`; no generaliza a otras tareas sin reentrenamiento.
- Repositorio con 0 descargas y 0 likes: no existe validación externa ni comunidad que lo respalde.
- No es un modelo de lenguaje: cualquier expectativa sobre texto, código, visión o capacidades multilingües carece de fundamento.
- La métrica declarada tiene `verified: false`, por lo que debe tratarse como un dato provisional del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loic-mmt/ppo-from-scratch
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio de código o demo) en la información disponible.
