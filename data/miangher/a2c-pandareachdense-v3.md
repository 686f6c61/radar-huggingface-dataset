# miangher/a2c-PandaReachDense-v3

## Resumen

`a2c-PandaReachDense-v3` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Advantage Actor-Critic (A2C) sobre el entorno robótico simulado `PandaReachDense-v3` de panda-gym, publicado por el usuario miangher en Hugging Face. Se trata de un artefacto educativo desarrollado como practica de la unidad 6 del curso de aprendizaje por refuerzo de Hugging Face, con pesos entrenados desde cero y evaluados tras 72.000 pasos de entrenamiento.

El modelo resuelve la tarea de alcance (reach) de un brazo robótico Panda en un entorno simulado con recompensa densa: el agente debe mover el efector final hasta una posicion objetivo en el espacio. No es un modelo de lenguaje ni una red neuronal de proposito general, sino una politica entrenada especificamente para este simulador, empaquetada en el formato `.zip` nativo de Stable-Baselines3.

Su relevancia es limitada fuera del ambito docente: sirve como ejemplo reproducible de un pipeline completo de entrenamiento y evaluacion de RL (entrenamiento, evaluacion sobre 50 episodios, registro de retornos y hash SHA-256 de los pesos), pero no esta pensado para produccion ni para transferencia a otros entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica MultiInputPolicy (MLP sobre observaciones de panda-gym), algoritmo A2C de Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de RL, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`model.zip`) |

## Arquitectura y entrenamiento

El agente emplea el algoritmo A2C (Advantage Actor-Critic) implementado en Stable-Baselines3 2.4.1 con una politica `MultiInputPolicy`, adecuada para observaciones con multiples componentes (tipicamente estado del brazo y posicion objetivo en panda-gym). El entorno es `PandaReachDense-v3` de panda-gym 3.0.7 sobre PyBullet 3.2.7, con recompensa densa.

El entrenamiento se realizo desde cero durante 72.000 pasos, automatizado localmente con asistencia de OpenAI Codex segun indica la model card. No se documenta el numero de semillas, hiperparametros concretos (learning rate, n_steps, ent_coef, etc.) ni la composicion exacta de la red, por lo que esos datos deben considerarse no disponibles. La evaluacion se hizo sobre 50 episodios, registrando retornos individuales y el hash SHA-256 de los pesos en un archivo `eval.json`.

## Capacidades

- Control de un brazo robótico simulado Panda en el entorno `PandaReachDense-v3` (tarea de alcance con recompensa densa).
- Inferencia determinista mediante `A2C.load("model.zip", device="cpu")` y `predict(obs, deterministic=True)` sobre el diccionario de observaciones sin normalizar.
- Ejecucion en CPU, sin necesidad de GPU para inferencia.
- Reproducibilidad parcial: la model card incluye retornos individuales y hash de pesos, aunque los resultados pueden variar con otras semillas.
- No soporta generacion de texto, codigo, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia y practicas de RL: sirve como referencia funcional para la unidad 6 del curso de aprendizaje por refuerzo de Hugging Face, permitiendo a estudiantes comparar su propia implementacion de A2C con un agente ya entrenado que supera el umbral de la practica (-3.5).
- Verificacion de pipelines de entrenamiento: el par `model.zip` + `eval.json` con hash SHA-256 permite comprobar que un pipeline local reproduce exactamente los pesos y los retornos registrados.
- Pruebas de integracion con Stable-Baselines3: util para validar la carga de politicas `MultiInputPolicy` y el flujo `load`/`predict` en entornos con observaciones en diccionario.
- Benchmarking de algoritmos en panda-gym: punto de partida para comparar A2C con PPO, SAC o TD3 sobre `PandaReachDense-v3` bajo el mismo presupuesto de 72.000 pasos.
- Experimentos de simulacion robotica educativa: permite visualizar el comportamiento de un brazo Panda en PyBullet sin entrenar desde cero, ahorrando el coste computacional del entrenamiento.
- Analisis de varianza entre semillas: dado que la model card advierte de que los resultados pueden variar con otras semillas, el agente sirve como baseline para estudiar la sensibilidad de A2C en tareas de recompensa densa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Tarea | Reinforcement Learning |
| Entorno / dataset | PandaReachDense-v3 |
| Mean reward | -0.2147 +/- 0.1030 |
| Episodios evaluados | 50 |
| Pasos de entrenamiento | 72.000 |
| Umbral de la practica | -3.5 |
| Resultado frente al umbral | -0.3177 puntos (por debajo del umbral, es decir, mejor) |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el propio autor indica `device="cpu"` en el ejemplo de carga; el modelo es lo suficientemente pequeno para ejecutarse sin GPU.
- GPU recomendadas: no disponible; no se requiere GPU para inferencia.
- Cabe en cualquier GPU consumer (y en CPU), dado que se trata de una politica MLP de RL, no de un modelo de lenguaje.
- Opciones de despliegue: Stable-Baselines3 2.4.1 con panda-gym 3.0.7 y PyBullet 3.2.7; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el agente es directamente comparable con otros entrenamientos de A2C, PPO o SAC sobre `PandaReachDense-v3` en panda-gym, pero no se han aportado cifras de esos modelos en esta ficha.

| Modelo | Algoritmo | Entorno | Mean reward | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| a2c-PandaReachDense-v3 (este) | A2C | PandaReachDense-v3 | -0.2147 +/- 0.1030 | no disponible | Hugging Face (miangher) |
| Alternativas A2C/PPO/SAC en panda-gym | no disponible | PandaReachDense-v3 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo educativo: la model card lo declara explicitamente como modelo educativo para este simulador; no esta pensado para produccion ni para entornos reales.
- No incluye los recursos del entorno: es necesario instalar panda-gym 3.0.7 y PyBullet 3.2.7 por separado para poder ejecutarlo.
- Resultados dependientes de la semilla: el autor advierte de que los retornos pueden variar con otras semillas; la recompensa media reportada corresponde a una unica ejecucion.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor.
- Metricas no verificadas: el model-index marca `verified: false`; los resultados son declarados por el autor.
- Sin datos de hiperparametros ni arquitectura exacta: dificulta la reproduccion fiel del entrenamiento.
- Sin soporte multilingue ni de texto: no es un modelo de lenguaje; cualquier uso fuera del entorno `PandaReachDense-v3` carece de sentido.
- Riesgo de sobreajuste al simulador: al entrenarse solo 72.000 pasos en un unico entorno, no se garantiza generalizacion a variaciones del entorno ni a otros simuladores.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/a2c-PandaReachDense-v3
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 6): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
