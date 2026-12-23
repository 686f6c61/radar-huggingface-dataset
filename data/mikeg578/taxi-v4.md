# MikeG578/Taxi-V4

## Resumen

Taxi-V4 es un agente de aprendizaje por refuerzo basado en Q-learning entrenado para resolver el entorno Taxi-v3 de Gymnasium (anteriormente OpenAI Gym). Lo publica el usuario MikeG578 en Hugging Face como un repositorio de tipo `reinforcement-learning` que contiene una tabla Q serializada en un fichero `q-learning.pkl`, no un modelo de lenguaje ni una red neuronal profunda. El problema que resuelve es el clasico problema de planificacion del taxi: recoger un pasajero en una de las cuatro paradas y dejarlo en su destino dentro de una cuadricula de 5x5 con 500 estados discretos.

Es relevante ahora como ejemplo de referencia para quienes quieren entender o reproducir el flujo de entrenamiento de un agente tabular en entornos Gymnasium y su publicacion en el Hub, ademas de servir como linea base pedagogica frente a metodos de deep RL. No dispone de arquitectura neuronal, parametros entrenables ni ventana de contexto: es una tabla de valores Q para un espacio de estados y acciones finito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla de valores Q sobre espacio discreto de estados) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones como maximo, segun el entorno Taxi-v3) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular, un algoritmo de control off-policy sin modelo que actualiza la tabla Q mediante la regla de Bellman con la recompensa inmediata y el maximo valor Q del estado siguiente. El entorno Taxi-v3 tiene 500 estados discretos (25 posiciones del taxi x 5 posiciones del pasajero incluyendo "en el taxi" x 4 destinos) y 6 acciones discretas (norte, sur, este, oeste, recoger y dejar). No hay red neuronal, no hay fases de preentrenamiento ni ajuste fino, y no se documenta en la model card el numero de episodios, la tasa de aprendizaje, el factor de descuento ni la politica de exploracion (epsilon-greedy u otra).

La model card no detalla la composicion del dataset ni hiperparametros de entrenamiento; el autor indica que el agente fue entrenado con una implementacion propia (`custom-implementation` en las etiquetas). El unico dato de rendimiento declarado es una recompensa media de 7.56 +/- 2.71 sobre Taxi-v3, marcada como no verificada (`verified: false`) en el model-index.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gymnasium mediante politica greedy derivada de la tabla Q.
- Aprendizaje tabular off-policy con Q-learning.
- Carga sencilla desde el Hub mediante `load_from_hub` y ejecucion con `gym.make(model["env_id"])`.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episodico del entorno Taxi-v3.
- No tiene capacidades multilingues.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de Q-learning tabular para ilustrar la actualizacion de Bellman y la convergencia de la tabla Q en un entorno de 500 estados.
- Linea base en experimentos de RL: comparar el rendimiento de algoritmos de deep RL (DQN, PPO, A2C) frente a una solucion tabular en Taxi-v3 antes de escalar a entornos mas complejos.
- Validacion de pipelines de evaluacion en Gymnasium: integrar el agente en un script de evaluacion que cargue el `.pkl`, ejecute N episodios y calcule la recompensa media para verificar que el flujo de carga y ejecucion funciona.
- Pruebas de reproducibilidad del Hub: emplear el repositorio como caso de prueba para pipelines que descargan artefactos de tipo `reinforcement-learning` y verifican el formato `q-learning.pkl`.
- Prototipado de entornos personalizados: reutilizar la estructura de carga y ejecucion como plantilla para agentes tabulares en otros entornos discretos de Gymnasium.
- Benchmarking de infraestructura de evaluacion: usar el agente como carga ligera para probar orquestadores de experimentos o sistemas de registro de metricas sin coste computacional apreciable.

## Benchmarks y rendimiento

| Modelo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-V4 | Taxi-v3 | mean_reward | 7.56 +/- 2.71 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el agente es una tabla Q en memoria RAM, no requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo, incluidos portatiles y entornos sin acelerador.
- Opciones de despliegue: script Python con `gymnasium` (o `gym`) y `huggingface_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de una consulta a una tabla de 500 entradas, la latencia por paso es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Metodo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Taxi-V4 | Q-learning tabular | Taxi-v3 | No aplica (tabla Q) | No aplica | No disponible | Hugging Face |
| DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | Red pequena (no disponible) | No aplica | No disponible | Repositorios de RL |
| PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | Red pequena (no disponible) | No aplica | No disponible | Repositorios de RL |

No se dispone de datos comparativos verificados de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El agente esta especializado exclusivamente en Taxi-v3; no generaliza a otros entornos ni tareas.
- La recompensa media declarada (7.56 +/- 2.71) no esta verificada y la desviacion tipica es alta, lo que sugiere variabilidad considerable entre episodios.
- La model card no documenta hiperparametros, numero de episodios ni politica de exploracion, lo que dificulta la reproducibilidad.
- La licencia no esta especificada; no se puede asumir uso comercial sin consultar al autor.
- El formato de pesos es pickle (`.pkl`), lo que implica riesgos de seguridad al deserializar ficheros de origen no verificado.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (perplejidad, MMLU, HumanEval, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/MikeG578/Taxi-V4
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `huggingface_hub` para `load_from_hub`: https://huggingface.co/docs/huggingface_hub
