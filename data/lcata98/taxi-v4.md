# lcata98/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular sobre el entorno Taxi-v4 de Gymnasium (antes OpenAI Gym). Lo desarrolla el usuario lcata98 y se publica en Hugging Face como un artefacto serializado en formato pickle (`q-learning.pkl`) que contiene la tabla Q y los metadatos del entorno. No es un modelo de lenguaje ni una red neuronal profunda: es una politica discreta que mapea los 500 estados del entorno Taxi a 6 acciones posibles.

El entorno Taxi-v4 es un problema clasico de planificacion con recogida y entrega de pasajeros en una cuadricula de 5x5, con 4 ubicaciones de recogida/entrega y 500 estados discretos. El agente aprende una tabla Q de dimensiones 500x6 mediante actualizaciones de Bellman con la regla de Q-Learning estandar, sin aproximacion funcional. Su relevancia es principalmente didactica y de referencia: sirve como linea base reproducible para comparar variantes de RL tabular, ajustes de hiperparametros y tecnicas de exploracion.

El modelo declara un `mean_reward` de 7,56 +/- 2,71 en el propio entorno Taxi-v4, un valor que indica que la politica aprendida completa episodios con recompensa positiva pero lejos del optimo teorico del entorno (cercano a 8-13 segun la politica y la penalizacion por pasos). El repositorio tiene 0 descargas y 0,0 GB de tamano, lo que sugiere un artefacto muy pequeno y sin traccion en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q de 500 estados x 6 acciones) |
| Parametros totales | no disponible (tabla Q discreta, no red neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entorno Markoviano de 500 estados discretos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular clasico, sin redes neuronales ni aproximacion funcional. El agente mantiene una tabla Q de 500 filas (una por estado del entorno Taxi-v4) y 6 columnas (sur, norte, este, oeste, recoger, dejar). Las actualizaciones siguen la regla de Bellman: Q(s,a) <- Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a)). No se especifican en la model card los hiperparametros concretos (alpha, gamma, epsilon, numero de episodios, politica de exploracion), por lo que no es posible reproducir el entrenamiento exacto solo con la informacion publicada.

No hay datos de entrenamiento en el sentido de un corpus: el agente interactua con el simulador Taxi-v4 durante un numero no declarado de episodios. No se aplican RLHF, DPO ni tecnicas de alineacion. La unica innovacion tecnica reseñable es el uso del wrapper de serializacion de Hugging Face para agentes de RL (`load_from_hub`), que permite cargar el pickle y reconstruir el entorno con `gym.make(model["env_id"])`. La model card advierte de que pueden ser necesarios atributos adicionales como `is_slippery=False`, lo que sugiere que el entorno se instancia con configuracion por defecto y puede requerir ajustes manuales.

## Capacidades

- Resolucion del entorno Taxi-v4: recoger y dejar pasajeros en una cuadricula 5x5 con 4 ubicaciones.
- Politica determinista derivada de la tabla Q (accion argmax por estado).
- Aprendizaje por refuerzo tabular sin aproximacion funcional.
- Serializacion y carga via `load_from_hub` de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle del entorno Gymnasium.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de RL tabular: usar el agente como ejemplo funcional de Q-Learning en un entorno discreto de 500 estados para explicar la ecuacion de Bellman y la exploracion epsilon-greedy.
- Linea base reproducible: comparar nuevas variantes (SARSA, Double Q-Learning, Dyna-Q) contra este agente con el mismo `mean_reward` de 7,56 +/- 2,71 como referencia.
- Ajuste de hiperparametros: partir del pickle cargado y reentrenar con distintos valores de alpha, gamma y epsilon para estudiar la sensibilidad del rendimiento en Taxi-v4.
- Pruebas de infraestructura de RL: validar pipelines de evaluacion y serializacion de agentes en Hugging Face antes de escalar a entornos mas complejos.
- Investigacion de estabilidad: analizar la varianza del retorno (desviacion tipica de 2,71) para estudiar la robustez de la politica aprendida frente a distintas semillas.
- Demostraciones interactivas: integrar el agente en un notebook o demo web que visualice la politica sobre la cuadricula de Taxi-v4 para audiencias no tecnicas.
- Benchmarking de wrappers: probar la compatibilidad de `load_from_hub` con distintas versiones de Gymnasium y detectar roturas de API en el proceso de carga.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,56 +/- 2,71 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q ocupa unos pocos kilobytes en memoria RAM.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: Python con `gymnasium` y `huggingface_hub` para cargar el pickle; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del bucle de simulacion del entorno, no del modelo.
- Almacenamiento: el repositorio ocupa 0,0 GB, por lo que el artefacto es inferior a 1 MB.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|---|
| lcata98/Taxi-v4 | Q-Learning tabular | Taxi-v4 | Tabla 500x6 | no aplica | mean_reward 7,56 +/- 2,71 | no disponible |
| Agentes Q-Learning de referencia en Taxi-v3/v4 | Q-Learning tabular | Taxi-v3/v4 | Tabla 500x6 | no aplica | no disponible | variable |
| Agentes DQN sobre Taxi | Deep Q-Network | Taxi-v3/v4 | Red pequena | no aplica | no disponible | variable |

No se dispone de datos publicos comparables verificados para establecer una comparativa cuantitativa con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El `mean_reward` declarado (7,56 +/- 2,71) no esta verificado por el hub (`verified: false`) y presenta una desviacion tipica alta, lo que indica una politica inestable.
- No se documentan los hiperparametros de entrenamiento ni el numero de episodios, lo que impide reproducir el resultado.
- La licencia no esta disponible, por lo que no se puede garantizar el uso comercial ni la redistribucion del pickle.
- El artefacto es un pickle de Python: cargarlo ejecuta codigo potencialmente arbitrario, con el riesgo de seguridad que ello implica.
- El agente solo funciona en Taxi-v4; no generaliza a otros entornos ni a variantes con distinta configuracion (`is_slippery`, `fmap`).
- La model card advierte de que puede requerir atributos adicionales al instanciar el entorno, lo que puede provocar fallos silenciosos si no se ajusta.
- No hay garantia de compatibilidad con versiones futuras de Gymnasium.
- El repositorio tiene 0 descargas y 1 like, sin senales de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lcata98/Taxi-v4
- Entorno Taxi-v4 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Hugging Face para agentes de RL: https://huggingface.co/docs/hub/en/models-downloading
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
