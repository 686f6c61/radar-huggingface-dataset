# bumie-e/Taxi-vb3

## Resumen

Taxi-vb3 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular para resolver el entorno Taxi-v3 (y evaluado sobre Taxi-v4) de Gymnasium. Lo publica el usuario bumie-e en Hugging Face y sigue la plantilla estandar de los agentes subidos con la libreria `stable-baselines3` y el formato de serializacion `q-learning.pkl` que emplea el ecosistema de Hugging Face para entornos de RL.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada que mapea pares estado-accion a valores de recompensa esperada, aprendida mediante iteracion de Q-Learning clasico. El entorno Taxi-v3 es un problema discreto de planificacion con 500 estados y 6 acciones, donde un taxi debe recoger y dejar pasajeros en cuatro ubicaciones de una cuadricula.

Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo reproducible de entrenamiento de RL clasico y como baseline para comparar con metodos mas modernos (DQN, PPO) sobre el mismo entorno. El autor declara una recompensa media de 7,56 +/- 2,71 en Taxi-v4, un resultado modesto que situa al agente lejos de la politica optima (que ronda las 8-13 recompensas medias segun la variante), lo que sugiere un entrenamiento incompleto o una politica suboptima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q discreta, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3; tamano exacto no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no aplica (pesos discretos en `q-learning.pkl`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python, serializado para `load_from_hub`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning tabular clasico (Watkins, 1989) sobre el entorno Taxi-v3 de Gymnasium. La tabla Q tiene una entrada por cada par (estado, accion) del espacio de observacion discreto del entorno: 500 estados posibles (25 posiciones del taxi x 5 ubicaciones de pasajero x 4 destinos) y 6 acciones (moverse norte, sur, este, oeste, recoger pasajero, dejar pasajero). La actualizacion sigue la regla de Bellman: Q(s,a) <- Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a)), con hiperparametros de alpha (tasa de aprendizaje), gamma (factor de descuento) y epsilon (exploracion epsilon-greedy) que no se detallan en la model card.

No hay datos sobre el numero de episodios de entrenamiento, la politica de decaimiento de epsilon ni la semilla utilizada. El autor indica que el agente fue entrenado para Taxi-v3 pero lo evalua sobre Taxi-v4, lo que puede explicar parcialmente el rendimiento reportado. No se menciona ninguna innovacion tecnica (no hay function approximation, ni experience replay, ni target network): es una implementacion custom y minimalista.

## Capacidades

- Resolucion del entorno Taxi-v3/v4: el agente selecciona acciones discretas (6 posibles) para completar la tarea de recogida y entrega de pasajeros.
- Politica greedy determinista: una vez cargada la tabla Q, la accion se obtiene como argmax sobre los valores Q del estado actual.
- Aprendizaje por refuerzo tabular: no requiere GPU ni inferencia neuronal; la consulta es una operacion de indexado O(1).
- Integracion con Gymnasium: se carga mediante `load_from_hub` y se ejecuta con `gym.make(model["env_id"])`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo minimo y reproducible de Q-Learning tabular para explicar la ecuacion de Bellman, la exploracion epsilon-greedy y la convergencia de la tabla Q en un entorno de juguete.
- Baseline de comparacion: permite contrastar el rendimiento de metodos mas avanzados (DQN, PPO, A2C) sobre Taxi-v3 con una referencia tabular sencilla y de bajo coste computacional.
- Pruebas de infraestructura de RL: util para validar pipelines de evaluacion, logging de recompensas y carga de agentes desde el Hub de Hugging Face sin depender de GPUs.
- Experimentos de curriculum y transferencia: al ser un agente ligero, se puede usar para estudiar la transferencia entre Taxi-v3 y Taxi-v4 (variantes con distinta dinamica de transiciones).
- Educacion en entornos discretos: util en talleres introductorios donde se quiere mostrar el ciclo completo entrenamiento-serializacion-despliegue en RL.
- Prototipado de sistemas de planificacion discreta: la tabla Q puede servir como referencia para validar heuristicas de planificacion en problemas con espacios de estados pequenos y finitos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,56 +/- 2,71 |

No se han publicado otros resultados de benchmarks en la informacion disponible. El valor de recompensa media de 7,56 es bajo en comparacion con la politica optima tipica de Taxi-v3 (que suele alcanzar valores cercanos a 8-13 segun la variante y la metrica), lo que sugiere un entrenamiento suboptimo o una discrepancia entre el entorno de entrenamiento (v3) y el de evaluacion (v4).

## Requisitos de hardware

- VRAM: no aplica; el agente es una tabla Q en memoria principal (unos pocos KB).
- GPU: no requiere GPU; la inferencia es una consulta de diccionario/array en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, incluidos dispositivos de bajo consumo.
- Despliegue: carga via `load_from_hub` del ecosistema Hugging Face RL; ejecucion con Gymnasium (`gym.make(model["env_id"])`). No requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por la naturaleza tabular, la latencia por paso es del orden de microsegundos y el throughput esta limitado por la simulacion del entorno, no por el agente.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taxi-vb3 (este) | Q-Learning tabular | Taxi-v3/v4 | 7,56 +/- 2,71 | no disponible | Hugging Face |
| Agentes Q-Learning de referencia (p. ej. los de la plantilla `stable-baselines3`) | Q-Learning tabular | Taxi-v3 | no disponible en esta busqueda | MIT (segun la libreria) | Hugging Face / repos publicos |
| DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | no disponible en esta busqueda | MIT (segun la libreria) | Repos publicos |
| PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | no disponible en esta busqueda | MIT (segun la libreria) | Repos publicos |

No se dispone de datos verificados de los modelos comparables en la informacion proporcionada; las filas se incluyen como referencia cualitativa y los valores de rendimiento se indican como no disponibles.

## Limitaciones y advertencias

- Rendimiento suboptimo: la recompensa media declarada (7,56) es baja para Taxi-v3/v4, lo que sugiere una politica incompleta o un entrenamiento insuficiente.
- Discrepancia entrenamiento/evaluacion: el agente se entrena en Taxi-v3 pero se evalua en Taxi-v4; las diferencias de dinamica pueden degradar el rendimiento.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita.
- Sin idiomas ni metadatos de uso: no hay informacion sobre sesgos (no aplica a un agente tabular) ni sobre condiciones de produccion.
- Riesgo de alucinacion: no aplica (no es un modelo generativo), pero la tabla Q puede contener valores no visitados durante el entrenamiento, lo que produce acciones arbitrarias en estados poco explorados.
- Sin verificacion externa: los resultados del model-index estan marcados como `verified: false`.
- No generaliza fuera del entorno Taxi: la tabla Q esta indexada por los 500 estados concretos de Taxi-v3 y no es transferible a otros entornos sin reentrenamiento.
- Repositorio de 0,0 GB: el peso real del artefacto `q-learning.pkl` no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bumie-e/Taxi-vb3
- Entorno Taxi-v3/v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Q-Learning en Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Paper original de Q-Learning (Watkins y Dayan, 1992): https://link.springer.com/article/10.1007/BF00992698
