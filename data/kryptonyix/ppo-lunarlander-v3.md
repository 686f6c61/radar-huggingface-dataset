# Kryptonyix/ppo-LunarLander-v3

## Resumen

`Kryptonyix/ppo-LunarLander-v3` es un agente de aprendizaje por refuerzo (RL) entrenado con el algoritmo PPO sobre el entorno LunarLander-v3 de Gymnasium, publicado en Hugging Face Hub por el usuario Kryptonyix. El modelo se ha entrenado con la librería stable-baselines3, una implementación de referencia de algoritmos de RL profundo en PyTorch mantenida por el DLR-RM, y se distribuye como checkpoint listo para cargar y evaluar en el entorno.

No se trata de un modelo de lenguaje ni de una red neuronal generativa: es una política entrenada para controlar el aterrizaje de una nave en una superficie lunar bidimensional, un benchmark clásico de control continuo. Su relevancia es docente y experimental: sirve como ejemplo reproducible de un flujo completo de RL (entorno, entrenamiento PPO, publicación en el Hub y carga desde `huggingface_sb3`).

La información pública es mínima. La model card no incluye detalles de arquitectura de la red, hiperparámetros de entrenamiento, licencia ni idiomas (en un agente de control no aplican idiomas). El único dato cuantitativo declarado por el autor es una recompensa media de 278,61 ± 25,08 en LunarLander-v3, marcada como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo profundo entrenada con PPO (stable-baselines3); topología de la red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (entorno de control; observación de 8 dimensiones en LunarLander-v3) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch estándar de stable-baselines3) |
| Idiomas soportados | No aplica (agente de control, no modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de stable-baselines3 (archivo `.zip` con pesos PyTorch y metadatos); formato GGUF no disponible |

## Arquitectura y entrenamiento

El modelo es un agente PPO (Proximal Policy Optimization) implementado con stable-baselines3. PPO es un algoritmo actor-crítico *on-policy* que optimiza una función objetivo recortada (*clipped surrogate objective*) para limitar el tamaño de las actualizaciones de política y mantener la estabilidad del entrenamiento. En stable-baselines3, la política se implementa habitualmente como un perceptrón multicapa (MLP) con capas fully connected y activación Tanh, con dos cabezas: una de política (distribución de acciones) y otra de valor (estimación del retorno). El tamaño exacto de las capas, el número de parámetros, la tasa de aprendizaje y el resto de hiperparámetros no están documentados en la información disponible.

El entrenamiento se realizó sobre LunarLander-v3, un entorno de Gymnasium con observaciones continuas de 8 dimensiones, acciones discretas (4 acciones: no hacer nada, encender motor principal, encender motor lateral izquierdo/derecho) y una recompensa que premia el aterrizaje suave en la plataforma y penaliza el uso de combustible y los impactos. No se ha documentado el número total de pasos de entorno, la composición de episodios, ni si se aplicó algún tipo de currículo o ajuste de recompensa. No hay indicios de RLHF, DPO ni ninguna otra técnica posterior al entrenamiento: se trata de un entrenamiento RL puro.

## Capacidades

- Control continuo en el entorno LunarLander-v3: el agente genera acciones discretas (4 posibles) a partir de observaciones continuas de 8 dimensiones.
- Política entrenada con PPO: soporta inferencia determinista (`deterministic=True`) o estocástica, según se configure al cargar el modelo.
- Integración nativa con stable-baselines3: se puede cargar con `PPO.load(...)`, evaluar con `model.predict(obs)` y reentrenar con `model.learn(...)`.
- Carga desde el Hub mediante la utilidad `huggingface_sb3.load_from_hub`, lo que facilita la reproducción en entornos de investigación.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, agentes multi-paso ni multilingüismo, por ser un agente de control y no un modelo generativo.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el modelo se puede cargar y evaluar en minutos para ilustrar el ciclo completo de entrenamiento PPO, publicación en el Hub y reproducción de resultados.
- Línea base (*baseline*) para nuevos experimentos en LunarLander-v3: sirve como punto de partida con una recompensa media declarada de 278,61 ± 25,08 frente a la cual comparar variantes de PPO, ajustes de hiperparámetros o algoritmos alternativos como A2C, DQN o SAC.
- Validación de pipelines de RL: al ser un checkpoint pequeño, permite probar infraestructura de evaluación (por ejemplo, scripts que cargan policy y ejecutan episodios con semillas fijas) antes de escalar a entornos más costosos.
- Análisis de políticas entrenadas: se puede inspeccionar la política con `model.predict` para estudiar qué acciones toma en estados concretos (posición, velocidad, ángulo, contacto con suelo) y comparar con una política heurística.
- Reproducción de entornos Gymnasium/Gymnasium wrappers: el checkpoint facilita la comprobación de compatibilidad entre versiones de Gymnasium y stable-baselines3 cuando se migran experimentos antiguos (LunarLander-v2 → v3).
- Demostración de carga desde el Hub: ejemplo mínimo de integración de `huggingface_sb3` en notebooks o aplicaciones didácticas que quieran mostrar el ecosistema de RL de Hugging Face.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Métrica | Valor | Entorno | Verificado |
|---|---|---|---|
| mean_reward | 278,61 ± 25,08 | LunarLander-v3 | No |

No se han publicado resultados de benchmarks adicionales (por ejemplo, número de episodios evaluados, desviación en percentiles, recompensa mínima/máxima o comparación con otros agentes) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, pero al tratarse de una política MLP de tamaño reducido (entorno de observación de 8 dimensiones y 4 acciones), cabe holgadamente en cualquier GPU consumer; en la práctica se puede ejecutar en CPU con latencias de milisegundos por paso.
- GPU recomendadas: no aplica para inferencia (CPU suficiente); para reentrenamiento, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es viable.
- Cabe en GPU consumer: sí, en cualquier GPU, e incluso en CPU.
- Opciones de despliegue: carga directa con stable-baselines3 (`PPO.load`) y descarga desde el Hub con `huggingface_sb3.load_from_hub`. No se distribuyen pesos en GGUF, por lo que llama.cpp, Ollama o vLLM no son aplicables.
- Latencia y throughput estimados: no disponibles de forma oficial; para una política MLP sobre LunarLander-v3, la inferencia en CPU suele ser del orden de microsegundos a milisegundos por paso, pero este dato no está documentado.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kryptonyix/ppo-LunarLander-v3 | PPO (stable-baselines3) | LunarLander-v3 | 278,61 ± 25,08 (declarada, no verificada) | No disponible | Hugging Face Hub |
| sb3/ppo-LunarLander-v2 | PPO (stable-baselines3) | LunarLander-v2 | No disponible en esta ficha | No disponible | Hugging Face Hub (referencia oficial de SB3) |
| sb3/a2c-LunarLander-v2 | A2C (stable-baselines3) | LunarLander-v2 | No disponible en esta ficha | No disponible | Hugging Face Hub (referencia oficial de SB3) |
| sb3/dqn-LunarLander-v2 | DQN (stable-baselines3) | LunarLander-v2 | No disponible en esta ficha | No disponible | Hugging Face Hub (referencia oficial de SB3) |

No se dispone de cifras oficiales de los agentes de referencia de `sb3` en la información proporcionada; la comparación relevante debe hacerse ejecutando cada checkpoint sobre el mismo entorno y número de episodios.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la model card ni en el Hub, por lo que el uso comercial queda sin marco legal claro hasta que el autor la defina.
- Resultado no verificado: el `mean_reward` de 278,61 ± 25,08 está marcado como `verified: false` en el model-index; no ha sido reproducido por un tercero.
- Falta de reproducibilidad: la model card no documenta hiperparámetros, número de timesteps de entrenamiento, semillas ni versión exacta de stable-baselines3 y Gymnasium empleadas.
- Dependencia del entorno: la política está entrenada para LunarLander-v3 y no generaliza a otras tareas; cambios en la dinámica o en el espacio de acciones invalidan el modelo.
- Sensibilidad a cambios de versión: variaciones entre versiones de Gymnasium/Gymnasium y stable-baselines3 pueden alterar la observación o la recompensa y degradar el rendimiento.
- Sin aplicación a producción general: no es un modelo de lenguaje ni un sistema de toma de decisiones en entornos reales; su uso está acotado a investigación y docencia en RL.
- Posibles sesgos de política: al ser una política entrenada sobre un único entorno sintético con recompensa fija, puede quedar atrapada en estrategias subóptimas locales características de PPO (por ejemplo, *hovering* o aterrizajes evitando la plataforma) detectables solo mediante inspección episódica.

## Enlaces

- Hugging Face: https://huggingface.co/Kryptonyix/ppo-LunarLander-v3
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- LunarLander-v3 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Hugging Face Hub (utilidad de carga): https://huggingface.co/docs/hub/stable-baselines3
- Documentación de PPO en stable-baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- Paper de PPO: https://arxiv.org/abs/1707.06347
