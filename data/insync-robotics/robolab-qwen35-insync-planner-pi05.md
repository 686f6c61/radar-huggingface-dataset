# insync-robotics/robolab-qwen35-insync-planner-pi05

## Resumen

InSync RoboLab Planner es un modelo de lenguaje y visión (VLM) de 4.539 millones de parámetros, afinado a partir de Qwen3.5-4B por el equipo de InSync Robotics, que actúa como planificador de "Sistema 2" para manipulación robótica. En cada decisión lee el objetivo de la tarea, hasta cinco fotogramas exteriores pasados y los fotogramas exterior y de muñeca actuales, y emite una instrucción corta en JSON que ejecuta una política de "Sistema 1" congelada, en concreto π0.5-DROID (`pi05_droid_jointpos`).

Su relevancia reside en el método de entrenamiento: en lugar de ajuste supervisado, aplica aprendizaje por refuerzo (GRPO seguido de InSync RL) con un verificador de estado del mundo basado en reglas que penaliza las instrucciones que la política de Sistema 1 no puede ejecutar de forma consistente (recompensa R = S − λV, con λ = 0.25). Esto reduce la inconsistencia de planificación al 2.9 % de las decisiones, frente al 10.8 % de un planificador GRPO convencional, y eleva la tasa de éxito en RoboLab-120 al 30.3 %.

El modelo se publica con licencia Apache 2.0, en formato safetensors bf16 compatible con Transformers y vLLM, y está pensado para investigación en robótica encarnada y evaluación de arquitecturas jerárquicas de planificación. No es un modelo de propósito general: su prompt de entrenamiento y su comportamiento están acoplados a la política π0.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3.5-4B) usado como planificador de Sistema 2 |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text, sin pasar por ajuste supervisado. El entrenamiento consta de dos etapas de RL: primero GRPO y después InSync RL, esta última la que produce los pesos publicados; el modelo GRPO, no publicado, sirve como referencia KL. En ambas etapas la política de Sistema 1 (π0.5-DROID) permanece congelada y solo se actualiza el planificador.

La innovación central es el verificador de estado del mundo basado en reglas: comprueba cada comando contra el estado antes y después de la ejecución y penaliza las inconsistencias verificadas en la recompensa (R = S − λV, λ = 0.25 por decisión marcada). El verificador solo se usa en entrenamiento. Los datos de entrenamiento cubren 23 tareas de RoboLab con jitter de objetos de ±5 cm y objetivos por defecto y vagos; las otras 97 tareas de RoboLab-120 quedan reservadas para evaluación. La salida es un JSON con los campos `observation`, `progress`, `reasoning` e `instruction`, y solo `instruction` se envía a Sistema 1.

## Capacidades

- Comprensión de imágenes: procesa hasta cinco fotogramas exteriores históricos (320 px de ancho) más los fotogramas exterior y de muñeca actuales (1280×720).
- Planificación jerárquica: descompone un objetivo de tarea en subtareas expresadas como instrucciones cortas para una política de control congelada.
- Razonamiento estructurado: emite JSON con observación, progreso, razonamiento e instrucción.
- Consistencia acción-plan: entrenado para alinearse con lo que la política de Sistema 1 ejecuta realmente.
- Generalización entre políticas: el mismo planificador, sin reentrenar, funciona con Cosmos3-Nano-Policy como Sistema 1 (35.8 % de éxito en RoboLab-120).
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: sí, en el sentido de planificación secuencial de subtareas robóticas; no es un agente de herramientas de software.
- Capacidades multilingües: no disponibles.
- Modo thinking: la model card recomienda desactivar las etiquetas think (`enable_thinking: false`) y usar decodificación greedy.

## Casos de uso

- Planificación de manipulación robótica en laboratorio: se integra como Sistema 2 sobre π0.5-DROID para convertir objetivos vagos ("recoge la mesa") en instrucciones ejecutables paso a paso, con contexto visual de los últimos cinco fotogramas.
- Evaluación de arquitecturas jerárquicas: sirve como referencia reproducible en RoboLab-120 y LIBERO-PRO para comparar planificadores RL frente a zero-shot o GRPO.
- Investigación en alineación acción-plan: el verificador de estado del mundo y la recompensa R = S − λV permiten estudiar cómo penalizar inconsistencias sin reentrenar la política de control.
- Sustitución de política de Sistema 1: al generalizar a Cosmos3-Nano-Policy sin reentrenar, es útil para experimentos de portabilidad entre políticas; para producción con Cosmos3 existe la variante `robolab-qwen35-insync-planner-cosmos3`.
- Prototipado de asistentes de robot con vLLM: el despliegue mediante `vllm serve` con `--limit-mm-per-prompt.image 8` permite servir el planificador en un pipeline de inferencia multimodal.
- Docencia y demostraciones de robótica encarnada: el formato JSON con `observation`, `progress` y `reasoning` facilita inspeccionar por qué el planificador elige cada subtarea.

## Benchmarks y rendimiento

RoboLab-120: 120 tareas × 3 ensayos, instrucciones vagas. SR = tasa de éxito (%); Inc. = porcentaje de decisiones marcadas por el verificador.

| Metodo | SR (%) ↑ | Inc. (%) ↓ |
|---|---:|---:|
| InSync (este modelo) | 30.3 | 2.9 |
| VoLo | 29.5 | no disponible |
| GiGPO | 26.9 | no disponible |
| GRPO | 25.6 | 10.8 |
| π0.5 solo | 17.8 | no disponible |
| Qwen3.5-4B zero-shot | 13.9 | 7.9 |

Cambio de Sistema 1 a Cosmos3-Nano-Policy (mismo planificador, sin reentrenar):

| Metodo | SR (%) ↑ | Inc. (%) ↓ |
|---|---:|---:|
| InSync | 35.8 | 4.3 |
| GRPO | 30.8 | 12.2 |
| GiGPO | 30.6 | 7.2 |
| Razonador nativo de Cosmos3 | 28.6 | no disponible |
| Cosmos3 solo | 20.6 | no disponible |
| Base (Qwen3.5-4B sin RL) | 18.6 | 14.7 |

LIBERO-PRO (perturbaciones de posición y tarea, 800 episodios, π0.5 afinado en LIBERO como Sistema 1):

| Metodo | SR (%) ↑ | Inc. (%) ↓ |
|---|---:|---:|
| InSync + π0.5 (este modelo) | 27.9 | 5.9 |
| π0.5 solo | 25.4 | no disponible |
| Qwen3.5-4B zero-shot + π0.5 | 25.1 | 18.6 |

## Requisitos de hardware

- VRAM estimada: los pesos en bf16 ocupan aproximadamente 9.1 GB (tamaño del repo); en inferencia con vLLM hay que sumar caché KV y buffers multimodales, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para servir con vLLM; una RTX 4090 (24 GB) es suficiente para bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, en GPUs de 12-16 GB; no se han publicado recetas de cuantización específicas.
- Despliegue: vLLM es la opción documentada (`vllm serve ... --max-model-len 16384 --limit-mm-per-prompt.image 8`); también es compatible con Transformers. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SR RoboLab-120 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InSync Planner (este) | 4.539 M | no disponible | 30.3 % | Apache 2.0 | Hugging Face |
| GRPO planner (referencia del paper) | 4.539 M (base Qwen3.5-4B) | no disponible | 25.6 % | no publicada | no publicado |
| Qwen3.5-4B zero-shot | 4.539 M | no disponible | 13.9 % | según modelo base | Hugging Face |
| π0.5-DROID (Sistema 1) | no disponible | no disponible | 17.8 % (sin planificador) | no disponible | openpi |

## Limitaciones y advertencias

- Acoplamiento a Sistema 1: el planificador aprendió lo que π0.5 ejecuta de forma fiable; con otra política conviene usar la variante entrenada para ella (por ejemplo, `robolab-qwen35-insync-planner-cosmos3`).
- Prompt sensible: la model card exige usar el prompt de entrenamiento literal (imágenes primero, texto al final) y decodificación greedy con thinking desactivado; desviarse degrada el rendimiento.
- Dominio estrecho: entrenado en 23 tareas de RoboLab con jitter de ±5 cm; no hay evidencia de generalización fuera de entornos de laboratorio similares.
- Riesgo de alucinación: el propio paper mide un 2.9 % de decisiones inconsistentes en RoboLab-120 y un 5.9 % en LIBERO-PRO; en producción robótica esto exige supervisión y verificación externa.
- Sesgos: no se documentan análisis de sesgo; los idiomas soportados no están disponibles.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B y la política π0.5 tienen sus propias condiciones que deben revisarse.
- Madurez: 60 descargas y 0 likes en el momento de la ficha; es un artefacto de investigación, no un producto soportado.

## Enlaces

- Hugging Face: https://huggingface.co/insync-robotics/robolab-qwen35-insync-planner-pi05
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante para Cosmos3: https://huggingface.co/insync-robotics/robolab-qwen35-insync-planner-cosmos3
- Paper: https://arxiv.org/abs/2612.04415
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
- LIBERO-PRO: https://github.com/Zxy-MLlab/LIBERO
