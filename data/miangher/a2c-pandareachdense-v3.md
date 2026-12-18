# miangher/a2c-PandaReachDense-v3

## Resumen

`miangher/a2c-PandaReachDense-v3` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Advantage Actor-Critic (A2C) sobre el entorno `PandaReachDense-v3` de panda-gym, un simulador de manipulacion robotica basado en PyBullet. Lo desarrolla Miguel Angel Hernandez Martinez (miangher) como practica de la unidad 6 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluacion automatizados localmente con asistencia de OpenAI Codex.

No es un modelo de lenguaje: es una politica neuronal para control robotico que recibe observaciones multimodales (estado del robot y del objetivo) y produce acciones continuas. Los pesos se entrenaron desde cero durante 72.000 pasos de entrenamiento y se empaquetan en formato `stable-baselines3` (`model.zip`), no en safetensors ni GGUF. Su relevancia es educativa y de referencia: documenta una ejecucion reproducible con metrica de evaluacion, retornos individuales y suma SHA-256 de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal A2C con `MultiInputPolicy` (Stable-Baselines3); arquitectura interna de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.zip` (Stable-Baselines3) |

## Arquitectura y entrenamiento

El agente es una politica A2C implementada con Stable-Baselines3 2.4.1 sobre panda-gym 3.0.7 y PyBullet 3.2.7. La politica `MultiInputPolicy` procesa un diccionario de observaciones sin normalizar, combinando entradas de distinta naturaleza propias del entorno `PandaReachDense-v3` (estado del brazo robotico y posicion del objetivo) para emitir acciones continuas de control. No se dispone del detalle de capas, dimensiones ocultas ni numero de parametros.

El entrenamiento se realizo desde cero durante 72.000 pasos, sin datos de composicion de dataset ni de tecnicas de ajuste adicionales (no aplica RLHF ni DPO en este paradigma). La evaluacion se automatizo y se midio sobre 50 episodios, registrando retornos individuales y la suma SHA-256 de los pesos en `eval.json`. El autor advierte que los resultados corresponden a esa ejecucion concreta y pueden variar con otras semillas.

## Capacidades

- Control continuo de un brazo robotico Panda para tareas de alcance de objetivo en el simulador `PandaReachDense-v3`.
- Inferencia determinista mediante `A2C.load("model.zip", device="cpu")` y `predict(obs, deterministic=True)` sobre el diccionario de observaciones sin normalizar.
- Ejecucion en CPU sin necesidad de GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Practica educativa de aprendizaje por refuerzo: sirve como ejemplo reproducible de un flujo completo de entrenamiento, evaluacion y publicacion con A2C en el curso de Hugging Face, incluyendo metrica y verificacion de pesos.
- Referencia de linea base en control robotico simulado: permite comparar recompensas medias frente a otros algoritmos (PPO, SAC, DQN) sobre el mismo entorno `PandaReachDense-v3`.
- Validacion de pipelines de entrenamiento automatizado: el proyecto demuestra la automatizacion local del entrenamiento y la evaluacion, util para montar flujos de CI en experimentos de RL.
- Pruebas de integracion con panda-gym y PyBullet: el agente se carga directamente con Stable-Baselines3 y permite verificar la compatibilidad de versiones (SB3 2.4.1, panda-gym 3.0.7, PyBullet 3.2.7).
- Demostracion de inferencia en CPU: adecuado para entornos sin GPU donde se quiera ejecutar una politica RL ligera en simulacion.
- Analisis de variabilidad entre semillas: los retornos individuales en `eval.json` permiten estudiar la dispersion de resultados y la reproducibilidad del entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | PandaReachDense-v3 | Mean reward | -0.2147 +/- 0.1030 |

Segun la model card, tras 72.000 pasos de entrenamiento y 50 episodios evaluados, la recompensa media fue -0.2147 con desviacion estandar poblacional de 0.1030, lo que da **-0.3177 puntos** al restarlas. El umbral de la practica es -3.5. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente `device="cpu"`; no se requiere GPU.
- VRAM estimada: no disponible; el tamano del repo es de 0.0 GB, lo que sugiere un modelo muy pequeno.
- GPU recomendadas: no aplica; cualquier CPU es suficiente para la inferencia.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue: carga directa con Stable-Baselines3 (`A2C.load`) sobre panda-gym y PyBullet; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio ecosistema del curso de Hugging Face incluye agentes PPO y DQN sobre entornos panda-gym, pero no se aportan datos de parametros, contexto, rendimiento ni licencia de esos modelos.

## Limitaciones y advertencias

- Modelo educativo para este simulador concreto; no se incluyen los recursos del entorno, que deben instalarse por separado (panda-gym, PyBullet).
- Los resultados corresponden a una unica ejecucion y pueden variar con otras semillas.
- La recompensa media es negativa (-0.2147 +/- 0.1030); el rendimiento es limitado y no consta que supere el umbral de la practica de forma holgada.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, vision ni multilingues.
- No se dispone de informacion sobre sesgos, alucinacion ni restricciones adicionales de produccion.
- La arquitectura interna y el numero de parametros no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/a2c-PandaReachDense-v3
- Perfil de Hugging Face del autor: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de aprendizaje por refuerzo de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
