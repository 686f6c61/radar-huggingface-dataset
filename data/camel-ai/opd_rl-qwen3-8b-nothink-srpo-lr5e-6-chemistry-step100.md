# camel-ai/opd_rl-qwen3-8b-nothink-srpo-lr5e-6-chemistry-step100

## Resumen

opd_rl-qwen3-8b-nothink-srpo-lr5e-6-chemistry-step100 es un checkpoint de investigación publicado por el equipo camel-ai dentro del proyecto opd_rl, derivado del modelo base Qwen/Qwen3-8B. No se trata de un modelo final ni evaluado, sino de un punto intermedio de un proceso de ajuste fino con aprendizaje por refuerzo orientado a razonamiento químico, concretamente en el paso 100 de entrenamiento sobre el conjunto de datos sciknoweval/chemistry.

El checkpoint aplica la variante SRPO (SDPO con `srpo=True`, `srpo_beta=1.0`, weight decay de 0.01 y recorte de gradiente en 1.0) sobre una bifurcación de verl del repositorio lasgroup/SDPO, con el modo de razonamiento desactivado (thinking off), respuestas de hasta 8.192 tokens y 32 preguntas por paso con 8 rollouts cada una. La tasa de aprendizaje empleada (5e-6) difiere tanto de la configuración del paper SDPO (1e-5) como de la de GRPO (1e-6), lo que se indica explícitamente en el nombre del artefacto.

Su relevancia es fundamentalmente metodológica: permite reproducir y auditar experimentos de auto-destilación con RL sobre Qwen3-8B. El repositorio contiene shards FSDP en formato nativo de verl (`model_world_size_4_rank_*.pt`), no pesos convertidos a safetensors, por lo que requiere un paso de conversión antes de poder usarse con frameworks de inferencia estándar. El autor advierte que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa respuestas de hasta 8.192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en shards FSDP sin convertir; la cuantizacion requeriria conversion previa a safetensors/GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de verl (`model_world_size_4_rank_*.pt`), sin convertir |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros, y se ajusta mediante RL con la variante SRPO del proyecto opd_rl. El entrenamiento se ejecuta con verl (bifurcación de lasgroup/SDPO), en modo sin razonamiento explícito (thinking off), con respuestas de hasta 8.192 tokens y un esquema de 32 preguntas por paso con 8 rollouts cada una. La configuración SRPO implica `srpo=True`, `srpo_beta=1.0`, weight decay de 0.01 y recorte de gradiente en 1.0, con una tasa de aprendizaje de 5e-6.

El dominio de entrenamiento es química, dentro del conjunto sciknoweval/chemistry, y el checkpoint corresponde al paso global 100 de la ejecución `srpo-chemistry-qwen3-8b-srpotab1`. El autor indica que los detalles exactos de las variantes judge, SRPO y OPD residen en scripts de trabajo que no se incluyen en el registro del modelo. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá del dominio químico.

## Capacidades

- Generación de texto y razonamiento en el dominio químico, heredado del ajuste sobre sciknoweval/chemistry.
- Modo sin razonamiento explícito (thinking off): las respuestas se generan sin etiquetas think.
- Capacidades generales de Qwen3-8B potencialmente preservadas: código, matemáticas y multilingüismo, aunque no verificadas en este checkpoint.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Reproducción de experimentos de RL: sirve como punto de control intermedio para replicar la curva de entrenamiento SRPO sobre Qwen3-8B en tareas de química y comparar con otras variantes (judge, OPD, GRPO).
- Investigación en auto-destilización: permite analizar el efecto de SRPO con `srpo_beta=1.0` frente a SDPO estándar en un dominio científico acotado.
- Evaluación de metodologías de RL: útil para estudiar cómo evoluciona el rendimiento en el paso 100 frente a checkpoints posteriores de la misma ejecución.
- Auditoría de configuraciones de entrenamiento: el nombre del artefacto codifica método, datos, paso y tasa de aprendizaje, lo que facilita trazar experimentos en un pipeline de investigación.
- Punto de partida para ajuste posterior: tras convertir los shards a safetensors, puede servir como inicialización para experimentos de RL adicionales en dominios científicos.
- Docencia y formación: ejemplo práctico de cómo verl organiza checkpoints FSDP y de los pasos necesarios para convertirlos a formatos estándar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que estos checkpoints no han sido evaluados en el protocolo cruzado de dominios de opd_rl.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint sin conversión; para Qwen3-8B en precisión completa se requieren aproximadamente 16 GB, y en cuantización de 4 bits alrededor de 5-6 GB, pero estos valores corresponden al modelo base, no al checkpoint convertido.
- RAM para conversión: aproximadamente 40 GB según la model card, necesarios para ejecutar `verl.model_merger` y fusionar los shards FSDP.
- GPU recomendadas: no disponible; para el modelo base Qwen3-8B se suelen emplear A100, H100 o RTX 4090, pero no se confirma para este artefacto.
- Cabe en GPU de consumo: no confirmado; el modelo base de 8B sí cabe en GPUs de consumo con cuantización, pero este checkpoint requiere conversión previa.
- Opciones de despliegue: tras la conversión a formato Hugging Face, podría desplegarse con vLLM, TGI, llama.cpp u Ollama, aunque no se ha validado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| opd_rl-qwen3-8b-nothink-srpo-lr5e-6-chemistry-step100 | 8B | no disponible | Apache 2.0 | Checkpoint de investigación sin evaluar |
| Qwen/Qwen3-8B | 8B | no disponible en esta ficha | Apache 2.0 | Modelo base publicado y evaluado |
| Otros checkpoints opd_rl (colección camel-ai) | 8B | no disponible | Apache 2.0 | Convertidos y evaluados según el autor |

La comparación con alternativas de la misma categoría (modelos de 8B ajustados para razonamiento científico) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación sin evaluar: el autor advierte que no ha pasado por el protocolo de evaluación cruzada de opd_rl, por lo que su rendimiento real es desconocido.
- Formato no listo para producción: los pesos están en shards FSDP de verl y requieren conversión con `verl.model_merger`, un proceso que consume unos 40 GB de RAM.
- Dominio restringido: el ajuste se centra en química (sciknoweval/chemistry), lo que puede degradar el rendimiento en otras tareas respecto al Qwen3-8B original.
- Modo sin razonamiento: al estar entrenado con thinking off, no se beneficia de cadenas de razonamiento explícitas, lo que puede limitar tareas complejas de matemáticas o lógica.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual para este checkpoint.
- Sesgos: no disponibles; no se ha documentado un análisis de sesgos para este artefacto.
- Idiomas: no se especifican los idiomas soportados tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero al ser un checkpoint no evaluado se recomienda precaución antes de desplegarlo en producción.
- Reproducibilidad limitada: los scripts de trabajo con la configuración exacta de SRPO no están incluidos en el registro del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/camel-ai/opd_rl-qwen3-8b-nothink-srpo-lr5e-6-chemistry-step100
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio verl: https://github.com/volcengine/verl
- Bifurcación SDPO de lasgroup: https://github.com/lasgroup/SDPO
- Colección de checkpoints opd_rl de camel-ai: no disponible como URL directa en la información proporcionada
