# mdeep14/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantages, una variante de PPO) dentro del entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario mdeep14 en Hugging Face y su proposito es jugar partidos de futbol 2 contra 2 en un entorno simulado de Unity, controlando uno de los cuatro agentes del campo. No es un modelo de lenguaje: es una politica de refuerzo profundo que mapea observaciones del entorno (posiciones, velocidades, orientacion de balon y jugadores) a acciones continuas de movimiento y rotacion.

El repositorio tiene un tamano de 0,1 GB y contiene los artefactos habituales de ML-Agents: pesos en formato ONNX y ficheros de configuracion del entrenamiento. La libreria declarada es ml-agents y el pipeline es reinforcement-learning. No se especifican parametros, contexto ni idiomas porque no aplican a este tipo de modelo.

Su relevancia es acotada: sirve como referencia para quien quiera reproducir o reanudar un entrenamiento de SoccerTwos, inspeccionar una politica POCA ya entrenada o desplegarla en el visor web de Hugging Face Unity. No hay informacion publica sobre la calidad del agente, el numero de pasos de entrenamiento ni los hiperparametros utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para ML-Agents (POCA, variante de PPO); topologia exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (y presumiblemente .nn de ML-Agents; no confirmado en la model card) |

## Arquitectura y entrenamiento

El agente se entrena con POCA, un algoritmo de gradiente de politica con ventaja recortada incluido en Unity ML-Agents. La politica consume las observaciones vectoriales que expone el entorno SoccerTwos (estado de los cuatro agentes y del balon) y produce acciones continuas de traslacion y rotacion, ademas de la accion discreta de disparo. La model card no detalla el numero de capas, unidades ocultas, funciones de activacion ni el uso de memoria recurrente o attention, por lo que la topologia concreta no esta disponible.

Tampoco se documentan el numero de pasos de entrenamiento, la composicion del curriculum, el uso de recompensas intrínsecas, self-play, ni si se aplicaron tecnicas de regularizacion o normalizacion de observaciones. El unico dato operativo que aporta la model card es el comando para reanudar el entrenamiento con `mlagents-learn --resume`, lo que implica que el autor conserva la configuracion YAML original fuera del repositorio o que el usuario debe aportarla.

## Capacidades

- Control de un agente en el entorno SoccerTwos de Unity ML-Agents (futbol 2 contra 2).
- Generacion de acciones continuas de movimiento y rotacion y de una accion discreta de disparo.
- Cooperacion potencial con otros tres agentes del mismo equipo o rivales, segun el modo de despliegue.
- Exportacion a ONNX para inferencia en el runtime de Unity Barracuda o en el visor web de Hugging Face.
- Reanudacion del entrenamiento desde el checkpoint publicado mediante ML-Agents.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL: cargar el agente en el entorno SoccerTwos para comparar el rendimiento de POCA frente a otras variantes de PPO o SAC en la misma tarea.
- Reanudacion de entrenamiento: usar el checkpoint como punto de partida con `mlagents-learn --resume` para afinar la politica con curriculums o recompensas modificadas.
- Demostracion en el navegador: desplegar el fichero ONNX en el visor de Hugging Face Unity para mostrar el comportamiento del agente sin instalar Unity.
- Baseline para investigacion en self-play: emplear el agente como oponente fijo mientras se entrena un agente nuevo en SoccerTwos.
- Docencia de ML-Agents: ilustrar el flujo completo de entrenamiento, exportacion y publicacion de un agente en el Hub.
- Pruebas de integracion de Barracuda: validar pipelines de inferencia ONNX en Unity con un modelo pequeno y de comportamiento conocido.
- Analisis de robustez: evaluar como responde la politica ante variaciones de posicion inicial o de parametros fisicos del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el repositorio completo ocupa 0,1 GB y el modelo ONNX es de tamano reducido.
- GPU recomendadas: cualquier GPU consumer reciente (GTX 1060, RTX 2060, RTX 3060 o superiores) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: Unity ML-Agents con Barracuda, visor web de Hugging Face Unity, runtime ONNX (onnxruntime) y scripts Python con `mlagents-envs`.
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de simulacion de Unity, no solo del modelo.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mdeep14/poca-SoccerTwos | SoccerTwos | POCA | no disponible | no aplica | no disponible | Hugging Face |
| unity/ML-Agents oficiales (varios) | SoccerTwos y otros | PPO/POCA | no disponible | no aplica | MIT (ML-Agents) | Hugging Face (org. unity) |
| Agentes POCA de la comunidad en SoccerTwos | SoccerTwos | POCA | no disponible | no aplica | variable | Hugging Face |

La comparacion cuantitativa no es posible porque no hay benchmarks publicados ni especificaciones de red en la model card. La alternativa mas cercana es la coleccion oficial de agentes de la organizacion unity en Hugging Face, que incluye politicas entrenadas para SoccerTwos con la misma libreria.

## Limitaciones y advertencias

- No hay informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizarlo en produccion.
- No se publican hiperparametros, numero de pasos ni curvas de entrenamiento, por lo que no es posible evaluar la calidad del agente sin ejecutarlo.
- El agente esta especializado exclusivamente en SoccerTwos; no generaliza a otros entornos ni a tareas de lenguaje o vision.
- El rendimiento puede degradarse si se cambian las dimensiones de observacion, la fisica del entorno o el numero de agentes.
- Riesgo de sobreajuste a la configuracion concreta de entrenamiento y de comportamientos degenerados (por ejemplo, quedarse quieto o girar sin avanzar) si el checkpoint no esta bien convergido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-06) es futura respecto a la redaccion de esta ficha; conviene verificar la integridad del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdeep14/poca-SoccerTwos
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto del curso de deep RL: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Agentes oficiales de Unity en Hugging Face: https://huggingface.co/unity
