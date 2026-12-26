# melos77/a2c-PandaReachDense-v3

## Resumen

`a2c-PandaReachDense-v3` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo A2C (Advantage Actor-Critic) mediante la librería Stable-Baselines3, publicado por el usuario `melos77`. No es un modelo de lenguaje: es una política neuronal para control robótico en el entorno `PandaReachDense-v3` de Panda-Gym, donde un brazo robótico Franka Panda debe llevar su efector final a menos de 5 cm de un objetivo generado aleatoriamente.

El entrenamiento se realizó como parte de la Unidad 6 del curso Deep RL de Hugging Face, con 100 000 pasos totales y cuatro entornos paralelos. La recompensa es densa y negativa: en cada paso se penaliza la distancia en metros al objetivo, de modo que un valor de 0 sería el óptimo teórico. La métrica declarada por el autor es un `mean_reward` de -0,21 ± 0,12 evaluado sobre 100 objetivos fijos eligiendo siempre la acción determinista.

Se trata de un artefacto pequeño (el repositorio ocupa 0,0 GB según Hugging Face), reproducible y de uso educativo, útil como referencia para replicar pipelines de RL con Stable-Baselines3 y para comparar entre algoritmos (A2C frente a PPO, SAC o TD3) sobre la misma tarea de manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | A2C (Advantage Actor-Critic), política neuronal implementada en Stable-Baselines3; no se detalla la topología de las redes actor y crítica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de RL sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (los pesos se guardan en formato nativo de Stable-Baselines3, no en GGUF ni safetensors) |
| Idiomas soportados | no disponible (modelo numérico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`a2c-PandaReachDense-v3.zip`) más estadísticas de normalización `vec_normalize.pkl` |

## Arquitectura y entrenamiento

El modelo sigue el algoritmo A2C, un método on-policy de gradiente de política con ventaja estimada mediante GAE, implementado sobre Stable-Baselines3. La política recibe la observación del entorno `PandaReachDense-v3` (Panda-Gym, construido sobre PyBullet) y devuelve una acción continua en el espacio de control del efector final. No se especifica en la model card el número de capas, neuronas ni parámetros de las redes actor y crítica.

Hiperparámetros declarados en la model card:

| Hiperparametro | Valor |
|---|---|
| Pasos de entrenamiento | 100 000 |
| Entornos paralelos (`arms`) | 4 |
| Tasa de aprendizaje | 0,0007 |
| `n_steps` | 5 |
| `gamma` | 0,99 |
| `gae_lambda` | 1,0 |
| `ent_coef` | 0,0 |

La evaluación se realizó sobre 100 objetivos fijos, siempre con acción determinista. No se menciona uso de RLHF, DPO ni técnicas adicionales como decodificación especulativa o atención lineal, por tratarse de un agente de control y no de un modelo generativo.

## Capacidades

- Control continuo de un brazo robótico Franka Panda en el entorno de simulación Panda-Gym.
- Tarea de alcance posicional (*reaching*): llevar el efector final a menos de 5 cm de un objetivo aleatorio.
- Política determinista explotable mediante `model.predict(obs, deterministic=True)`.
- Integración directa con el ecosistema Stable-Baselines3 para cargar pesos, reanudar entrenamiento o evaluar.
- Uso con `VecNormalize` para aplicar las estadísticas de normalización con las que fue entrenado.
- Evaluación reproducible sobre un conjunto fijo de 100 objetivos.
- No dispone de capacidades de generación de texto, código, visión, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Docencia en aprendizaje por refuerzo: sirve como ejemplo completo y ejecutable de la Unidad 6 del curso Deep RL de Hugging Face, con carga del modelo, reproducción con `VecNormalize` y evaluación determinista.
- Línea base para comparar algoritmos: permite medir `mean_reward` de A2C frente a PPO, SAC o TD3 sobre el mismo entorno `PandaReachDense-v3` con la misma semilla y presupuesto de pasos.
- Verificación de pipelines de RL: al ser un artefacto pequeño y autocontenido, se usa para comprobar que la cadena `panda-gym` + `PyBullet` + `stable-baselines3` + `huggingface_hub` funciona en un entorno nuevo o en CI.
- Simulación de maniobras de alcance en robótica: el agente puede renderizarse con `render_mode="human"` para visualizar la aproximación del brazo al objetivo y estudiar la convergencia de la política.
- Prototipado de controladores: su salida puede servir como referencia inicial para tareas de manipulación más complejas (PickAndPlace, Push, Slide) antes de entrenar desde cero.
- Estudio de sensibilidad a hiperparámetros: los valores declarados (`n_steps=5`, `gae_lambda=1.0`, `ent_coef=0.0`, `lr=0.0007`) permiten reproducir ablaciones sistemáticas sobre la misma tarea.
- Benchmark académico de bajo coste: al ejecutarse en CPU o en una GPU modesta, facilita repeticiones experimentales en lotes grandes sin requisitos de infraestructura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`):

| Modelo | Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|---|
| melos77/a2c-PandaReachDense-v3 | A2C | PandaReachDense-v3 | `mean_reward` | -0,21 ± 0,12 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros algoritmos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y la política de un agente A2C para PandaReachDense-v3 es de tamaño reducido; en la práctica cabe en CPU y en cualquier GPU con unos pocos cientos de MB de memoria libre.
- GPU recomendadas: no se especifican. Por el tamaño del artefacto, cualquier GPU (incluidas GTX 1060 o superiores) es más que suficiente; también es viable ejecutar únicamente en CPU.
- Encaje en GPU de consumo: sí, sin restricciones relevantes de memoria, aunque el renderizado con `render_mode="human"` depende de PyBullet y de la ventana gráfica más que de la GPU.
- Opciones de despliegue: carga mediante `Stable-Baselines3` (`A2C.load`), `huggingface_hub` (`hf_hub_download`) y el entorno `panda-gym`. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. Al ser una política pequeña y ejecutarse en PyBullet, el cuello de botella será normalmente la simulación física, no la inferencia de la red.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| melos77/a2c-PandaReachDense-v3 | A2C | PandaReachDense-v3 | no disponible | no aplica | no disponible | Hugging Face |
| Modelos PPO de la misma unidad del Deep RL de Hugging Face | PPO | PandaReachDense-v3 | no disponible | no aplica | no disponible | Hugging Face |
| Modelos SAC/TD3 sobre Panda-Gym | SAC, TD3 | PandaReachDense-v3 | no disponible | no aplica | no disponible | Repositorios de Stable-Baselines3 |

No se dispone de cifras de rendimiento comparadas en la información proporcionada, por lo que no se puede establecer un ranking numérico frente a PPO, SAC o TD3 en la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; en RL, el principal sesgo es de distribución, ya que la política está entrenada exclusivamente en el entorno simulado `PandaReachDense-v3` y podría no transferir a un brazo físico real.
- Rendimiento: el `mean_reward` declarado de -0,21 ± 0,12 implica una distancia media al objetivo del orden de decenas de centímetros en metros, coherente con un éxito solo parcial en la condición de alcanzar los 5 cm; además, la métrica no está verificada por terceros.
- Reproducibilidad: la evaluación se hizo sobre 100 objetivos fijos y con acciones deterministas, de modo que el resultado puede variar con otra semilla o con más pasos.
- Normalización: cargar solo el `.zip` sin `vec_normalize.pkl` degradará el comportamiento; es imprescindible aplicar las estadísticas de normalización con las que fue entrenado y desactivar la actualización durante la inferencia (`env.training = env.norm_reward = False`).
- Licencia: no disponible, lo que impide confirmar si se permite uso comercial o redistribución; conviene contactar con el autor antes de integrarlo en productos.
- Idiomas: no aplica; no es un modelo de lenguaje ni tiene capacidades multilingües.
- Contexto y cuantización: no aplican cuantizaciones GGUF/safetensors ni ventanas de contexto; el formato de pesos es exclusivo de Stable-Baselines3.
- Entorno: requiere `panda-gym` y PyBullet, con la compatibilidad de versiones correspondiente; cambios de versión pueden romper la carga de `vec_normalize.pkl`.
- Uso en producción: está concebido como ejercicio académico; para aplicaciones robóticas reales se recomienda validación en simulación con dominio aleatorizado y pruebas de seguridad en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melos77/a2c-PandaReachDense-v3
- Stable-Baselines3 (repositorio): https://github.com/DLR-RM/stable-baselines3
- Panda-Gym (entorno PandaReachDense-v3): https://github.com/qgallouedec/panda-gym
- Curso Deep RL de Hugging Face (Unidad 6): https://huggingface.co/deep-rl-course/unit6/introduction
