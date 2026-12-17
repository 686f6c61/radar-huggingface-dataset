# MikeG578/ppo-Huggy

## Resumen

`MikeG578/ppo-Huggy` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) dentro de la librería Unity ML-Agents. El agente juega al entorno Huggy, un escenario de control continuo en el que un perro virtual debe perseguir y recoger un palo. Lo publica el usuario MikeG578 en Hugging Face con el pipeline `reinforcement-learning` y la librería `ml-agents`.

No es un modelo de lenguaje: no tiene parametros en el sentido habitual de un transformer, ni ventana de contexto, ni capacidades de generacion de texto. Es una politica neuronal entrenada para una tarea concreta de control motor en un simulador Unity. Su relevancia es educativa y de demostracion: sirve como ejemplo reproducible de un flujo completo de entrenamiento con ML-Agents y de publicacion de artefactos en el Hub.

El repositorio ocupa 0,2 GB e incluye los ficheros de politica exportados (formatos `.nn` y/o `.onnx`, segun la model card) junto con los artefactos de TensorBoard del entrenamiento. No se dispone de informacion sobre hiperparametros, numero de pasos de entrenamiento ni recompensa final alcanzada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (PPO) sobre ML-Agents; topologia concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | artefactos ML-Agents (`.nn`) y `.onnx` |
| Tamano del repositorio | 0,2 GB |
| Libreria | ml-agents |
| Pipeline | reinforcement-learning |
| Entorno | Huggy (Unity ML-Agents) |
| Algoritmo | PPO |

## Arquitectura y entrenamiento

El agente se entrena con el algoritmo PPO implementado en Unity ML-Agents. En este framework, la politica suele ser una red neuronal pequena (MLP o red con capas recurrentes, segun la configuracion del fichero YAML de entrenamiento) que recibe observaciones del entorno Unity y emite acciones continuas o discretas. La model card no detalla la topologia exacta, el numero de capas, las unidades por capa ni si se empleo memoria recurrente (LSTM) o atencion.

Tampoco se especifican el numero total de pasos de entrenamiento, la recompensa media final, la composicion de episodios ni si se aplicaron tecnicas auxiliares como curriculum learning o recompensas por curiosidad. La model card unicamente indica que el entrenamiento se puede reanudar con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`, lo que sugiere que el autor conserva la configuracion de entrenamiento, aunque no se incluye en la informacion disponible.

## Capacidades

- Control motor continuo en el entorno Huggy de Unity ML-Agents: el agente aprende a moverse y perseguir el objetivo del escenario.
- Ejecucion en navegador a traves del visor de agentes de Hugging Face (seleccionando el fichero `.nn` o `.onnx` en la pagina del modelo).
- Exportacion a ONNX para inferencia fuera de Unity, si el artefacto `.onnx` esta incluido en el repositorio.
- Reanudacion del entrenamiento con ML-Agents para continuar el aprendizaje.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, tool calling, soporte de agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional en un curso o taller para mostrar el ciclo completo de entrenamiento con ML-Agents, desde la configuracion YAML hasta la publicacion en el Hub.
- Reproduccion de experimentos: cargar el modelo con `mlagents-learn --resume` para continuar el entrenamiento y comparar curvas de recompensa frente a ejecuciones propias.
- Demostracion interactiva en navegador: incrustar el agente en la pagina de Hugging Face para que cualquier visitante lo vea jugar sin instalar Unity.
- Integracion en pipelines de simulacion: exportar el `.onnx` y ejecutarlo en un runtime ONNX para prototipar inferencia de politica fuera del editor de Unity.
- Benchmark de entornos ML-Agents: utilizar el agente como linea base de rendimiento en Huggy al comparar nuevos algoritmos (SAC, PPO con hiperparametros distintos, etc.).
- Pruebas de infraestructura de despliegue: validar el flujo de carga de artefactos `.nn`/`.onnx` en el visor de agentes de Hugging Face antes de publicar modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No consta recompensa media, tasa de exito en la tarea de recoger el palo ni comparacion con otras politicas entrenadas en Huggy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tipo de politica ML-Agents y el tamano del repositorio (0,2 GB, que incluye TensorBoard y artefactos), la inferencia cabe previsiblemente en cualquier GPU consumer, aunque no hay datos confirmados.
- GPU recomendadas: no disponible. Para el entrenamiento, ML-Agents recomienda GPU con soporte CUDA; para inferencia en navegador no se requiere GPU local.
- Cabe en GPU consumer: si, previsiblemente, dado el reducido tamano de la politica; sin cifras confirmadas.
- Opciones de despliegue: visor de agentes de Hugging Face (`.nn`/`.onnx`), Unity ML-Agents runtime, ONNX Runtime para el fichero `.onnx`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikeG578/ppo-Huggy | Agente RL ML-Agents | Huggy | PPO | no disponible | Hugging Face |
| Agentes oficiales de Unity en Hugging Face (`unity/`) | Agentes RL ML-Agents | Varios entornos oficiales | PPO y otros | no disponible | Hugging Face |
| Politicas de referencia del curso Deep RL de Hugging Face | Agentes RL ML-Agents | Huggy y otros | PPO | no disponible | Hugging Face Learn |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El agente esta especializado exclusivamente en el entorno Huggy; no generaliza a otras tareas ni entornos.
- No es un modelo de lenguaje: no admite prompts, generacion de texto ni instrucciones en lenguaje natural.
- No se especifica la licencia, por lo que el uso comercial queda sin garantia legal hasta que el autor la declare.
- No se documentan hiperparametros, numero de pasos ni recompensa final, lo que dificulta evaluar la calidad del entrenamiento.
- El visor en navegador depende de que el entorno Huggy este disponible en el catalogo de agentes de Unity en Hugging Face.
- Riesgo de comportamiento suboptimo fuera de la distribucion de observaciones vista durante el entrenamiento (politica sobreajustada al simulador).
- No hay informacion sobre sesgos, alucinacion ni limitaciones idiomaticas porque no aplican a este tipo de artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MikeG578/ppo-Huggy
- Repositorio Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentacion ML-Agents Toolkit: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Catalogo de agentes Unity en Hugging Face: https://huggingface.co/unity
