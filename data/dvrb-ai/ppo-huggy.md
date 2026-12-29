# dvrb-AI/ppo-Huggy

## Resumen

ppo-Huggy es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno Huggy de Unity ML-Agents, un escenario de control continuo en el que un perro virtual debe recoger un palo. Lo publica el usuario dvrb-AI en Hugging Face con la librería `ml-agents` y el pipeline de `reinforcement-learning`, lo que lo integra directamente en el ecosistema de Unity y en las herramientas de visualización de agentes del Hub.

No es un modelo de lenguaje ni una red neuronal generativa: es una política entrenada para una tarea concreta de control motor en un entorno simulado. Su relevancia es práctica y educativa, ya que sirve como ejemplo reproducible de un flujo completo de entrenamiento con ML-Agents, exportación a ONNX y ejecución en el navegador, además de punto de partida para reanudar el entrenamiento o reiniciar el ajuste fino con la configuración del autor.

El repositorio ocupa 0,2 GB y contiene los artefactos habituales de ML-Agents (ficheros `.nn` o `.onnx` y metadatos de TensorBoard). El modelo se creó y actualizó el 28 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni «likes».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para aprendizaje por refuerzo profundo (agente ML-Agents entrenado con PPO); topología concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entorno de control continuo, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (agente de control, no modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `.nn` (formato nativo de ML-Agents) y `.onnx` según las etiquetas del repositorio y la model card |

## Arquitectura y entrenamiento

El agente se entrenó con el algoritmo PPO, el método de gradiente de política con recorte de la ratio de probabilidades que Unity ML-Agents implementa como entrenador por defecto para tareas de control continuo y discreto. La política recibe observaciones del entorno Huggy (estado del agente y del objetivo) y produce acciones continuas de movimiento; el valor asociado se aprende de forma conjunta en la misma pasada de optimización. La arquitectura exacta de las capas, el número de unidades y las funciones de activación no se detallan en la información disponible.

El entrenamiento se realizó dentro del entorno Huggy de la librería Unity ML-Agents, un escenario de «fetch» con observaciones vectoriales y recompensas por aproximarse y recoger el palo. No se especifican hiperparámetros, número de pasos, configuración YAML, ni si se aplicaron técnicas adicionales como currículo, recompensas por imitación o self-play. Tampoco hay información sobre el dataset de entrenamiento, ya que en refuerzo por política el aprendizaje se produce por interacción con el simulador. El repositorio incluye etiquetas de TensorBoard, lo que sugiere que se conservan registros de entrenamiento para su inspección.

## Capacidades

- Control motor continuo en el entorno Huggy de Unity ML-Agents: el agente aprende a desplazarse y a interactuar con el palo.
- Política estocástica entrenada con PPO, apta para inferencia en entornos simulados de ML-Agents.
- Exportación a ONNX y carga directa en el visor de agentes de Hugging Face («Watch the agent play»).
- Reanudación del entrenamiento mediante `mlagents-learn <config>.yaml --run-id=<run_id> --resume`.
- Integración con TensorBoard para supervisar curvas de recompensa, pérdidas y métricas de entrenamiento.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo: es un agente especializado en una única tarea de refuerzo.

## Casos de uso

- Replicación del tutorial introductorio de ML-Agents: el agente puede cargarse en el visor de Hugging Face para ver cómo el perro recoge el palo, validando así que la política entrenada funciona antes de pasar a entornos propios.
- Punto de partida para reanudar el entrenamiento: con `mlagents-learn --resume` y una configuración YAML modificada, se puede continuar el ajuste del agente con más pasos, otra tasa de aprendizaje o recompensas distintas, reutilizando los pesos guardados.
- Banco de pruebas para pipelines de RL: el repositorio sirve como caso mínimo y reproducible para testear herramientas de publicación de agentes en el Hub, exportación a ONNX y generación de metadatos de TensorBoard.
- Integración en aplicaciones Unity: los ficheros `.nn`/`.onnx` pueden incorporarse al proyecto de Unity para ejecutar el agente en tiempo real dentro de una escena, sin reentrenar.
- Docencia y formación: por su tamaño reducido (0,2 GB) y su entorno didáctico, es adecuado para demostrar el ciclo completo observación-acción-recompensa en un curso de aprendizaje por refuerzo.
- Base para fine-tuning en tareas de locomoción similares: la política puede reutilizarse como inicialización al entrenar agentes con observaciones y acciones análogas en entornos derivados de Huggy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa media, tasa de éxito en la tarea de recoger el palo, ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,2 GB) y la naturaleza de la tarea, la inferencia es muy ligera y cabe en cualquier GPU de gama baja, e incluso en CPU.
- GPU recomendadas: no se especifican; para entrenamiento continuado se recomienda una GPU con soporte CUDA (por ejemplo, RTX 3060 o superior), aunque la información disponible no confirma requisitos concretos.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU de consumo y en CPU; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Unity ML-Agents (entorno nativo), exportación a ONNX y visor de Hugging Face para agentes. No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del entorno Unity y del hardware de ejecución.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada otros agentes PPO para Huggy con los que establecer una comparación cuantitativa (parámetros, contexto, rendimiento, licencia y disponibilidad).

## Limitaciones y advertencias

- Licencia no especificada: al no declararse, no se puede garantizar el uso comercial ni la redistribución de los pesos; conviene contactar con el autor antes de integrarlo en un producto.
- Especialización extrema: la política solo está entrenada para el entorno Huggy y no generaliza a otras tareas, idiomas ni dominios sin reentrenamiento.
- Ausencia de métricas: no hay benchmarks ni curvas de recompensa publicadas en la model card, por lo que el rendimiento real de la política debe verificarse ejecutándola.
- Sesgos heredados del simulador: el comportamiento del agente refleja las recompensas y la dinámica del entorno Huggy, incluidas posibles estrategias atípicas aprendidas por PPO.
- Riesgo de sobreajuste al entorno: sin datos sobre el número de pasos de entrenamiento ni sobre regularización, no se puede descartar que la política dependa de condiciones concretas de la simulación.
- Idoneidad para producción: limitada; es un agente de demostración y no se documentan pruebas de robustez, estabilidad ni seguridad.
- Dependencia de versiones de ML-Agents: la carga de los ficheros `.nn`/`.onnx` puede requerir una versión compatible de la librería; no se indica la versión utilizada en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dvrb-AI/ppo-Huggy
- Biblioteca Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents Toolkit: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (entrenar a Huggy y jugar en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo sobre ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización de agentes Unity en Hugging Face: https://huggingface.co/unity
