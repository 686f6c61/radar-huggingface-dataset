# levankhai/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con el algoritmo MA-POCA y self-play sobre el entorno SoccerTwos de Unity ML-Agents, publicado por el usuario levankhai en Hugging Face. El repositorio contiene el export en formato ONNX del modelo entrenado, la configuracion del entrenador y el numero de pasos ejecutados (51304 pasos con semilla 42, usando Unity ML-Agents 1.1.0). No se trata de un modelo de lenguaje, sino de una politica neuronal para controlar agentes en un entorno de futbol 2 contra 2.

Su relevancia es formativa y de investigacion: SoccerTwos es el entorno de referencia del curso de deep reinforcement learning de Hugging Face (unidad 7), y este repositorio sirve como ejemplo reproducible de un entrenamiento con MA-POCA y self-play. El autor no declara ninguna puntuacion de evaluacion independiente, por lo que el valor del artefacto es principalmente como referencia de implementacion y como punto de partida para experimentos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (MA-POCA con self-play, exportada a ONNX via Unity ML-Agents) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entorno de agentes, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (export ONNX sin cuantizacion declarada) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (export de Unity ML-Agents) |

## Arquitectura y entrenamiento

El modelo se ha entrenado con MA-POCA (Multi-Agent POsthumous Credit Assignment), el algoritmo de Unity ML-Agents disenado para aprendizaje multiagente cooperativo y competitivo con asignacion de credito tras la finalizacion del episodio. El entrenamiento emplea self-play sobre el entorno SoccerTwos, donde dos equipos de dos agentes compiten en un campo reducido, y se ejecuto durante 51304 pasos con semilla 42 usando Unity ML-Agents 1.1.0.

El repositorio incluye el export ONNX de la politica, la configuracion del entrenador y el conteo de pasos. No se documentan detalles sobre la arquitectura interna de la red (numero de capas, unidades, funciones de activacion), la composicion del dataset —inexistente en RL, ya que los datos se generan por interaccion con el entorno— ni el uso de tecnicas adicionales como recompensas intrínsecas o curricula. El autor indica explicitamente que no se reclama ninguna puntuacion de evaluacion separada.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (futbol 2 contra 2).
- Aprendizaje multiagente cooperativo y competitivo mediante MA-POCA y self-play.
- Export a ONNX para inferencia fuera del entrenador de ML-Agents.
- Integracion con el ecosistema Unity ML-Agents 1.1.0 (configuracion del entrenador incluida).
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explicito ni de capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL multiagente: el repositorio incluye configuracion y conteo de pasos, lo que permite replicar el entrenamiento con semilla 42 y comparar curvas de recompensa frente a variantes propias.
- Docencia en cursos de deep reinforcement learning: SoccerTwos es el entorno de la unidad 7 del curso de Hugging Face, y este artefacto sirve como ejemplo funcional de MA-POCA con self-play para explicar asignacion de credito en entornos multiagente.
- Punto de partida para fine-tuning o continuacion del entrenamiento: la politica exportada puede cargarse en ML-Agents y continuar el entrenamiento con curricula o recompensas modificadas.
- Inferencia en Unity mediante ONNX: el export permite ejecutar la politica dentro de un proyecto Unity con el paquete ML-Agents sin necesidad de reentrenar.
- Benchmark interno de algoritmos: puede usarse como linea base para comparar MA-POCA frente a PPO u otros algoritmos en SoccerTwos bajo el mismo presupuesto de pasos.
- Pruebas de integracion de pipelines ONNX en entornos de simulacion: util para validar el flujo de exportacion, carga y ejecucion de politicas ONNX en herramientas de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclama ninguna puntuacion de evaluacion separada y solo se documenta el numero de pasos de entrenamiento (51304 pasos, semilla 42).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una politica de RL exportada a ONNX para SoccerTwos, el consumo previsible es muy bajo (del orden de decenas o cientos de MB), pero no hay datos publicados.
- GPU recomendadas: no disponible; el entorno SoccerTwos y las politicas de ML-Agents suelen ejecutarse en CPU o en GPU consumer, pero no se documenta hardware de referencia.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del entorno y del export ONNX, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: Unity ML-Agents (runtime de inferencia del paquete), ONNX Runtime para ejecucion del export, y el propio entrenador de ML-Agents para continuar el entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros agentes entrenados en SoccerTwos ni resultados comparativos de rendimiento, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No se declara licencia en el repositorio, por lo que el uso comercial queda sin marco legal explicito y requiere contactar con el autor.
- El autor no reclama ninguna puntuacion de evaluacion, de modo que no hay evidencia publicada del nivel de rendimiento alcanzado tras 51304 pasos.
- El entrenamiento es corto (51304 pasos) para un entorno multiagente con self-play, lo que sugiere una politica probablemente poco convergida.
- No se documenta la arquitectura interna de la red ni hiperparametros, lo que dificulta la reproducibilidad completa mas alla de la configuracion incluida.
- El modelo esta especializado exclusivamente en SoccerTwos y no generaliza a otras tareas ni entornos.
- Al ser un artefacto de RL, no aplica el riesgo de alucinacion de modelos de lenguaje, pero si el riesgo de comportamientos degenerados o no robustos fuera de la distribucion de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/levankhai/poca-SoccerTwos
- Entorno SoccerTwos (Space de Unity): https://huggingface.co/spaces/unity/ML-Agents-SoccerTwos
- Curso de deep RL, unidad 7 (hands-on): https://huggingface.co/learn/deep-rl-course/en/unit7/hands-on
