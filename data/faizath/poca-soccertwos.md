# faizath/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantage, variante de PPO) sobre el entorno SoccerTwos de Unity ML-Agents. Lo desarrolla el usuario faizath y lo publica en Hugging Face como artefacto de entrenamiento, no como modelo de lenguaje. El problema que resuelve es concreto: jugar partidos de futbol 2 contra 2 en un entorno simulado de Unity, con control de agentes mediante observaciones vectoriales y acciones continuas o discretas segun la configuracion del entorno.

El modelo es relevante como ejemplo reproducible de entrenamiento multiagente con ML-Agents: el repositorio incluye pesos en formato ONNX y checkpoints de TensorBoard, lo que permite reanudar el entrenamiento o desplegar el agente en el visor web de Unity. No es un modelo de proposito general: su utilidad esta acotada al entorno SoccerTwos y a la version de ML-Agents con la que se entreno.

El repositorio ocupa 0,1 GB, no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas. La fecha de creacion indicada (2026-12-11) es futura respecto a la redaccion de esta ficha, lo que sugiere un posible error en los metadatos del autor o de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para RL (ML-Agents, algoritmo POCA); arquitectura interna exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX y checkpoints de TensorBoard (.nn / .onnx segun el visor de Unity) |

## Arquitectura y entrenamiento

Se trata de un agente de aprendizaje por refuerzo profundo entrenado con la libreria Unity ML-Agents. El algoritmo indicado en el nombre es POCA, una variante de optimizacion de politica con ventaja recortada que ML-Agents emplea para entornos multiagente cooperativos y competitivos. El entorno SoccerTwos enfrenta a dos equipos de dos agentes en un campo de futbol simplificado, con recompensas por gol, posesion y penalizaciones por salir del terreno.

No se dispone de informacion sobre el numero de pasos de entrenamiento, la configuracion del fichero YAML, el tamano de las capas ocultas, la composicion de las observaciones ni si se aplicaron tecnicas de self-play, curriculum learning o recompensas intrínsecas. La model card solo documenta el comando para reanudar el entrenamiento (`mlagents-learn <config>.yaml --run-id=<run_id> --resume`) y el procedimiento para visualizar al agente en el navegador a traves del visor de Unity en Hugging Face. Los checkpoints de TensorBoard incluidos permiten inspeccionar curvas de recompensa y perdidas, pero no se han publicado resultados numericos en la informacion disponible.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents: el agente recibe observaciones del entorno y emite acciones de movimiento y patada.
- Juego multiagente 2 contra 2: entrenado para coordinarse con un companero y competir contra dos rivales.
- Reanudacion de entrenamiento: compatible con el flujo `--resume` de ML-Agents para continuar el aprendizaje desde los checkpoints.
- Exportacion a ONNX: los pesos pueden cargarse en el visor web de Unity o en otros runtimes compatibles con ONNX.
- No soporta generacion de texto, codigo, matematicas, vision general, tool calling, agentes basados en lenguaje ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Evaluacion de algoritmos de RL multiagente: el agente sirve como referencia entrenada para comparar curvas de recompensa y estabilidad de POCA frente a PPO en SoccerTwos, cargando los checkpoints de TensorBoard incluidos.
- Demostracion interactiva en navegador: mediante el visor de Unity en Hugging Face se puede seleccionar el fichero ONNX y ver al agente jugar sin instalar Unity, util para docencia y divulgacion.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `mlagents-learn --resume` permite ajustar hiperparametros o cambiar recompensas sin partir de cero.
- Investigacion en coordinacion cooperativa: el escenario 2v2 permite estudiar politicas de equipo, roles implicitos y comunicacion emergente entre agentes.
- Pruebas de robustez de entornos: usar el agente como oponente fijo para validar cambios en el entorno SoccerTwos (fisicas, recompensas, observaciones) antes de reentrenar.
- Benchmark interno de infraestructura de RL: medir throughput de pasos por segundo y uso de GPU al ejecutar el agente en paralelo con varias instancias del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) y la naturaleza del entorno, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU compatible con CUDA para entrenamiento (RTX 3060 en adelante acelera el entrenamiento); para inferencia basta CPU o una GPU integrada.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con soporte ONNX Runtime o con el runtime de ML-Agents.
- Opciones de despliegue: Unity ML-Agents (runtime nativo), ONNX Runtime, visor web de Unity en Hugging Face, y Barracuda/Inference Engine de Unity para integracion en builds.
- Latencia y throughput: no disponibles; dependen del numero de agentes, la frecuencia de decision y el hardware. En el visor web la latencia la determina el navegador y la red.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| faizath/poca-SoccerTwos | SoccerTwos | POCA | no disponible | no aplica | no disponible | Hugging Face |
| Agentes oficiales de Unity ML-Agents (unity/ml-agents) | SoccerTwos y otros | PPO / POCA | no disponible | no aplica | licencia del proyecto ML-Agents | GitHub y Hugging Face (org. unity) |
| Modelos de la comunidad ML-Agents en Hugging Face | SoccerTwos y variantes | PPO / POCA / SAC | variable | no aplica | variable | Hugging Face |

No se dispone de datos numericos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Acotado al entorno SoccerTwos: no generaliza a otros juegos ni a tareas fuera de ML-Agents.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor.
- Sin documentacion de entrenamiento: se desconocen hiperparametros, numero de pasos y semillas, lo que dificulta la reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a otros agentes.
- Metadatos sospechosos: la fecha de creacion (2026) es futura y el repositorio no tiene descargas ni likes, lo que reduce la confianza en su validacion por la comunidad.
- Posible sobreajuste al entorno: sin datos de evaluacion, no se puede descartar que el agente explote artefactos del simulador.
- Sin soporte de lenguaje natural ni de tareas generativas: no debe evaluarse con criterios de modelos de lenguaje.
- Compatibilidad de version: los pesos ONNX pueden requerir una version concreta de ML-Agents o de Unity; no se especifica cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faizath/poca-SoccerTwos
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
