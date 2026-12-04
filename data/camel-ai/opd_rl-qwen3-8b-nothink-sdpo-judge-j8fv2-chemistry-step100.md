# camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-chemistry-step100

## Resumen

El modelo `opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-chemistry-step100` es un checkpoint de investigación publicado por el equipo de camel-ai, derivado del modelo base Qwen/Qwen3-8B mediante un proceso de ajuste fino con aprendizaje por refuerzo. Concretamente, se trata de un punto de control intermedio (paso 100) de un experimento de auto-destilación (SDPO, Self-Distillation Policy Optimization) implementado sobre un fork de la librería verl, aplicado al dominio de química del conjunto de datos SciKnowEval.

El modelo forma parte del proyecto opd_rl, una línea de investigación centrada en explorar variantes de optimización de políticas con recompensas (RLHF/RLVR) para modelos de lenguaje de tamaño medio. La variante "judge" indica que el entrenamiento emplea una máscara de tokens proporcionada por un modelo juez, mientras que "nothink" señala que se ha desactivado el modo de razonamiento extendido de Qwen3 durante el ajuste, con respuestas limitadas a 8.192 tokens.

Es relevante ahora como artefacto de investigación reproducible: permite a otros investigadores inspeccionar el estado intermedio de un entrenamiento RL sobre Qwen3-8B, aunque no ha sido evaluado en el protocolo cruzado de dominios del proyecto y sus pesos se distribuyen en formato nativo de verl (shards FSDP), no en safetensors de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parámetros totales | 8.000 millones (aproximado, según modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (modelo base Qwen3-8B soporta hasta 32.768 tokens nativos, ampliable) |
| Tipos de cuantización | No disponible (los pesos se distribuyen sin cuantizar en formato verl FSDP) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP nativos de verl (`model_world_size_4_rank_*.pt`), no convertidos a safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint parte de la arquitectura de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.000 millones de parámetros. Sobre esta base se aplica un ajuste fino con aprendizaje por refuerzo mediante SDPO (Self-Distillation Policy Optimization) implementado en un fork de verl del repositorio lasgroup/SDPO. El entrenamiento se realiza con el modo "thinking" desactivado, respuestas de hasta 8.192 tokens y 32 preguntas por paso con 8 rollouts por pregunta (configuración j8fv2).

La variante "judge" introduce una máscara de tokens generada por un modelo juez durante el cálculo de la recompensa, lo que modifica la señal de entrenamiento respecto al SDPO estándar. El checkpoint corresponde al paso global 100 del conjunto de datos `sciknoweval/chemistry`, es decir, al dominio de química de SciKnowEval. Los hiperparámetros exactos del juez y de las variantes SRPO/OPD se encuentran en los scripts de trabajo del autor (xinhua), que no están incluidos en este registro. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre la composición completa del dataset más allá del dominio indicado.

## Capacidades

- Generación de texto y razonamiento en el dominio de química, heredadas del ajuste sobre SciKnowEval.
- Respuestas sin modo de razonamiento extendido (thinking desactivado), lo que produce salidas más directas y con menor latencia.
- Capacidad multilingüe heredada del modelo base Qwen3-8B (no verificada en este checkpoint).
- No se ha documentado soporte específico de tool calling, function calling ni razonamiento agéntico multi-paso en este checkpoint.
- No se ha documentado soporte de visión ni audio.
- Al ser un checkpoint de investigación no evaluado, sus capacidades reales no están verificadas empíricamente.

## Casos de uso

- Investigación en RL para LLM: sirve como punto de control intermedio para estudiar la evolución del entrenamiento SDPO con máscara de juez, comparando el paso 100 con checkpoints posteriores o con la línea base.
- Reproducibilidad de experimentos: permite a otros grupos reanudar o auditar el entrenamiento gracias a los shards FSDP originales, siempre que dispongan del fork de verl y los scripts del autor.
- Análisis de dominios especializados: al estar entrenado sobre el dominio de química de SciKnowEval, puede emplearse para inspeccionar cómo el RL afecta a la calidad de respuestas en preguntas científicas.
- Estudio de la desactivación del modo thinking: útil para comparar el comportamiento de Qwen3-8B con y sin razonamiento extendido bajo el mismo régimen de RL.
- Base para ajuste posterior: puede servir como inicialización para experimentos de RL adicionales sobre dominios científicos, dado que ya ha pasado por un ciclo de SDPO.
- Docencia y formación: como ejemplo didáctico de pipeline completo verl + FSDP + SDPO, incluyendo el proceso de conversión de pesos a formato Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 8.000 millones de parámetros en FP16 se requieren aproximadamente 16 GB, y en cuantización de 4 bits alrededor de 5-6 GB (estimación orientativa, no verificada para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con al menos 16 GB (RTX 4090, RTX 4080) para FP16; el entrenamiento original usó FSDP con 4 rangos (world size 4).
- Cabe en GPU consumer: probablemente sí en FP16 con 16 GB o más, y en cuantizaciones de 4 bits en GPUs de 8 GB, aunque no se ha validado.
- Opciones de despliegue: requiere primero la conversión a formato Hugging Face con `python -m verl.model_merger merge --backend fsdp --local_dir . --target_dir ./hf` (necesita unos 40 GB de RAM). Una vez convertido, podría servirse con vLLM, TGI o llama.cpp tras cuantización, aunque no se ha documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-chemistry-step100 | ~8.000 M | No disponible | Apache 2.0 | Shards FSDP, requiere conversión | Checkpoint de investigación no evaluado |
| Qwen/Qwen3-8B (base) | ~8.000 M | Hasta 32.768 tokens nativos | Apache 2.0 | Safetensors, GGUF, ampliamente disponible | Modelo base oficial, evaluado y con benchmarks publicados |
| Otros checkpoints opd_rl (colección camel-ai) | ~8.000 M | No disponible | Apache 2.0 | Convertidos y evaluados | Mismo proyecto, protocolo cruzado aplicado |

## Limitaciones y advertencias

- Checkpoint no evaluado: no hay métricas de rendimiento verificadas; no debe usarse en producción sin una evaluación propia.
- Formato no estándar: los pesos están en shards FSDP de verl y requieren conversión (unos 40 GB de RAM) antes de poder cargarse con herramientas habituales.
- Entrenamiento restringido a un dominio: el ajuste se realizó sobre el subconjunto de química de SciKnowEval, lo que puede degradar el rendimiento en otras tareas respecto al modelo base.
- Modo thinking desactivado: no aprovecha el razonamiento extendido de Qwen3, lo que puede reducir la calidad en problemas complejos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se ha caracterizado para este checkpoint.
- Sesgos: no documentados; hereda los del modelo base y los del dataset de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin evaluación, el uso en producción conlleva riesgo no cuantificado.
- Hiperparámetros incompletos: los scripts del juez y variantes no están incluidos, lo que dificulta la reproducción exacta.

## Enlaces

- Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-sdpo-judge-j8fv2-chemistry-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio SDPO (lasgroup): https://github.com/lasgroup/SDPO
- Librería verl: https://github.com/volcengine/verl
- Colección opd_rl checkpoints (camel-ai): no disponible como URL directa en la información proporcionada
- Dataset SciKnowEval: no disponible como URL directa en la información proporcionada
