# AndrewAitken123/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantages) dentro del entorno SoccerTwos de Unity ML-Agents. Lo desarrolla el usuario AndrewAitken123 y se publica en Hugging Face como un artefacto de entrenamiento reproducible, no como un modelo de lenguaje. El repositorio contiene los pesos resultantes del entrenamiento (formato .nn y .onnx) listos para cargarse en el runtime de ML-Agents o visualizarse en el visor web de Unity en Hugging Face.

SoccerTwos es un escenario competitivo 2 contra 2 en el que cuatro agentes humanoides comparten un campo y deben marcar goles coordinándose con su compañero y defendiendo su portería. El agente aprende una política de control motor (desplazamiento, orientación, patada) a partir de recompensas por gol y penalizaciones por contacto indebido con la pelota. La relevancia de esta ficha es acotada: sirve como ejemplo de entrenamiento de agentes en ML-Agents y como punto de partida para quienes quieran reproducir o reanudar un entrenamiento POCA en SoccerTwos.

No se trata de un modelo de lenguaje ni de un transformer generativo: no hay parámetros de lenguaje, contexto de tokens ni capacidades de razonamiento simbólico. El tamaño del repositorio (0,1 GB) corresponde a los pesos de la red neuronal del agente y a los ficheros de configuración, no a un modelo fundacional. La licencia y los idiomas no están declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para RL (Unity ML-Agents, algoritmo POCA); no es un transformer |
| Parametros totales | no disponible (no declarado; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL, sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (pesos en .nn y .onnx; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | .nn (ML-Agents) y .onnx (ONNX) |
| Libreria / runtime | ml-agents |
| Entorno | SoccerTwos (Unity ML-Agents) |
| Algoritmo | POCA |
| Tamano del repositorio | 0,1 GB |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El agente se entrena con POCA (Policy Optimization with Clipped Advantages), un algoritmo de gradiente de política con ventaja recortada que forma parte del conjunto de algoritmos soportados por Unity ML-Agents. La red neuronal es una MLP (perceptrón multicapa) que procesa observaciones vectoriales del entorno SoccerTwos: posiciones y velocidades de los agentes y de la pelota, orientación y estado del partido. La salida es una política de acciones continuas para el control motor del humanoide, junto con una función de valor para el cálculo de ventajas. No hay mecanismos de atención, decodificación especulativa ni capas de lenguaje.

El entrenamiento se realizó en el entorno SoccerTwos de ML-Agents, un escenario multiagente cooperativo-competitivo 2v2. El autor no documenta el número de pasos de entrenamiento, la composición del dataset (no aplica, es RL por interacción), ni si hubo currículo, self-play o recompensas conformadas. La model card solo indica que es un agente POCA entrenado en SoccerTwos y ofrece instrucciones para reanudar el entrenamiento con `mlagents-learn ... --resume`. No se publican hiperparámetros ni curvas de entrenamiento (aunque el tag tensorboard sugiere que existen logs, no se detallan).

## Capacidades

- Control motor de un humanoide en el entorno SoccerTwos: desplazamiento, giro y patada.
- Juego cooperativo 2v2: coordinación implícita con el compañero de equipo mediante la política aprendida.
- Toma de decisiones en tiempo real a partir de observaciones vectoriales del entorno.
- Carga en el runtime de ML-Agents (.nn) y exportación a ONNX para inferencia.
- Visualización interactiva en el navegador mediante el visor de Unity en Hugging Face.
- Reanudación del entrenamiento con el comando `mlagents-learn --resume`.
- No soporta tool calling, function calling, agentes multi-paso simbólicos, multilingüismo, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Reproducción de experimentos de RL: cargar el agente en ML-Agents para verificar el comportamiento aprendido y comparar con otras ejecuciones de POCA en SoccerTwos.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--resume` y modificar recompensas o hiperparámetros para estudiar la sensibilidad del algoritmo.
- Docencia de RL multiagente: usar el agente como ejemplo práctico de entrenamiento cooperativo-competitivo en un entorno Unity accesible desde el navegador.
- Evaluación de robustez: enfrentar el agente a oponentes con políticas distintas para medir su generalización dentro del mismo escenario.
- Benchmark interno de algoritmos: comparar POCA con PPO u otros algoritmos de ML-Agents en el mismo entorno y con el mismo presupuesto de pasos.
- Demostración de despliegue ONNX: exportar e integrar el agente en una aplicación Unity propia usando el fichero .onnx como referencia de inferencia.
- Análisis de comportamiento: inspeccionar las trayectorias del agente para estudiar estrategias emergentes de cooperación y defensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de victoria, recompensa media por episodio, número de pasos de entrenamiento ni comparaciones con otros agentes.

## Requisitos de hardware

- VRAM estimada: mínima (el repositorio pesa 0,1 GB y la red es una MLP pequeña); no se dispone de cifra exacta.
- GPU recomendadas: no disponible; el entrenamiento con ML-Agents se beneficia de GPU, pero la inferencia de una MLP puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: runtime de ML-Agents (Unity), ONNX Runtime, visor web de Unity en Hugging Face.
- Latencia y throughput: no disponibles; dependen del hardware y del número de agentes simulados en paralelo.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Contexto / escala |
|---|---|---|---|---|---|
| AndrewAitken123/poca-SoccerTwos | SoccerTwos | POCA | .nn, .onnx | no disponible | Agente RL, sin contexto de tokens |
| Agentes PPO de SoccerTwos en el Hub de Unity | SoccerTwos | PPO | .nn, .onnx | según autor | Agente RL, sin contexto de tokens |
| Agentes SAC de ML-Agents | Entornos varios | SAC | .nn, .onnx | según autor | Agente RL, sin contexto de tokens |

No se dispone de datos de rendimiento comparativo entre estos agentes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni procesa instrucciones en lenguaje natural.
- Específico del entorno SoccerTwos: la política no es transferible a otras tareas sin reentrenamiento.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de reutilizarlo.
- Sin datos de entrenamiento publicados: se desconoce el número de pasos, la configuración de recompensas y si hubo self-play, lo que dificulta la reproducibilidad.
- Sin métricas de rendimiento: no hay evidencia publicada de tasa de victoria ni de calidad de la política.
- Riesgo de sobreajuste al compañero y oponentes del entrenamiento: el comportamiento puede degradarse frente a políticas distintas.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El visor web de Unity requiere que el entorno esté entre los oficiales de ML-Agents; si no, la visualización puede no funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/AndrewAitken123/poca-SoccerTwos
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes Unity en Hugging Face: https://huggingface.co/unity
