# domonkosmartin/cartpole-dqn-ppo-beadando

## Resumen

`domonkosmartin/cartpole-dqn-ppo-beadando` es un repositorio de artefactos de aprendizaje por refuerzo publicado por el usuario domonkosmartin el 20 de diciembre de 2026. No es un modelo de lenguaje: contiene cuatro políticas entrenadas con Stable-Baselines3 sobre el entorno `CartPole-v1` de Gymnasium, correspondientes a dos algoritmos (DQN y PPO) y a dos configuraciones de recompensa (original y con *reward shaping* aditivo). El objetivo del trabajo es comparar el comportamiento de DQN y PPO bajo un presupuesto fijo de 100.000 pasos y evaluar el efecto de una función de recompensa conformada.

El interés del repositorio es fundamentalmente didáctico: ilustra cómo PPO, con un presupuesto de entorno comparable (100.352 pasos efectivos), alcanza el máximo de 500 pasos por episodio en el 100 % de las evaluaciones, mientras que DQN se queda en un retorno medio de 104,31 (configuración base) y 110,39 (configuración conformada), sin resolver el entorno. La inclusión de una gráfica comparativa de retorno medio y tiempo de entrenamiento refuerza su uso como material de referencia para comparativas de algoritmos en entornos de control clásico.

El tamaño del repositorio es de 0,0 GB según la plataforma, sin licencia, idiomas ni pipeline declarados. Los artefactos se distribuyen como ficheros `.zip` de Stable-Baselines3, no como pesos de un modelo de lenguaje ni en formatos como safetensors o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal generativa: políticas de aprendizaje por refuerzo (DQN y PPO) implementadas con Stable-Baselines3 sobre Gymnasium `CartPole-v1` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; entorno de control con observaciones de 4 dimensiones) |
| Tipos de cuantizacion | No disponible (artefactos `.zip` de Stable-Baselines3, sin cuantizacion) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`dqn_baseline.zip`, `ppo_baseline.zip`, `dqn_shaped.zip`, `ppo_shaped.zip`); gráfica en PNG (`comparison_chart.png`) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias de algoritmos de aprendizaje por refuerzo profundo. DQN se entrenó con `learning_rate = 0.0001`, `exploration_fraction = 0.1` y `target_update_interval = 1000`. PPO se entrenó con `learning_rate = 0.0003`, `n_steps = 1024` y `batch_size = 64`. En ambos casos se fijó `seed = 42`, `n_envs = 1`, `device = "cpu"` y un presupuesto solicitado de 100.000 pasos; PPO ejecutó 100.352 pasos efectivos por la recolección en bloques de 1024.

Se comparan dos funciones de recompensa. La configuración base usa la recompensa original de `CartPole-v1`. La configuración conformada aplica la fórmula aditiva `r_new = r_orig + 0.2 * max(0, 1 - |theta| / theta_max) + 0.1 * max(0, 1 - |x| / x_max)`, que premia el mantenimiento del ángulo del mástil y de la posición del carro cerca del centro. No se especifica la arquitectura interna de las redes (número de capas, unidades ocultas) ni el número de tokens o datos de entrenamiento, que no aplican en este dominio. No hay RLHF ni DPO: el entrenamiento es puramente de refuerzo sobre el simulador.

## Capacidades

- Control de un péndulo invertido sobre carro en el entorno `CartPole-v1`: dos acciones discretas (empujar a izquierda o derecha) a partir de una observación de 4 valores (posición del carro, velocidad del carro, ángulo del mástil, velocidad angular).
- Políticas PPO (`ppo_baseline.zip` y `ppo_shaped.zip`) que resuelven el entorno: retorno medio de 500,0 con desviación estándar 0,0 y tasa de éxito del 100 % en 100 episodios de evaluación.
- Políticas DQN (`dqn_baseline.zip` y `dqn_shaped.zip`) que no resuelven el entorno dentro del presupuesto: retorno medio de 104,31 y 110,39 respectivamente, con tasa de éxito del 0 % a 500 pasos.
- Agente aleatorio de referencia (`random_agent`) con retorno medio de 21,87 y desviación estándar de 9,64.
- No hay soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve para mostrar en clase la diferencia entre un método *off-policy* con replay (DQN) y un método *on-policy* (PPO) bajo el mismo presupuesto de interacciones, usando los `.zip` directamente con Stable-Baselines3.
- Evaluación del *reward shaping*: comparar `dqn_baseline.zip` frente a `dqn_shaped.zip` permite ilustrar que una recompensa conformada mejora el retorno medio (110,39 frente a 104,31) pero también aumenta la varianza (desviación de 17,94 frente a 9,08) y no garantiza la resolución del entorno.
- Calibración de presupuestos de entrenamiento: los datos de tiempo de entrenamiento en CPU (58,0 a 80,9 segundos para 100.000-100.352 pasos) permiten estimar coste computacional de experimentos de refuerzo en entornos ligeros.
- Referencia base para nuevos experimentos: las configuraciones de hiperparámetros documentadas (`seed = 42`, tasas de aprendizaje, `n_steps`, `target_update_interval`) actúan como línea base reproducible para probar otros algoritmos (A2C, SAC, TD3 adaptados) en `CartPole-v1`.
- Integración en pipelines de evaluación de políticas: los ficheros `.zip` pueden cargarse con `stable_baselines3.DQN.load` y `stable_baselines3.PPO.load` para ejecutar bucles de evaluación automatizados contra Gymnasium.
- Generación de material gráfico de comparativas: `comparison_chart.png` sirve como figura lista para informes o entradas de blog sobre retorno medio y tiempo de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluación sobre 100 episodios en el entorno original `CartPole-v1`:

| Modelo | Algoritmo | Recompensa | Pasos efectivos | Tiempo de entrenamiento (s) | Retorno medio (100 ep.) | Desviación | Mín | Máx | Éxito (500 pasos, %) |
|---|---|---|---|---|---|---|---|---|---|
| random_agent | Random | Base | 0 | 0,0 | 21,87 | 9,64 | 10,0 | 48,0 | 0,0 |
| dqn_baseline | DQN | Base | 100.000 | 58,68 | 104,31 | 9,08 | 88,0 | 129,0 | 0,0 |
| ppo_baseline | PPO | Base | 100.352 | 80,58 | 500,0 | 0,0 | 500,0 | 500,0 | 100,0 |
| dqn_shaped | DQN | Shaped | 100.000 | 58,0 | 110,39 | 17,94 | 85,0 | 184,0 | 0,0 |
| ppo_shaped | PPO | Shaped | 100.352 | 80,9 | 500,0 | 0,0 | 500,0 | 500,0 | 100,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de ningún otro benchmark de modelos de lenguaje, dado que el objeto no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento y la evaluación se ejecutaron con `device = "cpu"`, con tiempos de entrenamiento de 58,0 a 80,9 segundos por 100.000-100.352 pasos; la inferencia de una política de `CartPole-v1` es trivial en CPU.
- VRAM estimada: no disponible; las políticas de DQN y PPO para observaciones de 4 dimensiones y 2 acciones ocupan del orden de kilobytes a megabytes de parámetros, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: no aplica; no se documenta uso de GPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es innecesaria y no aporta ventaja medible en este entorno.
- Cabe en GPU consumer: sí, aunque no es necesario; también en CPU de un portátil.
- Opciones de despliegue: carga con Stable-Baselines3 (`DQN.load`, `PPO.load`) sobre Gymnasium; no se ha publicado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles de forma explícita; los tiempos de entrenamiento publicados (58,0-80,9 s para 100.000-100.352 pasos) implican del orden de miles de pasos por segundo en CPU, extremadamente rápidos para la escala de la tarea.

## Comparativa con modelos similares

| Aspecto | domonkosmartin/cartpole-dqn-ppo-beadando (PPO) | domonkosmartin/cartpole-dqn-ppo-beadando (DQN) | Políticas estándar de Stable-Baselines3 para CartPole-v1 |
|---|---|---|---|
| Algoritmo | PPO | DQN | DQN, PPO, A2C, entre otros |
| Parámetros | No disponible | No disponible | No disponible (dependen de la configuración) |
| Contexto | No aplica (observación de 4 dimensiones) | No aplica (observación de 4 dimensiones) | No aplica |
| Retorno medio (100 ep.) | 500,0 (base y shaped) | 104,31 (base) / 110,39 (shaped) | No publicados en los datos disponibles |
| Éxito a 500 pasos | 100 % | 0 % | No disponible |
| Licencia | No disponible | No disponible | MIT (biblioteca Stable-Baselines3; no confirmado para este repo) |
| Disponibilidad | Hugging Face, `.zip` | Hugging Face, `.zip` | Paquete `stable_baselines3` vía pip |

No se dispone de datos de otros repositorios comparables dentro de la información proporcionada, por lo que la comparación se limita a los cuatro artefactos del propio repositorio y a la referencia general a la biblioteca Stable-Baselines3.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni tiene capacidades de visión, audio o tool calling. Cualquier expectativa de ese tipo es incorrecta.
- Licencia no declarada: la ausencia de licencia impide asumir permisos de uso comercial o de redistribución; conviene contactar con el autor antes de reutilizar los artefactos en producción.
- Entorno trivial y específico: el rendimiento solo está validado en `CartPole-v1`, con observaciones de 4 dimensiones y 2 acciones; no hay evidencia de generalización a otros entornos ni de robustez ante perturbaciones.
- DQN no resuelve la tarea con 100.000 pasos: las políticas DQN publicadas tienen un 0 % de éxito a 500 pasos, por lo que no son adecuadas como solución de control del péndulo invertido.
- Evaluación limitada: los resultados proceden de 100 episodios con una única semilla (`seed = 42`); no hay intervalos de confianza entre semillas ni estudios de reproducibilidad.
- El *reward shaping* no mejora de forma concluyente a DQN: el retorno medio sube de 104,31 a 110,39, pero la desviación estándar casi se duplica (de 9,08 a 17,94), lo que sugiere mayor inestabilidad.
- Documentación mínima: faltan detalles de arquitectura de las redes, número de parámetros, licencia e idioma; el repositorio no declara pipeline ni metadatos de modelo en la plataforma.
- Tamaño del repositorio 0,0 GB reportado por la plataforma: puede indicar artefactos muy pequeños o un redondeo; conviene verificar los ficheros antes de descargar.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo.

## Enlaces

- Hugging Face: [domonkosmartin/cartpole-dqn-ppo-beadando](https://huggingface.co/domonkosmartin/cartpole-dqn-ppo-beadando)
- Ficheros citados en la model card: `dqn_baseline.zip`, `ppo_baseline.zip`, `dqn_shaped.zip`, `ppo_shaped.zip`, `comparison_chart.png` (disponibles en la ruta del repositorio en Hugging Face)
- Entorno de referencia: Gymnasium `CartPole-v1` (bases de la información publicada por el autor; enlace no incluido en los datos disponibles)
- Biblioteca de entrenamiento mencionada por el autor: Stable-Baselines3 (enlace no incluido en los datos disponibles)
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos.
