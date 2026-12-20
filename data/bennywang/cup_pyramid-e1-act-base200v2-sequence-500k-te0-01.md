# BennyWang/cup_pyramid-e1-act-base200v2-sequence-500k-te0.01

## Resumen

`cup_pyramid-e1-act-base200v2-sequence-500k-te0.01` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), publicado por el usuario BennyWang en Hugging Face dentro de la librería LeRobot. El modelo está entrenado específicamente para la tarea "Cup Pyramid": colocar seis vasos formando una pirámide 3-2-1. No es un modelo de lenguaje, sino un modelo de control visuomotor que mapea observaciones (imágenes de cámara y estado del robot) a acciones de un brazo robótico.

El checkpoint corresponde al paso 450.000 de un entrenamiento planificado de 500.000 pasos, con tamaño de lote 8, semilla 1000 y aumento de imágenes activado. Los pesos ocupan aproximadamente 51,7 millones de parámetros y el repositorio pesa 0,2 GB en formato safetensors. La configuración de inferencia activa *temporal ensembling* con coeficiente 0,01 y `n_action_steps=1` sobre un chunk de 100 acciones.

Su relevancia es acotada: se trata de un experimento de investigación con una tasa de éxito medida de 8/30 episodios (26,7 %, intervalo de Wilson del 95 %: 14 %-44 %) y un progreso medio de 3,3 vasos de 6. Es útil como referencia reproducible de un pipeline LeRobot/ACT completo, no como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política visuomotora para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de acciones de 100 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es una arquitectura de tipo transformer diseñada para imitación robótica que predice *chunks* de acciones futuras (en este caso, 100 acciones por inferencia) a partir de observaciones visuales y propioceptivas. El modelo se entrenó con 500.000 pasos planificados (este checkpoint es el paso 450.000), tamaño de lote 8, semilla 1000 y aumento de imágenes. La configuración de inferencia incluye *temporal ensembling* con `temporal_ensemble_coeff=0.01` y `n_action_steps=1`; la ejecución por chunks sin ensamblado sería `n_action_steps=100` y `temporal_ensemble_coeff=null`. Los pesos son idénticos al checkpoint original del paso 450.000 y solo difieren los ajustes de inferencia.

El conjunto de datos de entrenamiento es `LouisChang/cup_pyramid_base200_sequence` (revisión `a167b29d2b`), con 200 episodios, 895.461 fotogramas y frecuencia de 60 fps. El código de entrenamiento está en la rama `training`, en el fichero `training/runs/cup_pyramid-e1-act-base200v2-sequence-500k.yaml`, y la configuración completa en `train_config.json`.

## Capacidades

- Control visuomotor para una única tarea: apilar seis vasos en pirámide 3-2-1.
- Predicción de chunks de acciones de 100 pasos con *temporal ensembling* opcional.
- Entrada multimodal: imágenes de cámara más estado del robot (observaciones propioceptivas).
- Ejecución en bucle cerrado mediante `scripts/rollout.py` con `--policy_type=lerobot-act`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en imitación robótica: sirve como línea base reproducible para comparar variantes de ACT sobre la tarea Cup Pyramid, con métricas de éxito y progreso ya publicadas.
- Evaluación de *temporal ensembling*: permite medir el efecto de `temporal_ensemble_coeff=0.01` frente a la ejecución por chunks (`n_action_steps=100`) sobre una política entrenada.
- Desarrollo de pipelines LeRobot: ejemplo funcional de carga de checkpoint, configuración de inferencia y ejecución de rollouts con `scripts/rollout.py`.
- Estudio de modos de fallo: el 100 % de los fallos son timeouts (22 de 22), con 15 estancados en 1 o 2 vasos por cierre descentrado de la pinza; es un caso de análisis para estrategias de recuperación.
- Benchmark de hardware de robótica: con 51,7 M de parámetros y 0,2 GB de pesos, permite medir latencia de inferencia en GPU consumer para políticas ACT.
- Docencia y formación: ejemplo completo de entrenamiento y evaluación de una política de imitación con 200 episodios y 895.461 fotogramas a 60 fps.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de exito (30 episodios, semilla 42) | 8/30 = 26,7 % |
| Intervalo de confianza (Wilson 95 %) | 14 % - 44 % |
| Progreso medio | 3,3 de 6 vasos |
| Fallos por timeout | 22 de 22 |
| Fallos estancados en 1 o 2 vasos | 15 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la huella de pesos es pequeña y el consumo dominante será el de las imágenes de entrada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible explícitamente; el tamaño de pesos sugiere que cabe en cualquier GPU consumer moderna, pero no hay datos confirmados.
- Opciones de despliegue: LeRobot (`lerobot-act`) mediante `scripts/rollout.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_pyramid-e1-act-base200v2-sequence-500k-te0.01 | 51,7 M | no aplica | 26,7 % de éxito (8/30) | no disponible | Hugging Face, librería lerobot |
| Otros checkpoints ACT de la misma familia | no disponible | no aplica | no disponible | no disponible | no disponible |
| Políticas robóticas alternativas (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Tasa de éxito baja: 26,7 % (8/30), con intervalo de confianza amplio (14 %-44 %).
- Todos los fallos observados son timeouts; 15 de 22 se estancan en 1 o 2 vasos porque la pinza se cierra descentrada y la política no se recupera.
- Entrenado para una única tarea y un único entorno; no generaliza a otras tareas ni configuraciones de robot sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, idiomas ni alucinación (no es un modelo de lenguaje).
- El checkpoint no es el final del entrenamiento (paso 450.000 de 500.000) y el repositorio no incluye etiqueta de paso.
- Los ajustes de inferencia (`n_action_steps=1`, `temporal_ensemble_coeff=0.01`) difieren de la configuración de entrenamiento; cambiar a ejecución por chunks altera el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BennyWang/cup_pyramid-e1-act-base200v2-sequence-500k-te0.01
- Repositorio del run de entrenamiento: https://huggingface.co/BennyWang/cup_pyramid-e1-act-base200v2-sequence-500k
- Dataset de entrenamiento: https://huggingface.co/datasets/LouisChang/cup_pyramid_base200_sequence
