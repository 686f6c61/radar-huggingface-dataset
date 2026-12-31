# flavia04/a2c-PandaReach-v3

## Resumen

`flavia04/a2c-PandaReach-v3` es una política de aprendizaje por refuerzo (RL) entrenada con el algoritmo Advantage Actor-Critic (A2C) mediante la librería Stable-Baselines3, publicada en Hugging Face por el usuario `flavia04`. No se trata de un modelo de lenguaje ni de un modelo generativo: es un agente de control entrenado para la tarea de alcance (*reach*) del brazo robótico simulado Franka Emika Panda, dentro del conjunto de entornos `panda-gym` (registrado como `PandaReachDense-v3`).

El modelo resuelve un problema clásico de manipulación robótica en simulación: situar el efector final del brazo en una posición objetivo tridimensional. Se entrenó durante 2 000 000 de pasos con 4 entornos paralelos y obtiene una recompensa media de -3.81 con una desviación estándar de 3.10, valores coherentes con una política de tipo A2C tras 2M de interacciones.

Su relevancia es acotada: se trata de un artefacto pequeño (repo de 0.0 GB, 39 descargas y 1 *like* a fecha de creación) con valor fundamentalmente como referencia reproducible de una configuración A2C concreta sobre `panda-gym` y como política base para experimentos de RL robótico en simulación, no como componente para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal actor-crítico (Advantage Actor-Critic, A2C); topología de capas no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de RL con observación por paso, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Formato nativo de Stable-Baselines3 (`.zip` con política PyTorch); librería declarada: `stable-baselines3` |

## Arquitectura y entrenamiento

El agente sigue el esquema A2C: un actor que modela la política π(a|s) y un crítico que estima el valor V(s), ambos entrenados con ventaja estimada mediante GAE. La configuración declarada es: *learning rate* 0.0007, factor de descuento gamma 0.99, GAE lambda 0.95, 4 entornos vectorizados, 5 pasos por actualización y 2 000 000 de pasos totales de entrenamiento. No se detalla la arquitectura exacta de las redes (número de capas, unidades ocultas ni tipo de inicialización).

El entorno es `PandaReachDense-v3` de `panda-gym`, una tarea de recompensa densa donde el agente controla el brazo Panda en simulación física para aproximar el efector a un objetivo. El experimento se identificó como `PandaReachDense-v3__a2c-panda__1__1798454988`. No se documenta uso de RLHF, DPO ni técnicas adicionales de entrenamiento; la información disponible no indica si se aplicó normalización de observaciones o recompensas.

## Capacidades

- Control continuo de un brazo robótico simulado Franka Emika Panda en la tarea de alcance de objetivos 3D (`PandaReachDense-v3`).
- Política determinista/estocástica entrenada con A2C, adecuada para inferencia paso a paso dentro del bucle de simulación.
- Recompensa densa: el entorno evalúa la distancia del efector al objetivo en cada paso, lo que facilita señal de aprendizaje.
- No soporta tool calling ni function calling (no es un LLM).
- No soporta agentes basados en lenguaje, razonamiento multi-paso simbólico ni planificación textual.
- No tiene capacidades multilingües ni de visión/audio.
- No incorpora *thinking mode* ni ninguna capacidad de modelos generativos.

## Casos de uso

- Reproducción de experimentos de RL en robótica: sirve como referencia concreta de una configuración A2C (lr 0.0007, gamma 0.99, GAE lambda 0.95, 4 entornos, 5 pasos por update) para comparar frente a PPO o SAC en `PandaReachDense-v3`.
- Benchmark de políticas base: permite medir la recompensa media (-3.81) como línea base antes de introducir mejoras como normalización de observaciones o ajuste de hiperparámetros.
- Docencia y tutoriales de Stable-Baselines3: ejemplo mínimo y autocontenido de un agente A2C entrenado sobre `panda-gym`, útil para ilustrar el flujo `gym.make` → `VecEnv` → `A2C.learn` → `model.save`.
- Investigación en simulación robótica: punto de partida para estudiar transferencia sim-a-real o *domain randomization* partiendo de una política de alcance ya entrenada.
- Evaluación de robustez: la desviación estándar de 3.10 sobre una recompensa media de -3.81 sugiere varianza alta; el modelo puede usarse para analizar estabilidad de políticas A2C frente a variaciones aleatorias del objetivo.
- Integración en pipelines de evaluación automatizada: cargar el agente en un script de evaluación y medir métricas de éxito episodio a episodio sin necesidad de GPU dedicada, dado el reducido tamaño del artefacto.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de evaluación del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Algoritmo | A2C |
| Pasos de entrenamiento | 2 000 000 |
| Recompensa media | -3.81 |
| Desviacion estandar | 3.10 |
| Entornos paralelos | 4 |
| Pasos por update | 5 |

No se han publicado resultados de benchmarks comparativos (por ejemplo, frente a PPO, SAC o TD3) en la información disponible. Tampoco se reporta tasa de éxito por episodio ni número de semillas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el artefacto ocupa 0.0 GB en el repositorio y la política es una red pequeña típica de `panda-gym`. No se dispone de cifra exacta.
- GPU recomendadas: no son necesarias para la inferencia; cualquier CPU moderna es suficiente para ejecutar la política dentro del entorno simulado. Para reentrenar 2M de pasos, una GPU consumer (RTX 3060 o superior) acelera notablemente el proceso, aunque no es obligatoria.
- Cabe en cualquier GPU consumer y también en CPU; no se requieren aceleradores de datacenter (A100, H100).
- Opciones de despliegue: carga directa con Stable-Baselines3 (`A2C.load`) y ejecución en un bucle `gym`/`gymnasium`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput estimados: no disponibles; estarán dominados por el coste del simulador físico (PyBullet) más que por la inferencia de la red.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Pasos | Recompensa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flavia04/a2c-PandaReach-v3 | A2C | PandaReachDense-v3 | 2 000 000 | -3.81 ± 3.10 | no disponible | Hugging Face |
| Política PPO equivalente en panda-gym | PPO | PandaReachDense-v3 | no disponible | no disponible | no disponible | no disponible |
| Política SAC equivalente en panda-gym | SAC | PandaReachDense-v3 | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos publicados con métricas en el mismo entorno. La comparación con PPO o SAC solo puede plantearse a nivel metodológico, sin cifras verificadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política de RL en simulación, su comportamiento está sesgado hacia la distribución de objetivos y dinámicas de `PandaReachDense-v3`.
- Riesgo de alucinación: no aplica en el sentido de LLM; sí existe riesgo de generalización pobre fuera del entorno de entrenamiento (cambios en fricción, masas, ruido de sensores o tamaño de la escena).
- Limitaciones de contexto o idioma: no aplica; el agente consume observaciones numéricas del entorno y no procesa texto.
- Varianza alta en evaluación: una desviación estándar de 3.10 sobre una media de -3.81 indica resultados inestables entre episodios; conviene evaluar con muchas semillas antes de extraer conclusiones.
- Restricciones de licencia para uso comercial: la licencia no está declarada en la información disponible, por lo que no puede asumirse ningún permiso de uso comercial.
- Caveats para producción: no es un modelo de lenguaje ni un servicio de inferencia; su uso está restringido a entornos `panda-gym`/`gymnasium` compatibles. No se documenta número de parámetros, arquitectura de red ni semillas de entrenamiento, lo que limita la reproducibilidad exacta.
- Artefacto de baja tracción: 39 descargas y 1 *like*; no hay señales de mantenimiento ni validación por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flavia04/a2c-PandaReach-v3
- Repositorio de Stable-Baselines3 (dependencia declarada): no disponible en la información proporcionada
- Repositorio de panda-gym (entorno `PandaReachDense-v3`): no disponible en la información proporcionada
- Paper de A2C / Advantage Actor-Critic: no disponible en la información proporcionada
- Demos o blogs adicionales: no disponibles en la información proporcionada
