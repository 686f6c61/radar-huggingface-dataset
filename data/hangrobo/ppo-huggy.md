# hangrobo/ppo-Huggy

## Resumen

`hangrobo/ppo-Huggy` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Huggy, un entorno de ejemplo de la librería Unity ML-Agents en el que un perro virtual debe aprender a recoger un palo. Lo publica el usuario `hangrobo` en Hugging Face usando la librería `ml-agents`, y el repositorio ocupa 0,2 GB, lo que corresponde a los pesos del agente y los ficheros de configuración asociados a la ejecución de entrenamiento.

No se trata de un modelo de lenguaje ni de un modelo generativo: es una política entrenada para controlar un agente dentro de un entorno de simulación Unity. Su relevancia es, por tanto, educativa y experimental: sirve como ejemplo reproducible de un flujo completo de entrenamiento con ML-Agents (configuración YAML, entrenamiento con PPO, exportación a ONNX y visualización del agente en el navegador).

La información disponible no incluye detalles sobre hiperparámetros, número de pasos de entrenamiento, recompensa final ni licencia, por lo que esta ficha se limita a lo que puede verificarse en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal entrenada con PPO mediante Unity ML-Agents; topología concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; el repositorio incluye pesos en formato `.nn` y/o `.onnx` |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | `.nn` (formato nativo de ML-Agents) y `.onnx` |
| Tamano del repositorio | 0,2 GB |
| Libreria | `ml-agents` |
| Pipeline | `reinforcement-learning` |
| Entorno | Huggy (Unity ML-Agents) |
| Algoritmo | PPO |

## Arquitectura y entrenamiento

El agente se entrena con PPO, el algoritmo de policy gradient con recorte de la ratio de probabilidades que ML-Agents utiliza por defecto para entornos de control continuo y discreto. La política es una red neuronal que mapea observaciones del entorno Huggy (posición y velocidad del agente, del palo y del objetivo, entre otras) a acciones de movimiento. La model card no detalla el número de capas, el tamaño de las capas ocultas ni si se usó una red separada de valor (critic) o una compartida.

El entrenamiento se realiza con `mlagents-learn` a partir de un fichero de configuración YAML, y el repositorio permite reanudarlo con `--resume` indicando un `run-id`. No se especifican en la información disponible el número total de pasos, la composición de los datos (en RL no hay dataset fijo, sino experiencia generada por interacción con el entorno), ni si se aplicaron técnicas adicionales como curriculum learning, recompensas de imitación o self-play. Tampoco se indica la recompensa media alcanzada al final del entrenamiento.

## Capacidades

- Control de un agente en el entorno Huggy de Unity ML-Agents: el agente aprende a moverse para recoger un palo y llevarlo a un objetivo.
- Inferencia dentro de Unity mediante el componente `Behavior` de ML-Agents, cargando el fichero `.nn`.
- Exportación a ONNX para ejecución fuera de Unity o en el visor web de Hugging Face.
- Visualización del agente jugando directamente en el navegador a través de la integración de Hugging Face con los entornos oficiales de ML-Agents.
- Reanudación del entrenamiento con `mlagents-learn --resume` para continuar el aprendizaje.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Aprendizaje de RL en cursos y tutoriales: el agente sirve como ejemplo funcional para que estudiantes de aprendizaje por refuerzo vean un entrenamiento PPO completo con ML-Agents, desde la configuración hasta la visualización en el navegador.
- Reproducción de experimentos docentes: al poder reanudarse con `--resume`, un instructor puede partir de este checkpoint para demostrar cómo evoluciona la recompensa al continuar el entrenamiento.
- Integración en Unity como agente de referencia: un desarrollador puede cargar el `.nn` en un proyecto Unity con el entorno Huggy para comprobar el flujo de despliegue de un agente entrenado.
- Comparación de algoritmos: sirve como línea base PPO frente a otros algoritmos de ML-Agents (SAC, DDPG, MA-POCA) sobre el mismo entorno Huggy.
- Pruebas de pipeline de exportación a ONNX: permite validar el flujo de exportación de ML-Agents a ONNX y su ejecución en el visor web de Hugging Face.
- Demostraciones en clase o talleres: el visor web permite mostrar al agente jugando sin necesidad de instalar Unity, lo que facilita sesiones divulgativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye recompensa media, curva de aprendizaje ni comparación con otros agentes.

## Requisitos de hardware

- Inferencia en Unity: el agente es una red neuronal pequeña, por lo que puede ejecutarse en CPU sin GPU dedicada; no se dispone de cifras exactas de VRAM.
- Visualización en el navegador: se ejecuta en el visor de Hugging Face mediante ONNX, sin requisitos de hardware locales más allá de un navegador moderno.
- Entrenamiento: ML-Agents con PPO sobre Huggy puede entrenarse en CPU, aunque se recomienda GPU para acelerar; no se especifican modelos de GPU concretos en la información disponible.
- Despliegue: el flujo soportado es Unity ML-Agents (`mlagents-learn` para entrenamiento y el componente `Behavior` para inferencia) y ONNX para el visor web. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hangrobo/ppo-Huggy | Agente RL ML-Agents | Huggy | PPO | No disponible | Hugging Face |
| Agentes oficiales de Unity en Hugging Face (`unity/`) | Agentes RL ML-Agents | Varios entornos oficiales | PPO, SAC, entre otros | No disponible | Hugging Face |
| Agentes de la comunidad ML-Agents | Agentes RL ML-Agents | Huggy y otros | PPO, SAC | Variable | Hugging Face |

La comparación se limita a la categoría de agentes RL de ML-Agents, ya que no existen modelos de lenguaje comparables. No se dispone de datos de rendimiento de este agente frente a los agentes oficiales de Unity.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier uso fuera del entorno Huggy o de entornos ML-Agents compatibles no está soportado.
- La política está especializada en el entorno Huggy; no se garantiza que generalice a otros entornos ni a variaciones del mismo.
- No se dispone de licencia declarada, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en producción.
- No se han publicado métricas de rendimiento (recompensa final, tasa de éxito), por lo que no puede evaluarse la calidad del entrenamiento.
- El repositorio tiene 0 descargas y 1 like, lo que sugiere que no ha sido validado por la comunidad.
- Riesgo de alucinación no aplica, pero sí el riesgo de sobreajuste al entorno de entrenamiento y de comportamiento errático fuera de la distribución de observaciones vista durante el entrenamiento.
- La fecha de creación del repositorio (2026-12-25) es posterior a la fecha actual en el momento de redactar esta ficha, lo que puede indicar un error en los metadatos; conviene verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/hangrobo/ppo-Huggy
- Repositorio Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización oficial de Unity en Hugging Face: https://huggingface.co/unity
