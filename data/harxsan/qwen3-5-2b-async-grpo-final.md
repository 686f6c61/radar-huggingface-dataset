# harxsan/qwen3.5-2b-async-grpo-final

## Resumen

`harxsan/qwen3.5-2b-async-grpo-final` es un checkpoint de pesos completos derivado de `Qwen/Qwen3.5-2B`, entrenado de forma independiente por el usuario harxsan en el marco del Training Agents Course. El modelo se ha ajustado mediante GRPO asíncrono (Group Relative Policy Optimization) sobre tareas verificables de análisis de datos, partiendo de un checkpoint padre también entrenado con GRPO asíncrono y aplicando una continuación con un optimizador nuevo y tareas frescas.

El modelo tiene 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y se distribuye en formato safetensors con un repositorio de 8,9 GB, lo que sugiere pesos en precisión alta (probablemente bf16 o fp32) sin cuantizaciones publicadas. La pipeline declarada es `image-text-to-text`, lo que indica que hereda la capacidad multimodal del modelo base Qwen3.5-2B, aunque el entrenamiento GRPO se ha centrado en tareas de análisis de datos con recompensa verificable.

Su relevancia radica en que documenta un caso reproducible de entrenamiento por refuerzo asíncrono con recompensas verificables sobre un modelo pequeño (2B), con una mejora medible frente al modelo base (0,3402 frente a 0,1906 de recompensa media en 61 tareas de desarrollo) y frente al checkpoint padre (0,2869). Es un ejemplo útil para investigadores que quieran replicar pipelines de GRPO con TRL y OpenEnv en modelos de tamaño consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo; no se publican GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,9 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2,2 mil millones de parámetros con capacidad multimodal (pipeline `image-text-to-text`). No se dispone de detalles específicos sobre el número de capas, dimensiones ocultas, mecanismo de atención o si emplea alguna innovación como atención lineal o decodificación especulativa, ya que la model card no los documenta.

El entrenamiento se realizó con GRPO asíncrono usando TRL y OpenEnv, con recompensa verificable sobre tareas de análisis de datos. La continuación se ejecutó con 128 tareas, 8 rollouts por tarea, learning rate de 1e-06 y semilla 42, partiendo de la revisión `cd1a724deffe9fe88f2dcdcb46fb4442f4093355` de un checkpoint padre. No se documenta el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO. La evaluación pública se hizo sobre 61 tareas de análisis de datos con 8 intentos por tarea en un job de Modal emparejado.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-2B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque el ajuste GRPO se ha centrado en análisis de datos.
- Resolución de tareas de análisis de datos con recompensa verificable, que es el dominio principal del ajuste.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Evaluación de pipelines de GRPO asíncrono: el modelo sirve como referencia reproducible para investigadores que quieran comparar configuraciones de GRPO con recompensa verificable sobre un modelo de 2B, usando las métricas públicas de la model card como línea base.
- Análisis de datos tabulares en entornos controlados: el ajuste se ha realizado sobre tareas de análisis de datos con recompensa verificable, por lo que es adecuado para prototipos de agentes que respondan preguntas sobre conjuntos de datos estructurados.
- Experimentos de continuación de entrenamiento por refuerzo: al partir de un checkpoint padre documentado, permite estudiar el efecto de continuar el entrenamiento con un optimizador nuevo y tareas frescas sobre la recompensa media.
- Investigación académica en el marco del Training Agents Course: el modelo está etiquetado con `training-agents-course`, `trl` y `openenv`, lo que lo hace útil como ejemplo didáctico de un pipeline completo de agentes entrenados con refuerzo.
- Prototipado de asistentes conversacionales de dominio específico: gracias al tag `conversational` y a la pipeline image-text-to-text, puede emplearse en demos de conversación con entrada de imagen y texto, siempre que se valide su comportamiento fuera del dominio de entrenamiento.
- Comparación de checkpoints en una misma familia: el modelo permite comparar base, padre y continuación sobre las mismas 61 tareas de desarrollo, lo que resulta útil para estudiar la varianza entre semillas y la ganancia marginal de cada etapa de entrenamiento.

## Benchmarks y rendimiento

Evaluación pública de desarrollo: 61 tareas de análisis de datos, 8 intentos por tarea, en un job de Modal emparejado.

| Modelo | Recompensa media |
|---|---:|
| Base (Qwen/Qwen3.5-2B) | 0,1906 |
| Async parent | 0,2869 |
| Continued async (este modelo) | 0,3402 |

Comparaciones publicadas:

| Comparación | Diferencia | IC 95% | Proporción de sorteos por encima de 0 | Tareas mejor/peor/empate |
|---|---:|---|---:|---|
| Continued async vs Base | +0,1496 | [+0,1004, +0,2029] | 1,000 | 30/4/27 |
| Continued async vs Async parent | +0,0533 | [+0,0082, +0,1004] | 0,987 | 19/11/31 |

Notas: estas son tareas públicas de desarrollo previamente inspeccionadas, no una evaluación certificada independiente oculta. Los resultados provienen de una única semilla de continuación. Huella SHA-256 del manifiesto de exportación: `0ad395f07247cfabd2ea6c3e8215b9376611ae9b338c05089c9dea3a2b709f68`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5-5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 6 y 8 GB para contextos moderados.
- VRAM estimada en fp32: alrededor de 9 GB solo para pesos, más overhead; poco recomendable frente a bf16.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia cómoda en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16; en 6 GB requeriría cuantización, que no está publicada en el repositorio.
- Opciones de despliegue: transformers (formato nativo safetensors); vLLM, TGI, llama.cpp y Ollama no están documentados para este checkpoint, y al no haber GGUF publicado habría que convertirlo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recompensa media (61 tareas) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| harxsan/qwen3.5-2b-async-grpo-final | 2,21B | No disponible | 0,3402 | No disponible | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | ~2,2B | No disponible | 0,1906 | No disponible | Hugging Face |
| Async parent (checkpoint previo) | ~2,2B | No disponible | 0,2869 | No disponible | No disponible como enlace directo en la ficha |

La comparación se limita a los tres checkpoints de la misma familia documentados en la model card. No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; no se puede asumir uso comercial sin verificar la licencia del modelo base Qwen/Qwen3.5-2B y la del checkpoint.
- Los resultados de evaluación provienen de tareas públicas de desarrollo previamente inspeccionadas, no de una evaluación oculta independiente, por lo que pueden estar sesgados al alza.
- Los resultados corresponden a una única semilla de continuación (seed 42); no se documenta la varianza entre semillas.
- El ajuste GRPO se ha realizado sobre un dominio estrecho (análisis de datos con recompensa verificable); el rendimiento fuera de ese dominio no está caracterizado.
- No se documentan idiomas soportados; el comportamiento multilingüe heredado del modelo base no está verificado tras el ajuste.
- No se publican cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con poca VRAM o en motores como llama.cpp u Ollama sin conversión previa.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en producción; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El repositorio ocupa 8,9 GB para 2,2B parámetros, lo que sugiere pesos en precisión alta; conviene verificar el formato exacto antes de integrarlo en pipelines de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harxsan/qwen3.5-2b-async-grpo-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de TRL: https://github.com/huggingface/trl
- Proyecto OpenEnv: no disponible como enlace en la información proporcionada
- Paper de GRPO: no disponible como enlace en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
