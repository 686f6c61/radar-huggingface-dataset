# nchesk/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning sobre el entorno Taxi-v3 de Gymnasium (el clasico problema del taxi que debe recoger y dejar pasajeros en una cuadricula de 5x5). Lo publica el usuario nchesk en Hugging Face como un artefacto de tipo `reinforcement-learning`, con un unico fichero de pesos (`q-learning.pkl`) que contiene la tabla Q y los metadatos del entorno.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una implementacion tabular clasica de Q-Learning, orientada a demostrar el entrenamiento de un agente sobre un entorno discreto de juguete. Su relevancia es, por tanto, didactica y de referencia: sirve como ejemplo reproducible de un pipeline de RL con la libreria de Hugging Face para entornos Gymnasium, no como componente para produccion.

El repositorio tiene un tamano practicamente nulo (0.0 GB), cero descargas y cero likes en el momento de la consulta, y no declara licencia ni idiomas. El autor reporta una recompensa media de 7.42 +/- 2.80 en Taxi-v3, un valor modesto que sugiere un entrenamiento parcial o una politica no convergida al optimo del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q sobre estados discretos) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno episodico de horizonte fijo, 200 pasos maximos) |
| Tipos de cuantizacion | no aplica (pesos en pickle, no hay cuantizacion) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning tabular, un algoritmo de diferencias temporales off-policy que aprende una funcion de valor accion `Q(s, a)` mediante actualizaciones de Bellman sobre pares estado-accion visitados. En Taxi-v3 el espacio de estados es discreto y finito (500 estados: 25 posiciones del taxi x 5 posiciones de pasajero x 4 destinos) y el espacio de acciones tiene 6 opciones (mover en cuatro direcciones, recoger y dejar pasajero), por lo que la tabla Q resultante es de 500 x 6 valores.

La model card no detalla hiperparametros de entrenamiento (tasa de aprendizaje, factor de descuento, politica epsilon-greedy, numero de episodios) ni la composicion del dataset, ya que el "dataset" es el propio entorno Taxi-v3 generado proceduralmente. No se menciona uso de RLHF, DPO ni ninguna innovacion tecnica adicional; es una implementacion personal (`custom-implementation`) del algoritmo estandar.

## Capacidades

- Resolucion del entorno Taxi-v3: recoger un pasajero y dejarlo en el destino dentro de una cuadricula de 5x5 con paredes.
- Politica greedy derivada de la tabla Q almacenada en `q-learning.pkl`.
- Carga directa mediante `load_from_hub` de la libreria de Hugging Face para RL.
- Compatibilidad con Gymnasium a traves de `gym.make(model["env_id"])`.
- No soporta tool calling, agentes multi-paso fuera del entorno, vision, audio ni capacities multilingues.
- No dispone de modo de razonamiento ni etiquetas think.
- No generaliza a otros entornos: la tabla Q esta indexada a los estados concretos de Taxi-v3.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo resuelto de Q-Learning tabular para explicar actualizaciones de Bellman y exploracion epsilon-greedy en un curso introductorio.
- Reproducibilidad de experimentos: cargar el `.pkl` y comparar la recompensa media reportada (7.42) con la de un agente propio entrenado con los mismos hiperparametros.
- Baseline de referencia: servir como punto de partida de bajo coste computacional para comparar con metodos mas avanzados (DQN, PPO) sobre Taxi-v3.
- Pruebas de integracion de pipelines de RL: validar el flujo `load_from_hub` -> `gym.make` -> evaluacion en un entorno continuo de integracion sin dependencias pesadas.
- Demostraciones de entornos Gymnasium: ilustrar el bucle agente-entorno en talleres o tutoriales sin necesidad de GPU.
- Analisis de convergencia: estudiar por que una recompensa media de 7.42 +/- 2.80 se aleja del optimo del entorno y que ajustes de hiperparametros lo corregirian.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.42 +/- 2.80 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es una consulta a una tabla en memoria, sin GPU.
- GPU recomendadas: ninguna; el agente se ejecuta en CPU.
- Cabe en cualquier equipo consumer: el fichero `q-learning.pkl` ocupa practicamente nada (repositorio de 0.0 GB).
- Opciones de despliegue: carga directa con la libreria de Hugging Face para RL y Gymnasium; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una busqueda en tabla, la latencia por paso es del orden de microsegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Licencia | mean_reward reportado |
|---|---|---|---|---|---|
| nchesk/Taxi-v4 | Q-Learning tabular | Taxi-v3 | Tabla Q 500x6 | no disponible | 7.42 +/- 2.80 |
| Agente Q-Learning convergido tipico | Q-Learning tabular | Taxi-v3 | Tabla Q 500x6 | variable | cercano a 8-9 (referencia habitual del entorno) |
| DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | Red pequena (MLP) | variable | no disponible |

No se dispone de datos publicados de los modelos alternativos en la informacion proporcionada; las filas de comparacion son orientativas y no provienen de una evaluacion verificada.

## Limitaciones y advertencias

- Recompensa media de 7.42 +/- 2.80, con alta varianza y por debajo del rendimiento tipico de un agente convergido en Taxi-v3; puede indicar entrenamiento insuficiente.
- No generaliza fuera de Taxi-v3: la tabla Q esta ligada a los 500 estados del entorno.
- Sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor.
- Sin idiomas ni capacidades de lenguaje: no es un modelo de texto y no debe evaluarse como tal.
- El fichero es un pickle: cargarlo implica ejecucion de codigo Python, con el riesgo de seguridad asociado a ficheros pickle de origen no verificado.
- El resultado del benchmark no esta verificado (`verified: false`) por el hub.
- Sin documentacion de hiperparametros ni de semillas: la reproducibilidad exacta no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchesk/Taxi-v4
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de RL en Hugging Face: https://huggingface.co/docs/hub/en/models
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
