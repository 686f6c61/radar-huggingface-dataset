# AirrStorm/double-dqn-CartPole-v1

## Resumen

Double DQN (Pure NumPy) — CartPole-v1 es un agente de aprendizaje por refuerzo profundo implementado desde cero exclusivamente con NumPy, sin dependencias de frameworks como PyTorch o TensorFlow. Lo desarrolla el usuario AirrStorm y resuelve el entorno clasico CartPole-v1 de Gymnasium mediante el algoritmo Double DQN, una variante de Deep Q-Network que reduce el sesgo de sobreestimacion de los valores Q separando la seleccion de la accion de su evaluacion.

El agente emplea un perceptron multicapa de tres capas (128 -> 128 -> 64) con activacion ReLU y optimizador Adam, entrenado con recorte del error TD y bootstrapping unicamente en estados terminales. Su relevancia es principalmente educativa y de referencia: demuestra que es posible entrenar y desplegar un agente DQN funcional con un stack minimo de NumPy, lo que facilita su inspeccion, portabilidad y uso en entornos sin GPU.

El modelo alcanza una recompensa media de 500.0 en 10 episodios de evaluacion, el maximo del entorno CartPole-v1, segun los datos declarados por el autor. No es un modelo de lenguaje ni un transformer: es un artefacto de pesos de red neuronal para control de politicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas (128 -> 128 -> 64) con ReLU; agente Double DQN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno CartPole-v1, observacion de 4 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NumPy `.npz` (`best_params.npz`) |

## Arquitectura y entrenamiento

El agente es un Double DQN implementado integramente en NumPy. La red Q es un perceptron multicapa de tres capas con dimensiones 128, 128 y 64, activacion ReLU y una capa de salida que produce los valores Q para las dos acciones discretas de CartPole-v1. El entrenamiento utiliza el optimizador Adam, recorte del error de diferencia temporal (TD-error clipping) y bootstrapping restringido a estados terminales, lo que estabiliza las estimaciones de retorno.

La variante Double DQN desacopla la seleccion de la accion (red online) de la evaluacion de su valor (red target), mitigando el sesgo de sobreestimacion tipico del DQN estandar. No se dispone de informacion sobre el numero de episodios de entrenamiento, la composicion del buffer de replay, la tasa de exploracion ni la presencia de tecnicas adicionales como dueling o prioritized replay.

## Capacidades

- Control de politica en el entorno CartPole-v1 de Gymnasium: selecciona acciones discretas (izquierda/derecha) a partir de observaciones de 4 dimensiones.
- Aprendizaje por refuerzo con Double DQN: reduce el sesgo de sobreestimacion de valores Q.
- Ejecucion sin frameworks de deep learning: solo requiere NumPy para cargar los pesos y realizar inferencia.
- Portabilidad de pesos: el archivo `best_params.npz` contiene los parametros (w1, b1, w2, b2, w3, b3, w_out, b_out) en formato NumPy.
- No soporta generacion de texto, codigo, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente sirve como ejemplo minimo y legible de Double DQN en NumPy, ideal para explicar el algoritmo sin la complejidad de un framework.
- Verificacion de entornos Gymnasium: permite comprobar rapidamente que una instalacion de Gymnasium y CartPole-v1 funciona correctamente ejecutando una politica entrenada.
- Benchmark de referencia para entornos ligeros: su recompensa maxima de 500.0 en CartPole-v1 sirve como linea base para comparar implementaciones propias.
- Despliegue en sistemas embebidos o sin GPU: al requerir solo NumPy y un MLP pequeno, la inferencia puede ejecutarse en CPU o dispositivos con recursos muy limitados.
- Estudio de tecnicas de estabilizacion: el recorte de TD-error y el bootstrapping solo en terminales son puntos de partida para experimentar con variantes de DQN.
- Reproduccion e inspeccion de pesos: al estar los parametros en `.npz`, es sencillo auditar, visualizar o modificar la red Q para investigacion educativa.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor | Verificado |
|---|---|---|
| Mean reward (10 episodios) | 500.0 | No |
| Episode rewards | [500.0 x 10] | No |
| Replay reward | 500 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU con NumPy.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier CPU consumer: el MLP es de tamano reducido (128 -> 128 -> 64).
- Opciones de despliegue: carga directa de `best_params.npz` con `numpy.load` y ejecucion en Python con Gymnasium.
- Latencia y throughput: no disponibles; al ser un MLP pequeno, la inferencia por paso es del orden de microsegundos en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Double DQN (Pure NumPy) — CartPole-v1 | Double DQN en NumPy | CartPole-v1 | 500.0 (declarado) | no disponible | Hugging Face |
| DQN estandar (referencia) | DQN | CartPole-v1 | no disponible | no disponible | no disponible |
| PPO (referencia) | PPO | CartPole-v1 | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados de otros agentes en la informacion proporcionada.

## Limitaciones y advertencias

- El resultado de recompensa 500.0 esta declarado por el autor y marcado como no verificado.
- El agente esta especializado exclusivamente en CartPole-v1; no generaliza a otros entornos ni tareas.
- No es un modelo de lenguaje: no tiene capacidades de generacion, razonamiento simbolico ni multilingues.
- La licencia no esta disponible, por lo que el uso comercial no puede asumirse sin consultar al autor.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto porque no aplican a este tipo de artefacto.
- Para produccion en entornos reales de control, el modelo carece de robustez demostrada fuera de CartPole-v1.

## Enlaces

- Hugging Face: https://huggingface.co/AirrStorm/double-dqn-CartPole-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
