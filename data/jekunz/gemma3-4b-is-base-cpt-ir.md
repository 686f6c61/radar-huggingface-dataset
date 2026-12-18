# jekunz/Gemma3-4B-is-Base-CPT-IR

## Resumen

Gemma3-4B-is-Base-CPT-IR es una adaptación al islandés del modelo Gemma 3 de 4B parámetros de Google, publicada por el usuario jekunz. Se construye mediante preentrenamiento continuado (continued pre-training) de google/gemma-3-4b-pt sobre 3 millones de contextos de texto en islandés procedentes de FineWeb2, y posteriormente se le suma la "residual de instrucciones" (la diferencia de pesos entre google/gemma-3-4b-it y google/gemma-3-4b-pt, con α = 1) para recuperar la capacidad de seguir instrucciones sin necesidad de un ajuste supervisado adicional.

El modelo forma parte de un estudio comparativo sobre cómo recuperar la capacidad de instruction following tras un preentrenamiento continuado en un idioma de bajos recursos, explorando tres vías: residuales de instrucciones, fine-tuning con datos de instrucciones traducidos automáticamente y preentrenamiento continuado del modelo ya instruido. La relevancia radica en que demuestra una técnica barata (una simple suma de pesos) para adaptar modelos multilingües a idiomas con poca cobertura sin degradar sus capacidades conversacionales.

Con 4.300.079.472 parámetros, arquitectura Gemma 3 multimodal (image-text-to-text en origen), licencia Gemma y un repositorio de 17,2 GB en safetensors, el modelo está orientado a generación de texto y conversación en islandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal, image-text-to-text en el modelo base) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base Gemma 3 admite cuantizaciones estándar como int8/int4, no confirmadas para este checkpoint) |
| Idiomas soportados | islandés (is) |
| Licencia | Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-pt, la versión preentrenada de Gemma 3 de 4B parámetros, y se somete a un preentrenamiento continuado sobre 3 millones de contextos de texto en islandés extraídos del dataset FineWeb2 (HuggingFaceFW/fineweb-2). Posteriormente se aplica la técnica de "instruction residuals": se calcula la diferencia de pesos entre google/gemma-3-4b-it y google/gemma-3-4b-pt, y se suma a los pesos del modelo adaptado al islandés con un factor α = 1.

Esta aproximación busca restaurar la capacidad de seguir instrucciones que se pierde durante el preentrenamiento continuado en un nuevo idioma, sin requerir datos de instrucciones anotados ni un ajuste supervisado adicional. El estudio compara esta vía con el fine-tuning sobre datos de instrucciones traducidos automáticamente y con el preentrenamiento continuado del modelo ya instruido. No se especifican en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO en esta adaptación.

## Capacidades

- Generación de texto en islandés, idioma objetivo del preentrenamiento continuado.
- Seguimiento de instrucciones y conversación, recuperado mediante la suma de la residual de instrucciones del modelo Gemma 3 4B-it.
- Razonamiento y generación de código heredados del modelo base Gemma 3 (no verificados específicamente tras la adaptación al islandés).
- Capacidad multimodal (image-text-to-text) heredada del modelo base Gemma 3, aunque la model card declara pipeline_tag text-generation y no detalla el uso de visión tras la adaptación.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: el modelo está etiquetado únicamente para islandés (is); no se documenta el mantenimiento de otros idiomas del base.

## Casos de uso

- Generación de texto en islandés: el modelo puede producir contenido en islandés gracias al preentrenamiento continuado sobre 3M contextos de FineWeb2, útil para redacción, resúmenes o artículos en un idioma con poca cobertura en modelos generales.
- Asistentes conversacionales en islandés: al incorporar la residual de instrucciones de Gemma 3 4B-it, puede gestionar diálogos multi-turno siguiendo instrucciones en islandés, un caso poco cubierto por modelos comerciales.
- Traducción y adaptación de contenidos: puede emplearse como base para tareas de reescritura o adaptación de textos islandeses en pipelines editoriales o administrativos.
- Investigación en adaptación lingüística: sirve como referencia reproducible para estudiar técnicas de recuperación de instruction following tras preentrenamiento continuado en idiomas de bajos recursos.
- Prototipado de aplicaciones locales en islandés: con 4,3B parámetros y pesos safetensors, puede desplegarse en infraestructura propia para experimentación con modelos de tamaño medio.
- Evaluación comparativa de métodos de adaptación: el checkpoint forma parte de una colección (Instruction Residuals) que permite comparar empíricamente residuales de instrucciones frente a fine-tuning con datos traducidos.
- Generación aumentada por recuperación (RAG) en islandés: puede integrarse como generador en sistemas RAG para responder preguntas sobre documentación en islandés, siempre que se valide su fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 4,3B parámetros en safetensors (precisión completa alrededor de 8,6 GB en fp16), se requeriría aproximadamente esa cantidad en fp16 y menos con cuantización, pero estos valores no están confirmados para este checkpoint.
- GPU recomendadas: no disponible. El modelo base Gemma 3 4B puede ejecutarse en GPUs de consumo de gama alta, pero no se documenta para esta adaptación.
- Cabe en consumer GPU: no confirmado en la información disponible; por tamaño (4,3B) es plausible en GPUs con 8-16 GB de VRAM en cuantización, pero no hay datos publicados para este checkpoint.
- Opciones de despliegue: la model card indica compatibilidad con transformers y text-generation-inference (tags: transformers, text-generation-inference, endpoints_compatible). No se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-4B-is-Base-CPT-IR (este) | 4,3B | no disponible | islandés | Gemma | Hugging Face (jekunz) |
| google/gemma-3-4b-pt | 4,3B (aprox.) | no disponible en la información | multilingüe | Gemma | Hugging Face (Google) |
| google/gemma-3-4b-it | 4,3B (aprox.) | no disponible en la información | multilingüe | Gemma | Hugging Face (Google) |

La comparación se limita a los modelos base declarados en la información disponible; no se han identificado en la búsqueda otros modelos adaptados al islandés comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 3, hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información proporcionada; el preentrenamiento continuado sobre FineWeb2 puede introducir ruido del corpus web.
- Limitaciones de contexto o idioma: el modelo está etiquetado solo para islandés; no se garantiza el mantenimiento de las capacidades multilingües del base. La longitud de contexto no está documentada.
- Restricciones de licencia: licencia Gemma, que impone términos de uso específicos (política de uso prohibido de Google); es necesario revisar las condiciones antes de un uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin benchmarks publicados; se recomienda validación propia antes de desplegarlo. La suma de residuales con α = 1 es una técnica experimental y su robustez en producción no está verificada.
- Capacidad multimodal: aunque el base es image-text-to-text, la model card declara pipeline text-generation y no detalla el comportamiento de visión tras la adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-is-Base-CPT-IR
- Colección Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
- Modelo base preentrenado: https://huggingface.co/google/gemma-3-4b-pt
- Modelo base instruido: https://huggingface.co/google/gemma-3-4b-it
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
