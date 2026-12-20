# domonkosmartin/cartpole-dqn-ppo-beadando

## Resumen

`domonkosmartin/cartpole-dqn-ppo-beadando` no es un modelo de lenguaje, sino un paquete de artefactos de aprendizaje por refuerzo (RL) para el entorno `CartPole-v1` de Gymnasium, entrenados con Stable-Baselines3. El repositorio contiene cuatro politicas entrenadas: DQN y PPO con la funcion de recompensa original, y DQN y PPO con una recompensa moldeada (reward shaping) aditiva que premia mantener el angulo y la posicion cerca de cero.

El autor lo publica como entrega academica ("beadando" significa tarea o entrega en hungaro) y el repositorio tiene un tamano de 0,0 GB con cero descargas y cero likes en el momento de la consulta. Su relevancia es puramente educativa: sirve como referencia reproducible de como el reward shaping afecta al aprendizaje en un entorno de control clasico y de la diferencia de convergencia entre un metodo off-policy (DQN) y uno on-policy (PPO) con el mismo presupuesto de pasos.

No hay informacion sobre arquitectura de red, numero de parametros, contexto ni licencia en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica/valor de Stable-Baselines3 para DQN y PPO (capas y unidades no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de observacion de 4 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | archivos ZIP de Stable-Baselines3 (`dqn_baseline.zip`, `ppo_baseline.zip`, `dqn_shaped.zip`, `ppo_shaped.zip`) |

## Arquitectura y entrenamiento

Se trata de agentes de RL tabular/neuronal sobre el entorno `CartPole-v1`, que observa cuatro variables de estado (posicion y velocidad del carro, angulo y velocidad angular del poste) y devuelve dos acciones discretas. El entrenamiento se realizo con Stable-Baselines3 en CPU, con `seed = 42`, `n_envs = 1` y un presupuesto solicitado de 100.000 pasos.

Hiperparametros declarados: DQN con `learning_rate = 0.0001`, `exploration_fraction = 0.1` y `target_update_interval = 1000`; PPO con `learning_rate = 0.0003`, `n_steps = 1024` y `batch_size = 64`. La variante con reward shaping usa la formula `r_new = r_orig + 0.2 * max(0, 1 - |theta| / theta_max) + 0.1 * max(0, 1 - |x| / x_max)`, es decir, bonificaciones acotadas por cercania del angulo y la posicion a cero. No se describe la topologia de las redes ni si se aplico normalizacion de observaciones.

## Capacidades

- Control de un pendulo invertido sobre carro en el entorno `CartPole-v1` de Gymnasium.
- Dos familias de algoritmos: DQN (off-policy, con red objetivo y exploracion epsilon-greedy) y PPO (on-policy, con recorte de ratio).
- Dos variantes de recompensa por algoritmo: original y con reward shaping aditivo.
- Evaluacion reproducible: el repositorio incluye `comparison_chart.png` con recompensa media de 100 episodios y tiempo de entrenamiento.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: comparar en clase o en un laboratorio la convergencia de DQN frente a PPO con el mismo presupuesto de 100.000 pasos, usando los ZIP como punto de partida reproducible.
- Estudio experimental de reward shaping: evaluar si la bonificacion por angulo y posicion mejora el retorno medio en DQN (104,31 frente a 110,39 en la tabla del autor) y si es irrelevante cuando PPO ya satura el entorno.
- Linea base para proyectos de RL: usar `ppo_baseline.zip` como referencia de politica que resuelve `CartPole-v1` al 100 % de exito en 500 pasos antes de probar algoritmos propios.
- Pruebas de infraestructura de evaluacion: validar pipelines de carga de modelos de Stable-Baselines3, registro de metricas y generacion de graficas con un caso de coste computacional minimo (menos de 80 segundos de entrenamiento en CPU).
- Analisis de sensibilidad a hiperparametros: partir de las configuraciones declaradas (`learning_rate`, `n_steps`, `batch_size`, `target_update_interval`) y variarlas sistematicamente.
- Reproduccion de resultados academicos: verificar la tabla de resultados del autor (media, desviacion, minimo, maximo y tasa de exito) con la semilla 42 fijada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, evaluados durante 100 episodios en el entorno original `CartPole-v1`:

| Modelo | Algoritmo | Recompensa | Pasos reales | Tiempo de entrenamiento (s) | Recompensa media (100 ep.) | Desviacion | Min | Max | Exito (500 pasos, %) |
|---|---|---|---|---|---|---|---|---|---|
| random_agent | Random | Base | 0 | 0,0 | 21,87 | 9,64 | 10,0 | 48,0 | 0,0 |
| dqn_baseline | DQN | Base | 100.000 | 58,34 | 104,31 | 9,08 | 88,0 | 129,0 | 0,0 |
| ppo_baseline | PPO | Base | 100.352 | 79,65 | 500,0 | 0,0 | 500,0 | 500,0 | 100,0 |
| dqn_shaped | DQN | Shaped | 100.000 | 58,31 | 110,39 | 17,94 | 85,0 | 184,0 | 0,0 |
| ppo_shaped | PPO | Shaped | 100.352 | 79,28 | 500,0 | 0,0 | 500,0 | 500,0 | 100,0 |

Lectura de los datos: PPO alcanza el maximo del entorno (500 pasos por episodio) con y sin shaping, mientras que DQN no llega a resolverlo en 100.000 pasos; el shaping mejora ligeramente la media de DQN (de 104,31 a 110,39) a costa de una mayor varianza (desviacion de 17,94 frente a 9,08). No hay benchmarks adicionales publicados.

## Requisitos de hardware

- Inferencia en CPU: los agentes se entrenaron con `device = "cpu"` y el entrenamiento completo de cada uno tardo entre 58 y 80 segundos, por lo que la evaluacion es viable en cualquier portatil.
- VRAM estimada: no disponible; no se requiere GPU.
- GPU recomendadas: no aplica; cualquier GPU es innecesaria para este entorno.
- Despliegue: carga mediante Stable-Baselines3 (`DQN.load` / `PPO.load`) sobre Gymnasium; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del entorno, cada paso de inferencia es una pasada de una red pequena y el cuello de botella es la simulacion de Gymnasium.

## Comparativa con modelos similares

| Aspecto | Este repositorio (DQN/PPO CartPole) | Stable-Baselines3 Zoo (CartPole-v1) | RL Baselines3 Zoo PPO CartPole | Implementaciones de referencia de CleanRL |
|---|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible | no disponible |
| Contexto | no aplica | no aplica | no aplica | no aplica |
| Rendimiento | PPO: 500,0 de media; DQN: 104,31-110,39 | Politica PPO que resuelve CartPole-v1 (no disponible el numero exacto en la informacion) | no disponible | No disponible en la informacion proporcionada |
| Licencia | no disponible | MIT (Stable-Baselines3) | MIT (Stable-Baselines3) | MIT (CleanRL) |
| Disponibilidad | Repo Hugging Face con 0 descargas | Repositorio oficial de Farama Foundation | Repositorio oficial de Farama Foundation | Repositorio GitHub de CleanRL |

La comparativa se limita a referencias del ecosistema porque la model card no cita modelos comparables ni resultados de terceros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, parametros, cuantizacion, idiomas).
- Presupuesto de entrenamiento muy corto (100.000 pasos): DQN no converge a una politica que resuelva el entorno, con 0 % de exito en 500 pasos.
- El reward shaping solo se probo en una semilla (`seed = 42`) y un unico entorno; no hay evidencia de generalizacion a otras semillas ni a otros entornos.
- La recompensa moldeada introduce un sesgo hacia el centro de la pista y angulo cero, lo que puede no ser deseable en variantes del entorno con perturbaciones.
- Licencia no declarada: no hay autorizacion explicita para uso comercial ni para redistribucion; conviene contactar con el autor antes de reutilizar los pesos.
- El repositorio tiene 0 descargas y 0 likes, y la model card esta en hungaro; la documentacion en ingles es inexistente.
- No se especifica la topologia de las redes ni los detalles de normalizacion, lo que dificulta la reproduccion exacta fuera de Stable-Baselines3.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/domonkosmartin/cartpole-dqn-ppo-beadando
- Stable-Baselines3 (libreria de entrenamiento citada): https://github.com/DLR-RM/stable-baselines3
- Gymnasium `CartPole-v1` (entorno citado): https://gymnasium.farama.org/environments/classic_control/cart_pole/
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
