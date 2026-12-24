# miangher/q-learning-Taxi-v3

## Resumen

`miangher/q-learning-Taxi-v3` es una práctica de la unidad 2 del curso de aprendizaje por refuerzo de Hugging Face, publicada por Miguel Angel Hernandez Martinez (miangher). No es un modelo de lenguaje neuronal: es una tabla Q entrenada mediante programación de un agente sobre el entorno Taxi-v3 de Gymnasium, con 500 estados y 6 acciones discretas.

El problema que resuelve es el clásico de control tabular en un MDP pequeño: recoger y dejar pasajeros en una parrilla de 5x5 con estaciones de recogida y destino. Su relevancia es puramente didáctica y reproducible: el entrenamiento se automatizó localmente con asistencia de OpenAI Codex, los pesos se entrenaron desde cero y los resultados de evaluación se declaran con intervalos.

El repositorio ocupa 0,0 GB en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026 y actualizado el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q de 500 estados x 6 acciones, sin red neuronal) |
| Parametros totales | 3.000 entradas (500 estados x 6 acciones); no es un modelo neuronal con parametros entrenables por gradiente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; el agente observa un estado discreto) |
| Tipos de cuantizacion | no disponible (no aplica; la tabla se almacena en NumPy) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `qtable.npy` (matriz NumPy cargada con `np.load(..., allow_pickle=False)`) |

## Arquitectura y entrenamiento

La arquitectura es una tabla Q estandar para el entorno Taxi-v3: 500 estados fila a fila y 6 acciones, sin representacion neuronal ni generalizacion entre estados. El entrenamiento se realizó desde cero durante 449.747 pasos y 25.000 episodios de exploracion epsilon-greedy, con posterior evaluacion de la politica voraz sobre las 100 semillas del cuaderno del curso. No se documenta tasa de aprendizaje, factor de descuento, decaimiento de epsilon ni composicion del dataset, ya que el entorno genera la experiencia al interactuar.

La innovacion tecnica es nula a proposito: el objetivo es una implementacion reproducible y verificable. El autor indica que el entrenamiento y la evaluacion se automatizaron localmente con asistencia de OpenAI Codex, y que el archivo `eval.json` contiene los retornos individuales de los 100 episodios ademas de la suma SHA-256 de los pesos para comprobar integridad. La model card advierte explicitamente que los resultados corresponden a esa ejecucion concreta y pueden variar con otras semillas.

## Capacidades

- Politica de control en el entorno Taxi-v3: recoger al pasajero y llevarlo a su destino en una parrilla de 5x5 con 4 estaciones de recogida y 4 de destino.
- Seleccion de accion voraz a partir de la observacion: `int(q[estado].argmax())` con NumPy.
- Inspeccion tabular: la tabla Q es directamente legible para depuracion y visualizacion de valores por estado.
- Reproducibilidad de evaluacion: 100 episodios con semillas fijas y registro de retornos individuales en `eval.json`.
- No soporta tool calling, function calling, agentes multi-paso generales, generacion de texto, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.
- No incluye los recursos del entorno; require Gymnasium y Taxi-v3 para su ejecucion.

## Casos de uso

- Docencia y aprendizaje por refuerzo: ejemplo de referencia para entender Q-learning tabular, epsilon-greedy y evaluacion por politica voraz, ya con un umbral de practica de 4 puntos superado.
- Comparacion de hiperparametros: dado que el entorno es determinista en transiciones de estado, sirve como linea base sobre la que medir el efecto de epsilon, alpha o gamma sin coste computacional apreciable.
- Verificacion de pipelines de RL: el par `qtable.npy` y `eval.json` con SHA-256 de los pesos permite montar una prueba de extremo a extremo en CI que compruebe que la politica cargada reproduce un retorno minimo.
- Analisis del espacio de estados: la tabla completa de 500x6 permite visualizar los valores Q de todos los estados y detectar regiones con aprendizaje incompleto.
- Prototipos de simulacion de despacho: el MDP del taxi (recoger y dejar pasajeros con coste de movimiento) es una abstraccion usable para ilustrar logicas de routing en charlas y clase.
- Validacion de entornos Gymnasium: el agente es un consumidor trivial del entorno y sirve para comprobar que una instalacion de Taxi-v3 y sus semillas funcionan correctamente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, no verificados (`verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | Taxi-v3 | Mean reward | 7.5600 +/- 2.7067 |

El autor detalla que se midieron 100 episodios; la recompensa media fue 7,5600 con desviacion estandar poblacional de 2,7067, lo que da una cota inferior de 4,8533 puntos, por encima del umbral de 4 de la practica. No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparativa directa con otros agentes en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: ninguna. La tabla Q ocupa 3.000 valores numericos; el entorno Taxi-v3 corre en CPU.
- GPU recomendadas: no aplica. No hay dependencias de GPU.
- Cabe en cualquier CPU consumer; la ejecucion completa es una consulta a una matriz NumPy.
- Opciones de despliegue: script local con NumPy y Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI porque no existen pesos neuronales ni tokenizador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste computacional dominante es el bucle de simulacion del entorno, no la inferencia del agente.

## Comparativa con modelos similares

| Modelo | Tipo | Estado/parametros | Contexto | Rendimiento en Taxi-v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| miangher/q-learning-Taxi-v3 | Q-learning tabular | 500x6 (3.000 entradas) | no aplica | Mean reward 7,5600 +/- 2,7067 (100 episodios, no verificado) | no disponible | Hugging Face, 0 descargas |
| Politica aleatoria sobre Taxi-v3 | Baseline | ninguno | no aplica | no disponible en la informacion | no disponible | entorno Gymnasium estandar |
| Agentes tabulares alternativos (SARSA, Monte Carlo) | Tabular | variable | no aplica | no disponible en la informacion | no disponible | no disponible |

No se dispone de datos de otros agentes tabulares en la informacion proporcionada para una comparativa cuantitativa; la unica cifra disponible es el retorno declarado por el autor de esta tabla Q.

## Limitaciones y advertencias

- Ambito restringido: es un modelo educativo para el simulador Taxi-v3 y no generaliza a ningun otro entorno, tarea de lenguaje ni dominio de produccion.
- Resultados no verificados: el unico valor de rendimiento esta marcado como `verified: false` y procede de una ejecucion unica; el autor advierte que puede variar con otras semillas.
- Sensibilidad de la evaluacion: con desviacion estandar de 2,7067 sobre media 7,5600, la varianza entre semillas es elevada; cualquier comparacion debe usar el mismo conjunto de semillas.
- Licencia no disponible: no consta licencia en el repositorio, por lo que no hay permiso explicito de uso comercial ni redistribucion.
- No incluye los recursos del entorno; sin instalar Gymnasium y Taxi-v3 el modelo no se puede ejecutar.
- No es un modelo generativo: no admite prompts, contexto, cuantizacion, ni despliegue con servidores de inferencia tipo TGI o vLLM.
- Sin sesgos de texto documentados porque no procesa texto ni imagenes; el riesgo de alucinacion en el sentido habitual no aplica, aunque una tabla Q mal entrenada puede dar politicas suboptimas de forma silenciosa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miangher/q-learning-Taxi-v3
- Perfil del autor en Hugging Face: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de aprendizaje por refuerzo de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
