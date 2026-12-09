# bumie-e/a2c-PandaReachDense-v3

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo A2C (Advantage Actor-Critic) sobre el entorno `PandaReachDense-v3`, un problema de control robótico del conjunto de entornos Gymnasium-Robotics. El modelo ha sido entrenado con la librería Stable-Baselines3 y publicado en Hugging Face por el usuario bumie-e. Su propósito es servir como artefacto reproducible de un experimento de aprendizaje por refuerzo profundo: un brazo robótico Panda debe alcanzar una posición objetivo en el espacio tridimensional, y la recompensa se define de forma densa en función de la distancia al objetivo.

No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general: es una política neuronal que mapea observaciones del entorno (posición del efector final y del objetivo) a acciones continuas de control del manipulador. Por tanto, su ámbito de aplicación es exclusivamente la simulación robótica y la investigación en RL, no la inferencia de texto, código o visión.

La relevancia actual es limitada y de carácter didáctico o de referencia: sirve para comparar el rendimiento de A2C frente a otros algoritmos (PPO, SAC, TD3) en una tarea estándar de reaching, y para verificar pipelines de entrenamiento con Stable-Baselines3 y `huggingface_sb3`. El rendimiento declarado es modesto (recompensa media de -0,23 ± 0,13), lo que sugiere un entrenamiento corto o no convergido plenamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | A2C (Advantage Actor-Critic), política actor-crítico con red neuronal para observaciones y acciones continuas, implementada en Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; el entorno PandaReachDense-v3 proporciona observaciones vectoriales por paso) |
| Tipos de cuantizacion | no disponible (pesos de política RL; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto de Stable-Baselines3, presumiblemente `.zip`; el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El agente emplea el algoritmo A2C, un método de gradiente de política con ventaja (advantage) que combina una red de actor que parametriza la política y una red de crítico que estima la función de valor. En Stable-Baselines3, A2C se implementa con redes MLP para observaciones vectoriales y distribución gaussiana para acciones continuas, entrenando con rollouts síncronos y actualizaciones por lotes. El entorno `PandaReachDense-v3` (Gymnasium-Robotics) simula un brazo Franka Panda con control de efector final y recompensa densa basada en la distancia al objetivo.

No se dispone de información sobre el número de pasos de entrenamiento, hiperparámetros, semillas, composición de datos (en RL no hay dataset fijo, sino interacción con el simulador) ni sobre técnicas de estabilización adicionales. La model card es una plantilla autogenerada por `huggingface_sb3` con el bloque de uso sin completar ("TODO: Add your code"), lo que indica que el autor no documentó detalles del entrenamiento. No hay evidencia de RLHF, DPO ni innovaciones técnicas destacables; se trata de un entrenamiento estándar de A2C sobre un único entorno.

## Capacidades

- Control continuo de un brazo robótico simulado (Franka Panda) para alcanzar una posición objetivo.
- Política de RL entrenada específicamente para `PandaReachDense-v3`; no es transferible sin reentrenamiento a otras tareas.
- Inferencia paso a paso en el simulador mediante `model.predict(observation)` de Stable-Baselines3.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No dispone de modo "thinking" ni etiquetas think; es una política puramente reactiva (Markoviana) sin memoria explícita más allá de la observación actual.

## Casos de uso

- Reproducción de experimentos de RL: cargar el agente con `huggingface_sb3.load_from_hub` y evaluarlo en `PandaReachDense-v3` para verificar la reproducibilidad de un baseline A2C.
- Comparación de algoritmos: usar este agente como referencia de A2C frente a PPO, SAC o TD3 entrenados en el mismo entorno para estudiar diferencias de convergencia y estabilidad.
- Docencia y formación: ilustrar el flujo completo de entrenamiento, publicación y carga de un agente Stable-Baselines3 en Hugging Face en cursos de aprendizaje por refuerzo.
- Pruebas de infraestructura: validar pipelines de CI que descargan artefactos de Hugging Face y ejecutan rollouts en entornos Gymnasium-Robotics.
- Investigación en control robótico simulado: punto de partida para estudiar recompensas densas en tareas de reaching y su efecto en la varianza del gradiente de política.
- Benchmarking de entornos: medir la dificultad intrínseca de `PandaReachDense-v3` observando la recompensa media alcanzada por un agente A2C estándar.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| A2C | PandaReachDense-v3 | mean_reward | -0,23 ± 0,13 |

No se han publicado resultados de benchmarks adicionales (comparativas con PPO, SAC, TD3 u otros) en la información disponible. El valor negativo indica que el agente se queda lejos del objetivo en promedio; en `PandaReachDense-v3` la recompensa densa es negativa y se aproxima a cero al alcanzar la meta, por lo que -0,23 sugiere un rendimiento bajo o un entrenamiento insuficiente.

## Requisitos de hardware

- VRAM estimada: mínima (del orden de decenas o pocos cientos de MB); las redes MLP de A2C para observaciones vectoriales son pequeñas. No se dispone de cifra exacta.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable la inferencia en CPU.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU para evaluación.
- Opciones de despliegue: Stable-Baselines3 (`model.load` / `load_from_hub`), con Gymnasium-Robotics para el entorno. No aplica vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles; dependen del paso de simulación de MuJoCo y del hardware, no del modelo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bumie-e/a2c-PandaReachDense-v3 | A2C | PandaReachDense-v3 | no disponible | no disponible | Hugging Face |
| Agentes PPO en PandaReachDense-v3 | PPO | PandaReachDense-v3 | no disponible | variable | Habituales en RL Zoo / HF, pero no se dispone de una referencia concreta verificada en esta información |
| Agentes SAC/TD3 en PandaReachDense-v3 | SAC/TD3 | PandaReachDense-v3 | no disponible | variable | Habituales en RL Zoo / HF, sin referencia concreta verificada |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparativa anterior es orientativa y no incluye métricas contrastadas.

## Limitaciones y advertencias

- Rendimiento bajo: recompensa media de -0,23 ± 0,13, lejos de la convergencia típica de un agente bien entrenado en esta tarea.
- Especialización total: la política solo es válida para `PandaReachDense-v3`; no generaliza a otros entornos ni tareas sin reentrenamiento.
- Licencia no especificada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier uso productivo.
- Model card incompleta: el bloque de uso contiene "TODO: Add your code", sin instrucciones reproducibles ni hiperparámetros.
- Sin verificación de resultados: el `mean_reward` figura con `verified: false`.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para generación de texto, código o visión.
- Riesgo de sobreajuste al simulador: el comportamiento en un robot físico no está garantizado.
- Repositorio de tamaño 0.0 GB reportado: posible artefacto ausente o no indexado; verificar la descarga antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bumie-e/a2c-PandaReachDense-v3
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- `huggingface_sb3`: https://github.com/huggingface/huggingface_sb3
- Gymnasium-Robotics (PandaReachDense-v3): https://robotics.farama.org/
- RL Zoo (referencia de entrenamientos): https://github.com/DLR-RM/rl-baselines3-zoo
