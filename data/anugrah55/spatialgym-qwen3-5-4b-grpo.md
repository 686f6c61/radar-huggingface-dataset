# anugrah55/spatialgym-qwen3.5-4b-grpo

## Resumen

SpatialGym Qwen3.5-4B GRPO es un adaptador LoRA (r=32, aplicado a todas las capas lineales) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario anugrah55. El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) mediante la utilidad `environment_factory` de la libreria TRL, con 8 rollouts por prompt, dentro de SpatialGym: un entorno OpenEnv en el que el modelo debe responder preguntas de razonamiento espacial 3D escribiendo codigo Python contra herramientas de percepcion en un kernel persistente (la interfaz de accion SpatialClaw).

El problema que aborda es concreto: el modelo base Qwen3.5-4B apenas resuelve tareas de razonamiento espacial con presupuesto limitado de interaccion (0,12 de media en 192 episodios retenidos de niveles 0 a 3), y el adaptador eleva esa cifra a 0,35, principalmente porque aprende a terminar dentro del presupuesto de 8 celdas (132 de 192 episodios respondidos frente a 34 del base). Es relevante como ejemplo reproducible de entrenamiento por refuerzo con recompensas basadas en entorno para tareas de agente con uso de herramientas, no como modelo de proposito general.

El adaptador tiene 75 pasos de entrenamiento y se distribuye como pesos PEFT en safetensors (1,1 GB de repositorio). No es un modelo autonomo: requiere cargar el base Qwen3.5-4B y aplicar el adaptador encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, todas las capas lineales) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (pesos PEFT en safetensors; el base admite las cuantizaciones habituales) |
| Idiomas soportados | no disponible |
| Licencia | other / all-rights-reserved (enlace a LICENSE del repositorio GitHub del autor) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado a todas las capas lineales del transformer Qwen3.5-4B. El entrenamiento usa GRPO con 8 rollouts por prompt a traves de `environment_factory` de TRL, dentro del entorno SpatialGym. La tarea consiste en responder preguntas espaciales 3D escribiendo codigo Python que invoca herramientas de percepcion en un kernel persistente (SpatialClaw), con un presupuesto de 8 celdas de interaccion por episodio. La recompensa se calcula en el entorno, no con un modelo de recompensa separado.

El autor documenta 75 pasos de entrenamiento y experimentos de continuacion (repos `-v4` y `-v5a/b/c/d`) con KL entre 0,02 y 0,04 y truncamientos enmascarados: estas variantes evitan un colapso tardio del entrenamiento pero no superan el 0,35 de media mas alla del ruido estadistico. El dataset de entrenamiento es anugrah55/spatialgym-runs. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Razonamiento espacial 3D mediante generacion de codigo Python contra herramientas de percepcion (interfaz SpatialClaw).
- Uso de herramientas en bucle multi-paso con kernel persistente: el modelo mantiene estado entre celdas de ejecucion.
- Razonamiento de agente con presupuesto acotado: aprende a cerrar la tarea dentro de 8 celdas de interaccion.
- Generacion de codigo Python como accion (no solo como salida de texto).
- Capacidades generales de texto y codigo heredadas del base Qwen3.5-4B (no evaluadas de forma especifica en la model card).
- Soporte de tool calling en despliegue via vLLM con parser de herramientas `qwen3_coder`.
- Modo sin pensamiento (`--no-thinking`) usado en el script de agente del autor.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de RL con entorno para agentes: sirve como referencia reproducible de entrenamiento GRPO con recompensas de entorno en tareas de uso de herramientas, usando TRL `environment_factory` y 8 rollouts por prompt.
- Investigacion en razonamiento espacial 3D: permite comparar el base Qwen3.5-4B con un adaptador afinado en el benchmark SpatialGym (niveles 0 a 3, 192 episodios retenidos), con metricas publicadas por nivel.
- Prototipado de agentes que escriben codigo contra APIs de percepcion: el adaptador demuestra el patron de generar Python que invoca herramientas en un kernel persistente, reutilizable en pipelines de vision 3D o robotica simulada.
- Estudio de comportamiento de presupuesto de interaccion: util para analizar por que un modelo falla por agotar pasos en lugar de por responder mal (el base responde 34/192; el adaptador, 132/192).
- Base para experimentos de continuacion de entrenamiento: el autor documenta variantes con KL 0,02-0,04 y truncamientos enmascarados, utiles como punto de partida para ajustar estabilidad del RL.
- Despliegue en serving con LoRA dinamico: con vLLM (`--enable-lora --lora-modules spatialgym=<repo>`) se puede servir el adaptador junto al base y enrutar peticiones al modulo `spatialgym` sin duplicar el modelo completo.
- Reproduccion de experimentos: el dataset anugrah55/spatialgym-runs y el repositorio GitHub permiten replicar el entrenamiento y las curvas publicadas.

## Benchmarks y rendimiento

Resultados en 192 episodios retenidos, niveles 0 a 3, presupuesto de 8 celdas y las mismas semillas:

| Modelo | L0 | L1 | L2 | L3 | Media | Respondidos |
|---|---|---|---|---|---|---|
| Qwen3.5-4B base | 0,12 | 0,12 | 0,12 | 0,11 | 0,12 | 34 / 192 |
| Este adaptador | 0,46 | 0,32 | 0,27 | 0,34 | 0,35 | 132 / 192 |
| Experto con scripts (solo herramientas) | 0,99 | 0,90 | 0,95 | 0,90 | 0,94 | 192 / 192 |

El autor senala que la mayor parte de la mejora proviene de aprender a terminar dentro del presupuesto, y que la precision cuando el modelo responde es el margen restante. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador LoRA anade una sobrecarga pequena sobre el base Qwen3.5-4B (repositorio de 1,1 GB). Con cuantizacion del base en 4 bits, un modelo de 4B suele caber en GPUs de consumo, pero no hay cifras publicadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un base de 4B con adaptador LoRA, aunque no se confirma en la model card.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules spatialgym=<repo>` y parser de herramientas `qwen3_coder`; ejecucion del agente con `python -m spatialgym.agent --model spatialgym --tool-calling --no-thinking` desde el repositorio SpatialGym.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SpatialGym (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-4B + LoRA GRPO) | 4B base + LoRA r=32 | no disponible | 0,35 | all-rights-reserved | Hugging Face |
| Qwen3.5-4B base | 4B | no disponible | 0,12 | segun Qwen | Hugging Face |
| Experto con scripts (solo herramientas) | no aplica (baseline no neuronal) | no disponible | 0,94 | no disponible | referencia del autor |

No se dispone de comparaciones con otros adaptadores de razonamiento espacial en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial sin autorizacion explicita del autor; revisar el LICENSE enlazado en el repositorio GitHub.
- No es un modelo autonomo: requiere el base Qwen3.5-4B y el entorno SpatialGym con el kernel SpatialClaw para funcionar como se describe.
- Rendimiento limitado: 0,35 de media frente a 0,94 del experto con scripts; la precision cuando responde sigue siendo el principal margen de mejora.
- Entrenamiento corto (75 pasos) y con senales de colapso tardio; las continuaciones documentadas no superan el resultado base mas alla del ruido.
- El adaptador esta especializado en una tarea muy concreta (razonamiento espacial 3D con herramientas); su efecto sobre capacidades generales del base no se ha evaluado.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingue especifico.
- Riesgo de alucinacion y de generacion de codigo incorrecto contra las herramientas de percepcion: el modelo puede producir llamadas invalidas o agotar el presupuesto sin respuesta.
- Sin datos de benchmarks estandar ni de latencia/throughput; no apto para planificacion de produccion sin evaluacion propia.
- Model card generada con asistencia de Claude Code (declarado por el autor); conviene verificar los detalles tecnicos contra el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/anugrah55/spatialgym-qwen3.5-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio SpatialGym: https://github.com/anugrah55/spatialgym
- Licencia: https://github.com/anugrah55/spatialgym/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/anugrah55/spatialgym-runs
- Explicador (Space): https://huggingface.co/spaces/anugrah55/spatialgym
