# 202020-gif/deep-rl-a2c-reach

## Resumen
`deep-rl-a2c-reach` es un agente de aprendizaje por refuerzo entrenado con Stable-Baselines3 2.7.1 sobre el entorno `PandaReachDense-v3` (simulacion robótica de manipulador en PyBullet/ManiSkill-like). Emplea el algoritmo Advantage Actor-Critic (A2C) sobre una política multi-input y se entrenó durante 60 000 pasos de interacción. El autor lo publica como artefacto reproducible: pesos `a2c.zip`, estadísticas de normalización `vecnormalize.pkl` y retornos brutos en `returns.csv`.

El modelo alcanza un retorno medio de -0,2453 (desviación estándar poblacional 0,3022) evaluado sobre 100 episodios con semillas deterministas (60300 + índice de episodio). La recompensa negativa indica que la tarea no está resuelta de forma consistente: el brazo se aproxima al objetivo pero no lo mantiene dentro del umbral de éxito con fiabilidad. Es relevante como referencia mínima y reproducible de pipeline RL para robótica, no como política lista para producción.

El repositorio está vacío en peso (0,0 GB según Hugging Face), por lo que los artefactos citados en la model card (`a2c.zip`, `vecnormalize.pkl`, `returns.csv`) no figuran en los metadatos del repo en el momento de redactar esta ficha. No es un modelo de lenguaje: los campos de arquitectura de transformers, cuantizaciones y contexto no aplican.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor-Critic A2C (Stable-Baselines3 2.7.1) con política multi-input |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (agente RL) |
| Tipos de cuantización | no aplica (pesos en formato `.zip` de SB3) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.zip` (Stable-Baselines3), más `vecnormalize.pkl` y `returns.csv` |

| Campo adicional | Valor |
|---|---|
| Entorno de entrenamiento | `PandaReachDense-v3` |
| Pasos de entrenamiento | 60 000 |
| Versión de librería | stable-baselines3 2.7.1 |
| Vectorización | `DummyVecEnv` (una única instancia del entorno) |
| Normalización observación/recompensa | `VecNormalize` (cargar con `training=False`, `norm_reward=False`) |
| Evaluación | `evaluate_policy` con `deterministic=True`, 1 episodio, semilla 60300 + índice |

## Arquitectura y entrenamiento
Se trata de un agente A2C (Advantage Actor-Critic) implementado con Stable-Baselines3. A2C es un método on-policy síncrono que actualiza simultáneamente una política (actor) y una función de valor (crítico) usando ventajas calculadas con `n` pasos. La política es "multi-input", pensada para combinar observaciones heterogéneas del entorno robótico (típicamente estado de articulaciones y posición del objetivo en `PandaReachDense-v3`).

El entrenamiento consistió en 60 000 pasos de interacción sobre una sola instancia del entorno envuelta en `DummyVecEnv`, sin paralelismo de rollouts. Se aplicó `VecNormalize` sobre observaciones y recompensas; para evaluar hay que fijar `training=False` y `norm_reward=False` antes de usar `VecNormalize.load("vecnormalize.pkl", venv)`. La evaluación se realizó cargando `A2C.load("a2c.zip")` y ejecutando `evaluate_policy` con `deterministic=True` para un episodio, repitiendo con semilla 60300 + índice del episodio para generar 100 retornos. El entorno es de recompensa densa (`Dense`), es decir, la recompensa mide proximidad al objetivo en cada paso, lo que suaviza el gradiente de aprendizaje pero no garantiza éxito.

## Capacidades
- Control de política continua en un entorno simulado de manipulador: genera acciones de bajo nivel para mover el efector hacia un objetivo.
- Aprendizaje por refuerzo con método actor-critic (A2C) y valoración con función de ventaja.
- Reproducibilidad determinista: el autor documenta el esquema de semillas (60300 + índice de episodio) y el modo determinista de evaluación.
- Manejo de observaciones heterogéneas mediante política multi-input.
- No dispone de generación de texto, código, visión, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso
- Referencia de línea base en RL de manipuladores: permite comparar A2C sobre `PandaReachDense-v3` contra PPO, SAC o TD3 usando exactamente las mismas condiciones de entorno y semillas.
- Validación de pipelines de entrenamiento personalizados: el script se puede reutilizar para comprobar que `VecNormalize`, `DummyVecEnv` y `evaluate_policy` se comportan como se espera antes de escalar a otras tareas.
- Depuración de la configuración de `VecNormalize`: evaluar el agente requiere cargar `vecnormalize.pkl` con `training=False` y `norm_reward=False`; si el retorno se degrada, se ha cargado mal, lo que sirve como test de regresión del guardado/carga de estadísticas.
- Experimentos de aula o laboratorio sobre RL on-policy: A2C con 60 000 pasos y un solo entorno es barato de entrenar y reproduce bien, ideal para enseñar ventajas, retorno normalizado y determinismo.
- Benchmark de simulación robótica: el retorno medio de -0,2453 y la desviación de 0,3022 permiten fijar umbrales de aceptación para nuevos agentes; un retorno superior con menos pasos indicaría mejora real.
- Comparación de métodos de evaluación: `evaluate_policy` con 1 episodio por semilla frente a 100 episodios muestra el impacto de la varianza en tareas de recompensa densa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Tarea | Entorno | Métrica | Valor |
|---|---|---|---|
| Reinforcement learning | PandaReachDense-v3 | Mean reward | -0,24533422 ± 0,30215863 |
| Reinforcement learning | PandaReachDense-v3 | Retorno medio menos desviación estándar | -0,547493 |

Notas de la model card: los 100 retornos registrados tienen media -0,245334 y desviación estándar poblacional 0,302159; los datos brutos están en `returns.csv`. Todos los valores están marcados como `verified: false` en el model-index.

## Requisitos de hardware
- Inferencia de este agente: CPU suficiente. Es un actor-critic pequeño; entrenamiento con 60 000 pasos en un solo entorno corre en CPU en minutos.
- VRAM estimada: no disponible; al no publicarse la configuración de red ni el tamaño de los pesos, no se puede calcular. A2C con MLP en entorno ManiSkill-like típicamente opera en decenas de MB.
- GPU recomendadas: no necesarias; cualquier GPU moderna aceleraría el entrenamiento, pero no es requisito.
- Cabe en consumidor: sí, sin problema; incluso en un portátil sin GPU.
- Despliegue: `stable-baselines3` 2.7.1 (`A2C.load`, `VecNormalize.load`), Python con el entorno `PandaReachDense-v3` instalado. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Método | Entorno | Pasos | Mean reward | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deep-rl-a2c-reach | A2C, multi-input | PandaReachDense-v3 | 60 000 | -0,2453 ± 0,3022 | no disponible | Hugging Face (`202020-gif/deep-rl-a2c-reach`) |
| Alternativas A2C/PPO/SAC sobre `PandaReachDense-v3` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han localizado en la información proporcionada modelos comparables con resultados publicados en `PandaReachDense-v3`; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias
- Rendimiento bajo: retorno medio negativo (-0,2453) y desviación estándar mayor que la media en magnitud (0,3022), lo que indica alta variabilidad episodio a episodio y ejecución de la tarea poco fiable.
- Licencia no declarada: no se especifica licencia en el repositorio; uso comercial y redistribución quedan en un limbo legal.
- El repositorio aparece con tamaño 0,0 GB: los artefactos `a2c.zip`, `vecnormalize.pkl` y `returns.csv` no están presentes en los metadatos; sin ellos no es posible reproducir la evaluación.
- Carga incorrecta de `VecNormalize` (`training=True` o `norm_reward=True`) altera por completo el resultado; es una fuente frecuente de errores.
- Dependencia fuerte del entorno: requiere exactamente `PandaReachDense-v3` y Stable-Baselines3 2.7.1 para reproducir el agente.
- Cero descargas y cero likes: no hay validación externa de la comunidad sobre la calidad del artefacto.
- Los benchmarks son autodeclarados y no verificados (`verified: false`).
- Es un agente RL especializado, no un modelo de lenguaje: no soporta texto, código, diálogo, tool calling ni multilingüismo.

## Enlaces
- Hugging Face: https://huggingface.co/202020-gif/deep-rl-a2c-reach
- Sin más enlaces (papers, blogs, repos o demos) disponibles en la búsqueda web.
