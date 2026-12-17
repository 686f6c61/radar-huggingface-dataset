# jbautistapj/ppo-Huggy

## Resumen

`jbautistapj/ppo-Huggy` es un agente de aprendizaje por refuerzo (reinforcement learning) entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Huggy, un escenario de Unity ML-Agents en el que un perro virtual aprende a recoger un palo. Lo publica el usuario jbautistapj en Hugging Face dentro de la librería `ml-agents`, con pesos exportados en formato ONNX y ficheros de red neuronal `.nn`.

No es un modelo de lenguaje: es una política neuronal que mapea observaciones del entorno (posiciones del agente, del palo y del objetivo) a acciones de movimiento. Su relevancia es educativa y de demostración: sirve como ejemplo reproducible de entrenamiento PPO en ML-Agents y puede visualizarse directamente en el navegador a través de la integración de Unity con Hugging Face.

El repositorio ocupa aproximadamente 0,2 GB, no registra descargas ni likes en el momento de la consulta y no incluye información sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de reinforcement learning (PPO) para ML-Agents; topología exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`.onnx`) y red neuronal ML-Agents (`.nn`) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de policy gradient con clipping de la ratio de probabilidades y una función de valor crítica, implementado en la librería Unity ML-Agents. La política consume las observaciones vectoriales que el entorno Huggy expone (posición y velocidad del agente, del palo y de la zona de entrega) y produce acciones continuas de desplazamiento. La topología concreta de las capas ocultas, el número de parámetros y los hiperparámetros de entrenamiento no están documentados en la model card.

No se especifican el número de pasos de entorno, la composición de episodios, ni si se aplicaron técnicas adicionales como recompensas conformadas, currículo o self-play. La model card únicamente indica que el entrenamiento puede reanudarse con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`, lo que sugiere que el autor dispone del fichero de configuración, aunque no se incluye en el repositorio.

## Capacidades

- Control de un agente en el entorno Huggy de Unity ML-Agents: desplazamiento hacia el palo y entrega en la zona objetivo.
- Inferencia en navegador mediante la integración de Unity con Hugging Face (botón "Watch the agent play").
- Exportación a ONNX para ejecución fuera de Unity (por ejemplo, con ONNX Runtime).
- Reanudación del entrenamiento con ML-Agents para continuar el aprendizaje.
- No soporta generación de texto, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Docencia de reinforcement learning: usar el agente como ejemplo funcional de PPO en ML-Agents para explicar política, crítica y clipping en un entorno visual sencillo.
- Demostración interactiva en navegador: publicar el modelo en el Hub de Unity y mostrar el comportamiento del perro directamente en una página web sin instalar nada.
- Punto de partida para reentrenamiento: reanudar el entrenamiento con `mlagents-learn --resume` y comparar curvas de recompensa en TensorBoard frente a ejecuciones nuevas.
- Evaluación de pipelines de exportación ONNX: verificar que el grafo exportado produce las mismas acciones que el fichero `.nn` original en un conjunto de observaciones de prueba.
- Integración en entornos Unity personalizados: cargar el `.onnx` como `ModelAsset` en un proyecto Unity con el paquete ML-Agents para prototipar agentes de recogida de objetos.
- Benchmark de infraestructura de RL: medir latencia de inferencia y throughput de pasos por segundo en distintas configuraciones de hardware con un entorno ligero y determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la política es una red pequeña de ML-Agents y el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) acelera la inferencia.
- Cabe en cualquier GPU consumer y en equipos sin GPU.
- Opciones de despliegue: Unity ML-Agents (`.nn`), ONNX Runtime (`.onnx`), visor web de Unity en Hugging Face y `mlagents-learn` para reanudar entrenamiento.
- Latencia y throughput estimados: no disponibles; al tratarse de un entorno de un solo agente, la latencia vendrá dominada por el bucle de simulación de Unity más que por la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jbautistapj/ppo-Huggy | Agente PPO en ML-Agents (Huggy) | No disponible | No aplica | No disponible | Hugging Face |
| unity/ppo-Huggy (referencia oficial) | Agente PPO en ML-Agents (Huggy) | No disponible | No aplica | No disponible | Hugging Face |
| unity/sac-Huggy | Agente SAC en ML-Agents (Huggy) | No disponible | No aplica | No disponible | Hugging Face |

La comparación se limita a otros agentes del mismo entorno Huggy publicados por la organización Unity; no se dispone de datos de parámetros ni de rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa ni genera texto, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- La política está especializada en el entorno Huggy; no generaliza a otras tareas sin reentrenamiento.
- No se documenta la licencia, por lo que el uso comercial queda sin garantías legales claras.
- No se especifican hiperparámetros, semilla ni número de pasos de entrenamiento, lo que dificulta la reproducibilidad exacta.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia externa de validación por parte de la comunidad.
- El rendimiento del agente depende de la versión del paquete ML-Agents y del entorno Huggy utilizados; cambios en la observación o en la recompensa pueden degradar la política.
- Riesgo de sobreajuste al escenario de entrenamiento: el agente puede fallar ante variaciones de posición inicial o de física no vistas durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jbautistapj/ppo-Huggy
- Repositorio Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización Unity en Hugging Face: https://huggingface.co/unity
