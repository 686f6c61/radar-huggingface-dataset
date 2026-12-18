# MichelePuzzolante/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo basado en Q-learning tabular, publicado por el usuario MichelePuzzolante en Hugging Face. El modelo resuelve el entorno Taxi-v3 de Gymnasium, un problema clasico de control donde un taxi debe recoger y dejar pasajeros en una cuadricula de 5x5 con cuatro posibles destinos. No es un modelo de lenguaje: se trata de una politica entrenada que mapea estados discretos a acciones discretas mediante una tabla Q.

El repositorio tiene un tamano practicamente nulo (0.0 GB) y el artefacto principal es un fichero `q-learning.pkl` con la tabla Q serializada. El autor declara un rendimiento medio de recompensa de 7.56 +/- 2.71 en Taxi-v3, un valor moderado que sugiere que la politica no ha convergido completamente hacia la solucion optima (que en Taxi-v3 suele rondar recompensas medias cercanas a 8-9 con politicas bien entrenadas, aunque el maximo teorico por episodio es 20).

Es relevante como ejemplo minimo y reproducible de un agente de RL tabular empaquetado en el formato de Hugging Face para entornos Gymnasium, util para docencia, pruebas de pipelines de RL y comparacion de implementaciones caseras de Q-learning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q sobre estados discretos de Taxi-v3) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3, segun el entorno estandar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular, un algoritmo de diferencias temporales off-policy. La politica se representa mediante una tabla Q que asigna un valor esperado a cada par (estado, accion). En Taxi-v3 el espacio de estados es discreto y finito (500 estados) y el de acciones tambien (6 acciones: mover en cuatro direcciones, recoger y dejar pasajero), por lo que no se requiere aproximacion funcional ni red neuronal.

La model card no detalla hiperparametros de entrenamiento (tasa de aprendizaje, factor de descuento, politica epsilon-greedy, numero de episodios ni semillas). Tampoco se especifica si se uso una implementacion propia o una libreria de referencia; la etiqueta `custom-implementation` sugiere que el autor escribio el bucle de entrenamiento. El artefacto se carga con `load_from_hub` y se usa junto a `gym.make(model["env_id"])`, lo que implica que el pickle contiene al menos la clave `env_id` y la tabla Q.

## Capacidades

- Control de politica en el entorno Taxi-v3 de Gymnasium: selecciona una de las 6 acciones discretas a partir del estado discreto observado.
- Aprendizaje por refuerzo tabular off-policy mediante Q-learning.
- Inferencia determinista a partir de la tabla Q (accion argmax), sin necesidad de GPU ni de framework de deep learning.
- Serializacion en pickle para carga rapida en Python.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente sirve como ejemplo minimo y autocontenido de Q-learning tabular para explicar diferencias temporales, exploracion y explotacion en clase o talleres.
- Validacion de pipelines de RL en Hugging Face: permite probar el flujo `load_from_hub` + `gym.make` + evaluacion de recompensa media sin depender de modelos grandes ni de GPU.
- Baseline de comparacion: puede usarse como referencia tabular frente a agentes con aproximacion funcional (DQN, policy gradient) en Taxi-v3 para medir la brecha de rendimiento.
- Pruebas de integracion de entornos Gymnasium: util para verificar que la version del entorno, las dependencias y el formato del pickle son compatibles antes de escalar a experimentos mayores.
- Experimentos de reproducibilidad: al ser un artefacto pequeno y determinista en inferencia, facilita auditorias de resultados declarados (recompensa media 7.56 +/- 2.71) en entornos academicos.
- Prototipado de sistemas de planificacion discreta: la logica de tabla Q puede trasladarse a problemas pequenos de enrutamiento o asignacion con espacios de estados finitos, siempre que se reentrene la tabla para el nuevo entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Entorno | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-v3 | reinforcement-learning | mean_reward | 7.56 +/- 2.71 | no |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el agente es una tabla Q en memoria RAM (del orden de kilobytes para 500 estados x 6 acciones).
- GPU recomendadas: ninguna; la inferencia es puramente CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna, asi como en entornos sin acelerador.
- Opciones de despliegue: Python con `gymnasium`/`gym` y `huggingface_hub` para cargar el pickle; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; al tratarse de una consulta a tabla, la latencia por paso es del orden de microsegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| MichelePuzzolante/Taxi-v4 | Q-learning tabular | Taxi-v3 | tabla Q (500x6 en el entorno estandar) | no aplica | mean_reward 7.56 +/- 2.71 | no disponible | Hugging Face |
| Agentes Q-learning de referencia en RL Baselines3 Zoo | Q-learning tabular | Taxi-v3 | tabla Q equivalente | no aplica | no disponible en la informacion proporcionada | MIT (segun el proyecto SB3) | GitHub / Zoo |
| DQN en Taxi-v3 (implementaciones comunitarias) | Red neuronal profunda | Taxi-v3 | del orden de decenas de miles | no aplica | no disponible en la informacion proporcionada | variable segun repositorio | GitHub |

No se dispone de datos comparativos verificados en la informacion proporcionada; la comparativa anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- El rendimiento declarado (7.56 +/- 2.71) no esta verificado y presenta una desviacion estandar alta, lo que indica variabilidad considerable entre episodios y posible convergencia incompleta.
- La politica esta especializada exclusivamente en Taxi-v3; no generaliza a otros entornos sin reentrenamiento.
- El formato pickle (`q-learning.pkl`) implica riesgos de seguridad al deserializar ficheros de origen no confiable; conviene cargarlo en entornos aislados.
- La model card menciona "Taxi-v4" en el titulo pero el entorno y los benchmarks declarados corresponden a Taxi-v3; existe una inconsistencia de nomenclatura que debe tenerse en cuenta al reproducir resultados.
- La licencia no esta especificada, por lo que el uso comercial queda sin marco legal claro y requiere contactar con el autor.
- No se documentan hiperparametros, semillas ni numero de episodios de entrenamiento, lo que dificulta la reproducibilidad exacta.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni desplegarse en tareas de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/MichelePuzzolante/Taxi-v4
- Entorno Taxi-v3 de Gymnasium (referencia del entorno): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `load_from_hub` de Hugging Face: https://huggingface.co/docs/huggingface_hub
