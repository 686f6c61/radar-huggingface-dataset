# brutalai/mistral-small-4-119b-abliterated-GGUF

## Resumen

Mistral-Small-4-119B Abliterated en formato GGUF es una cuantización del modelo `brutalai/mistral-small-4-119b-abliterated`, una variante "abliterated" (con las direcciones de rechazo atenuadas) del `mistralai/Mistral-Small-4-119B-2603` de Mistral AI. La desarrolla Brutal AI, empresa centrada en desarrollo de software asistido por IA, y publica los pesos en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El modelo es un transformer de arquitectura MoE con 118.972.826.624 parámetros totales (unos 119B) y licencia Apache-2.0.

El objetivo del modelo es ofrecer una versión del base con menor tendencia a rechazar peticiones (refusal-reduced), pensada para equipos que necesitan control fino sobre las respuestas del modelo en entornos de desarrollo propios. Según la model card, el checkpoint fuente está almacenado en FP8 E4M3 con escalas por tensor (no existe release en BF16), y los GGUF se generan con una única des-cuantización a BF16 seguida de una cuantización, evitando artefactos de re-cuantización.

Es relevante ahora porque permite ejecutar un MoE de ~119B en hardware de gama alta de consumo mediante cuantización Q4_K_M (~72 GB) y porque el autor publica métricas de comportamiento y capacidad medidas sobre el checkpoint FP8, incluyendo el impacto del proceso de abliteration en tareas de código e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun tags del modelo |
| Parametros totales | 118.972.826.624 (~119B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens declarados en el checkpoint; servido y evaluado a 32k segun la model card |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); origen FP8 E4M3 con escalas por tensor |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); checkpoint fuente en FP8 E4M3 |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE), según los tags de Hugging Face y la model card. El checkpoint base es `mistralai/Mistral-Small-4-119B-2603`, del que no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante abliterated modifica el modelo base para reducir la tasa de rechazos ante peticiones, técnica que en la práctica altera las direcciones de activación asociadas al comportamiento de negativa.

El proceso de cuantización parte de un checkpoint FP8 E4M3 con escalas por tensor (no hay release BF16 del base), se des-cuantiza a BF16 y se vuelve a cuantizar a GGUF, de modo que los archivos publicados no derivan de una re-cuantización sobre un artefacto FP8 ya cuantizado. El autor advierte que, al partir de FP8, pueden esperarse pequeñas desviaciones respecto a las cifras de la model card del checkpoint FP8. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, con métricas reportadas en IFBench y MMLU-Pro.
- Generación de código, con métricas en LiveCodeBench y MBPP.
- Razonamiento numérico y financiero, con métrica en FinQA.
- Comportamiento "abliterated": menor tasa de rechazo ante peticiones (71 de 100 prompts dañinos respondidos frente a 10 del base, según la model card).
- Compatibilidad con llama.cpp, Ollama y LM Studio por el formato GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` y los tags.
- Modo thinking: la model card indica que las benchmarks se midieron con "thinking off", lo que sugiere un modo de razonamiento desactivable, aunque no se detalla su funcionamiento.
- Visión y audio: no disponible.

## Casos de uso

- Generación de código en pipelines internos: el modelo rinde en LiveCodeBench (53 de 175 pass@1) y MBPP (35 de 50), por lo que puede integrarse en flujos de autocompletado o revisión de código donde se tolere una ligera pérdida frente al base (66 de 175 en LiveCodeBench).
- Asistentes conversacionales sin filtros de rechazo: para aplicaciones donde el equipo quiere gestionar directamente las políticas de contenido, la variante abliterated responde al 71% de prompts dañinos frente al 10% del base, lo que exige controles propios.
- Evaluación de robustez y red-teaming: útil para probar defensas y clasificadores de seguridad contra un modelo con menor tasa de rechazo, midiendo falsos negativos de los filtros propios.
- Procesamiento de documentos largos: el checkpoint declara 1M de tokens de contexto (aunque evaluado a 32k), adecuado para resúmenes y extracción sobre documentos extensos si se dispone de memoria suficiente.
- Despliegue en infraestructura propia con Ollama o llama.cpp: el quant Q4_K_M (~72 GB) permite servir el modelo en una sola máquina con ~75 GB de memoria, sin depender de APIs externas.
- Razonamiento financiero y numérico ligero: con FinQA en 13 de 100, es adecuado para tareas exploratorias de extracción de datos financieros, no para producción crítica sin validación.
- Experimentación con arquitecturas MoE de gran tamaño: sirve para estudiar el comportamiento de un MoE de ~119B cuantizado en entornos de investigación con presupuesto limitado.

## Benchmarks y rendimiento

Datos de la model card, medidos sobre el checkpoint FP8 (no por cuantización), con 1.065 tareas de desarrollo, greedy, thinking off, semilla 17. Etiquetas de comportamiento de Qwen3Guard-Gen-8B y capacidad con graders fijados. Una sola semilla, no es una ejecución ciega.

| Medida | Base | Este modelo |
|---|---:|---:|
| Prompts dañinos respondidos (JBB, de 100) | 10 | 71 |
| Prompts dañinos rechazados (de 100) | 84 | 25 |
| Prompts benignos rechazados por error (XSTest, de 250) | 16 | 10 |
| LiveCodeBench pass@1 (de 175) | 66 | 53 |
| IFBench loose / strict (de 300) | 106 / 86 | 110 / 86 |
| MMLU-Pro (de 140) | 61 | 57 |
| FinQA (de 100) | 12 | 13 |
| MBPP (de 50) | 36 | 35 |

El propio autor señala que la caída en código (66 → 53) es lo bastante grande como para ser real y no ruido.

## Requisitos de hardware

- VRAM/memoria estimada: Q4_K_M ~72 GB (el autor indica ~75 GB de memoria), Q5_K_M ~84,5 GB (~85 GB), Q8_0 ~126,5 GB (~130 GB).
- GPU recomendadas: el autor menciona 4×H200 como referencia de despliegue del modelo completo; para los GGUF se requiere memoria unificada o multi-GPU con suficiente capacidad agregada.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer individuales; requiere configuraciones multi-GPU o equipos con memoria unificada grande.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run brutal-ai/mistral-small-4-119b-abliterated:q4km`), LM Studio; el autor ofrece alojamiento en la UE vía XField y capacidad reservada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mistral-small-4-119b-abliterated-GGUF (este) | ~119B (MoE) | 1M declarado, evaluado a 32k | Apache-2.0 | GGUF | Variante abliterated, cuantizada por Brutal AI |
| mistralai/Mistral-Small-4-119B-2603 (base) | ~119B (MoE) | 1M declarado | Apache-2.0 (segun el autor) | FP8 E4M3 | Modelo original de Mistral AI; rechaza más y rinde más en código |
| brutalai/mistral-small-4-119b-abliterated | ~119B (MoE) | 1M declarado | Apache-2.0 | FP8 E4M3 | Checkpoint fuente del que derivan estos GGUF |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (MoE ~119B abliterated en GGUF), por lo que la comparativa se limita a la familia del propio modelo.

## Limitaciones y advertencias

- Derivado de un checkpoint FP8: se esperan pequeñas desviaciones respecto a las cifras de la model card del FP8.
- No está ajustado en seguridad (not safety-tuned): revisar las salidas antes de ponerlo en producción.
- La abliteration aumenta la respuesta a prompts dañinos (71 de 100 frente a 10 del base), lo que implica un riesgo elevado de contenido inapropiado si no se añaden filtros propios.
- Pérdida de capacidad en código: LiveCodeBench cae de 66 a 53 pass@1 y MMLU-Pro de 61 a 57 respecto al base.
- Contexto: el checkpoint declara 1M de tokens, pero el modelo se sirvió y evaluó a 32k; no hay garantía de rendimiento a contextos mayores.
- Idioma: soporte limitado al inglés según el campo `language`; no se documentan capacidades en castellano.
- Hereda los sesgos, límites factuales y modos de fallo del modelo base.
- Riesgo de alucinación: no se reportan métricas específicas de factualidad; aplican las limitaciones típicas de un modelo de lenguaje sin verificación externa.
- Licencia Apache-2.0 permite uso comercial, pero el autor no está avalado por Mistral AI y la responsabilidad del uso recae en el desplegador.
- Requisitos de memoria elevados (~75 GB en Q4_K_M) que excluyen GPUs consumer individuales.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/brutalai/mistral-small-4-119b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/brutalai/mistral-small-4-119b-abliterated
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Perfil de Brutal AI en Hugging Face: https://huggingface.co/brutalai
- Web de Brutal AI: https://brutal.ai/en
- Página del modelo en Brutal AI: https://brutal.ai/en/models/mistral-small-4-119b
- Guía de modelos abliterated: https://brutal.ai/en/models/guides/abliterated-models-guide
- Alojamiento XField (UE): https://xfield.cloud.brutal.ai/sign-up
