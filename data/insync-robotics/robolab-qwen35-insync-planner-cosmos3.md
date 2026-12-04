# insync-robotics/robolab-qwen35-insync-planner-cosmos3

## Resumen

InSync RoboLab Planner es un modelo de visión-lenguaje de 4.539 millones de parámetros (4,54 mil millones) construido a partir de Qwen3.5-4B mediante ajuste fino con aprendizaje por refuerzo. Lo desarrolla el grupo de investigación InSync Robotics y está pensado como "System 2" (planificador) dentro de una arquitectura jerárquica de control robótico: en cada decisión lee el objetivo de la tarea, hasta cinco fotogramas exteriores pasados y los fotogramas actuales exterior y de muñeca, y emite la siguiente subtarea como instrucción corta para una política "System 1" congelada, Cosmos3-Nano-Policy-DROID.

La innovación central es el entrenamiento con RL guiado por un verificador de estado del mundo basado en reglas, que comprueba si cada comando del planificador es consistente con el estado antes y después de la ejecución; las inconsistencias verificadas se penalizan en la recompensa (R = S − λV, con λ = 0.25). El verificador solo se usa en entrenamiento y la política System 1 permanece congelada.

El modelo es relevante porque aborda el desajuste entre lo que un planificador de alto nivel ordena y lo que una política de bajo nivel ejecuta de verdad, un problema clásico en robótica de manipulación. Sobre el benchmark RoboLab-120 alcanza un 40,8 % de éxito frente al 20,6 % de Cosmos3 solo y el 34,2 % de un planificador GRPO, con una tasa de decisiones inconsistentes del 3,4 %. Se distribuye con licencia Apache-2.0 en formato Transformers (safetensors, bf16) y es compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-4B), usado como planificador System 2 |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | pesos publicados en bf16; cuantizaciones GGUF/AWQ no publicadas oficialmente |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta ademas a los terminos de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (formato Hugging Face Transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text, y se ajusta en dos etapas de RL sin SFT previo: primero GRPO y después InSync RL, que produce este checkpoint. En ambas etapas la política System 1 es Cosmos3-Nano-Policy-DROID, congelada; el modelo GRPO (no publicado) actúa como referencia KL. La entrada combina el objetivo textual de la tarea con hasta cinco fotogramas exteriores históricos (320 px de ancho) y los fotogramas actuales exterior y de muñeca a 1280×720, con las imágenes primero (historial del más antiguo al más reciente) y el texto al final.

La salida es un JSON con los campos `observation`, `progress`, `reasoning` e `instruction`; solo `instruction` se envía a System 1. La recompensa combina éxito de tarea y progreso de subtarea, menos una penalización λ = 0.25 por cada decisión que el verificador de estado del mundo marca como inconsistente. Los datos de entrenamiento cubren 23 tareas de RoboLab con jitter de objetos de ±5 cm y objetivos por defecto y vagos; las otras 97 tareas de RoboLab-120 quedan reservadas para evaluación. El proyecto se apoya en verl, vLLM, EmbodiedBench, RoboLab, VoLoAgent, openpi (π0.5), Cosmos3 y LIBERO-PRO.

## Capacidades

- Planificación jerárquica de manipulación robótica: descompone un objetivo de tarea en subtareas sucesivas expresadas como instrucciones cortas para una política de bajo nivel.
- Razonamiento visual multiimagen: procesa hasta cinco fotogramas históricos más los fotogramas actuales exterior y de muñeca en cada decisión.
- Salida estructurada en JSON con observación, progreso, razonamiento e instrucción, lo que facilita su integración en bucles de control.
- Seguimiento de progreso de la tarea: el campo `progress` permite monitorizar el avance hacia el objetivo.
- Consistencia acción-ejecución: entrenado explícitamente para alinearse con lo que Cosmos3-Nano-Policy-DROID ejecuta de forma fiable.
- Modo thinking configurable (etiquetas think): la evaluación usa `enable_thinking: false` con decodificación greedy.
- Compatibilidad con vLLM y Transformers, incluido tooling de chat template.
- Capacidades generales heredadas de Qwen3.5-4B (generación de texto, razonamiento, código, matemáticas): no documentadas específicamente para este checkpoint.

## Casos de uso

- Manipulación robótica con arquitectura de dos niveles: desplegar el modelo como planificador que emite instrucciones a Cosmos3-Nano-Policy-DROID en un bucle cerrado, leyendo el estado visual antes de cada subtarea.
- Investigación en alineación System 1 / System 2: usar el checkpoint como referencia para estudiar cómo el RL con verificación de estado reduce el desajuste entre plan y ejecución (3,4 % de inconsistencias frente a 6,2 % de GRPO).
- Evaluación comparativa en RoboLab-120: reproducir el pipeline de evaluación del repositorio para contrastar planificadores alternativos (GRPO, Atomic-WAM, razonador nativo de Cosmos3) bajo instrucciones vagas.
- Prototipado de tareas de laboratorio con jitter de objetos: el entrenamiento con ±5 cm de variación y objetivos vagos lo hace adecuado para entornos donde la posición de los objetos no es exacta.
- Generación de instrucciones estructuradas para pipelines de robótica: el JSON de salida permite registrar observación, progreso y razonamiento en sistemas de telemetría o depuración de políticas.
- Sustitución de políticas System 1: para π0.5 existe el checkpoint hermano `robolab-qwen35-insync-planner-pi05`, útil al comparar backends de bajo nivel.
- Despliegue en servidor con vLLM: servir el modelo con `--max-model-len 16384` y `--limit-mm-per-prompt.image 8` para integraciones que requieran API compatible con OpenAI.

## Benchmarks y rendimiento

RoboLab-120: 120 tareas × 3 ensayos, instrucciones vagas. SR = tasa de éxito (%); Inc. = porcentaje de decisiones del planificador marcadas por el verificador.

| Metodo | SR (%) ↑ | Inc. (%) ↓ |
|---|---|---|
| InSync (este modelo) | 40,8 | 3,4 |
| GRPO | 34,2 | 6,2 |
| Atomic-WAM | 31,6 | no disponible |
| Razonador nativo de Cosmos3 | 28,6 | no disponible |
| Cosmos3 solo | 20,6 | no disponible |
| Qwen3.5-4B zero-shot | 18,6 | 14,7 |
| DreamZero | 14,9 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB para los pesos (el repositorio ocupa 9,1 GB), más overhead de activaciones y de procesamiento de hasta 8 imágenes por prompt.
- En cuantización de 8 bits o 4 bits (si se generan conversiones no oficiales) cabría en GPUs de consumo con 8-12 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para servicio concurrente con vLLM; RTX 4090 (24 GB) es suficiente para inferencia en bf16 de un solo flujo.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 3090) en bf16; en gamas medias requeriría cuantización.
- Opciones de despliegue: vLLM (comando documentado en la model card), Transformers; llama.cpp/Ollama no documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR RoboLab-120 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSync Planner (este) | 4,54 mil millones | no disponible | 40,8 % | Apache-2.0 | Hugging Face |
| Planificador GRPO | 4,54 mil millones (base) | no disponible | 34,2 % | no disponible | no publicado |
| Qwen3.5-4B zero-shot | 4 mil millones aprox. | no disponible | 18,6 % | Apache-2.0 (base) | Hugging Face |
| Cosmos3-Nano-Policy-DROID (System 1) | no disponible | no disponible | 20,6 % (sin planificador) | no disponible | no disponible |

## Limitaciones y advertencias

- Acoplado a System 1: el planificador aprendió lo que Cosmos3-Nano-Policy-DROID ejecuta de forma fiable; con otras políticas (por ejemplo π0.5) debe usarse el checkpoint específico.
- Entrenado solo en 23 tareas de RoboLab; el rendimiento fuera de esa distribución (otras tareas, entornos o robots) no está validado.
- Requiere usar el prompt de entrenamiento literal (imágenes primero, texto al final) y decodificación greedy con thinking desactivado; desviarse puede degradar el rendimiento.
- Riesgo de alucinación en los campos `observation` y `reasoning` del JSON: solo `instruction` se envía a System 1, pero un consumidor que use el resto debe validarlo.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el modelo está orientado a instrucciones en inglés según los prompts del repositorio.
- Licencia Apache-2.0, pero los pesos derivan de Qwen3.5-4B y quedan sujetos a sus términos; verificar condiciones para uso comercial en robótica.
- El verificador de estado del mundo solo se usa en entrenamiento; no hay garantía en tiempo de inferencia de que las instrucciones sean consistentes con el estado real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insync-robotics/robolab-qwen35-insync-planner-cosmos3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint hermano para π0.5: https://huggingface.co/insync-robotics/robolab-qwen35-insync-planner-pi05
- Paper (alphaXiv): https://www.alphaxiv.org/abs/2612.insync
- Código: https://github.com/InSync-robotics/InSync
- Página del proyecto: https://InSync-robotics.github.io
- Prompts de referencia: https://github.com/InSync-robotics/InSync/blob/HEAD/common/prompts.py
- Evaluación RoboLab-120: https://github.com/InSync-robotics/InSync/blob/HEAD/robolab/README.md#evaluation
- verl: https://github.com/verl-project/verl
- vLLM: https://github.com/vllm-project/vllm
- EmbodiedBench: https://github.com/EmbodiedBench/EmbodiedBench
- RoboLab: https://github.com/NVlabs/RoboLab
- VoLoAgent: https://github.com/NVlabs/VoLoAgent
- openpi (π0.5): https://github.com/Physical-Intelligence/openpi
- Cosmos3: https://github.com/NVIDIA/cosmos-framework
- LIBERO-PRO: https://github.com/Zxy-MLlab/LIBERO-PRO
