# mdeep14/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario mdeep14 en Hugging Face y sigue el formato estándar de los agentes generados con la librería `rl_zoo3` (antiguamente Stable-Baselines3 RL Zoo), que empaqueta el agente entrenado en un fichero `q-learning.pkl` junto con metadatos del entorno.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q almacenada como artefacto serializado que asigna valores de acción a pares estado-acción del entorno Taxi-v3. El entorno Taxi-v3 es un problema de cuadrícula de 5x5 con 500 estados discretos, cuatro destinos posibles y seis acciones (norte, sur, este, oeste, recoger pasajero y dejar pasajero), por lo que el agente es extremadamente ligero y su utilidad se limita a docencia, experimentación con algoritmos tabulares y validación de pipelines de RL.

Su relevancia es, por tanto, educativa y de referencia: sirve como ejemplo mínimo reproducible de un agente Q-Learning con una recompensa media declarada de 7,56 ± 2,71 en Taxi-v3, un resultado modesto que sugiere un entrenamiento limitado o una política no del todo convergida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-acción) |
| Parametros totales | no disponible (tabla Q discreta, sin recuento publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno Taxi-v3 con 500 estados discretos) |
| Tipos de cuantizacion | no aplica (artefacto `.pkl` serializado) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.pkl` (pickle de Python, fichero `q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clásico, un algoritmo de diferencias temporales off-policy que actualiza una tabla Q(s, a) mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. El espacio de estados de Taxi-v3 es finito y pequeño (500 estados), de modo que la tabla Q cabe holgadamente en memoria y no requiere aproximación funcional ni red neuronal.

No se dispone de información sobre hiperparámetros (tasa de aprendizaje, factor de descuento, política epsilon-greedy, número de episodios de entrenamiento) ni sobre la composición del proceso de entrenamiento, ya que la model card no los detalla. El fichero se distribuye como pickle y, según el ejemplo de uso de la model card, se carga con `load_from_hub` indicando `repo_id="mdeep14/q-Taxi-v3"` y `filename="q-learning.pkl"`, tras lo cual se instancia el entorno con `gym.make(model["env_id"])`. La model card advierte de que puede ser necesario ajustar atributos del entorno como `is_slippery=False`.

## Capacidades

- Resolución del entorno Taxi-v3: selecciona acciones discretas (movimiento y recogida/entrega de pasajero) para maximizar la recompensa acumulada.
- Política greedy derivada de la tabla Q entrenada, consultable por estado.
- Serialización portable en un único fichero `.pkl` cargable con las utilidades de `rl_zoo3`.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episódico del entorno Taxi-v3.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo mínimo y reproducible para explicar Q-Learning tabular, la actualización de Bellman y la política epsilon-greedy en un entorno de 500 estados.
- Validación de pipelines de RL: permite comprobar que la carga de artefactos con `load_from_hub`, la instanciación del entorno con Gymnasium y la evaluación episódica funcionan de extremo a extremo antes de escalar a entornos mayores.
- Pruebas de integración en CI: al ser un artefacto de tamaño despreciable (repo de 0,0 GB), puede incluirse en tests automáticos que verifican la compatibilidad de versiones de Gymnasium y de las utilidades de carga.
- Referencia comparativa de algoritmos: útil como línea base frente a agentes basados en redes (DQN, PPO) en Taxi-v3 para ilustrar el coste y el beneficio de la aproximación funcional.
- Demostraciones interactivas: se puede integrar en un cuaderno o una demo web que muestre la política del agente resolviendo el problema del taxi paso a paso.
- Reproducción de experimentos: sirve para replicar el resultado declarado de recompensa media 7,56 ± 2,71 y estudiar la varianza entre episodios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,56 ± 2,71 |

No se han publicado otros resultados de benchmarks en la información disponible. No hay comparación con otros agentes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el agente es una tabla Q tabular y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer: el repo ocupa 0,0 GB y el fichero `.pkl` es de tamaño mínimo.
- Opciones de despliegue: Python con Gymnasium y las utilidades de carga de `rl_zoo3` (`load_from_hub`); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una consulta de tabla, la latencia por paso es del orden de microsegundos y el cuello de botella es la simulación del entorno.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto/estados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 (mdeep14) | Q-Learning tabular | Taxi-v3 | 500 estados | no disponible | Hugging Face |
| Agentes `rl_zoo3` Taxi-v3 | Q-Learning tabular | Taxi-v3 | 500 estados | según repo original | Hugging Face / RL Zoo |
| Agentes DQN en Taxi-v3 | Deep Q-Network | Taxi-v3 | 500 estados | variable | implementaciones varias |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada; la comparación se limita a algoritmo, entorno y disponibilidad.

## Limitaciones y advertencias

- El resultado declarado (7,56 ± 2,71) no está verificado y una recompensa media de ese orden en Taxi-v3 indica una política lejos de la óptima (un agente bien entrenado suele superar 7-8 de forma estable, con menor varianza); conviene reentrenar o evaluar antes de usarlo como referencia.
- Sesgos conocidos: no aplica en el sentido de sesgos de lenguaje, pero la política puede estar sobreajustada a la configuración exacta del entorno (por ejemplo, `is_slippery`).
- Riesgo de alucinación: no aplica; el agente no genera texto.
- Limitaciones de contexto o idioma: no procesa lenguaje ni tiene ventana de contexto; está atado al espacio de estados de Taxi-v3.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; debe consultarse con el autor antes de reutilizarlo en producción.
- Caveat importante: el artefacto es un pickle de Python; cargar pickles de fuentes no confiables implica riesgo de ejecución de código, por lo que debe verificarse la procedencia.
- El repo tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdeep14/q-Taxi-v3
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- RL Zoo / rl_zoo3 (utilidades de carga y formato de agentes): https://github.com/DLR-RM/rl-baselines3-zoo
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
