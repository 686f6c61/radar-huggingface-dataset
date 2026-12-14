# Can1178/others

## Resumen

`Can1178/others` es un repositorio de artefactos de investigación publicado por el usuario Can1178 en Hugging Face, no un modelo entrenado con una model card al uso. Contiene un conjunto heterogéneo de pesos, resultados de evaluación, curvas de entrenamiento, trayectorias de rollout y registros de ejecución procedentes de un proyecto de investigación sobre razonamiento agéntico y búsqueda profunda. El único artefacto que es un modelo en sentido estricto es un checkpoint fusionado de Qwen3-8B, resultado de un proceso de entrenamiento RSI (probablemente *reinforcement learning with self-improvement* o similar) con PRM-GRPO sobre 32 GPUs, en el paso físico 1120.

El repositorio ocupa 25,8 GB y se organiza en directorios temáticos: `weights/`, `evals/`, `traininfo/`, `probe/` y `logs/`. La model card está redactada en chino y actúa como índice de procedencia, indicando para cada directorio su origen en el sistema de ficheros local (`/mnt/data/nas2/xiaocan.wc`) y su relación con otros repositorios del mismo autor (`Can1178/main_result`, `Can1178/rubric-noend`, `Can1178/train_info`, `Can1178/directed-capability-extension`). No se declara licencia, idiomas, pipeline ni métricas de rendimiento en la información disponible.

Su relevancia es fundamentalmente documental: permite reproducir y auditar una campaña de entrenamiento con RL sobre Qwen3-8B orientada a tareas de búsqueda y razonamiento multi-paso, con evaluaciones sobre 2Wiki, WebWalker, GAIA, ResearchQA, QA2DR y DeepSearchQA. No debe interpretarse como un modelo listo para producción ni como una release estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla en la model card |
| Parámetros totales | 8 mil millones (según el nombre del checkpoint `Qwen3-8B-rsi-prm-grpo-32gpu-gs1120`) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se distribuyen safetensors sin cuantizar) |
| Idiomas soportados | no disponible (las evaluaciones incluyen inglés y chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuatro shards), más tokenizer y configuración |

## Arquitectura y entrenamiento

El checkpoint principal, `weights/Qwen3-8B-rsi-prm-grpo-32gpu-gs1120/`, es una fusión de un Qwen3-8B entrenado con una combinación de RSI y PRM-GRPO (GRPO con *process reward model*) sobre 32 GPUs, hasta el paso físico 1120. La model card distingue explícitamente entre pasos físicos y pasos mostrados: el paso mostrado 560 corresponde al paso físico 1008, y el modelo usado como "Ours" en la tabla principal del autor es el paso físico 560, alojado en otro repositorio. El directorio incluye un subdirectorio `eval/` con residuos de evaluación que no forman parte de la tabla principal.

El resto del repositorio no son pesos de modelo sino artefactos de la campaña: evaluaciones parciales sobre seis conjuntos (2Wiki, WebWalker, GAIA, ResearchQA, QA2DR, DeepSearchQA), curvas de puntuación y entropía del PRM-GRPO entre los pasos 0 y 560, ocho ejecuciones cortas de filter-GRPO y filter-PRM-GRPO entre el 12 y el 15 de septiembre de 2026, y ocho ejecuciones cortas de evo-PRM-GRPO con entre 10 y 553 ficheros de rollout cada una. También se incluyen dos tar con trayectorias de *probe* (`cases.tar`, `sources_meta.tar`) y un `logs/binary_logs.tar` con registros que contienen bytes binarios. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre Qwen3-8B, con ajuste específico mediante RL para tareas de búsqueda profunda y respuesta a preguntas.
- Razonamiento agéntico orientado a *deep search*: las evaluaciones cubren WebWalker, GAIA, ResearchQA, QA2DR y DeepSearchQA, lo que indica entrenamiento para navegación web y recuperación iterativa.
- Uso de herramientas de búsqueda: los registros mencionan integración con Tavily (`evolvebench500-allpr09_lr2e6_tavily`), lo que sugiere soporte de *tool calling* para motores de búsqueda.
- Capacidades multilingües parciales: hay evaluaciones en inglés (DRB English 50) y en chino (DRB Chinese 50).
- Modo de razonamiento con *process reward model*: el entrenamiento PRM-GRPO implica puntuación a nivel de paso, no solo de resultado final.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Auditoría de experimentos de RL: el repositorio permite reconstruir la progresión de puntuaciones y entropía del PRM-GRPO entre los pasos 0 y 560, útil para investigadores que quieran replicar la dinámica de entrenamiento o detectar inestabilidades.
- Reproducción de evaluaciones de *deep search*: los directorios `evals/half_rsi_gs1120/` y `evals/half_only_rubric_gs560/` contienen trayectorias, respuestas y ficheros de puntuación para 2Wiki (500), WebWalker (170), GAIA (51), ResearchQA (194), QA2DR (50) y DRB English (25), lo que permite recalcular métricas con otro juez.
- Comparación de variantes de entrenamiento: los subdirectorios de `evals/otherckpt_researchqa/` permiten contrastar filter-GRPO frente a filter-PRM-GRPO en distintos pasos locales (40, 60, 64, 102, 112) sobre el mismo conjunto de 100 preguntas de ResearchQA.
- Estudio de la integración de búsqueda web: los ficheros `search_advantage_spotcheck_qwen37_round2.json` y `search_advantage_spotcheck_qwen37max.json` documentan la ventaja de búsqueda frente a Qwen3.7 y Qwen3.7-Max, útiles para analizar cuándo la recuperación aporta valor.
- Punto de partida para *fine-tuning* adicional: el checkpoint fusionado en safetensors de Qwen3-8B puede cargarse con `transformers` o `vLLM` para continuar el entrenamiento o evaluar en dominios propios, siempre que se respete la licencia original de Qwen3 (no declarada en este repositorio).
- Docencia y formación: el material de `traininfo/filtergrpo/` (ocho ejecuciones cortas con `grpo_metrics.jsonl` y curvas) sirve como ejemplo didáctico de configuración de GRPO con filtrado y PRM.
- Depuración de pipelines de evaluación: los `logs/` incluyen registros de vLLM para val300, ejecuciones de rubric-noend y errores de puntuación con GPT-4.1-mini, útiles para diagnosticar fallos en el juez automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una "tabla principal" de seis conjuntos de evaluación, pero los valores numéricos residen en otros repositorios (`Can1178/main_result`, `Can1178/rubric-noend`, `Can1178/train_info`, `Can1178/directed-capability-extension`) y no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB para contexto moderado.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4,5-5 GB, aunque no se distribuyen versiones GGUF ni AWQ/GPTQ en este repositorio.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para el checkpoint sin cuantizar con contexto largo; RTX 4090 (24 GB) es suficiente para FP16 con contexto corto o para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con FP16 y contexto limitado, o en RTX 4060 Ti 16 GB y superiores si se cuantiza.
- Opciones de despliegue: `transformers`, `vLLM` (los logs del repositorio confirman su uso), `TGI` y `llama.cpp`/`Ollama` previa conversión a GGUF, que no se incluye.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Can1178/others` (Qwen3-8B + RSI + PRM-GRPO) | 8B | no disponible | no disponible | Hugging Face, safetensors | Checkpoint de investigación, sin benchmarks publicados en este repo |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | Apache 2.0 (según el modelo original) | Hugging Face, amplia cuantización | Punto de partida del entrenamiento; licencia original aplicable |
| Qwen3.7 / Qwen3.7-Max | no disponible | no disponible | no disponible | Referenciados en los ficheros de *spotcheck* | Usados como comparación de "ventaja de búsqueda" en el proyecto |

La comparación con modelos de la misma categoría (agentes de búsqueda de 7-8B, como WebGPT, Search-R1 o DeepResearcher) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo publicado con model card convencional: el repositorio es un contenedor de artefactos de investigación, con rutas locales, nombres en chino y referencias a otros repositorios del mismo autor.
- Licencia no declarada: no se puede asumir uso comercial. La licencia del Qwen3-8B subyacente debe verificarse en el repositorio original de Qwen.
- Los pesos del checkpoint están entrenados con RL sobre tareas de búsqueda; es esperable un rendimiento degradado fuera de ese dominio y un riesgo elevado de alucinación en preguntas factuales sin recuperación.
- El paso físico 1120 no es el checkpoint de la tabla principal (paso físico 560), por lo que los resultados reportados en otros repositorios no son directamente atribuibles a estos pesos.
- El repositorio incluye registros con bytes binarios empaquetados en tar, lo que complica la inspección directa y la trazabilidad.
- La model card está en chino y no documenta sesgos, idiomas soportados ni limitaciones de contexto; cualquier despliegue en producción requiere una evaluación propia.
- El tamaño del repositorio (25,8 GB) y la presencia de múltiples evaluaciones parciales hacen fácil confundir conjuntos de datos (por ejemplo, ResearchQA 100 frente a ResearchQA 388) y obtener métricas no comparables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Can1178/others
- Repositorio con la tabla principal de evaluación: https://huggingface.co/Can1178/main_result
- Repositorio con val300 y pesos fusionados: https://huggingface.co/Can1178/rubric-noend
- Repositorio con curvas de entrenamiento y rollouts: https://huggingface.co/Can1178/train_info
- Repositorio con SFT 414 y RSI paso físico 560: https://huggingface.co/Can1178/directed-capability-extension
