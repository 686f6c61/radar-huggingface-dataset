# jdgxr9/act_so101_maze_v2

## Resumen

`jdgxr9/act_so101_maze_v2` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), publicada en Hugging Face por el usuario jdgxr9 y entrenada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador robótico que recibe observaciones visuales y de estado del robot y predice secuencias cortas de acciones (chunks) para ejecutar tareas de manipulación, en este caso entrenado sobre el dataset `so101_maze_v2` para un robot SO-101.

El modelo resuelve el problema clásico de las políticas de imitación paso a paso: el error acumulado y la falta de coherencia temporal. ACT aborda esto prediciendo bloques de acciones futuras de forma conjunta, lo que produce trayectorias más suaves y con mayor tasa de éxito en tareas de manipulación aprendidas a partir de demostraciones teleoperadas.

Con 51,67 millones de parámetros y un repositorio de 0,6 GB, es un modelo compacto que puede ejecutarse en GPU de consumo. Su relevancia es práctica: permite reproducir y evaluar una política entrenada end-to-end para un robot de bajo coste (SO-101) en un entorno tipo laberinto, usando el ecosistema LeRobot para entrenamiento, registro de episodios y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y decodificador transformer |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observaciones y chunks de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone de visión (codificador de imágenes tipo ResNet, según el paper original) con un transformer encoder-decoder que, en lugar de predecir una única acción por paso, genera un chunk de acciones futuras. Esto reduce el error de compounding y mejora la estabilidad del control. El modelo condiciona la predicción en las observaciones visuales y el estado de las articulaciones del robot.

El entrenamiento se realizó con LeRobot sobre el dataset `jdgxr9/so101_maze_v2`, compuesto por episodios teleoperados del robot SO-101 en una tarea de laberinto. No se dispone de información sobre el número de episodios, horas de demostración ni composición exacta del dataset más allá de su identificador. No se menciona uso de RLHF ni DPO, algo esperable en aprendizaje por imitación supervisado.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Procesamiento de observaciones visuales y estado propioceptivo del robot.
- Ejecución de tareas de navegación en laberinto con el robot SO-101.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales (thinking mode, visión general, audio): no disponible.

## Casos de uso

- Manipulación robótica en laberintos: la política ejecuta trayectorias aprendidas para que el SO-101 navegue un entorno de laberinto, usando las observaciones visuales para corregir desviaciones.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT y estudiar el efecto del chunking en la tasa de éxito.
- Prototipado con robots de bajo coste: el tamaño compacto (51,7 M de parámetros) permite iterar rápidamente en hardware asequible tipo SO-101.
- Evaluación de pipelines LeRobot: útil para validar el flujo `lerobot-train` / `lerobot-record` con un checkpoint real y un dataset propio.
- Benchmark interno de políticas: base para medir éxito, suavidad de trayectoria y latencia frente a otras políticas entrenadas con el mismo dataset.
- Educación y docencia en robótica: ejemplo completo de entrenamiento y despliegue de una política de imitación con documentación oficial.
- Reentrenamiento con datos propios: punto de partida para fine-tuning sobre nuevas tareas de manipulación con el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 2 GB en FP32 dado el tamaño de 51,7 M de parámetros; en la práctica, el consumo depende del codificador visual y del tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_maze_v2 | 51,7 M | ACT (imitación) | no aplica | apache-2.0 | Hugging Face |
| Políticas ACT de LeRobot (otras) | variable | ACT | no aplica | variable | Hugging Face |
| Diffusion Policy | no disponible | imitación por difusión | no aplica | variable | Hugging Face / repos |
| VQ-BeT | no disponible | imitación con cuantización | no aplica | variable | Hugging Face / repos |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para una tarea y un robot concretos (SO-101, dataset `so101_maze_v2`); no generaliza a otras tareas sin reentrenamiento.
- Riesgo de fallo ante condiciones visuales distintas a las del dataset de entrenamiento (iluminación, fondo, posición inicial).
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones.
- Sesgos conocidos: no documentados, pero cabe esperar sesgo hacia las trayectorias y posiciones presentes en las demostraciones.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Caveat importante: el número de descargas (3) y likes (0) indica un modelo poco validado por la comunidad; conviene evaluarlo en el propio entorno antes de usarlo.
- No se documentan cuantizaciones ni optimizaciones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/jdgxr9/act_so101_maze_v2
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset: https://huggingface.co/datasets/jdgxr9/so101_maze_v2
