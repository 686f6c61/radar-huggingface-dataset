# alessiodicomo/a2c-PandaReachDense-v3

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo A2C (Advantage Actor-Critic) sobre el entorno `PandaReachDense-v3` de la suite de robótica de Gymnasium-Robotics. El modelo lo publica el usuario `alessiodicomo` y se distribuye en formato de pesos de Stable-Baselines3, la librería de referencia para aprendizaje por refuerzo profundo en PyTorch. No se trata de un modelo de lenguaje, sino de una política neuronal que controla un brazo robótico Franka Emika Panda para alcanzar una posición objetivo en el espacio 3D.

El entorno `PandaReachDense-v3` es una tarea de control continuo con recompensa densa (basada en la distancia al objetivo), observaciones que combinan la posición de la pinza, la posición del objetivo y sus velocidades, y acciones continuas de desplazamiento cartesiano. El agente aprende una política que minimiza la distancia entre el efector final y el punto objetivo a lo largo del episodio.

La relevancia de este repositorio es limitada: se trata de un artefacto de entrenamiento con cero descargas y cero likes, sin model card completada (el bloque de uso contiene un `TODO`), sin licencia declarada y con un rendimiento declarado de recompensa media negativa (-0.21 ± 0.12), lo que sugiere una política poco entrenada o inestable. Es útil como referencia para reproducir experimentos de RL con Stable-Baselines3, pero no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para A2C (actor-critic, MLP) sobre Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de RL con horizonte de episodio) |
| Tipos de cuantizacion | no disponible (pesos PyTorch, no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Stable-Baselines3 (`.zip` con política PyTorch) |
| Entorno | PandaReachDense-v3 (Gymnasium-Robotics) |
| Algoritmo | A2C (Advantage Actor-Critic) |
| Libreria | stable-baselines3 |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

A2C es un algoritmo de gradiente de política síncrono que combina un actor (política estocástica que produce la distribución de acciones) y un crítico (estimador del valor del estado) entrenados conjuntamente con la ventaja como señal de actualización. En Stable-Baselines3, la implementación por defecto usa una MLP de dos capas ocultas de 64 unidades para actor y crítico, aunque los hiperparámetros concretos de este entrenamiento no están documentados en la model card.

El entrenamiento se realizó sobre `PandaReachDense-v3`, un entorno de manipulación robótica con recompensa densa. No se especifican en la información disponible el número de pasos de entrenamiento, la composición del dataset (en RL no aplica un dataset estático), ni si se aplicaron técnicas adicionales como normalización de observaciones, reward shaping o currículo. Tampoco se documenta ninguna innovación técnica destacable.

## Capacidades

- Control continuo de un brazo robótico Franka Emika Panda para alcanzar un objetivo 3D.
- Política entrenada específicamente para el entorno `PandaReachDense-v3`; no es transferible a otras tareas sin reentrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso en el sentido de LLM; es un agente de RL de un solo entorno.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL: sirve como punto de partida para comparar A2C frente a PPO o SAC en `PandaReachDense-v3`, cargando los pesos con `load_from_hub` de `huggingface_sb3`.
- Docencia y formación: ejemplo mínimo de cómo se publica un agente de Stable-Baselines3 en Hugging Face, útil en cursos de aprendizaje por refuerzo.
- Baseline de referencia: permite medir la brecha de rendimiento entre A2C y algoritmos más modernos en tareas de alcance robótico.
- Depuración de pipelines de evaluación: útil para validar que un entorno Gymnasium-Robotics se instala y ejecuta correctamente antes de entrenar modelos propios.
- Investigación en control continuo: como política inicial para fine-tuning con técnicas de imitation learning o RL offline.
- Pruebas de infraestructura: para verificar integraciones de `stable-baselines3` con `huggingface_sb3` en CI/CD sin depender de modelos grandes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| A2C | PandaReachDense-v3 | mean_reward | -0.21 +/- 0.12 |

No se han publicado resultados comparativos con otros algoritmos en la información disponible.

## Requisitos de hardware

- VRAM estimada: mínima (inferior a 1 GB); la política es una MLP pequeña y el repo ocupa 0.0 GB.
- GPU recomendadas: cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) o incluso CPU para inferencia.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: `stable-baselines3` con `huggingface_sb3` para carga desde el Hub; no aplica vLLM, llama.cpp ni TGI (no es un LLM).
- Latencia y throughput: no disponibles; al ser una MLP de pocas capas, la inferencia por paso es del orden de microsegundos en GPU y milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a2c-PandaReachDense-v3 (este) | A2C | PandaReachDense-v3 | no aplica | no disponible | Hugging Face, 0 descargas |
| ppo-PandaReachDense-v3 (referencia SB3) | PPO | PandaReachDense-v3 | no aplica | MIT (SB3) | Hugging Face (modelos de ejemplo) |
| sac-PandaReachDense-v3 (referencia SB3) | SAC | PandaReachDense-v3 | no aplica | MIT (SB3) | Hugging Face (modelos de ejemplo) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la comparación se limita al algoritmo y la disponibilidad.

## Limitaciones y advertencias

- Rendimiento declarado negativo (-0.21 ± 0.12) y no verificado: la política probablemente no resuelve la tarea de forma fiable.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución.
- Model card incompleta: el bloque de uso contiene un `TODO` y no hay instrucciones de reproducción.
- Cero descargas y cero likes: sin validación comunitaria.
- Específico del entorno `PandaReachDense-v3`: no generaliza a otras tareas ni a otros robots.
- Sin información sobre semillas, hiperparámetros ni número de pasos de entrenamiento, lo que impide reproducir el resultado.
- Riesgo de sobreajuste a la configuración exacta del entorno (versión de Gymnasium-Robotics, parámetros de simulación).
- No apto para producción en robótica real sin validación exhaustiva y sin análisis de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/alessiodicomo/a2c-PandaReachDense-v3
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
- Gymnasium-Robotics (PandaReachDense-v3): https://robotics.farama.org/envs/fetch/reach/
- Documentación de A2C en SB3: https://stable-baselines3.readthedocs.io/en/master/modules/a2c.html
