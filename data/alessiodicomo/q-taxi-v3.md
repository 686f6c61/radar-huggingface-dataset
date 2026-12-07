# alessiodicomo/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado mediante Q-Learning tabular para resolver el entorno Taxi-v3 de Gym. Lo desarrolla el usuario alessiodicomo como parte de la Unidad 2 del Hugging Face Deep RL Course, y se publica en Hugging Face Hub con el pipeline `reinforcement-learning`. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada en formato pickle que se carga con la utilidad `load_from_hub` y se ejecuta contra el entorno `gym.make(model["env_id"])`.

El problema que resuelve es el clasico de Taxi-v3: un agente debe recoger a un pasajero en una de las cuatro paradas de una cuadricula 5x5 y dejarlo en su destino, con un espacio de estados discreto de 500 estados y 6 acciones. La relevancia es fundamentalmente didactica: sirve como referencia minima y reproducible de un agente Q-Learning funcional, no como componente para produccion. El autor declara un `mean_reward` de 7.56 +/- 2.71 en el conjunto de evaluacion, sin verificacion externa.

El repositorio ocupa 0.0 GB y no declara licencia, idiomas ni arquitectura neuronal. Cualquier uso fuera del entorno Taxi-v3 carece de sentido, ya que la politica aprendida esta indexada a los 500 estados discretos de ese entorno concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q sobre espacio de estados discreto) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3; el autor no declara dimensiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos serializados en pickle, no cuantizables) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning clasico, un metodo de aprendizaje por refuerzo off-policy y sin modelo. El agente mantiene una tabla Q que asocia cada par (estado, accion) con un valor estimado de retorno, y actualiza dichos valores mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. En Taxi-v3 el espacio de estados es finito y pequeno (500 estados), por lo que la representacion tabular es suficiente y no requiere aproximacion funcional.

El entrenamiento se realizo sobre el entorno Taxi-v3 en el marco del Hugging Face Deep RL Course (Unidad 2). La model card no detalla hiperparametros como la tasa de aprendizaje, el factor de descuento, la politica de exploracion (epsilon-greedy u otra) ni el numero de episodios. Tampoco indica si se aplico decaimiento de epsilon, ni la semilla utilizada. El artefacto final se guarda como un diccionario serializado en pickle que contiene, como minimo, la tabla Q y el identificador del entorno (`env_id`).

## Capacidades

- Resolucion del entorno Taxi-v3: selecciona acciones (moverse norte, sur, este, oeste, recoger pasajero, dejar pasajero) a partir del estado discreto observado.
- Politica greedy determinista derivada de la tabla Q aprendida.
- Carga directa desde el Hub mediante `load_from_hub` con el fichero `q-learning.pkl`.
- Integracion con Gym a traves de `gym.make(model["env_id"])`.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo minimo y ejecutable de Q-Learning tabular para ilustrar la actualizacion de Bellman y la exploracion epsilon-greedy en un entorno con espacio de estados finito.
- Verificacion de pipelines de RL: al ser un artefacto pequeno y con una recompensa media declarada, permite comprobar que un entorno de evaluacion y las utilidades de carga del Hub funcionan correctamente.
- Baseline en experimentos con Taxi-v3: cualquier propuesta nueva (DQN, policy gradient, etc.) puede compararse contra este agente tabular para medir la mejora sobre el `mean_reward` de 7.56.
- Reproduccion de tutoriales del Deep RL Course: encaja directamente en la Unidad 2 del curso y permite reproducir el flujo de entrenamiento, guardado y publicacion en el Hub.
- Pruebas de integracion de Gym: util para validar versiones de Gym/Gymnasium y la API de entornos discretos en pipelines de CI, dado el reducido tamano del artefacto.
- Demostraciones de carga desde el Hub: ejemplo de como descargar y ejecutar un modelo de RL alojado en Hugging Face sin infraestructura adicional.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.56 +/- 2.71 |

No se han publicado en la informacion disponible otros resultados de benchmarks ni comparaciones con agentes alternativos sobre Taxi-v3.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es una consulta a una tabla en memoria y puede ejecutarse en CPU.
- GPU recomendadas: ninguna; cualquier CPU es suficiente.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos sin acelerador.
- Despliegue: no aplican servidores de inferencia como vLLM, TGI o llama.cpp; el uso previsto es cargar el pickle con `load_from_hub` y ejecutar el bucle del entorno con Gym.
- Latencia y throughput: no disponibles; dependen del bucle de simulacion del entorno, no del modelo en si.

## Comparativa con modelos similares

| Modelo | Metodo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 (alessiodicomo) | Q-Learning tabular | Taxi-v3 | 7.56 +/- 2.71 (declarado) | no disponible | Hugging Face Hub |
| Agentes Q-Learning del Deep RL Course | Q-Learning tabular | Taxi-v3 | no disponible | no disponible | Hugging Face Hub (multiples autores) |
| DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | no disponible | no disponible | Implementaciones de referencia en repos publicos |

No se dispone de datos comparativos verificados en la informacion proporcionada; las alternativas se citan por categoria y no por resultados medidos.

## Limitaciones y advertencias

- La politica aprendida solo es valida para el entorno Taxi-v3; no generaliza a otros entornos ni a variaciones del mapa o del numero de paradas.
- El `mean_reward` de 7.56 +/- 2.71 esta declarado por el autor y marcado como no verificado; la desviacion tipica es elevada en relacion con la media, lo que sugiere alta varianza entre episodios.
- No se declara licencia, por lo que el uso comercial queda sin marco juridico claro y debe consultarse con el autor.
- El formato pickle puede ejecutar codigo arbitrario al deserializarse; cargar solo ficheros de fuentes de confianza y en entornos aislados.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingues ni de generacion, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- No se documentan hiperparametros ni semilla, lo que limita la reproducibilidad exacta del entrenamiento.
- No apto para produccion en tareas del mundo real; su valor es didactico y como baseline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/q-Taxi-v3
- Hugging Face Deep RL Course: https://huggingface.co/deep-rl-course/unit0/introduction
- Entorno Taxi-v3 (Gym): https://gymnasium.farama.org/environments/toy_text/taxi/
