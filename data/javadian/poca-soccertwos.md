# javadian/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantages, la variante de PPO implementada en Unity ML-Agents) para jugar al entorno SoccerTwos de Unity ML-Agents. SoccerTwos es un escenario de futbol 2 contra 2 en el que dos equipos de dos agentes compiten por marcar goles en un campo reducido, con observaciones vectoriales y acciones discretas de movimiento y patada. El agente se distribuye como pesos entrenados en formato ONNX y .nn, listos para cargarse con la libreria ml-agents.

El modelo lo publica el usuario javadian en Hugging Face y no incluye documentacion tecnica adicional mas alla de la plantilla estandar de ML-Agents. No se especifican hiperparametros, numero de pasos de entrenamiento, arquitectura de red ni resultados de evaluacion. El repositorio ocupa aproximadamente 0,1 GB, coherente con un checkpoint de politica pequena para un entorno de control continuo/discreto de baja dimensionalidad.

Su relevancia es limitada y acotada al ecosistema de investigacion y docencia en aprendizaje por refuerzo con Unity. No es un modelo de lenguaje ni un modelo fundacional: es una politica especializada para una tarea concreta, sin capacidades de generacion de texto, razonamiento simbolico ni uso general. Resulta util como ejemplo reproducible de entrenamiento multiagente competitivo y como punto de partida para experimentar con self-play en ML-Agents.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para RL (ML-Agents, algoritmo POCA); arquitectura exacta de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, observaciones por paso, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX y .nn; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (.onnx) y ML-Agents (.nn) |

## Arquitectura y entrenamiento

El agente se entrena con el algoritmo POCA de Unity ML-Agents, una implementacion de policy gradient con ventaja truncada y clipping, orientada a entornos multiagente. En SoccerTwos, cada agente recibe observaciones vectoriales del estado del campo (posiciones y velocidades de jugadores y balon) y emite acciones discretas de movimiento y patada. La red combina un encoder de observaciones con cabezas de politica y de valor, aunque el numero de capas, unidades y funciones de activacion no se detalla en la model card.

No se documentan el numero de pasos de entrenamiento, la composicion del curriculum, el uso de self-play con equipos adversarios, ni si se aplicaron tecnicas de regularizacion como reward shaping o entropy bonus. La unica indicacion es que se trata de un checkpoint entrenado con ML-Agents y que puede reanudarse mediante `mlagents-learn --resume`. No hay informacion sobre datos de entrenamiento en el sentido habitual (no hay corpus de texto): el "dataset" es la experiencia generada por interaccion con el entorno simulado.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (futbol 2 contra 2).
- Toma de decisiones en tiempo real a partir de observaciones vectoriales del estado del juego.
- Comportamiento competitivo multiagente derivado del entrenamiento con POCA.
- Exportacion a ONNX para inferencia fuera del runtime de ML-Agents.
- Reanudacion del entrenamiento con la CLI de ML-Agents.
- Visualizacion del agente en el navegador a traves del visor de Hugging Face (https://huggingface.co/unity).
- No soporta tool calling, function calling, agentes LLM, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia e investigacion en RL multiagente: usar el checkpoint como ejemplo funcional de un agente POCA entrenado en SoccerTwos para ilustrar self-play, recompensas competitivas y estabilidad del entrenamiento.
- Reproduccion de experimentos: reanudar el entrenamiento con `mlagents-learn --resume` para comparar curvas de aprendizaje frente a nuevas configuraciones de hiperparametros.
- Baseline en competiciones internas: emplear el agente como referencia contra la que medir politicas propias en el mismo entorno SoccerTwos.
- Pruebas de integracion de ML-Agents: validar pipelines de carga de modelos .nn y ONNX en Unity antes de desplegar agentes propios.
- Demostraciones interactivas: cargar el modelo en el visor web de Hugging Face para mostrar el comportamiento del agente en el navegador sin instalacion local.
- Investigacion sobre robustez competitiva: analizar el comportamiento del agente frente a oponentes con estrategias distintas (por ejemplo, politicas entrenadas con otros algoritmos) para estudiar generalizacion en entornos de suma cero.
- Generacion de datos sinteticos de trayectorias: ejecutar el agente para recolectar episodios que sirvan como datos de imitacion o para analisis de estrategias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,1 GB, por lo que la politica cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la practica).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime o con el runtime de ML-Agents; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier GPU moderna (GTX 1050 o superior) e incluso en CPU para inferencia por paso.
- Opciones de despliegue: Unity ML-Agents (runtime .nn), ONNX Runtime, visor web de Hugging Face (https://huggingface.co/unity).
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de simulacion de Unity, no del modelo en si.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| javadian/poca-SoccerTwos | SoccerTwos (ML-Agents) | POCA | ONNX, .nn | no disponible | Hugging Face |
| Agentes oficiales de Unity en huggingface.co/unity | SoccerTwos y otros entornos ML-Agents | PPO/POCA | .nn, ONNX | segun el repositorio de Unity | Hugging Face |
| Politicas PPO genericas de ML-Agents | Multiples entornos | PPO | .nn | MIT (ML-Agents) | GitHub de Unity |

No se dispone de datos de rendimiento comparativo entre estos agentes en la informacion proporcionada. La comparacion se limita a aspectos de disponibilidad y formato.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en SoccerTwos; no es reutilizable en otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes LLM.
- No se documentan hiperparametros, numero de pasos ni resultados de evaluacion, lo que impide reproducir el entrenamiento con fidelidad.
- La licencia no esta disponible, por lo que el uso comercial queda en una situacion juridica indeterminada; conviene contactar con el autor antes de integrarlo en productos.
- Riesgo de sobreajuste a la dinamica concreta del entorno y a los oponentes vistos durante el entrenamiento; el rendimiento frente a politicas no vistas no esta documentado.
- Ausencia de informacion sobre sesgos: en RL, el comportamiento puede reflejar estrategias degeneradas (por ejemplo, explotar fallos del simulador) no evaluadas por el autor.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere ausencia de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-06) es futura respecto a la redaccion de esta ficha, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/javadian/poca-SoccerTwos
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
- Tutorial corto de ML-Agents (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
