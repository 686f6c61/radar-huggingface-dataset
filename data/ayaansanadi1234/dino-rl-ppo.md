# AyaanSanadi1234/dino-rl-ppo

## Resumen

`AyaanSanadi1234/dino-rl-ppo` es un agente de refuerzo (RL) entrenado con PPO para jugar al juego Dino de Chrome en un motor C++17 headless ("dino-rl"). Lo desarrolla AyaanSanadi y lo publica en Hugging Face como registro de modelos automatizado (MLOps) que promociona generaciones de forma continua. No es un modelo de lenguaje: es una política Actor-Critic representada por redes neuronales pequeñas que mapean el estado del entorno (24 características) a 3 acciones discretas (saltar, agacharse, no hacer nada).

El modelo se implementa con Stable-Baselines3 y se distribuye en dos formatos: `champion.zip` (checkpoint de entrenamiento SB3) y `champion.npz` (pesos NumPy ligeros para inferencia sin dependencias de PyTorch). La generación campeona actual es la Gen 12, con una puntuación media de 54.510 y una desviación estándar de 333, tras 300.000 pasos de entrenamiento.

Es relevante como ejemplo de ciclo MLOps completo reproducible (entrenamiento, evaluación, promoción automática por criterio de puntuación y registro versionado) aplicado a un problema de RL discreto con presupuesto computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-Critic MLP: Actor 24 → 64 → 64 → 3, Critic 24 → 64 → 64 → 1 |
| Parametros totales | No disponible de forma explícita; estimación a partir de las capas totalmente conectadas: Actor ≈ 6.275 y Critic ≈ 6.209 (total ≈ 12.484) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente RL sin contexto de tokens; observación de 24 características por paso) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante FP32 en `.npz`/`.zip`) |
| Idiomas soportados | No disponible (no es un modelo multilingüe) |
| Licencia | MIT |
| Formato de pesos | `.zip` (checkpoint Stable-Baselines3) y `.npz` (pesos NumPy para inferencia) |

## Arquitectura y entrenamiento

El modelo es una política PPO (Proximal Policy Optimization) implementada con Stable-Baselines3, compuesta por dos redes MLP independientes: una red Actor con arquitectura `24 → 64 → 64 → 3` que produce la distribución de probabilidad sobre 3 acciones discretas, y una red Critic con arquitectura `24 → 64 → 64 → 1` que estima el valor del estado. La observación de 24 características corresponde al estado del entorno Dino, extraído del motor C++17 headless.

El entrenamiento es continuo y automatizado: cada generación se entrena durante 300.000 pasos con hiperparámetros variables (learning rate en {0.0001, 0.0003} y coeficiente de entropía en {0.005, 0.015}, con semillas distintas por generación). El historial de 12 generaciones muestra una mejora desde una puntuación media de 140 (Gen 1) hasta 54.510 (Gen 5), y de ahí se estanca en 54.510 con std 333 hasta la Gen 12. Solo se promueve una nueva generación cuando su puntuación media supera la del campeón vigente, lo que explica que las generaciones 5 a 12 contengan el mismo modelo ligeramente promocionado o reevaluado.

## Capacidades

- Control de política discreta en el entorno Dino: seleccionar entre 3 acciones (saltar, agacharse, permanecer en suelo).
- Inferencia ligera mediante pesos NumPy (`champion.npz`), sin necesidad de PyTorch en producción.
- Reproducibilidad completa: semillas e hiperparámetros registrados por generación en `history.json`.
- Evaluación automatizada y promoción por criterio de puntuación media.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico ni capacidades lingüísticas.

## Casos de uso

- Benchmark de RL discreto de bajo coste: sirve para validar pipelines de entrenamiento PPO sin necesidad de GPU ni datasets extensos, ya que el entorno es un juego con recompensa determinista.
- Demostración de ciclo MLOps versionado: el patrón de registro por generación con `metadata.json` y `history.json` es reutilizable como plantilla para proyectos de RL en producción.
- Servido de bajo latencia en CPU: los pesos `.npz` (≈12.500 parámetros) permiten inferencia en microsegundos sin aceleración hardware.
- Investigación en estabilización de PPO: el historial muestra una meseta a partir de la Gen 5, lo que lo convierte en un caso de estudio sobre saturaciones de recompensa y ajuste de entropía.
- Educación en RL: el código del entorno headless en C++17 y el agente SB3 son fáciles de inspeccionar para explicar actor-critic.
- Integración en entornos de test automatizados de videojuegos: el agente puede sustituir a un bot heurístico en pruebas de regresión del motor.

## Benchmarks y rendimiento

| Métrica | Gen 1 | Gen 3 | Gen 4 | Gen 5-12 (campeón) |
|---|---|---|---|---|
| Puntuación media | 140.0 | 350.0 | 650.0 | 54.510.0 |
| Desviación estándar | 156.2 | 335.4 | 458.8 | 333.0 |
| Pasos de entrenamiento | 300.000 | 300.000 | 300.000 | 300.000 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB (pesos ≈ 50 KB en FP32); irrelevante para cualquier GPU.
- GPU recomendadas: ninguna en particular; CPU suficiente (inferencia en microsegundos).
- Cabe en cualquier consumer GPU y en CPU embebida.
- Opciones de despliegue: inferencia directa con NumPy sobre `champion.npz`; entrenamiento o reanudación con Stable-Baselines3 (requiere PyTorch); sin soporte nativo en vLLM, llama.cpp, Ollama o TGI (no son herramientas aplicables a un agente RL).
- Latencia y throughput: no disponibles de forma explícita; por el tamaño de la red se espera latencia sub-milisegundo por paso en CPU.

## Comparativa con modelos similares

La información proporcionada no incluye modelos comparables de la misma categoría (agentes PPO específicos del juego Dino). Como alternativa dentro de Stable-Baselines3 se puede señalar el propio algoritmo PPO de referencia de SB3 con red por defecto, pero no se dispone de datos de rendimiento comparativo. En consecuencia: no disponible.

## Limitaciones y advertencias

- Especialización extrema: solo resuelve el entorno Dino definido por el motor `dino-rl`; no generaliza a otras tareas.
- Meseta de rendimiento: a partir de la Gen 5 la puntuación media se congela en 54.510 pese a variar learning rate, entropía y semilla, lo que sugiere saturación del entorno o de la arquitectura.
- Sesgo de evaluación: la puntuación depende del motor y de la política de terminación del entorno; no es comparable con marcas humanas o de otros motores sin normalización.
- Licencia MIT: permite uso comercial, modificación y redistribución sin restricciones relevantes.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje generativo).
- No incluye tokenizador, idiomas ni contexto; cualquier expectativa de uso como LLM carece de fundamento.
- El repo reporta un tamaño de 0.0 GB, coherente con pesos minúsculos; verificar la integridad de los artefactos antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/AyaanSanadi1234/dino-rl-ppo
- Repositorio del proyecto: https://github.com/AyaanSanadi123/dino-rl
- Stable-Baselines3 (librería): no se proporcionan enlaces adicionales en la información disponible.
