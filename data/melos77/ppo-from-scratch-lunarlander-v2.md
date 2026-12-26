# melos77/ppo-from-scratch-LunarLander-v2

## Resumen
`melos77/ppo-from-scratch-LunarLander-v2` es un agente de reinforcement learning que implementa el algoritmo PPO (Proximal Policy Optimization) desde cero en PyTorch, sin emplear bibliotecas de RL como Stable-Baselines3 o RLlib. Lo desarrolla el usuario melos77 como resultado del trabajo de la unidad 8 del curso Deep RL de Hugging Face y resuelve el entorno LunarLander-v2 de Gymnasium, en el que un módulo debe aterrizar de forma controlada sobre una zona determinada.

No es un modelo de lenguaje, sino una política neuronal ligera (perceptrón multicapa de 8 entradas, dos capas ocultas de 64 unidades con activación tanh y 4 salidas discretas) entrenada con recolección de rollouts, Generalized Advantage Estimation, objetivo recortado y términos de valor y entropía. Con 1.000.000 de pasos de entorno y 16 entornos paralelos alcanza una recompensa media de 254,61 +/- 41,12 sobre 100 episodios de inicio fijo, un dato en línea con el umbral habitual de resolución del entorno (200 puntos) y relevante como ejemplo reproducible de implementación didáctica y verificable de PPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) para politica y funcion de valor; algoritmo PPO |
| Parametros totales | No disponible (la arquitectura declarada implica approx. 4.868 parametros en el actor: 8x64 + 64x64 + 64x4, sin sesgos contabilizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el entorno LunarLander-v2 proporciona observaciones de 8 dimensiones |
| Tipos de cuantizacion | No disponible; unica version float32 en PyTorch (`model.pt`) |
| Idiomas soportados | No aplica (modelo de reinforcement learning) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint de PyTorch (`model.pt`, carga con `weights_only=True`) |

## Arquitectura y entrenamiento
El agente implementa PPO escrito a mano en PyTorch. La política (actor) es un MLP de 8 entradas, dos capas ocultas de 64 neuronas con tanh y 4 salidas correspondientes a las acciones discretas del entorno. En inferencia se selecciona la acción con mayor valor (`argmax`). El algoritmo incluye recolección de rollouts, Generalized Advantage Estimation (GAE), el objetivo recortado de PPO y los términos de valor y entropía mencionados en la model card.

El entrenamiento declarado emplea 1.000.000 de timesteps totales, 16 entornos paralelos, 2.048 pasos de rollout, batch size de 64, 10 épocas por actualización, tasa de aprendizaje de 0,0003, gamma de 0,999, GAE lambda de 0,95, clip range de 0,2, ent_coef de 0,0, vf_coef de 0,5 y max_grad_norm de 0,5. La evaluación se realizó sobre 100 inicios fijos tomando siempre la acción más probable, con una recompensa media de 254,61 +/- 41,12. No hay información sobre composición de datos (al ser RL, la «fuente de datos» es el simulador LunarLander-v2 de Gymnasium) ni sobre PPO iteraciones o RLHF, que no aplican.

## Capacidades
- Control de un agente en el entorno LunarLander-v2 (aterrizaje controlado con 4 acciones discretas).
- Implementación didáctica de PPO desde cero sin bibliotecas de RL.
- Política determinista extraíble con `argmax` sobre la salida del actor.
- Checkpoint autocontenido en PyTorch, cargable con `torch.load(..., weights_only=True)`.
- No dispone de capacidades de generación de texto, visión, tool calling, agentes o multilingüismo.
- Reproducción de resultados de investigación y docencia sobre Deep RL.

## Casos de uso
- Docencia de reinforcement learning: se puede diseccionar el código de PPO (recolección de rollouts, GAE, objetivo recortado, término de valor) y comprobar que supera el umbral de 200 en LunarLander-v2.
- Prueba de entornos de simulación: uso del checkpoint como línea base al cambiar parámetros del simulador o al ajustar recompensas, verificando si la política mantiene la recompensa media.
- Investigación reproducible: emplear la semilla y configuración descritas (1M timesteps, 16 entornos, LR 3e-4, gamma 0.999) para replicar el entrenamiento y estudiar sensibilidad a hiperparámetros.
- Validación de infraestructura de entrenamiento: comprobar workers paralelos (n_envs=16), gestión de Gymnasium 0.29 con Box2D y servicios de descarga con `huggingface_hub`.
- Referencia para comparación de implementaciones: contrastar PPO hecho a mano con bibliotecas estándar (por ejemplo, Stable-Baselines3) en el mismo entorno y con la misma configuración.
- Demostración interactiva: renderizado con `render_mode="human"` para mostrar visualmente el aterrizaje del módulo y la selección estocástica/argmax de acciones.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index (no verificados externamente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | LunarLander-v2 | mean_reward | 254.61 +/- 41.12 |

Contexto: el umbral habitualmente considerado como «resuelto» en LunarLander-v2 es una recompensa media de 200, por lo que el valor declarado se sitúa por encima de ese umbral. La evaluación se realizó sobre 100 inicios fijos tomando siempre la acción más probable.

## Requisitos de hardware
- Se trata de un MLP de 4 capas y una dimensión de entrada de 8; no requiere GPU para inferencia ni para entrenamiento en un único proceso.
- GPU recomendadas: ninguna imprescindible; el entrenamiento de 1M de timesteps con 16 entornos es viable en CPU o en una GPU consumer de gama baja (por ejemplo, RTX 3060 o superior) por el paralelismo de entornos.
- Cabe en cualquier GPU consumer e incluso en ejecución solo CPU.
- Opciones de despliegue: Python con PyTorch y Gymnasium 0.29 (con Box2D) para ejecutar el agente; no dispone de formato GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a un checkpoint de RL.
- Latencia y throughput estimados: no disponible; al ser un MLP de tamaños de kilobitios, la inferencia por paso es del orden de microsegundos en CPU moderna (estimación no medida).

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `melos77/ppo-from-scratch-LunarLander-v2` | PPO (MLP) desde cero | No disponible | 254,61 +/- 41,12 en LunarLander-v2 (100 inicios) | No disponible | Hugging Face Hub |
| Implementaciones PPO de Stable-Baselines3 en LunarLander-v2 | PPO con biblioteca | No disponible | No disponible en la informacion facilitada | MIT (proyecto SB3) | Repositorio público |
| Otros checkpoints PPO para LunarLander-v2 en el Hub | PPO (MLP) | No disponible | No disponible en la informacion facilitada | Variable | Hugging Face Hub |

Se limita la comparativa a alternativas de la misma tarea (LunarLander-v2 con PPO) porque no se han proporcionado datos de benchmarks de los modelos comparables; los rangos de parámetros, contexto y licencia de esos modelos no están disponibles en la información facilitada.

## Limitaciones y advertencias
- Licencia no disponible: no se especifican términos de uso comercial; conviene contactar con el autor antes de reutilizarlo en producción o en material distribuido.
- No es un modelo fundacional: solo resuelve LunarLander-v2 y no transfiere a otros entornos sin reentrenamiento.
- Resultados no verificados (`verified: false` en el model-index); la media de 254,61 corresponde a 100 inicios fijos y selección argmax, por lo que no debe generalizarse a otras condiciones de evaluación.
- El término de entropía se entrenó con `ent_coef = 0.0`, lo que reduce la exploración y puede limitar la robustez ante distribuciones de estado distintas a las de entrenamiento.
- Dependencia explícita de Gymnasium 0.29 con Box2D; versiones incompatibles del entorno pueden romper la carga de pesos o el bucle de inferencia.
- Pesos orientados a un actor MLP concreto (arquitectura fijada en el README); cargarlos en una red distinta produce un `load_state_dict` fallido.
- Riesgo de sobreajuste a la estocasticidad del simulador y a las semillas de entrenamiento; no hay evaluación con múltiples semillas en la información facilitada.
- Repositorio de tamaño 0,0 GB y sin descargas ni likes en la fecha de la ficha: puede no haber sido validado por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/melos77/ppo-from-scratch-LunarLander-v2
- Curso Deep RL de Hugging Face (unidad 8, contexto didáctico): https://huggingface.co/deep-rl-course/unit8/introduction-to-ppo
- Documentación de Gymnasium y LunarLander-v2: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Implementación de referencia de PPO (Stable-Baselines3): https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- Artículo original de PPO (Schulman et al., 2017): https://arxiv.org/abs/1707.06347
- Paper de GAE (Schulman et al., 2015): https://arxiv.org/abs/1506.02438
- Nota: los resultados de la búsqueda web proporcionada (artículos de Booking.com y DW sobre destinos de viaje) no guardan relación con el modelo y se descartan.
