# loic-mmt/ppo-from-scratch

## Resumen

`loic-mmt/ppo-from-scratch` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno `LunarLander-v2` de Gymnasium. Lo publica el usuario `loic-mmt` en Hugging Face como parte de un ejercicio de implementacion propia ("custom-implementation") asociado a un curso de deep reinforcement learning, con el objetivo de demostrar el entrenamiento de un agente PPO desde cero.

El repositorio no contiene pesos de un modelo de lenguaje ni una red neuronal de gran tamano: es un artefacto de un agente RL con politicas y funciones de valor pequenas (redes MLP tipicas para LunarLander), entrenado durante 50 000 pasos de entorno con 4 entornos paralelos. Su relevancia es educativa y de referencia: sirve para reproducir un pipeline PPO completo (recoleccion de rollouts, GAE, clipping, normalizacion de ventajas) y para comparar hiperparametros en un entorno de control continuo de baja dimension.

El rendimiento declarado por el autor es un `mean_reward` de -119,34 +/- 78,84 en LunarLander-v2, una puntuacion por debajo del umbral habitual de resolucion del entorno (200), lo que indica un entrenamiento corto o incompleto mas que un agente competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de reinforcement learning con PPO (politica y funcion de valor, redes neuronales pequenas; arquitectura exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo indica un tamano de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es un agente PPO entrenado sobre `LunarLander-v2` con una implementacion propia basada en la estructura de hiperparametros de CleanRL (se observan las claves `wandb_project_name: cleanRL`, `exp_name: ppo`, `num_envs`, `num_steps`, `gae`, entre otras). La configuracion registrada en la model card es: `total_timesteps=50000`, `learning_rate=0.00025` con annealing, `num_envs=4`, `num_steps=128`, `gamma=0.99`, `gae_lambda=0.95`, `num_minibatches=4`, `update_epochs=4`, `norm_adv=True`, `clip_coef=0.2`, `clip_vloss=True`, `ent_coef=0.01`, `vf_coef=0.5`, `max_grad_norm=0.5`, `batch_size=512` y `minibatch_size=128`. El entrenamiento se ejecuto con `cuda=True`, `torch_deterministic=True` y semilla `seed=1`.

No se especifica en la informacion disponible la arquitectura concreta de las redes (numero de capas, unidades ocultas ni funciones de activacion), ni el numero total de episodios, ni si se aplico normalizacion de observaciones o recompensas. Tampoco hay datos sobre el dataset de entrenamiento, ya que en RL el "dataset" es la experiencia generada por interaccion con el entorno.

## Capacidades

- Control de un agente en el entorno `LunarLander-v2` (acciones discretas de propulsion y orientacion de la nave).
- Politica estocastica entrenada con PPO, con clipping de la funcion objetivo y ventajas normalizadas (GAE con lambda 0.95).
- Funcion de valor aprendida de forma conjunta (`vf_coef=0.5`, `clip_vloss=True`).
- Entrenamiento reproducible: semilla fija y modo determinista de PyTorch.
- Registro de metricas con TensorBoard (tag `tensorboard` en el repo).
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling, agentes multi-paso ni multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Reproduccion de un pipeline PPO didactico: el repositorio permite reconstruir el ciclo completo de entrenamiento (rollouts, calculo de GAE, minibatches, actualizacion con clipping) con los hiperparametros exactos documentados, util como plantilla en cursos de RL.
- Comparacion de hiperparametros en LunarLander-v2: sirve como linea base con `total_timesteps=50000` para medir el efecto de variar `learning_rate`, `num_steps` o `num_envs` frente a configuraciones mas largas.
- Depuracion de implementaciones propias de PPO: al estar etiquetado como `custom-implementation`, se puede usar como referencia para validar que una implementacion nueva converge de forma similar en el mismo entorno y semilla.
- Analisis de sensibilidad a la semilla: con `seed=1` y modo determinista, es un punto de partida para estudiar la varianza del `mean_reward` (aqui +/- 78,84) entre ejecuciones.
- Docencia y evaluacion de algoritmos on-policy: el entorno LunarLander-v2 tiene observaciones de baja dimension (8 valores) y acciones discretas (4), lo que lo hace adecuado para demostrar PPO en aula sin requisitos de computo elevados.
- Integracion en herramientas de seguimiento de experimentos: las etiquetas `tensorboard` y las claves de wandb (`wandb_project_name`, `wandb_entity`) indican que el flujo de entrenamiento se puede conectar a TensorBoard o Weights & Biases para visualizar curvas de recompensa y perdidas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Algoritmo | Tarea | Entorno | Metrica | Valor |
|---|---|---|---|---|
| PPO | reinforcement-learning | LunarLander-v2 | mean_reward | -119,34 +/- 78,84 |

No se han publicado otros resultados de benchmarks en la informacion disponible. Como referencia contextual, el entorno LunarLander-v2 se considera resuelto a partir de una recompensa media de 200, por lo que el valor declarado queda muy por debajo de ese umbral.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tipo de tarea (redes pequenas sobre observaciones de 8 dimensiones) el requisito es minimo, del orden de decenas de MB, aunque no hay dato confirmado en la informacion.
- GPU recomendadas: no disponible. El entrenamiento se ejecuto con `cuda=True`, pero no se especifica el modelo de GPU.
- Cabe en GPU consumer: previsiblemente si, dado el bajo coste computacional de LunarLander-v2, aunque no se documenta explicitamente.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama o TGI no aplican a un agente RL). El uso previsto es cargar el agente en Python con PyTorch y evaluarlo en Gymnasium.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se indica arquitectura, numero de parametros ni resultados de otros agentes PPO sobre LunarLander-v2).

| Modelo | Parametros | Contexto | Rendimiento (mean_reward) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loic-mmt/ppo-from-scratch | no disponible | no disponible | -119,34 +/- 78,84 | no disponible | Hugging Face |
| Alternativas PPO en LunarLander-v2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: el `mean_reward` declarado (-119,34) esta muy lejos del umbral de resolucion de LunarLander-v2 (200), con una desviacion de +/- 78,84 que indica alta varianza entre episodios.
- Entrenamiento corto: `total_timesteps=50000` es una cifra reducida para este entorno; los resultados no son representativos de un PPO bien convergido.
- Resultados no verificados: el `model-index` marca `verified: false`, por lo que las metricas son autodeclaradas por el autor.
- Licencia no especificada: no hay licencia en el repositorio, lo que impide determinar condiciones de uso comercial o redistribucion.
- Repositorio sin pesos: el tamano indicado es 0.0 GB, por lo que no se confirma que los pesos entrenados esten disponibles para descarga.
- Arquitectura no documentada: no se detallan capas, unidades ocultas ni normalizacion, lo que dificulta la reproduccion exacta.
- Alcance limitado: no es un modelo de lenguaje; no tiene capacidades de texto, codigo, vision ni multilingues, y no debe evaluarse con benchmarks de LLM.
- Sesgos: no hay informacion sobre sesgos; en RL, el comportamiento depende por completo de la funcion de recompensa del entorno.

## Enlaces

- Hugging Face: https://huggingface.co/loic-mmt/ppo-from-scratch
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
