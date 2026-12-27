# ExclusiveMoviesOfficial/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal denso de 8.190.735.360 parámetros (8,2 B en total, 6,95 B sin contar embeddings) desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la réplica publicada en Hugging Face por el usuario ExclusiveMoviesOfficial, que se declara como un fine-tuning sobre Qwen/Qwen3-8B-Base y que redistribuye el modelo bajo una licencia propia denominada `proprietary-exclusive-movies-ltd`, distinta de la licencia original de Qwen. La arquitectura es un transformer decoder-only de 36 capas con atención agrupada por consultas (GQA, 32 cabezas para Q y 8 para KV).

El modelo está diseñado para generación de texto conversacional e instrucciones, con soporte nativo de modo razonamiento (etiquetas think) y modo directo conmutables dentro del mismo modelo. Su ventana de contexto nativa es de 32.768 tokens, ampliable a 131.072 tokens mediante RoPE escalado con YaRN. Es relevante ahora porque la familia Qwen3 cubre desde modelos densos pequeños hasta MoE de gran tamaño y compite en tareas de razonamiento, código y uso de herramientas con modelos abiertos de su categoría.

Conviene señalar de entrada una advertencia importante: aunque el repositorio se presenta como "Qwen3-8B", no es la publicación oficial del equipo Qwen sino una réplica de terceros con licencia propietaria, 209 descargas y 0 likes en el momento de la consulta, y sin documentación propia sobre el fine-tuning realizado. Para uso en producción se recomienda contrastar con el repositorio oficial Qwen/Qwen3-8B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only denso (Qwen3), GQA con 32 cabezas Q y 8 cabezas KV, 36 capas |
| Parámetros totales | 8.190.735.360 (8,2 B); 6,95 B no-embedding |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantización | No disponible en la información del repositorio (el ecosistema llama.cpp/Ollama soporta GGUF; pesos publicados en safetensors) |
| Idiomas soportados | No disponibles en los metadatos del repositorio; la model card de la familia Qwen3 declara soporte de más de 100 idiomas y dialectos |
| Licencia | `proprietary-exclusive-movies-ltd` (etiqueta `other`); la model card enlaza a la licencia del repositorio oficial Qwen/Qwen3-8B |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con 36 capas, 32 cabezas de consulta y 8 de clave/valor (GQA), y 8,2 B de parámetros totales de los cuales 6,95 B son no-embedding. Las etiquetas del repositorio apuntan al artículo arXiv:2505.09388 (Qwen3 Technical Report) y a arXiv:2309.00071, y el modelo base declarado es Qwen/Qwen3-8B-Base. La arquitectura integra las dos innovaciones principales de la familia Qwen3: la conmutación entre modo razonamiento (etiquetas think) y modo no razonamiento dentro del mismo modelo, y el escalado de contexto mediante YaRN, que lleva la ventana de 32.768 a 131.072 tokens.

No se dispone de información específica sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si este repositorio concreto aplicó RLHF, DPO u otra etapa de post-entrenamiento tras partir de Qwen3-8B-Base. La model card replicada describe las etapas genéricas de pretraining y post-training de la familia Qwen3, pero no detalla el proceso de este fine-tuning de ExclusiveMoviesOfficial. Tampoco se documenta la variación de pesos respecto al modelo oficial.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con `apply_chat_template`.
- Modo razonamiento con etiquetas think activable mediante `enable_thinking=True` (por defecto) y desactivable para diálogo directo.
- Razonamiento matemático y lógico, según las mejoras declaradas de la familia Qwen3 frente a QwQ y Qwen2.5-Instruct.
- Generación de código y tareas de programación.
- Soporte de agentes y uso de herramientas externas (tool calling) en ambos modos, según la documentación de la familia Qwen3.
- Alineación de preferencias humanas orientada a escritura creativa, role-playing y seguimiento de instrucciones.
- Capacidades multilingües declaradas para la familia Qwen3: más de 100 idiomas y dialectos, con seguimiento de instrucciones y traducción.
- Compatibilidad con endpoints compatibles con OpenAI vía vLLM y SGLang (parsers de razonamiento `qwen3` y `deepseek_r1`).
- No se documentan capacidades de visión, audio ni modalidad distinta de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo (131.072 con YaRN), suficiente para integrar historial de cliente, políticas y documentación en una sola ventana.
- Asistente de código en IDE o CI/CD: soporta tool calling y modo razonamiento para depuración de errores, generación de tests y revisión de parches; puede servirse con vLLM exponiendo una API compatible con OpenAI.
- Agentes de automatización de tareas: la familia Qwen3 declara integración con herramientas externas en ambos modos, lo que permite orquestar llamadas a APIs y razonamiento multi-paso en pipelines internos.
- Generación de documentación técnica multilingüe: con soporte declarado de más de 100 idiomas, puede traducir y adaptar documentación manteniendo terminología técnica dentro de un mismo prompt.
- Sistemas RAG de contexto largo: la extensión a 131.072 tokens con YaRN permite incluir grandes bloques de documentación o varios documentos completos sin trocear en exceso.
- Chatbot de escritura creativa y role-playing: la alineación de preferencias declarada para la familia Qwen3 y la posibilidad de desactivar el modo razonamiento permiten respuestas más naturales y con menor latencia.
- Análisis de contratos o informes extensos: extracción de cláusulas y resúmenes estructurados aprovechando la ventana ampliada, con salida en formato JSON si se instruye adecuadamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card replicada remite al blog, GitHub y documentación de Qwen para evaluación detallada, pero no incluye tablas numéricas en el repositorio de ExclusiveMoviesOfficial, y no hay evidencia de que este fine-tuning reproduzca los resultados del modelo oficial.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 16,4 GB de pesos, por lo que se necesita al menos 18-20 GB de VRAM considerando caché KV y overhad de runtime.
- Con cuantización de 8 bits: entorno a 9-10 GB de VRAM; en 4 bits (GGUF Q4) aproximadamente 5-6 GB, suficiente para GPUs consumer de 8 GB en la práctica con ventanas moderadas.
- GPU recomendadas para FP16 completo: A100 40/80 GB, H100, L40S o dos GPUs consumer de 24 GB (RTX 3090/4090) con tensor parallel.
- GPU consumer: cabe en RTX 4090/3090 (24 GB) en BF16 con contexto moderado, y en GPUs de 8-12 GB usando cuantización de 4-8 bits vía llama.cpp u Ollama.
- Opciones de despliegue documentadas: vLLM >= 0.8.5 y SGLang >= 0.4.6.post1 con parsers de razonamiento; también Ollama, LM Studio, MLX-LM, llama.cpp y KTransformers para uso local.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ExclusiveMoviesOfficial/Qwen3-8B | 8,2 B (denso) | 32.768 nativos / 131.072 con YaRN | `proprietary-exclusive-movies-ltd` | Hugging Face, 209 descargas |
| Qwen/Qwen3-8B (oficial) | 8,2 B (denso) | 32.768 nativos / 131.072 con YaRN | Licencia Qwen3 (enlazada en el repo oficial) | Hugging Face, publicación oficial |
| QwQ-32B | 32 B (denso) | 32.768 nativos, ampliable | Licencia Qwen | Hugging Face |
| Qwen2.5-7B-Instruct | 7,6 B (denso) | 128.000 nativos | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la propia familia citados en la documentación. No se dispone de datos de rendimiento para ordenar estos modelos en benchmarks dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia propietaria de terceros (`proprietary-exclusive-movies-ltd`): no es la licencia original de Qwen; el uso comercial, la redistribución y las obligaciones legales dependen de los términos de ExclusiveMoviesOfficial, que no se detallan en el repositorio.
- El repositorio no es la publicación oficial y no documenta el proceso de fine-tuning ni la magnitud de los cambios respecto a Qwen3-8B-Base, por lo que los benchmarks y comportamiento del modelo oficial no son extrapolables sin verificación.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de evaluación publicada en este repositorio.
- La model card replicada advierte de no usar decodificación greedy en modo razonamiento (se recomienda Temperature=0.6, TopP=0.95, TopK=20, MinP=0); respetarlo es necesario para evitar degradación.
- La model card replicada está truncada en el momento de la consulta, por lo que pueden faltar instrucciones de uso relevantes.
- Los idiomas soportados no están declarados en los metadatos del repositorio (solo en la documentación de la familia).
- La ventana de 131.072 tokens requiere configuración YaRN explícita; sin ella el modelo opera con 32.768 tokens.
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen3-8B
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3-8B-Base
- Licencia enlazada por la model card: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Demo de chat: https://chat.qwen.ai/
- Artículo Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Artículo referenciado en etiquetas: https://arxiv.org/abs/2309.00071
