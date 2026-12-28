# ITRolf/ppo-LunarLander-v3-cleanrl

## Resumen

`ITRolf/ppo-LunarLander-v3-cleanrl` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno LunarLander-v3 de Gymnasium. Lo publica el usuario ITRolf en Hugging Face como parte de un ejercicio del curso de deep reinforcement learning de Hugging Face, empleando una implementación propia de CleanRL en PyTorch.

El modelo no es un modelo de lenguaje ni una red neuronal generativa: es una política entrenada para controlar un módulo de aterrizaje en 2D dentro del simulador LunarLander, con el objetivo de maximizar la recompensa acumulada durante el episodio. Su relevancia es formativa y de referencia: sirve como ejemplo reproducible de un pipeline PPO completo con hiperparámetros documentados y resultados de evaluación declarados por el autor.

El autor reporta una recompensa media de 88,97 ± 50,83 tras 500.000 pasos de entorno. El repositorio no contiene pesos publicados (tamaño 0,0 GB) y la model card conserva marcadores de plantilla sin sustituir en varios campos, por lo que la reproducibilidad efectiva del agente no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) implementada en PyTorch con CleanRL; tamaño de red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; observaciones del entorno LunarLander-v3 (vector de estado, dimensión no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; no es un modelo de lenguaje |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio ocupa 0,0 GB y no se listan ficheros de pesos) |

Hiperparámetros declarados por el autor: `learning_rate` 0,0003, `num_envs` 8, `num_steps` 128, `gamma` 0,999, `gae_lambda` 0,98, `num_minibatches` 4, `update_epochs` 4, `clip_coef` 0,2, `ent_coef` 0,01, `vf_coef` 0,5, `max_grad_norm` 0,5, `batch_size` 1024, `minibatch_size` 256, `total_timesteps` 500.000, `torch_deterministic` true, semilla 1.

## Arquitectura y entrenamiento

El entrenamiento sigue el algoritmo PPO en su variante CleanRL: recolección de rollouts mediante 8 entornos paralelos con 128 pasos cada uno, estimación de ventajas con GAE (lambda 0,98, gamma 0,999), normalización de ventajas, recorte de la política (`clip_coef` 0,2), recorte de la función de valor y decaimiento de la tasa de aprendizaje. El cálculo se realizó con CUDA activado y determinismo de PyTorch habilitado, con una semilla fija (1).

No se especifica la arquitectura de la red de política ni de la red crítica, ni la composición del dataset, ya que el entrenamiento es online sobre el simulador. Tampoco se documenta el número de actualizaciones efectivas más allá de los 500.000 pasos totales, ni si se aplicó algún tipo de exploración adicional. No hay evidencia de RLHF, DPO ni fases de ajuste posteriores, algo esperable en un entorno de control simulado.

## Capacidades

- Control de un agente en el entorno LunarLander-v3 de Gymnasium (aterrizaje de un módulo en 2D sobre una plataforma).
- Política estocástica entrenada con PPO, apta para evaluar recompensa media en episodios de evaluación.
- Integración con TensorBoard y el ecosistema de evaluación de Hugging Face (`reinforcement-learning`).
- Reproducibilidad parcial gracias a la semilla fija y los hiperparámetros publicados, aunque sin pesos disponibles.
- Sin soporte de tool calling, agentes de texto, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como referencia de hiperparámetros PPO sobre LunarLander-v3 para comparar con implementaciones propias.
- Reproducción de experimentos académicos: la semilla fija y el JSON de hiperparámetros permiten replicar el experimento con CleanRL si se dispusiera de los pesos o del script de entrenamiento.
- Evaluación de políticas en entornos de control continúo discreto: útil como caso de prueba para pipelines de evaluación (mean_reward) dentro de herramientas compatibles con el formato `model-index`.
- Selección de hiperparámetros en PPO: los valores publicados (lr, gamma, GAE lambda, clipping) sirven de punto de partida en experimentos con entornos de Gymnasium similares.
- Benchmarking interno de infraestructuras de entrenamiento: el experimento CUDA con 8 entornos paralelos sirve para medir rendimiento de GPU en cargas de RL.
- Integración en pipelines de validación de model cards: útil para probar validadores de `model-index`, metadatos y documentación de modelos de RL.
- Comparación didáctica entre implementaciones de PPO (CleanRL frente a Stable-Baselines3) usando el mismo entorno LunarLander-v3.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card:

| Modelo | Tarea | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| PPO (ITRolf) | reinforcement-learning | LunarLander-v2 (tag) | mean_reward | 88,97 ± 50,83 | No |

Notas: el campo `value` del `model-index` aparece sin sustituir en la model card (marcador `<keep your existing score here>`), mientras que el README indica una recompensa media de 88,97 ± 50,83. El `model-index` etiqueta el dataset como LunarLander-v2, aunque el entorno declarado en `env_id` y en el título es LunarLander-v3. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No se dispone de información sobre el tamaño de las redes de política y crítica, por lo que no se puede estimar la VRAM necesaria para inferencia.
- El entrenamiento se ejecutó con CUDA activado sobre 8 entornos paralelos y lotes de 1024; la GPU concreta no está documentada.
- Dado el reducido tamaño típico de políticas MLP en LunarLander (unos pocos cientos de miles de parámetros), es razonable esperar que la inferencia quepa en cualquier GPU de gama media o incluso en CPU, aunque este dato no está confirmado por el autor.
- No se publican los pesos, por lo que no aplica un despliegue con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- No hay datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITRolf/ppo-LunarLander-v3-cleanrl | PPO (CleanRL) | LunarLander-v3 | mean_reward 88,97 ± 50,83 | No disponible | Repositorio sin pesos |
| Agentes PPO de referencia de CleanRL | PPO (CleanRL) | LunarLander-v3 | No disponible en la información proporcionada | No disponible | Scripts públicos de CleanRL |
| Modelos PPO-LunarLander de la comunidad en Hugging Face | PPO | LunarLander | No disponible en la información proporcionada | No disponible | Variable |

No se han identificado comparativas cuantitativas verificadas en la información disponible. La recompensa media de 88,97 no supera con fiabilidad el umbral habitual de resolución del entorno (200 puntos en la versión 2 de Gymnasium clásico) y la desviación estándar de 50,83 indica una varianza elevada entre episodios.

## Limitaciones y advertencias

- No se publican los pesos del modelo (tamaño de repositorio 0,0 GB); no es posible cargar ni inferir la política a partir del repositorio.
- El campo de recompensa en el `model-index` mantiene un marcador de plantilla, por lo que el dato de benchmark no está completamente formalizado en los metadatos.
- El `model-index` referencia LunarLander-v2 mientras que el entrenamiento y el título citan LunarLander-v3, lo que supone una inconsistencia en la documentación.
- La licencia no está declarada: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- La recompensa media (88,97) con desviación estándar de 50,83 sugiere una política con comportamiento variable entre semillas o episodios; no hay datos de robustez.
- No hay información sobre la arquitectura de la red (capas, unidades, activaciones), lo que limita la reproducción exacta.
- No dispone de capacidades de lenguaje, visión ni tool calling; cualquier comparación con modelos generativos no es aplicable.
- Documentación minimalista: presencia de textos de plantilla sin eliminar en la model card (por ejemplo, el marcador de recompensa).
- Al ser un ejemplo formativo del curso de deep RL, debe tomarse como ilustración de pipeline y no como un agente robusto para control en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITRolf/ppo-LunarLander-v3-cleanrl
- Repositorio CleanRL (implementación base): https://github.com/vwxyzjn/cleanrl
- Curso de deep reinforcement learning de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Entorno LunarLander de Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/
