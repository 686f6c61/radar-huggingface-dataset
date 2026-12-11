# justadzr/fprm-maze-unique-seeds

## Resumen

FPRM (Fixed-Point Reasoners) sobre Maze-Unique con objetivos MazeField es un conjunto de checkpoints de investigación publicados por el usuario justadzr. Contiene tres semillas de entrenamiento (2077, 2177 y 2277) de un modelo de razonamiento iterativo entrenado para resolver laberintos, donde cada celda abierta se etiqueta con la dirección del primer paso hacia la meta. El modelo se basa en la receta de los autores de Fixed-Point Reasoners (arXiv 2606.18206) y se emplea como referencia en el artículo "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering".

El repositorio no es un modelo de lenguaje de propósito general, sino un artefacto de investigación orientado a experimentos de razonamiento iterativo sobre tareas de laberinto. Cada semilla incluye checkpoints cada 3.255 pasos (24 por semilla) en formato PyTorch (`.pt`), con pesos EMA y el estado del entrenador para reanudar. El tamaño total del repositorio es de 13,8 GB.

La relevancia es acotada: sirve para reproducir y comparar resultados del artículo citado, no para despliegue en producción. No se documentan idiomas, pipeline ni parámetros del modelo en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de razonamiento iterativo tipo Fixed-Point Reasoners, según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`): `ema_step<N>.pt` y `train_state_step<N>.pt` |

## Arquitectura y entrenamiento

La model card indica que se trata de checkpoints de Fixed-Point Reasoners (FPRM), una familia de modelos de razonamiento iterativo o en bucle ("looped reasoning"), entrenados con la receta de laberintos de los autores originales. No se detalla el número de parámetros, la profundidad ni el mecanismo interno de atención o iteración. El objetivo de entrenamiento son las etiquetas MazeField: cada celda abierta del laberinto se anota con la dirección de su primer paso hacia la meta, lo que convierte la tarea en una predicción de campo de direcciones sobre la cuadrícula.

El entrenamiento se realizó con una NVIDIA H200 por semilla, con 2 micro-batches, para las semillas 2077, 2177 y 2277. Se publican checkpoints cada 3.255 pasos (hasta 9.765 pasos por semilla), con pesos EMA y el bundle de reanudación del entrenador, además de los ficheros `all_config.yaml` y `ema_release/all_config.yaml` que describen la configuración leída en la evaluación. El repositorio incluye `SHA256SUMS` con el hash de cada checkpoint. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Resolución de laberintos sobre la tarea Maze-Unique con objetivos MazeField (predicción de la dirección del primer paso hacia la meta en cada celda abierta).
- Razonamiento iterativo en bucle, propio de la familia Fixed-Point Reasoners.
- Evaluación de exactitud de tablero completo (board equals the label path) sobre checkpoints intermedios.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documentan capacidades multilingües.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos del artículo "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering": cargar los checkpoints EMA de cada semilla y comparar la exactitud de validación en los pasos 3.255 y 6.510.
- Estudio de estabilidad entre semillas: las tres semillas permiten medir la varianza de la exactitud de validación (49,5 / 44,2 / 35,7 % en el paso 3.255 y 90,0 / 90,0 / 97,2 % en el 6.510) y analizar la convergencia.
- Análisis de trayectorias de entrenamiento: los checkpoints cada 3.255 pasos permiten trazar curvas de aprendizaje y detectar saltos de rendimiento entre el paso 3.255 y el 6.510.
- Reanudación de entrenamiento: los ficheros `train_state_step<N>.pt` permiten retomar el entrenamiento desde cualquier checkpoint con la configuración registrada en `all_config.yaml`.
- Evaluación de la receta MazeField: usar los checkpoints como referencia para comparar variantes de etiquetado de laberintos (por ejemplo, dirección del primer paso frente a otras representaciones).
- Verificación de integridad de artefactos: el fichero `SHA256SUMS` permite validar la descarga de los 13,8 GB del repositorio en pipelines de CI o en entornos de investigación.
- Estudio de pesos EMA frente a pesos crudos: comparar el rendimiento de `ema_step<N>.pt` con el estado del entrenador para analizar el efecto del promediado exponencial.

## Benchmarks y rendimiento

La model card solo reporta exactitud de validación (board equals the label path) en dos pasos de entrenamiento:

| Semilla | Paso 3.255 | Paso 6.510 |
|---|---|---|
| 2077 | 49,5 % | 90,0 % |
| 2177 | 44,2 % | 90,0 % |
| 2277 | 35,7 % | 97,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Entrenamiento: una NVIDIA H200 por semilla, con 2 micro-batches, según la model card.
- VRAM estimada para inferencia: no disponible (no se especifican parámetros ni tamaño por checkpoint).
- GPU recomendadas: no disponible; el único dato es el uso de H200 en entrenamiento.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas; los pesos están en formato PyTorch (`.pt`), no en GGUF ni safetensors, por lo que no hay soporte directo conocido en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma familia o tarea, ni datos de parámetros, contexto o rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo de investigación acotado a la tarea de laberintos Maze-Unique; no es un modelo de lenguaje de propósito general.
- No se documentan parámetros, contexto, idiomas ni arquitectura detallada, lo que impide evaluar su idoneidad fuera del experimento original.
- Los pesos están en formato `.pt` de PyTorch, sin versiones GGUF o safetensors, lo que limita su uso con herramientas de inferencia estándar.
- Riesgo de sobreajuste a la receta y al dataset concretos; la varianza entre semillas en el paso 3.255 (35,7 % a 49,5 %) sugiere sensibilidad a la inicialización.
- No se han publicado evaluaciones de sesgo, alucinación o robustez.
- Licencia MIT: permite uso comercial y modificación, pero el repositorio no incluye garantías ni documentación de soporte.
- El repositorio ocupa 13,8 GB; conviene verificar la integridad con `SHA256SUMS` antes de usar los checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/justadzr/fprm-maze-unique-seeds
- Dataset de objetivos MazeField citado: https://huggingface.co/justadzr/mazefield-targets
- Artículo citado: Fixed-Point Reasoners, arXiv 2606.18206 (no se proporciona URL directa en la información disponible)
- Artículo citado: "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering" (no se proporciona URL directa en la información disponible)
