# AndrewAitken123/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado mediante Q-learning tabular para resolver el entorno Taxi-v3 de OpenAI Gym. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una implementacion de Q-learning que aprende una tabla de valores Q para las 500 combinaciones de estado del entorno Taxi-v3 (25 posiciones del taxi × 5 posiciones de pasajero × 4 destinos). Lo publica el usuario AndrewAitken123 en Hugging Face como repositorio de pesos serializados en formato pickle.

El modelo resuelve el problema clasico de planificacion en un grid world: recoger un pasajero en una de las cuatro paradas y dejarlo en su destino con el menor coste de recompensa posible. Es relevante como referencia educativa y como baseline reproducible para comparar algoritmos de RL, no como componente de produccion. El repositorio tiene un tamano de 0.0 GB, lo que confirma que los pesos son una tabla Q de pequeno tamano y no un conjunto de parametros neuronales.

La informacion disponible es muy limitada: no hay licencia declarada, no se especifican idiomas (no aplica), y la model card es la plantilla generada automaticamente por el framework de Hugging Face para agentes de RL. El unico dato de rendimiento es el `mean_reward` declarado por el autor, no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (no neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados × 6 acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-learning tabular clasico, sin red neuronal. El agente mantiene una tabla Q indexada por el estado discreto del entorno Taxi-v3 (500 estados) y las 6 acciones posibles (mover norte, sur, este, oeste, recoger pasajero, dejar pasajero). El entrenamiento se realiza mediante actualizaciones de Bellman con una politica epsilon-greedy, tipicamente durante un numero elevado de episodios hasta la convergencia de la tabla.

No se dispone de informacion sobre hiperparametros (tasa de aprendizaje, factor de descuento, epsilon, numero de episodios), composicion del dataset (el entorno es determinista en su dinamica base, con opcion `is_slippery`), ni sobre tecnicas de mejora como Double Q-learning o DQN. La model card indica que el usuario debe verificar atributos del entorno como `is_slippery=False` al cargar el modelo, lo que sugiere que el agente fue entrenado en la variante determinista del entorno.

## Capacidades

- Resolucion del entorno Taxi-v3 de OpenAI Gym: recogida y entrega de pasajeros en un grid world de 5×5.
- Politica greedy derivada de la tabla Q aprendida, con rendimiento declarado de recompensa media positiva.
- Carga mediante `load_from_hub` con el fichero `q-learning.pkl`.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del entorno.
- No tiene capacidades multilingues, de vision, audio ni generacion de texto.
- No dispone de modo thinking ni de agentes generales.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo minimo y reproducible de Q-learning tabular para explicar la ecuacion de Bellman y la exploracion epsilon-greedy en un entorno discreto.
- Baseline de comparacion: permite contrastar implementaciones propias de Q-learning, SARSA o DQN contra un agente ya entrenado en Taxi-v3.
- Validacion de pipelines de RL: util para comprobar que un entorno Gym, un wrapper de carga de modelos y un bucle de evaluacion funcionan de extremo a extremo.
- Pruebas de integracion en frameworks de agentes: al ser un artefacto pequeno y rapido de cargar, sirve para testear sistemas de registro y despliegue de modelos de RL.
- Demostraciones interactivas: se puede visualizar la politica aprendida en un notebook para mostrar como el agente optimiza la ruta de recogida y entrega.
- Investigacion sobre generalizacion en entornos discretos: punto de partida para estudiar transferencia a variantes como `is_slippery=True` o a entornos similares (FrozenLake).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.52 +/- 2.62 |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor de recompensa media positiva indica que el agente completa episodios con exito, aunque la desviacion tipica de 2.62 sugiere variabilidad entre episodios de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q ocupa unos pocos kilobytes.
- GPU recomendadas: no requiere GPU; se ejecuta en CPU sin problema.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluida Raspberry Pi.
- Opciones de despliegue: carga directa con `load_from_hub` desde Hugging Face, ejecucion en Python con Gym/Gymnasium; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: despreciables; una consulta a la tabla Q es una operacion de acceso a diccionario o array, del orden de microsegundos.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AndrewAitken123/q-Taxi-v3 | Taxi-v3 | Q-learning | 7.52 +/- 2.62 | no disponible | Hugging Face |
| KraTUZen/q-Taxi-v3 | Taxi-v3 | Q-learning | no disponible (menciona politica optima) | no disponible | Hugging Face |
| Learnix-AI-Lab/q-Taxi-v3 | FrozenLake-v1 (segun su card) | Q-learning | no disponible | no disponible | Hugging Face |

Los tres son artefactos de Q-learning tabular de la misma familia de entornos Gym. No hay datos suficientes para una comparacion cuantitativa rigurosa entre ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite prompts.
- Sesgos conocidos: no aplica en el sentido habitual; su comportamiento esta limitado a la politica aprendida en Taxi-v3.
- Riesgo de alucinacion: no aplica; el agente solo selecciona acciones de un conjunto finito.
- Limitaciones de contexto o idioma: no aplica; el estado es discreto y el entorno no tiene lenguaje.
- Restricciones de licencia: la licencia no esta declarada, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Caveat de produccion: los pesos estan en pickle, formato que puede ejecutar codigo arbitrario al deserializarse; conviene cargarlos solo desde fuentes de confianza o migrarlos a un formato seguro como JSON o NumPy.
- La recompensa declarada no esta verificada (`verified: false`) y la model card no documenta hiperparametros ni protocolo de evaluacion.
- El agente probablemente fue entrenado con `is_slippery=False`; su comportamiento en la variante estocastica del entorno puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/AndrewAitken123/q-Taxi-v3
- Repositorio similar KraTUZen/q-Taxi-v3: https://huggingface.co/KraTUZen/q-Taxi-v3
- Repositorio similar Learnix-AI-Lab/q-Taxi-v3: https://huggingface.co/Learnix-AI-Lab/q-Taxi-v3
- Implementacion de referencia en GitHub (lhvy): https://github.com/lhvy/Taxi-v3-Q-Learning
- Implementacion de referencia en GitHub (Mehrab-Kalantari): https://github.com/Mehrab-Kalantari/Taxi-v3-Q-Learning
- Ficha en BimAnt Model Zoo: https://zoo.bimant.com/model/102134
