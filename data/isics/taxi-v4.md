# Isics/taxi-v4

## Resumen

Isics/taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-learning para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario Isics en Hugging Face como un repositorio de tipo reinforcement-learning, con un unico artefacto de pesos en formato pickle (`q-learning.pkl`) que contiene la politica aprendida y los metadatos del entorno.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un agente tabular de Q-learning, el algoritmo clasico de control off-policy que aprende una funcion de valor accion-estado mediante actualizaciones de Bellman. Su relevancia es docente y experimental: sirve como referencia minima y reproducible de un pipeline completo de RL (entorno, entrenamiento, evaluacion y publicacion en el Hub) y como baseline para comparar algoritmos mas avanzados en un problema de planificacion con estado discreto.

El rendimiento declarado por el autor es una recompensa media de 7,54 +/- 2,73 en Taxi-v3, un valor bajo en terminos absolutos para este entorno (el optimo ronda 8-13 segun la politica), lo que sugiere una politica funcional pero no plenamente convergida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (sin red neuronal) |
| Parametros totales | no disponible (tabla Q de estados x acciones del entorno Taxi-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular sobre el espacio de observaciones discreto de Taxi-v3 (500 estados) y 6 acciones. El autor indica explicitamente "custom-implementation", es decir, una implementacion propia del algoritmo en lugar de un agente generado por una libreria estandar como Stable-Baselines3. El repositorio ocupa 0,0 GB, coherente con una tabla Q pequena serializada en pickle.

La model card no documenta hiperparametros (tasa de aprendizaje, factor de descuento, epsilon de exploracion, numero de episodios), ni la composicion del entrenamiento, ni si hubo tecnicas adicionales como decaimiento de epsilon o replay. Tampoco se indica si el entorno se instancio con `is_slippery=False` u otra configuracion; la propia model card advierte al usuario de que compruebe si necesita anadir atributos adicionales al entorno al cargarlo.

## Capacidades

- Control de politica en el entorno Taxi-v3: selecciona acciones (movimiento, recogida y entrega de pasajeros) a partir de observaciones discretas.
- Aprendizaje off-policy tabular: la funcion Q se actualiza con la regla de Bellman sin necesidad de modelo del entorno.
- Carga directa desde el Hub mediante `load_from_hub(repo_id="Isics/taxi-v4", filename="q-learning.pkl")`.
- Integracion con Gymnasium: el diccionario cargado incluye `env_id`, que se pasa a `gym.make`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento en lenguaje natural, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo y reproducible de un pipeline de Q-learning completo, desde el entrenamiento hasta la publicacion en el Hub, para que el alumnado inspeccione la tabla Q y compare con implementaciones propias.
- Baseline de comparacion: servir como referencia de rendimiento (recompensa media 7,54) frente a agentes entrenados con Deep Q-Networks, SARSA o metodos basados en politica en el mismo entorno.
- Pruebas de infraestructura de evaluacion: validar pipelines de evaluacion de agentes RL en el Hub (carga de pickle, instanciacion del entorno, ejecucion de episodios) antes de desplegar agentes mas complejos.
- Experimentos de ablation: modificar hiperparametros de Q-learning (alpha, gamma, epsilon) y comparar la curva de recompensa frente a esta politica de referencia.
- Demostraciones interactivas de entornos discretos: integrar el agente en notebooks o demos web que muestren la politica aprendida paso a paso en Taxi-v3.
- Investigacion sobre reproducibilidad en RL: analizar la variabilidad de la recompensa (desviacion de 2,73) y su relacion con la inicializacion y la exploracion en algoritmos tabulares.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,54 +/- 2,73 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el agente es una tabla Q tabular de 500 estados x 6 acciones y cabe en memoria RAM convencional (unos pocos kilobytes).
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer, incluido un portatil sin GPU.
- Opciones de despliegue: carga directa del pickle con `load_from_hub` y ejecucion con Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia por paso es despreciable y el cuello de botella es la simulacion del entorno.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye agentes comparables en el Hub ni resultados de otros algoritmos en Taxi-v3.

## Limitaciones y advertencias

- Rendimiento bajo: la recompensa media de 7,54 +/- 2,73 indica una politica funcional pero no convergida; el optimo en Taxi-v3 es notablemente superior.
- Alta varianza: la desviacion de 2,73 sobre una media de 7,54 sugiere inestabilidad entre episodios y posiblemente una exploracion residual o una politica incompleta.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Artefacto en pickle: la carga de archivos pickle implica riesgos de seguridad si el origen no es confiable; conviene inspeccionar el contenido antes de deserializarlo.
- Dependencia del entorno: la politica solo es valida para Taxi-v3 con la configuracion exacta de entrenamiento; la model card advierte de que pueden ser necesarios atributos adicionales como `is_slippery=False`.
- Sin documentacion de hiperparametros ni de reproducibilidad: no se puede reconstruir el entrenamiento a partir del repositorio.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/Isics/taxi-v4
