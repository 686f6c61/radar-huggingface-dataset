# ahmedalshamrani88/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo que implementa Q-Learning tabular para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario ahmedalshamrani88 en Hugging Face como parte del Hugging Face Deep RL Course, con el objetivo de servir como ejemplo reproducible de un agente entrenado desde cero sobre un problema de control discreto con estados y acciones finitos.

El modelo no es una red neuronal ni un modelo de lenguaje: es una tabla Q almacenada en un fichero pickle, entrenada durante 25.000 episodios con tasa de aprendizaje 0,7, factor de descuento 0,95 y una política epsilon-greedy con decaimiento. El entorno Taxi-v3 tiene 500 estados discretos y 6 acciones, por lo que la tabla Q resultante es pequena y cabe en memoria sin problemas.

Su relevancia es fundamentalmente didactica y de referencia: permite reproducir el flujo de entrenamiento, evaluacion y publicacion de un agente de RL en el Hub de Hugging Face, con una metrica declarada de recompensa media de 7,54 +/- 2,73 sobre los 100 episodios de evaluacion del curso. El repositorio no ocupa espacio apreciable (0,0 GB) y no tiene descargas ni likes registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q, sin red neuronal) |
| Parametros totales | 500 estados x 6 acciones (3.000 entradas en la tabla Q; dimension exacta no disponible en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de RL con 500 estados discretos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Pickle (.pkl) con un diccionario que contiene la clave `qtable` |

## Arquitectura y entrenamiento

Se trata de Q-Learning tabular clasico, sin funcion de aproximacion ni red neuronal. El agente mantiene una tabla Q que asigna un valor a cada par (estado, accion) del entorno Taxi-v3, que cuenta con 500 estados discretos y 6 acciones posibles (moverse al norte, sur, este, oeste, recoger pasajero y dejar pasajero). La actualizacion sigue la regla estandar de Q-Learning con tasa de aprendizaje 0,7 y factor de descuento 0,95.

El entrenamiento se realizo durante 25.000 episodios con una politica epsilon-greedy con decaimiento, segun indica la model card. La evaluacion se llevo a cabo sobre los 100 seeds de evaluacion definidos por el curso, obteniendo una recompensa media de 7,54 con una desviacion de 2,73. No se documentan tecnicas adicionales como doble Q-Learning, experience replay ni decodificacion especulativa, dado que no aplican a este tipo de agente.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gymnasium mediante politica greedy derivada de la tabla Q.
- Aprendizaje por refuerzo tabular con actualizacion de valores Q por diferencias temporales.
- Carga directa en Python mediante `pickle.load` sobre el fichero `q-learning.pkl`, accediendo a la tabla con la clave `qtable`.
- Evaluacion reproducible sobre los 100 seeds del curso Deep RL de Hugging Face.
- No soporta generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente sirve como ejemplo completo y reproducible del flujo de entrenamiento con Q-Learning tabular en el curso Deep RL de Hugging Face, desde la definicion del entorno hasta la publicacion en el Hub.
- Verificacion de implementaciones propias: un desarrollador que escriba su propio agente de Q-Learning puede comparar su tabla Q y su recompensa media (7,54 +/- 2,73) con las de este modelo para depurar errores de hiperparametros o de actualizacion.
- Punto de partida para experimentos con Taxi-v3: sirve como baseline para probar variantes como SARSA, doble Q-Learning o Q-Learning con eligibility traces, comparando frente a esta referencia tabular.
- Integracion en pipelines de evaluacion de RL: el fichero pickle puede cargarse en scripts de evaluacion para generar curvas de recompensa o analizar la politica aprendida en cada estado del entorno.
- Analisis de politicas tabulares: al ser una tabla Q explicita, permite inspeccionar directamente los valores estado-accion y estudiar por que el agente elige cada accion en estados concretos, algo imposible en agentes con redes neuronales.
- Reproduccion de resultados del curso: los 100 seeds de evaluacion del curso permiten reproducir la metrica declarada y validar que el entorno y la version de Gymnasium son compatibles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,54 +/- 2,73 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q de 500 estados x 6 acciones ocupa unos pocos kilobytes en memoria.
- GPU recomendadas: no se requiere GPU; el agente se ejecuta en CPU sin penalizacion apreciable.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU (Raspberry Pi, contenedores ligeros, etc.).
- Opciones de despliegue: carga directa en Python con `pickle`, integracion con Gymnasium para ejecutar episodios y evaluacion mediante scripts propios. No aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del bucle de simulacion del entorno, no del agente.

## Comparativa con modelos similares

| Modelo | Enfoque | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v3 | Q-Learning tabular | Taxi-v3 | 7,54 +/- 2,73 | No disponible | Hugging Face |
| Agentes Q-Learning del curso Deep RL | Q-Learning tabular | Taxi-v3 | No disponible | No disponible | Hugging Face |
| Agentes DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | No disponible | No disponible | Repositorios varios |

No se dispone de datos comparativos verificados de otros agentes concretos en la informacion proporcionada; la comparativa se limita a categorias genericas de enfoque.

## Limitaciones y advertencias

- La metrica de recompensa media (7,54 +/- 2,73) esta marcada como no verificada en el model-index; conviene reproducirla antes de usarla como referencia.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- El agente esta especializado exclusivamente en Taxi-v3; no generaliza a otros entornos ni tareas.
- La tabla Q esta serializada en pickle, formato que puede ejecutar codigo arbitrario al cargarse; solo debe cargarse de fuentes de confianza.
- No se documenta la version exacta de Gymnasium ni la semilla de entrenamiento, lo que puede dificultar la reproduccion exacta de los resultados.
- Al ser Q-Learning tabular, no escala a entornos con espacios de estados continuos o de gran dimension.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedalshamrani88/q-Taxi-v3
