# kyrillvovk/taxiv3model

## Resumen

`kyrillvovk/taxiv3model` es un agente de aprendizaje por refuerzo basado en Q-learning tabular entrenado para resolver el entorno `Taxi-v3` de Gymnasium. Lo publica el usuario kyrillvovk en Hugging Face como artefacto de un experimento de entrenamiento, no como un modelo de lenguaje: no contiene pesos de red neuronal en el sentido habitual, sino una tabla Q serializada en un fichero `q-learning.pkl`.

El objetivo del entorno `Taxi-v3` es recoger un pasajero en una de cuatro paradas y dejarlo en su destino dentro de una cuadrícula de 5x5, con un espacio de estados discreto de 500 estados y 6 acciones. El agente declara una recompensa media de 7,50 +/- 2,94 en la métrica `mean_reward` sobre el conjunto de evaluación `Taxi-v3`, un resultado modesto que sugiere un entrenamiento incompleto o una política todavía lejos de la convergencia óptima (el máximo teórico del entorno ronda los 20 puntos por episodio).

Su relevancia es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline de RL con `stable-baselines3` y `rl-zoo3`, y como referencia para comparar implementaciones propias de Q-learning en un entorno clásico de control discreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q sobre espacio de estados discreto) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3, sin pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El modelo implementa Q-learning, un algoritmo de diferencias temporales off-policy que actualiza una tabla Q(`s`, `a`) mediante la regla de Bellman con tasa de aprendizaje y factor de descuento. El entorno `Taxi-v3` de Gymnasium tiene 500 estados (25 posiciones del taxi x 5 posibles ubicaciones del pasajero x 4 destinos) y 6 acciones (norte, sur, este, oeste, recoger y dejar). La tabla Q resultante es, por tanto, de dimensiones 500 x 6.

No se dispone de información sobre hiperparámetros de entrenamiento (tasa de aprendizaje, gamma, epsilon de exploración, número de episodios, política de decaimiento) ni sobre si se empleó una implementación propia o una librería como `stable-baselines3`. La model card indica explícitamente "custom-implementation" en las etiquetas, lo que apunta a una implementación propia del algoritmo. Tampoco se documenta si hubo evaluación separada, semillas múltiples ni criterios de parada.

## Capacidades

- Resolución del entorno `Taxi-v3` de Gymnasium mediante política greedy derivada de la tabla Q.
- Aprendizaje por refuerzo tabular en espacios de estados y acciones discretos.
- Carga directa desde el Hub mediante `load_from_hub(repo_id="kyrillvovk/taxiv3model", filename="q-learning.pkl")`.
- Integración con `gym.make(model["env_id"])` para reconstruir el entorno de evaluación.
- No soporta generación de texto, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo reproducible de Q-learning tabular sobre un entorno clásico, permitiendo a estudiantes inspeccionar la tabla Q y comparar políticas.
- Comparación de implementaciones propias: servir de referencia para validar una implementación casera de Q-learning frente a una política publicada con recompensa media conocida (7,50 +/- 2,94).
- Depuración de pipelines de RL con Gymnasium: comprobar que el flujo de carga desde el Hub, reconstrucción del entorno y evaluación con `evaluate_policy` funciona correctamente antes de escalar a entornos más complejos.
- Análisis de convergencia: estudiar por qué una recompensa media de 7,50 indica una política subóptima en Taxi-v3 (el óptimo ronda 20) y qué hiperparámetros podrían corregirlo.
- Benchmarking de entornos discretos: usar el agente como baseline débil en experimentos que comparen Q-learning tabular con Deep Q-Networks o métodos basados en política.
- Reproducción de experimentos académicos: integrar el agente en cuadernos de Jupyter para ilustrar la diferencia entre políticas aleatorias (recompensa media negativa) y políticas aprendidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| Taxi-v3 | mean_reward | 7,50 +/- 2,94 | no |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El agente es una tabla Q de 500 x 6 valores en un fichero pickle de tamaño despreciable (el repositorio ocupa 0,0 GB).
- GPU recomendadas: no aplica. La inferencia es una consulta a un diccionario o array en CPU.
- Cabe en cualquier CPU, incluidos entornos sin GPU y dispositivos embebidos.
- Opciones de despliegue: Python con `gymnasium`, `stable-baselines3` o `rl-zoo3`; carga mediante `load_from_hub` o `pickle.load` directo.
- Latencia y throughput: no disponibles; en la práctica la inferencia es una búsqueda en tabla con coste O(1) por paso.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyrillvovk/taxiv3model | Q-learning tabular | Taxi-v3 | 7,50 +/- 2,94 | no disponible | Hugging Face |
| sb3/ppo-Taxi-v3 (rl-zoo3) | PPO | Taxi-v3 | no disponible en esta ficha | MIT (habitual en rl-zoo3) | Hugging Face |
| sb3/dqn-Taxi-v3 (rl-zoo3) | DQN | Taxi-v3 | no disponible en esta ficha | MIT (habitual en rl-zoo3) | Hugging Face |
| sb3/a2c-Taxi-v3 (rl-zoo3) | A2C | Taxi-v3 | no disponible en esta ficha | MIT (habitual en rl-zoo3) | Hugging Face |

La comparativa se limita a señalar la existencia de agentes equivalentes publicados por el proyecto `rl-zoo3` de Stable-Baselines3 sobre el mismo entorno; no se dispone de sus métricas en la información proporcionada para establecer una comparación numérica directa.

## Limitaciones y advertencias

- La recompensa media declarada (7,50 +/- 2,94) es baja para Taxi-v3, donde una política convergida suele superar los 7 puntos de forma estable y acercarse a 20; sugiere entrenamiento insuficiente o hiperparámetros no ajustados.
- La métrica está marcada como `verified: false`; no ha sido validada por un tercero.
- El fichero de pesos es un pickle de Python: cargarlo implica ejecutar código arbitrario si el fichero no es de confianza. Se recomienda inspeccionarlo o cargarlo en un entorno aislado.
- No se especifica la licencia, por lo que el uso comercial queda en un limbo legal y no debería asumirse permitido.
- El modelo solo es válido para el entorno `Taxi-v3` con la configuración empleada durante el entrenamiento; la model card advierte de que pueden faltar atributos como `is_slippery=False` al reconstruir el entorno.
- No hay información sobre semillas, número de episodios de entrenamiento ni metodología de evaluación, lo que dificulta la reproducibilidad.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni emplearse en tareas de generación, razonamiento o diálogo.

## Enlaces

- Hugging Face: https://huggingface.co/kyrillvovk/taxiv3model
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- RL Zoo3 (agentes de referencia sobre Taxi-v3): https://github.com/DLR-RM/rl-baselines3-zoo
