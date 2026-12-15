# miangher/q-learning-Taxi-v3

## Resumen

`miangher/q-learning-Taxi-v3` es una tabla Q (Q-table) entrenada mediante Q-learning tabular para resolver el entorno Taxi-v3 de Gymnasium, un problema clásico de control discreto con 500 estados y 6 acciones. Lo desarrolla el usuario miangher como práctica de la unidad 2 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluación automatizados localmente con asistencia de OpenAI Codex.

No se trata de una red neuronal ni de un modelo de lenguaje: los pesos son una matriz de valores Q de 500x6 almacenada en un archivo NumPy (`qtable.npy`), y la política se extrae seleccionando la acción con mayor valor Q para cada estado. Su relevancia es puramente educativa y de referencia: sirve como ejemplo reproducible de un pipeline de RL tabular con métricas verificables (recompensa media y desviación estándar sobre 100 episodios) y umbral de superación documentado.

El entrenamiento se realizó desde cero con exploración épsilon-greedy durante 25.000 episodios y un total de 449.747 pasos, y la evaluación sobre las 100 semillas del cuaderno del curso arroja una recompensa media de 7,5600 con una desviación estándar poblacional de 2,7067.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q de 500 estados x 6 acciones) |
| Parametros totales | 3.000 valores Q (500 x 6) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de un paso; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (los valores Q se almacenan en NumPy, sin cuantizacion documentada) |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NumPy (`qtable.npy`, cargado con `allow_pickle=False`) y `eval.json` con retornos y suma SHA-256 |

## Arquitectura y entrenamiento

El modelo es una tabla Q tabular sin función de aproximación: 500 estados del entorno Taxi-v3 por 6 acciones. El entrenamiento emplea Q-learning con política de exploración épsilon-greedy durante 25.000 episodios, acumulando 449.747 pasos de entorno. Los pesos se inicializan y entrenan desde cero; no hay red neuronal, ni replay buffer, ni target network, ni proceso de RLHF o DPO.

La evaluación se realiza con la política voraz (`argmax` sobre la fila del estado) sobre 100 episodios correspondientes a las 100 semillas del cuaderno del curso. El archivo `eval.json` documenta los retornos individuales y la suma SHA-256 de los pesos para trazabilidad. La innovación técnica es mínima por diseño: el interés está en la reproducibilidad del pipeline y en la verificación de la métrica frente al umbral de la práctica (4 puntos).

## Capacidades

- Control discreto en el entorno Taxi-v3: selecciona una de las 6 acciones (norte, sur, este, oeste, recoger, dejar) para cada uno de los 500 estados.
- Política voraz determinista extraíble con `int(q[estado].argmax())`.
- Evaluación reproducible sobre semillas fijas con retornos individuales registrados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del bucle episódico del entorno.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Docencia de RL tabular: usar la tabla Q como ejemplo resuelto de Q-learning para ilustrar convergencia, exploración épsilon-greedy y evaluación voraz en un entorno de 500 estados.
- Verificación de pipelines de entrenamiento: comparar la recompensa media y la desviación estándar obtenidas con las reportadas (7,5600 +/- 2,7067) para validar que un pipeline propio reproduce el resultado.
- Referencia de trazabilidad: emplear `eval.json` y la suma SHA-256 de los pesos como plantilla para registrar artefactos de evaluación en prácticas y trabajos académicos.
- Punto de partida para experimentos de comparación: sustituir Q-learning tabular por SARSA, Double Q-learning o aproximación con redes y medir la diferencia frente a esta línea base.
- Integración en un bucle de simulación: cargar `qtable.npy` con NumPy y consultar la acción voraz en cada paso del entorno Taxi-v3 dentro de un script de evaluación propio.
- Material de aula para discutir varianza en evaluación: los 100 retornos individuales permiten analizar la dispersión (desviación estándar 2,7067) y el margen sobre el umbral de 4 puntos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Dataset | Tarea |
|---|---|---|---|
| Mean reward | 7,5600 +/- 2,7067 | Taxi-v3 | Reinforcement Learning |

El autor indica que, tras 449.747 pasos de entrenamiento, la recompensa media sobre 100 episodios fue 7,5600 con desviación estándar poblacional 2,7067, lo que deja 4,8533 puntos por encima del umbral de la práctica (4). Los resultados corresponden a esa ejecución concreta y pueden variar con otras semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; la tabla Q ocupa 3.000 valores (del orden de decenas de kilobytes en punto flotante).
- GPU recomendadas: no se requiere GPU; la inferencia es una consulta `argmax` sobre una fila de 6 valores.
- Cabe en cualquier equipo, incluido CPU de gama baja y dispositivos embebidos.
- Opciones de despliegue: Python con NumPy (`np.load("qtable.npy", allow_pickle=False)`); no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por la naturaleza tabular, la consulta es de coste constante y muy bajo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en Taxi-v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| miangher/q-learning-Taxi-v3 | Q-learning tabular | 3.000 valores Q | no aplica | 7,5600 +/- 2,7067 (100 episodios) | no disponible | Hugging Face |
| SARSA tabular en Taxi-v3 | RL tabular on-policy | 3.000 valores Q | no aplica | no disponible | no disponible | no disponible |
| DQN en Taxi-v3 | Aproximación con red neuronal | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos publicados en la información proporcionada para alternativas de la misma tarea.

## Limitaciones y advertencias

- Modelo específico del simulador Taxi-v3: no generaliza a otros entornos ni a problemas con espacio de estados continuo.
- No es un modelo de lenguaje ni un agente conversacional; no admite prompts, texto ni tool calling.
- La licencia no está declarada, por lo que el uso comercial queda sin marco explícito y debe consultarse con el autor.
- La recompensa media de 7,5600 con desviación estándar 2,7067 indica variabilidad apreciable entre episodios; conviene evaluar con más semillas antes de extraer conclusiones.
- Los resultados son de una única ejecución y pueden variar con otras semillas, tal como advierte el propio autor.
- No se incluyen los recursos del entorno; es necesario disponer de Gymnasium con Taxi-v3 para ejecutar la política.
- Los resultados del model-index están marcados como no verificados (`verified: false`).
- Riesgo de alucinación: no aplica, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/q-learning-Taxi-v3
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 2): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
