# learner1119/pi05-posco-real10-square-joint27-50k

## Resumen

`pi05-posco-real10-square-joint27-50k` es una política robótica de una sola tarea entrenada por el usuario learner1119 sobre la base Pi0.5 (variante `pi05` de LeRobot 0.4.4, derivada de `lerobot/pi05_base`). El objetivo concreto es manipular una bandeja cuadrada ("square saggar") con el brazo y la mano derechos hasta depositarla sobre la bandeja derecha, a partir de datos de teleoperación reales FFW SH5 recogidos en POSCO el 12-09. No es un modelo de lenguaje ni un modelo multimodal de propósito general: es un controlador visuomotor que mapea observaciones (cámara de cabeza y cámara de muñeca activa) y estado articular a acciones articulares absolutas.

El modelo se entrenó durante 50.000 pasos sobre un subconjunto filtrado del dataset `learner1119/261209-POSCO-merge-10fps-sim-text` (solo los episodios de la tarea "square", a 10 fps, excluyendo 8 episodios reservados cada 10 para selección de checkpoint por error de acción). La representación de estado y acción es `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos y normalización por cuantiles.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de entrenamiento de políticas tipo flow-matching/VLA sobre hardware real (una NVIDIA B200), con checkpoints cada 10.000 pasos y estructura de carpetas compatible con el ecosistema LeRobot. El repositorio ocupa 7,5 GB en safetensors y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pi0.5 (`pi05` de LeRobot 0.4.4, base `lerobot/pi05_base`); política visuomotora con chunk de acciones |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos; estado/acción rellenados a 32) |
| Tipos de cuantización | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `checkpoint-<step>/` con estructura `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se ajusta con el pipeline `pi05` de LeRobot 0.4.4. La política consume observaciones visuales de dos cámaras (cabeza y muñeca del brazo activo) junto con el estado articular `joint27` y produce chunks de 30 acciones articulares absolutas. El estado y la acción se rellenan a 32 dimensiones y se normalizan por cuantiles; el tokenizador se configura con un tamaño de 200. El entrenamiento usó batch 32, learning rate 2,5e-5 con decaimiento coseno durante 50.000 pasos, precisión bf16 y semilla 42, sobre una única NVIDIA B200.

Los datos provienen de teleoperación real FFW SH5 en POSCO (12-09), concretamente los episodios de la tarea "square" del dataset `learner1119/261209-POSCO-merge-10fps-sim-text` a 10 fps, excluyendo 8 episodios reservados (uno de cada diez) para elegir el checkpoint según el error de acción. Se guardó un checkpoint cada 10.000 pasos. No se documentan en la información disponible detalles sobre volumen total de episodios, número de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO; al tratarse de una política de imitación, lo esperable es entrenamiento supervisado sobre acciones teleoperadas, pero no se confirma explícitamente.

## Capacidades

- Control visuomotor de una tarea única: mover la bandeja cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de acciones articulares absolutas en un espacio `joint27` (7 articulaciones de brazo + 20 de mano).
- Generación de chunks de acción de 30 pasos, adecuada para control a 10 fps.
- Fusión de dos vistas de cámara (cabeza y muñeca activa) con el estado propioceptivo.
- Integración con el ecosistema LeRobot: los checkpoints se cargan con sus pre/post-procesadores correspondientes.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento; no es un modelo de propósito general.

## Casos de uso

- Reproducción de la tarea de manipulación: desplegar el checkpoint en el mismo montaje FFW SH5 para recoger la bandeja cuadrada y colocarla en la bandeja derecha, usando las cámaras de cabeza y muñeca tal como se entrenó.
- Selección de checkpoint por error de acción: los ocho episodios reservados permiten evaluar los checkpoints de 10k, 20k, 30k, 40k y 50k y elegir el de menor error antes de un despliegue real.
- Base para ajuste fino en tareas similares: al derivar de `pi05_base` y usar el pipeline `pi05` de LeRobot, sirve como punto de partida para reentrenar con otros objetos o bandejas manteniendo el espacio `joint27`.
- Validación de pipelines de entrenamiento en hardware concreto: reproduce una configuración completa (batch 32, lr 2,5e-5 coseno, bf16, B200) útil para comparar recetas y tiempos de entrenamiento.
- Evaluación de generalización con datos held-out: los episodios excluidos permiten medir la brecha entre error de acción en entrenamiento y en episodios no vistos.
- Docencia y prototipado en robótica de imitación: ejemplo realista de política de una tarea con teleoperación, normalización por cuantiles y chunks de acción para estudiar el flujo completo en LeRobot.
- Integración en un lazo de control cerrado: cargar el checkpoint con sus pre/post-procesadores y ejecutar inferencia a 10 fps sobre las observaciones de las dos cámaras y el estado articular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que se reservaron 8 episodios (uno de cada diez de la tarea) para elegir el checkpoint por error de acción, pero no se proporcionan valores numéricos de error ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 7,5 GB en safetensors, lo que da una cota inferior orientativa del peso de los checkpoints almacenados.
- GPU de entrenamiento documentada: una NVIDIA B200 para los 50.000 pasos en bf16.
- GPU recomendadas para inferencia: no disponibles en la información; por el tamaño del repositorio, es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no se confirma.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: el ecosistema LeRobot (carga de `checkpoint-<step>/` como carpeta `pretrained_model` con sus pre/post-procesadores). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el control se plantea a 10 fps según los datos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/pi05-posco-real10-square-joint27-50k` | Política visuomotora Pi0.5, una tarea | no disponible | no disponible (chunk 30) | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | Modelo base Pi0.5 de LeRobot | no disponible | no disponible | no disponible | Hugging Face (referencia de partida) |
| Otras políticas de imitación de una tarea | ACT, Diffusion Policy, etc. | no disponible | no disponible | no disponible | Ecosistema LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otros objetos, bandejas ni montajes distintos del entrenado.
- Entrenado con un espacio de acción `joint27` concreto (brazo y mano derechos); no es trasladable sin reentrenamiento a otras configuraciones de robot.
- Depende de las dos cámaras exactas (cabeza y muñeca activa) y de la frecuencia de 10 fps; cambios de cámara o de tasa pueden degradar el comportamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin métricas publicadas de éxito, error de acción ni robustez; el rendimiento real es desconocido más allá de la selección de checkpoint por error de acción.
- Riesgo de sobreajuste a la distribución de teleoperación de POSCO (12-09); la variabilidad de iluminación, posiciones iniciales o características del objeto puede provocar fallos.
- No se documentan sesgos, alucinaciones ni capacidades lingüísticas por tratarse de una política robótica; esos criterios no aplican.
- Repositorio con 0 descargas y 0 likes: sin validación externa ni evidencia de uso por terceros.
- El estado y la acción se rellenan a 32 dimensiones y se normalizan por cuantiles; es imprescindible usar los pre/post-procesadores incluidos en cada `checkpoint-<step>/` para que las acciones tengan sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/pi05-posco-real10-square-joint27-50k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/learner1119/261209-POSCO-merge-10fps-sim-text
- LeRobot (framework): https://github.com/huggingface/lerobot
