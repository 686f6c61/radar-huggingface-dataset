# insync-robotics/robolab-qwen35-insync-planner-cosmos3

## Resumen

InSync RoboLab Planner for Cosmos3-Nano-Policy es un modelo de vision-lenguaje de 4.539 millones de parámetros (4,54 mil millones) construido por insync-robotics mediante ajuste fino de Qwen/Qwen3.5-4B. Se emplea como planificador de "Sistema 2" en manipulación robótica: en cada decisión lee el objetivo de la tarea, hasta cinco fotogramas exteriores pasados y los fotogramas actuales exterior y de muñeca, y emite la siguiente subtarea como una instrucción corta en JSON para una política de "Sistema 1" congelada, Cosmos3-Nano-Policy-DROID.

La innovación central es el entrenamiento con aprendizaje por refuerzo (RL) que alinea al planificador con lo que su política Sistema 1 ejecuta realmente. Un verificador de estado del mundo basado en reglas comprueba cada comando antes y después de la ejecución, y las inconsistencias verificadas se penalizan en la recompensa (R = S − λV, con λ = 0,25). El verificador solo se usa en entrenamiento y el Sistema 1 permanece congelado.

El modelo es relevante ahora porque demuestra que un planificador de 4B puede superar a un razonador mayor (Cosmos3 nativo) en la tarea RoboLab-120: 40,8 % de éxito frente a 20,6 % de Cosmos3 solo y 34,2 % de un planificador GRPO. La reducción de inconsistencias de planificación (3,4 % frente a 6,2 %) es igualmente significativa para despliegues robóticos donde un comando inválido cuesta tiempo de ejecución. Se distribuye con licencia Apache-2.0 y pesos en formato Transformers (bf16), compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Qwen3.5-4B), usada como planificador Sistema 2 |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a los términos de Qwen/Qwen3.5-4B) |
| Formato de pesos | safetensors (formato Transformers, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de tipo vision-lenguaje, y se ajusta como planificador jerárquico. La cadena de entrenamiento es Qwen3.5-4B → GRPO → InSync RL, sin fase de SFT. Ambas etapas de RL usan Cosmos3-Nano-Policy como Sistema 1 congelado; el modelo GRPO (no publicado) actúa como referencia KL. Los datos de entrenamiento cubren 23 tareas de RoboLab con jitter de objetos de ±5 cm y objetivos por defecto y vagos; las otras 97 tareas de RoboLab-120 quedan reservadas para evaluación.

La entrada combina el objetivo textual, hasta cinco fotogramas exteriores pasados (320 px de ancho) y los fotogramas actuales exterior y de muñeca (1280×720). La salida es un JSON con los campos `observation`, `progress`, `reasoning` e `instruction`; solo `instruction` se envía al Sistema 1. La recompensa combina éxito de tarea y progreso de subtarea, menos una penalización de λ = 0,25 por cada decisión marcada por el verificador de estado del mundo. El verificador es una pieza exclusiva de entrenamiento: en inferencia no se ejecuta, lo que mantiene el coste de despliegue bajo.

## Capacidades

- Planificación jerárquica de manipulación robótica: descompone un objetivo de tarea en subtareas ejecutables por una política Sistema 1.
- Razonamiento multimodal sobre imágenes: procesa fotogramas exteriores e imágenes de muñeca del robot.
- Memoria visual a corto plazo: incorpora hasta cinco fotogramas exteriores históricos para mantener coherencia temporal.
- Generación de salida estructurada en JSON con campos de observación, progreso, razonamiento e instrucción.
- Alineación con la política Sistema 1: el RL penaliza instrucciones que Cosmos3-Nano-Policy no ejecuta de forma fiable.
- Modo de pensamiento desactivable: la evaluación usa `enable_thinking: false`; el modelo base soporta etiquetas think.
- Integración con vLLM y Transformers, incluido soporte de múltiples imágenes por prompt (`--limit-mm-per-prompt.image 8`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Manipulación robótica de laboratorio: el planificador recibe el objetivo y los fotogramas de la escena y emite la siguiente subtarea para Cosmos3-Nano-Policy-DROID, con una tasa de éxito de 40,8 % en RoboLab-120 frente al 20,6 % de la política sola.
- Investigación en robótica encarnada: sirve como referencia reproducible para estudiar la alineación Sistema 1 / Sistema 2, ya que el paper y el código de evaluación están publicados.
- Evaluación de planificadores alternativos: al estar el modelo GRPO como referencia interna del entrenamiento, permite comparar estrategias de RL sobre la misma base Qwen3.5-4B.
- Despliegue en entornos con restricciones de latencia: al ser un modelo de 4,5B en bf16, cabe en una GPU de 24 GB y puede servirse con vLLM con contexto de 16K, lo que facilita bucles de planificación frecuentes.
- Sustitución de razonadores de mayor tamaño: con 4,5B supera a Cosmos3 nativo como razonador (40,8 % frente a 28,6 %), lo que reduce el coste por decisión en pipelines robóticos.
- Tareas con instrucciones vagas: el entrenamiento incluye objetivos vagos y jitter de ±5 cm, por lo que el planificador tolera variaciones de posición de objetos en escenarios reales.
- Integración con políticas π0.5: existe una variante específica (`robolab-qwen35-insync-planner-pi05`) para quien use π0.5 como Sistema 1 en lugar de Cosmos3.

## Benchmarks y rendimiento

RoboLab-120: 120 tareas × 3 ensayos, instrucciones vagas. SR: tasa de éxito (%). Inc.: porcentaje de decisiones del planificador marcadas por el verificador.

| Metodo | SR (%) | Inc. (%) |
|---|---:|---:|
| InSync (este modelo) | 40,8 | 3,4 |
| GRPO | 34,2 | 6,2 |
| Atomic-WAM | 31,6 | – |
| Razonador Cosmos3 nativo | 28,6 | – |
| Cosmos3 solo | 20,6 | – |
| Qwen3.5-4B zero-shot | 18,6 | 14,7 |
| DreamZero | 14,9 | – |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,1 GB en bf16 (tamaño del repo); con cuantización a 8 bits bajaría a unos 4,5-5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM y procesar hasta 8 imágenes por prompt; una RTX 4090 (24 GB) es suficiente para bf16 con contexto de 16K.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y previsiblemente en GPUs de 16 GB con cuantización, aunque esta no está publicada.
- Opciones de despliegue: vLLM (comando de la model card con `--max-model-len 16384 --limit-mm-per-prompt.image 8`), Transformers. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR RoboLab-120 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSync RoboLab Planner (este) | 4,54 B | 16K en el ejemplo de vLLM | 40,8 % | Apache-2.0 | Pesos abiertos en HF |
| Planificador GRPO (referencia interna) | 4,54 B (base Qwen3.5-4B) | No disponible | 34,2 % | No liberado | No publicado |
| Razonador Cosmos3 nativo | No disponible | No disponible | 28,6 % | No disponible | Integrado en Cosmos3 |
| Qwen3.5-4B zero-shot | 4,54 B | No disponible | 18,6 % | Apache-2.0 (base) | Pesos abiertos en HF |

## Limitaciones y advertencias

- Acoplamiento al Sistema 1: el planificador aprendió lo que Cosmos3-Nano-Policy ejecuta de forma fiable; con otra política (por ejemplo π0.5) debe usarse la variante correspondiente, no este modelo.
- El prompt de entrenamiento debe usarse literalmente: primero las imágenes (historial de más antigua a más reciente y luego exterior y muñeca actuales) y el texto al final; alterar el orden degrada el rendimiento.
- Decodificación voraz y pensamiento desactivado en la evaluación; otros ajustes de muestreo no están validados.
- Entrenado solo con 23 tareas de RoboLab con jitter de ±5 cm; la generalización a escenas, objetos o robots fuera de esa distribución no está demostrada.
- Tasa de éxito absoluta del 40,8 %: más de la mitad de las tareas de RoboLab-120 fallan, por lo que no es apto para despliegues autónomos sin supervisión.
- Riesgo de alucinación en los campos `observation` y `reasoning` del JSON; solo `instruction` se consume, pero un razonamiento incorrecto puede propagarse a la instrucción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el prompt de entrenamiento está en inglés.
- Licencia Apache-2.0, pero los pesos derivan de Qwen/Qwen3.5-4B y quedan sujetos a sus términos; conviene revisar las condiciones de la base para uso comercial.
- El verificador de estado del mundo solo existe en entrenamiento; en producción no hay validación automática de las instrucciones emitidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/insync-robotics/robolab-qwen35-insync-planner-cosmos3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante para π0.5: https://huggingface.co/insync-robotics/robolab-qwen35-insync-planner-pi05
- Paper (arXiv:2612.04415): https://arxiv.org/abs/2612.04415
- Código: https://github.com/InSync-robotics/InSync
- Página del proyecto: https://InSync-robotics.github.io
- Prompt de referencia: https://github.com/InSync-robotics/InSync/blob/HEAD/common/prompts.py
- Evaluación RoboLab-120: https://github.com/InSync-robotics/InSync/blob/HEAD/robolab/README.md#evaluation
- verl: https://github.com/verl-project/verl
- vLLM: https://github.com/vllm-project/vllm
- EmbodiedBench: https://github.com/EmbodiedBench/EmbodiedBench
- RoboLab: https://github.com/NVlabs/RoboLab
- VoLoAgent: https://github.com/NVlabs/VoLoAgent
- openpi (π0.5): https://github.com/Physical-Intelligence/openpi
- Cosmos3: https://github.com/NVIDIA/cosmos-framework
- LIBERO-PRO: https://github.com/Zxy-MLlab/LIBERO-PRO
