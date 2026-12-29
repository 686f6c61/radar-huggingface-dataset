# learner1119/gr00t-n1.7-square-initial-200-end-s102

## Resumen
`learner1119/gr00t-n1.7-square-initial-200-end-s102` es un checkpoint de investigación publicado por el usuario `learner1119` en Hugging Face que consiste en un ajuste fino (fine-tuning) del modelo de robótica de propósito general NVIDIA GR00T N1.7 (variante de 3 000 millones de parámetros publicada como `nvidia/GR00T-N1.7-3B`) sobre la tarea robótica `Square` del conjunto de simulaciones robomimic, orientada a manipulación con un único brazo.

El modelo ha sido entrenado con 200 demostraciones generadas por script correspondientes a la primera versión del código de recolección de datos. Cada paso de una demostración se emplea como entrada, y las acciones posteriores al final de la epótica repiten la última acción disponible (el cargador público omite los últimos 15 pasos, por lo que ese remate artificial alinea las secuencias). Es relevante ahora porque combina el backbone robótico multimodal GR00T N1.7 con una tarea de manipulación concreta, configurando un dataset de estudios sobre el efecto de los detalles de empaquetado de secuencias en el ajuste fino de políticas robóticas.

La información de la ficha se limita a los metadatos del repositorio y a la descripción del README. No hay model card detallada de NVIDIA incluida ni datos de evaluación publicados, por lo que numerosos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: NVIDIA GR00T N1.7; el autor indica ajuste fino sobre `nvidia/GR00T-N1.7-3B`) |
| Parametros totales | No disponible de forma explicita; el ID del modelo base indica 3B (3 000 millones de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tag de Hugging Face); tamano del repositorio 12,6 GB |

Datos adicionales del checkpoint proporcionados por el autor:
- Frecuencia de control: 16 acciones a 20 Hz.
- Entradas: dos cámaras (exterior y de muñeca), pose de la mano y apertura de los dedos como estado.
- Etiqueta de cuerpo (embodiment tag): `LIBERO_PANDA`.
- Hiperparámetros de entrenamiento: batch 64, learning rate 1e-4.
- Datos: 200 demostraciones scripted de robomimic Square (brazo único, simulación).

## Arquitectura y entrenamiento
El modelo es un ajuste fino de una política robótica de manipulación basada en el backbone apilado de NVIDIA GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), un modelo de visión-lenguaje-acción (VLA) diseñado para controlar robots a partir de observaciones visuales y entradas de estado. No se dispone de la arquitectura exacta (transformer denso, MoE u otro) en la información proporcionada, por lo que dichos detalles se registran como no disponibles.

El proceso de ajuste fino se describe en la model card: 200 demostraciones procedentes del código inicial de recolección de la tarea robomimic `Square` en simulación, con doble cámara (exterior y muñeca), estado de pose de la mano y apertura de dedos, etiqueta de cuerpo `LIBERO_PANDA`, 16 acciones a 20 Hz, batch de 64 y learning rate de `1e-4`. El autor señala una particularidad de empaquetado de secuencias: todos los pasos de la demostración se emplean como entrada y las acciones posterioriores al final repiten la última acción disponible (el cargador público omite los últimos 15 pasos), de modo que la longitud efectiva de las trayectorias es distinta a la del dataset original. No se reportan datos sobre composición del dataset, número de tokens vistos en el ajuste, o uso de RLHF/DPO, por lo que no se pueden indicar.

## Capacidades
- Generación de acciones robóticas a 20 Hz a partir de dos cámaras (exterior y muñeca) y estado de la mano (pose y apertura de dedos).
- Control de manipulación de un brazo en simulación para la tarea `Square` de robomimic.
- Acondicionamiento por etiqueta de cuerpo `LIBERO_PANDA`, lo que permite aligerar la interfaz de control para ese embodiment concreto.
- Predicción de secuencias de 16 acciones por paso de control.
- Capacidades heredadas del backbone GR00T N1.7 (visión-lenguaje-acción), no detalladas en la información disponible.
- No se documenta en la información disponible soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni transmisión de vídeo por streaming.

## Casos de uso
- Replicación de la tarea robomimic Square en simulación: el checkpoint produce trayectorias de 16 acciones a 20 Hz a partir de las dos cámaras y del estado de la mano, lo que permite ejecutar la política en el entorno simulado de robomimic con `LIBERO_PANDA`.
- Estudio del efecto del empaquetado de secuencias en el ajuste fino de políticas VLA: el autor documenta que las acciones repetidas al final y la omisión de los últimos 15 pasos por el cargador público cambian la longitud efectiva de las trayectorias; el checkpoint sirve como referencia experimental para comparar configuraciones de data-loader.
- Evaluación comparativa de políticas de imitación sobre Square: al tratarse de un ajuste fino de 200 demostraciones, es útil como línea base de pocos datos para contrastar frente a modelos entrenados con millones de trayectorias.
- Depuración de pipelines de conversión de datos robomimic a formato GR00T: los detalles de etiqueta de cuerpo, cámaras y frecuencias documentados hacen del checkpoint un caso de prueba para validar el cargador.
- Investigación sobre adaptación por embodiment: con la etiqueta `LIBERO_PANDA`, se puede evaluar si el acondicionamiento por cuerpo facilita el ajuste fino en escenarios con un solo brazo.
- Análisis de robustez a la distribución de entrenamiento limitada: con solo 200 demostraciones, es un caso de estudio sobre sobreajuste y generalización en políticas visuales de manipulación.
- Generación de vídeos de trayectoria grabados en simulación para depuración visual: al consumir dos cámaras, permite inspeccionar el comportamiento cualitativo de la política en bucle cerrado dentro de la simulación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 12,6 GB, lo que sugiere pesos en precisión de 16 bits o mixta para un modelo del orden de 3 000 millones de parámetros; el tamaño no permite deducir la VRAM mínima de inferencia con los datos disponibles.
- No se indica en la información disponible la VRAM necesaria para inferencia ni la cuantización soportada.
- GPU recomendadas: no disponible. En ausencia de datos oficiales, el modelo base GR00T N1.7-3B de NVIDIA se asocia habitualmente a GPUs de datacenter (A100, H100); no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.): no disponibles en la información proporcionada; el entrenamiento y la evaluación del modelo base GR00T se realiza mediante el código de NVIDIA, no indicado aquí.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-square-initial-200-end-s102` | No disponible (base 3B) | No disponible | Robomimic Square (simulacion, 1 brazo) | No disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B (segun ID) | No disponible en esta ficha | Robotica VLA general | No disponible en esta ficha | Hugging Face (modelo base) |
| Otros ajustes finos sobre robomimic Square | No disponibles | No disponibles | Square (simulacion) | No disponible | No disponible en la informacion proporcionada |

La comparativa se limita a la relación con el modelo base; no se dispone de datos de rendimiento ni de alternativas específicas publicadas en la información proporcionada.

## Limitaciones y advertencias
- Dataset muy reducido: 200 demostraciones scripted de una única tarea (`Square`) y un único cuerpo (`LIBERO_PANDA`); la generalización a otras tareas, cuerpos o escenarios de mundo real no está documentada y es improbable sin ajuste adicional.
- Particularidad de empaquetado de secuencias: el autor señala que las acciones al final se repiten y que el cargador público omite los últimos 15 pasos, lo que puede introducir artefactos en la política.
- Licencia no disponible: no se puede determinar si el uso comercial está permitido; conviene comprobar la licencia del modelo base `nvidia/GR00T-N1.7-3B` antes de producción.
- Idiomas no disponibles: no se puede confirmar si la interfaz de lenguaje del backbone está operativa en esta variante.
- Evaluación no publicada: sin benchmarks ni métricas de éxito en Square, no se puede afirmar el rendimiento de la política.
- Checkpoint de investigación: 0 descargas y 0 likes en el momento de los metadatos; el autor es un usuario individual, no hay validación externa publicada.
- No se especifican cuantizaciones ni formatos alternativos (GGUF, etc.); el único formato confirmado es safetensors.

## Enlaces
- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-initial-200-end-s102
- Modelo base citado en el README: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Tarea robomimic Square: no disponible en la información proporcionada.
- Paper, blog o repos adicionales: no disponibles en la información proporcionada.
