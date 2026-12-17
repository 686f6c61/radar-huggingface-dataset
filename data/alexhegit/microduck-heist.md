# alexhegit/microduck-heist

## Resumen

`alexhegit/microduck-heist` es una política de control (policy) para el robot caminante Microduck, publicada por el usuario alexhegit y presentada al evento `sock-heist-6m` de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un controlador entrenado con PPO en MuJoCo que recibe 61 observaciones y emite 14 objetivos de posición articular a 50 Hz.

La variante documentada en la model card, `heist-stopgo-rocm`, parte de un checkpoint previo (`model_59500`) y se reentrena durante 250 iteraciones con temporizaciones de iluminación similares a las de la Arena, una fracción de reposo del 50 %, un peso de inmovilidad de 6 y velocidades de marcha de 0,6 a 1,2 m/s. El resultado reportado (`model_59750`) es de 13,231 s con 5/5 de éxito.

Su relevancia es acotada pero clara para la comunidad de robótica: demuestra un flujo de entrenamiento PPO completo sobre MuJoCo ejecutado en GPU AMD ROCm y distribuido en formato ONNX con licencia Apache 2.0, lo que facilita su integración en pipelines de inferencia en tiempo real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (entrenada con PPO); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Datos adicionales de la model card: 61 observaciones de entrada, 14 objetivos de posición articular de salida, frecuencia de control de 50 Hz, pipeline `robotics`, etiqueta `microduck-policy`.

## Arquitectura y entrenamiento

La model card no describe la topología de la red (número de capas, anchura, tipo de activación ni si emplea memoria recurrente). Lo que sí se especifica es el procedimiento de entrenamiento: PPO sobre el simulador MuJoCo, mediante el repositorio `microduck_rl_unilab`, ejecutado en una GPU AMD con ROCm. La variante `heist-stopgo-rocm` reanuda el checkpoint `model_59500` y lo entrena 250 iteraciones adicionales con temporizaciones de iluminación similares a las de la Arena, una fracción de reposo del 50 %, un peso de inmovilidad de 6 y un rango de velocidad de marcha de 0,6 a 1,2 m/s.

El checkpoint resultante, `model_59750`, alcanza 13,231 s con 5/5 de éxito según la model card. No se detallan la composición del dataset (en robótica, la distribución de estados y acciones generada por el simulador), el número total de pasos de entrenamiento ni si hubo fases de ajuste fino adicionales más allá de las 250 iteraciones indicadas.

## Capacidades

- Control de locomoción de un robot caminante Microduck a 50 Hz.
- Política de marcha con parada y arranque ("stop-and-go"), con una fracción de reposo configurada al 50 % durante el entrenamiento.
- Regulación de velocidad de desplazamiento en el rango de 0,6 a 1,2 m/s.
- Salida de 14 objetivos de posición articular a partir de 61 observaciones.
- Ejecución en formato ONNX, apta para inferencia en tiempo real.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Participación en la Microduck Arena (`sock-heist-6m`): la política está entrenada específicamente para las condiciones de iluminación y temporización del evento, por lo que su uso directo en la competición es el escenario principal.
- Investigación en aprendizaje por refuerzo para locomoción: sirve como punto de partida reproducible para estudiar el efecto de la fracción de reposo, el peso de inmovilidad y el rango de velocidades sobre el rendimiento de la marcha.
- Benchmark de entrenamiento PPO en ROCm: el flujo completo (MuJoCo + PPO + GPU AMD) permite validar herramientas de RL sobre hardware no NVIDIA.
- Control de parada y arranque en robots de bajo coste: la política implementa transiciones marcha-reposo que pueden trasladarse a plataformas con actuadores de posición.
- Integración en simuladores o gemelos digitales: al exportarse en ONNX, puede cargarse en entornos de simulación para evaluar políticas antes de desplegarlas en hardware.
- Docencia y prototipado en robótica: ejemplo compacto de política de 61 entradas y 14 salidas con licencia permisiva para prácticas de control y RL.

## Benchmarks y rendimiento

La model card reporta un único resultado de evaluación:

| Checkpoint | Métrica | Valor |
|---|---|---|
| model_59750 | Tiempo | 13,231 s |
| model_59750 | Tasa de éxito | 5/5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere pesos muy pequeños, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU AMD con ROCm, sin especificar modelo.
- Compatibilidad con GPU de consumo: probable por el tamaño aparente del artefacto ONNX, pero no confirmada en la información disponible.
- Opciones de despliegue: inferencia mediante runtime ONNX (ONNX Runtime, entre otros); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La frecuencia de control objetivo es de 50 Hz (20 ms por paso), pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de la Microduck Arena ni otros controladores de locomoción con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La política está entrenada para las condiciones específicas del evento `sock-heist-6m` (temporizaciones de iluminación similares a las de la Arena, fracción de reposo del 50 %, velocidades de 0,6 a 1,2 m/s); su generalización fuera de ese régimen no está documentada.
- No se especifica la arquitectura interna ni el número de parámetros, lo que dificulta evaluar robustez, sobreajuste o coste computacional.
- El resultado de 13,231 s con 5/5 de éxito proviene de una evaluación limitada; no se detallan el número de episodios, la varianza ni las condiciones exactas de medida.
- No hay información sobre sesgos, alucinación ni comportamiento ante perturbaciones físicas o fallos de actuador.
- La licencia Apache 2.0 permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento del controlador en hardware real.
- Al ser un artefacto ONNX sin documentación de la topología, la reproducibilidad del entrenamiento depende del repositorio `microduck_rl_unilab` y de la configuración exacta de hiperparámetros, que no se detalla en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-heist
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento microduck_rl_unilab: https://github.com/rocPAI-Forge/microduck_rl_unilab
