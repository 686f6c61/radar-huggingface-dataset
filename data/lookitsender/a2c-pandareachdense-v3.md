# LookItsEnder/a2c-PandaReachDense-v3

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo Advantage Actor-Critic (A2C) mediante la librería Stable-Baselines3 sobre el entorno `PandaReachDense-v3`, una tarea de control robótico de la familia panda-gym en la que un brazo manipulador Franka Emika Panda debe alcanzar una posición objetivo en el espacio tridimensional. La recompensa es densa (basada en la distancia al objetivo en cada paso), lo que facilita la señal de aprendizaje frente a variantes con recompensa dispersa.

El modelo lo publica el usuario LookItsEnder y se distribuye como un artefacto de política entrenada lista para cargar con Stable-Baselines3, no como un modelo de lenguaje ni un modelo generativo. Su relevancia es acotada: sirve como referencia reproducible de un entrenamiento A2C en un benchmark estándar de manipulación robótica y como punto de partida para comparar algoritmos o hiperparámetros en panda-gym.

El rendimiento declarado es modesto: una recompensa media de -0,18 con desviación de 0,10 en la evaluación sobre `PandaReachDense-v3`, lo que indica que el agente se aproxima al objetivo pero no lo alcanza de forma consistente. El repositorio no incluye información sobre arquitectura de red, hiperparámetros, número de pasos de entrenamiento ni semillas utilizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política A2C de Stable-Baselines3; por defecto, MLP para observaciones vectoriales) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de control, no modelo de lenguaje) |
| Tipos de cuantización | No disponible (no aplica a políticas de RL de este tamaño) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | Pesos de Stable-Baselines3 (`.zip`) gestionados vía `huggingface_sb3`; el repositorio declara 0,0 GB |

## Arquitectura y entrenamiento

El agente emplea el algoritmo A2C (Advantage Actor-Critic) tal como lo implementa Stable-Baselines3. A2C es un método on-policy de gradiente de política con una función de ventaja estimada mediante un crítico, y en Stable-Baselines3 se materializa habitualmente con una red de política y una red de valor separadas o compartidas de tipo perceptrón multicapa cuando la observación es un vector de estado. No se especifica en la model card la topología exacta, el tamaño de las capas, la tasa de aprendizaje ni el número total de pasos de entorno utilizados durante el entrenamiento.

El entorno `PandaReachDense-v3` pertenece a panda-gym y simula un brazo Franka Panda con control de efector final; la recompensa densa penaliza la distancia entre el efector y el objetivo en cada paso. La model card no documenta la composición de episodios, el número de semillas, ni si se aplicó normalización de observaciones o recompensas. Tampoco se indica ninguna innovación técnica adicional (por ejemplo, decodificación especulativa, atención lineal o mecanismos híbridos), lo cual es coherente con un agente de RL clásico.

## Capacidades

- Control de un brazo robótico simulado Franka Panda para tareas de alcance de posición objetivo en `PandaReachDense-v3`.
- Aprendizaje de política de control continuo mediante A2C con recompensa densa.
- Carga e inferencia mediante Stable-Baselines3 y `huggingface_sb3`.
- Evaluación reproducible sobre el entorno declarado en el model-index.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes LLM; su "razonamiento" es la política de control.
- No tiene capacidades multilingües.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Reproducción de experimentos en panda-gym: cargar el agente con `load_from_hub` para verificar la recompensa declarada (-0,18 ± 0,10) y usarlo como línea base en comparaciones de algoritmos.
- Comparación de algoritmos de RL: enfrentar este A2C contra PPO, SAC o TD3 en el mismo entorno para medir la brecha de rendimiento con recompensa densa.
- Estudio de sensibilidad a hiperparámetros: partir de este agente y variar la tasa de aprendizaje, el tamaño de la red o el número de entornos vectorizados para analizar el efecto en la recompensa media.
- Docencia y formación en RL: ejemplo mínimo de entrenamiento A2C con Stable-Baselines3 sobre una tarea de manipulación, útil para prácticas guiadas.
- Pruebas de infraestructura de RL: validar pipelines de entrenamiento, registro de métricas y carga de modelos desde el Hub antes de escalar a entornos más costosos.
- Investigación en recompensas densas: analizar cómo la forma de la recompensa en `PandaReachDense-v3` afecta la convergencia de A2C frente a variantes dispersas.
- Punto de partida para ajuste fino: continuar el entrenamiento del agente con más pasos o con currículo de objetivos para mejorar la recompensa media.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| A2C | PandaReachDense-v3 | mean_reward | -0,18 ± 0,10 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una política MLP de Stable-Baselines3 para observaciones vectoriales suele ocupar del orden de megabytes, aunque no se dispone de la cifra exacta al no documentarse la topología.
- GPU recomendadas: no es necesario GPU para inferencia; cualquier CPU moderna es suficiente. Para reentrenamiento, una GPU consumer como RTX 3060 o superior acelera el entrenamiento, aunque el cuello de botella suele estar en la simulación física.
- Cabe en cualquier GPU consumer y también en CPU; no requiere A100 ni H100.
- Opciones de despliegue: Stable-Baselines3 con `huggingface_sb3` para carga desde el Hub; el bucle de simulación se ejecuta en panda-gym (PyBullet). No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen principalmente del paso de simulación de panda-gym y del hardware, no del modelo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / observación | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LookItsEnder/a2c-PandaReachDense-v3 | A2C | PandaReachDense-v3 | Vector de estado del entorno | -0,18 ± 0,10 | No disponible | Hugging Face |
| Alternativas A2C en panda-gym | A2C | PandaReachDense-v3 | No disponible | No disponible | No disponible | No disponible |
| Agentes PPO en panda-gym | PPO | PandaReachDense-v3 | No disponible | No disponible | No disponible | No disponible |
| Agentes SAC en panda-gym | SAC | PandaReachDense-v3 | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados comparables verificables en la información proporcionada para PPO, SAC u otros algoritmos en el mismo entorno; la comparativa cuantitativa queda por tanto no disponible.

## Limitaciones y advertencias

- El rendimiento declarado es negativo (-0,18 ± 0,10), lo que sugiere que el agente no alcanza el objetivo de forma fiable; no debe usarse como referencia de calidad en producción robótica.
- El resultado del model-index está marcado como no verificado (`verified: false`); no hay evidencia independiente de la evaluación.
- La model card no documenta hiperparámetros, número de pasos, semillas ni topología de red, lo que dificulta la reproducibilidad.
- El código de uso de la model card está incompleto (marcado como TODO), por lo que la carga puede requerir adaptación manual.
- La licencia no está especificada; no se puede asumir uso comercial sin consultar al autor.
- El agente está entrenado para un único entorno (`PandaReachDense-v3`) y no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos ni riesgo de alucinación en el sentido habitual, pero sí puede fallar sistemáticamente en configuraciones del entorno distintas de las de entrenamiento.
- El repositorio declara 0,0 GB, lo que puede indicar que los pesos no están efectivamente subidos o que el tamaño es inferior a la precisión de medida; conviene verificar la descarga antes de usarlo.
- Riesgo de sobreajuste al entorno y a la semilla de entrenamiento no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/LookItsEnder/a2c-PandaReachDense-v3
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
- panda-gym: https://github.com/qgallouedec/panda-gym
