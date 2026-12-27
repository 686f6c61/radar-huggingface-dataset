# Artyom2308/poca-SoccerTwos

## Resumen

`poca-SoccerTwos` es un agente de aprendizaje por refuerzo profundo entrenado con la librería Unity ML-Agents para el entorno `SoccerTwos`, un escenario de fútbol 2 contra 2 (dos agentes por equipo) en el que los agentes compiten por llevar un balón a la portería contraria dentro de un campo cuadrado. El modelo lo publica el usuario Artyom2308 en Hugging Face con fecha del 27 de diciembre de 2026, ocupa aproximadamente 0,2 GB y se distribuye en el Hub bajo la librería `ml-agents`.

El nombre del repositorio sugiere el uso del algoritmo POCA (Policy Optimization with Cooperative Agents), una variante de PPO pensada para entornos cooperativos y competitivos como SoccerTwos, aunque la model card no lo confirma explícitamente. El problema que resuelve es el control de políticas multi-agente en un entorno físico continuo; su relevancia reside en que sirve como referencia reproducible para investigar coordinación multiagente, y puede cargarse directamente en Unity o mediante el reproductor web de Hugging Face.

Al tratarse de un agente de refuerzo y no de un modelo de lenguaje, no tiene parámetros de tipo LLM, ventana de contexto, capacidades multilingües ni formato de pesos estándar; el artefacto desplegable es un fichero `.nn`/`.onnx` con la red neuronal de la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y critica entrenada con Unity ML-Agents (algoritmo no detallado en la model card; el nombre del repo sugiere POCA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefactos .nn y .onnx) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | .nn (Unity ML-Agents) y .onnx |
| Tamano del repositorio | 0,2 GB |
| Entorno de entrenamiento | SoccerTwos (Unity ML-Agents) |
| Libreria | ml-agents |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de un modelo entrenado con Unity ML-Agents para el entorno `SoccerTwos`, con etiquetas `deep-reinforcement-learning` y `reinforcement-learning`. No se especifica el algoritmo de entrenamiento, el número de pasos, la configuración del fichero YAML, la estructura de capas ni el número de parámetros. El nombre del repositorio (`poca-SoccerTwos`) sugiere el uso de POCA sobre PPO, pero la model card no lo confirma ni detalla hiperparámetros.

En SoccerTwos los agentes observan raycasts, posición y velocidad del balón, posición relativa de los jugadores y estado de la portería, y actúan sobre desplazamiento y rotación. La model card documenta cómo reanudar el entrenamiento con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`, pero no incluye el YAML utilizado ni datos sobre recompensas, duración de los episodios o la política de recompensas configurada. No hay mención de RLHF, DPO ni de innovaciones técnicas adicionales.

## Capacidades

- Control de un agente en el entorno `SoccerTwos` de Unity ML-Agents (fútbol 2 contra 2).
- Generación de acciones de movimiento y rotación a partir de observaciones del entorno físico simulado.
- Ejecución en inferencia con los artefactos `.nn` (barra), `.onnx` (Unity Barracuda/Sentis) y reproductor web del Hub.
- Reanudación del entrenamiento mediante `mlagents-learn --resume`.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas, no soporta tool calling ni razonamiento multi-paso y no tiene capacidades multilingües.

## Casos de uso

- Entrenamiento de agentes multiagente en entornos cooperativos y competitivos: el modelo sirve como política base para experimentar con recompensas y algoritmos en SoccerTwos, un escenario de referencia para investigar coordinación.
- Investigación en POCA frente a PPO: el repositorio permite reproducir o comparar políticas entrenadas con POCA en un entorno controlado y de bajo coste computacional.
- Demostración didáctica con ML-Agents: cargando el `.onnx` en Unity o usando el reproductor de Hugging Face (sección "Watch the agent play") se puede visualizar el comportamiento del agente sin entrenar.
- Punto de partida para ajuste fino: el comando `mlagents-learn --resume` permite continuar el entrenamiento de este agente en una configuración YAML propia para adaptarlo a variantes del entorno.
- Benchmark de frameworks de refuerzo: un agente de 0,2 GB entrenado en SoccerTwos sirve para medir velocidad de inferencia en Barracuda/Sentis o en ONNX Runtime.
- Prototipos de simulación robótica o de juego con Unity Physics: el patrón de observación-acción del modelo puede reutilizarse en entornos con agentes móviles y un objeto manipulable.
- Comparación de técnicas de entrenamiento multiagente: al ser un único agente entre dos equipos, permite analizar cómo influye la política del compañero y del rival en el resultado del partido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia del agente: no requiere GPU; un fichero `.nn`/`.onnx` de una red de política de ML-Agents suele ejecutarse en CPU con latencia de milisegundos por paso, pero no se han publicado cifras de latencia ni throughput.
- Entrenamiento o reanudación (`mlagents-learn`): requiere Unity ML-Agents instalado y, en función de la configuración, GPU opcional; no hay datos del hardware utilizado.
- GPU recomendadas: no disponible. Cualquier GPU compatible con CUDA o con Unity (RTX, A100, H100) resulta sobredimensionada para un agente de 0,2 GB; una CPU moderna es suficiente para la inferencia.
- Cabe en cualquier «consumer GPU» y en CPU sin problema por tamaño del artefacto.
- Despliegue: Unity ML-Agents (Barracuda/Sentis) para `.onnx`, Unity con el runtime de ML-Agents para `.nn`, ONNX Runtime o el reproductor web de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artyom2308/poca-SoccerTwos | SoccerTwos (Unity ML-Agents) | Agente de RL | ~0,2 GB | no disponible | Hugging Face |
| Otros agentes de SoccerTwos del Hub (organización `unity`) | SoccerTwos | Agente de RL | no disponible | no disponible (depende del repo) | Hugging Face |
| Agentes de ML-Agents para entornos «huggy»/«soccer» | ML-Agents varios | Agente de RL | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables en la información proporcionada; la única diferencia documentada frente a otros agentes de SoccerTwos es el algoritmo sugerido por el nombre del repositorio (POCA) y la propiedad del repositorio (usuario `Artyom2308`, no la organización oficial `unity`).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; las políticas de RL heredan los sesgos del entorno y de la recompensa configurada, pero no se documenta análisis alguno en la model card.
- Riesgo de alucinación: no aplica en el sentido de LLM; en RL, el agente puede generalizar mal a configuraciones del entorno diferentes de las de entrenamiento (por ejemplo, distintos rivales o tamaños de campo).
- Limitaciones de contexto o idioma: no aplica; el modelo solo actúa en el entorno SoccerTwos.
- Restricciones de licencia: la licencia no está indicada en la model card ni en los metadatos del repositorio; conviene comprobar la licencia de Unity ML-Agents y del propio repositorio antes de cualquier uso comercial.
- No se incluye el fichero de configuración YAML de entrenamiento, por lo que no se pueden reproducir exactamente las condiciones de entrenamiento ni conocer los hiperparámetros.
- No hay documentación de resultados de partidos, tasas de victoria ni comparación frente a las políticas oficiales de SoccerTwos.
- El repositorio tiene 0 descargas y 1 like; no hay evidencia pública de uso ni validación por terceros.
- Al ser un modelo de refuerzo, no debe utilizarse en tareas de generación de texto, código o visión.

## Enlaces

- Hugging Face: https://huggingface.co/Artyom2308/poca-SoccerTwos
- Documentation ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto de ML-Agents (Huggy): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents (unidad 5): https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Repositorio oficial de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Organización `unity` en Hugging Face: https://huggingface.co/unity
