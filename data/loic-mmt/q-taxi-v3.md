# loic-mmt/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo publicado por el usuario loic-mmt en Hugging Face. Se trata de una Q-table entrenada con el algoritmo Q-learning sobre el entorno Taxi-v3 de Gymnasium, implementada desde cero con NumPy, sin redes neuronales ni pesos en el sentido habitual del aprendizaje profundo.

El modelo resuelve el problema de navegación y recogida/entrega de pasajeros del entorno Taxi-v3: el agente debe recoger a un pasajero en una de cuatro localizaciones y dejarlo en su destino dentro de una cuadrícula de 5x5, gestionando 500 estados discretos y 6 acciones posibles. El artefacto resultante es un diccionario serializado en `q-learning.pkl` que contiene la Q-table y los parámetros del entorno.

Su relevancia es principalmente didáctica y de referencia: es un ejemplo mínimo, reproducible y de coste computacional nulo que permite estudiar el flujo completo de entrenamiento, evaluación y publicación de un agente tabular en el ecosistema de Hugging Face, incluyendo el uso de `model-index` para declarar métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (Q-table, sin red neuronal) |
| Parametros totales | No aplica: tabla de 500 estados x 6 acciones (3000 entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica: entorno discreto de 500 estados |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-learning off-policy tabular, el algoritmo clásico de diferencias temporales. La política se representa mediante una Q-table almacenada en NumPy, con una fila por estado (500 en Taxi-v3) y una columna por acción (6 acciones). No existe aproximación funcional, red neuronal, vectorización de estados ni mecanismo de atención: el valor Q(s, a) se almacena y actualiza directamente.

El entrenamiento se realizó con Gymnasium durante 25.000 episodios sobre el entorno Taxi-v3. La model card no detalla hiperparámetros como la tasa de aprendizaje, el factor de descuento, la política epsilon-greedy ni el esquema de decaimiento de exploración; tampoco indica si hubo múltiples semillas de entrenamiento. La evaluación se realizó sobre 100 episodios de test, obteniendo una recompensa media de 7,50 con una desviación típica de 2,71 y un score de clasificación de 4,79.

## Capacidades

- Selección de acciones discretas en entornos con espacio de estados y acciones finitos (Taxi-v3: 500 estados, 6 acciones).
- Política greedy determinista: dada una observación `state`, la acción óptima según la tabla es `int(np.argmax(qtable[state]))`.
- Recuperación directa de los hiperparámetros del entorno almacenados en el diccionario (`env_id`, `env_kwargs`) para reconstruir el entorno con `gym.make`.
- No soporta tool calling, function calling, generación de texto, visión, audio, razonamiento multi-paso libre ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de mecanismos de decodificación especulativa.

## Casos de uso

- Docencia de aprendizaje por refuerzo: permite mostrar de forma completa el ciclo entrenamiento-evaluación-publicación en Hugging Face con un agente tabular de coste nulo y resultados reproducibles.
- Verificación de pipelines de RL: integrable en tests de CI para comprobar que los scripts de carga de `q-learning.pkl`, creación del entorno y ejecución de la política greedy funcionan tras cambios en el código.
- Línea base en experimentos con Taxi-v3: al ser un Q-learning tabular estándar, sirve como referencia mínima frente a métodos con aproximación funcional, DQN o aprendizaje profundo por refuerzo.
- Prototipado de entornos Gymnasium personalizados: el patrón de guardado de `env_id` y `env_kwargs` dentro del diccionario del modelo se puede reutilizar para otros entornos discretos.
- Demostración de metadatos `model-index`: útil como plantilla para declarar métricas de RL en la model card y validar su visualización en Hugging Face.
- Análisis comparativo de algoritmos tabulares: la Q-table resultante se puede inspeccionar estado a estado para estudiar la política aprendida y compararla con soluciones óptimas mediante programación dinámica.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.5000 +/- 2.7111 | No |
| reinforcement-learning | Taxi-v3 | score | 4.79 | No |

Evaluación declarada: 100 episodios de test, recompensa media de 7,50, desviación típica de 2,71 y score de clasificación de 4,79. Se comparan con una política aleatoria implícita del entorno Taxi-v3, que ronda recompensas negativas, pero la model card no incluye comparaciones formales con otros agentes ni detalles del protocolo de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. La Q-table ocupa 3000 entradas numéricas, es decir, unos pocos kilobytes en memoria RAM.
- GPU recomendada: ninguna. La inferencia consiste en un `argmax` de NumPy sobre una fila de la tabla.
- Cabe en cualquier hardware, incluido un portatil sin GPU, una CPU embebida o un contenedor sin acelerador.
- Opciones de despliegue: ejecución directa con Python, NumPy y Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI, ya que el artefacto es un pickle con una tabla, no pesos de un modelo de lenguaje.
- Latencia y throughput estimados: microsegundos por decisión; no se han publicado medidas formales. El cuello de botella en producción sería el propio entorno Gymnasium, no la política.

## Comparativa con modelos similares

| Modelo | Metodo | Entorno | Recompensa declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 (loic-mmt) | Q-learning tabular con NumPy, 25.000 episodios | Taxi-v3 | 7.50 +/- 2.71 | No disponible | Hugging Face, 0 descargas, 0 likes |
| Q-learning tabular de referencia (Gymnasium) | Q-learning tabular | Taxi-v3 | No disponible en los datos | No aplica | Tutorial oficial del entorno |
| DQN sobre Taxi-v3 (implementaciones academicas) | Deep Q-Network | Taxi-v3 | No disponible en los datos | Variable segun implementacion | Repos publicos |
| SARSA sobre Taxi-v3 | SARSA tabular | Taxi-v3 | No disponible en los datos | No aplica | Tutoriales y repos publicos |

No se dispone de cifras oficiales de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a método y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. La model card no menciona sesgos ni análisis de equidad; al tratarse de un entorno sintetico, no hay datos personales implicados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la política greedy puede explotar estados de la Q-table poco visitados durante el entrenamiento y devolver acciones suboptimas. La desviacion tipica de 2,71 sobre una media de 7,50 indica una variabilidad considerable entre episodios.
- Limitaciones de contexto o idioma: la política solo es valida para el espacio exacto de Taxi-v3 (500 estados, 6 acciones). No generaliza a entornos con distinta topologia ni a estados continuos.
- Restricciones de licencia: la licencia no esta declarada en Hugging Face, por lo que no se puede asumir uso comercial sin consultar al autor.
- Advertencia de seguridad: el artefacto es un archivo `pickle`, formato que puede ejecutar codigo arbitrario al deserializarse. Debe cargarse unicamente en entornos de confianza o en sandboxes aislados.
- Los hiperparametros de entrenamiento (alpha, gamma, epsilon) no estan documentados, lo que dificulta reproducir exactamente los resultados decl
