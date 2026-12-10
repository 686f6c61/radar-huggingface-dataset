# jdgxr9/dp_so101_maze_v2

## Resumen

`jdgxr9/dp_so101_maze_v2` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en el Hub mediante LeRobot. No es un modelo de lenguaje: es un modelo de robótica que trata el control motor como un proceso generativo de difusión, produciendo trayectorias de acción multimple paso suaves en lugar de una única acción por observación. Está entrenada sobre el dataset `jdgxr9/so101_maze_v2`, orientado presumiblemente a una tarea de navegación o manipulación en un laberinto con el brazo SO-101.

El modelo lo publica el usuario `jdgxr9` bajo licencia Apache 2.0 y tiene 266.622.884 parámetros según los pesos safetensors, con un tamaño de repositorio de 1,1 GB. Es relevante para quien quiera reproducir o adaptar una política de imitación sobre hardware asequible SO-101 (el brazo de bajo coste de la familia LeRobot) y para quienes estudien la aplicación de modelos de difusión a control robótico de contacto.

La ficha se basa en la información disponible en el Hub y en la model card; no hay datos publicados de benchmarks, idiomas ni resultados de evaluación en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión aplicado a control visuomotor) |
| Parámetros totales | 266.622.884 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de observaciones imagen/estado, no texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | jdgxr9/so101_maze_v2 |
| Tamaño del repositorio | 1,1 GB |
| Fecha de creación | 2026-12-10 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, descrita en el paper arXiv:2303.04137. En lugar de predecir una acción determinista a partir de la observación, el modelo aprende a generar la distribución de trayectorias de acción mediante un proceso de difusión: parte de ruido y lo denoisa condicionado por las observaciones visuales y el estado del robot, produciendo una secuencia de acciones multimple paso coherente. Este enfoque destaca en manipulación con contacto rico, donde una política determinista tiende a producir movimientos bruscos o a fallar ante la multimodalidad de las demostraciones.

El entrenamiento se ha realizado con LeRobot sobre el dataset `jdgxr9/so101_maze_v2`, presumiblemente compuesto por demostraciones teleoperadas de la tarea de laberinto con el brazo SO-101. No se dispone de información sobre el número de episodios, la composición del dataset, el número de pasos de entrenamiento ni si se aplicó algún tipo de refinamiento posterior. La model card no detalla hiperparámetros ni la configuración exacta del entrenamiento.

## Capacidades

- Generación de trayectorias de acción multimple paso para control visuomotor.
- Control de manipulación con contacto rico, donde la difusión produce movimientos suaves.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- Ejecución sobre el robot SO-101 (y potencialmente otros brazos compatibles con LeRobot).
- No soporta tool calling, function calling, razonamiento multi-step en lenguaje ni capacidades multilingües: es un modelo de robótica, no un LLM.

## Casos de uso

- Reproducción de la tarea de laberinto: ejecutar la política sobre un SO-101 para navegar o manipular objetos dentro de un laberinto, usando el checkpoint publicado tal cual.
- Base para fine-tuning en tareas de manipulación similares: partir de estos pesos y reentrenar con un dataset propio de demostraciones para adaptar la política a otra tarea de contacto.
- Evaluación comparativa de algoritmos de imitación: usar esta política como referencia de Diffusion Policy frente a ACT u otros métodos en el mismo hardware SO-101.
- Docencia e investigación en robótica de bajo coste: el SO-101 y LeRobot permiten montar un banco de pruebas asequible para estudiar políticas generativas.
- Prototipado de pipelines de evaluación: emplear `lerobot-record` para grabar episodios de evaluación y medir la tasa de éxito de la política.
- Generación de datos sintéticos de trayectorias: analizar las trayectorias multimple paso que produce el modelo para estudiar la multimodalidad de las demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 266,6 M de parámetros en precisión completa el peso ronda 1,1 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; para entrenamiento se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100) según el tamaño del dataset y el batch.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jdgxr9/dp_so101_maze_v2 | Diffusion Policy (robótica) | 266,6 M | no aplica | Apache 2.0 | Hub de Hugging Face |
| Políticas ACT de LeRobot | Imitation learning (robótica) | no disponible | no aplica | según checkpoint | Hub de Hugging Face |
| Otras políticas Diffusion Policy en LeRobot | Diffusion Policy | variable | no aplica | según checkpoint | Hub de Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Específica de la tarea y del robot: entrenada sobre `so101_maze_v2` con el SO-101; no se espera que generalice a otras tareas, entornos u otros brazos sin reentrenamiento.
- Sin métricas publicadas: no hay tasas de éxito ni evaluación formal, por lo que su rendimiento real es desconocido.
- Riesgo de sobreajuste a las condiciones de las demostraciones (iluminación, posiciones iniciales, fondo).
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución; en robótica esto se traduce en fallos de seguridad física ante situaciones no vistas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: modelo recién publicado y sin validación por la comunidad.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jdgxr9/dp_so101_maze_v2
- Dataset: https://huggingface.co/datasets/jdgxr9/so101_maze_v2
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
