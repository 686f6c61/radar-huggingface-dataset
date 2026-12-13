# JJHou1/ConTra-0.8B

## Resumen

ConTra-0.8B es un modelo generador de prefijos contextuales para pipelines de recuperación aumentada por generación (RAG), desarrollado por Jiajun Hou y Jingbang Chen (CUHK-Shenzhen y SLAI). Se trata de un fine-tuning por aprendizaje por refuerzo del modelo base Qwen3.5-0.8B, con 852.985.920 parámetros totales. Su función no es responder preguntas ni generar texto libre, sino escribir un prefijo corto de contexto para cada fragmento (chunk) de un documento en el momento de la indexación. Ese prefijo se antepone al chunk y se reutiliza tanto en la fase de embedding como en la de reranking, de modo que el mismo contexto acompaña al pasaje a lo largo de todo el pipeline de recuperación.

La relevancia del modelo radica en que aborda un problema clásico de RAG: los chunks aislados pierden el contexto del documento del que proceden (referencias a entidades, antecedentes, dominio), lo que degrada la calidad del embedding y del reranking. ConTra genera ese contexto una sola vez y lo reutiliza, evitando recalcularlo en cada etapa. El modelo forma parte de una familia de tres tamaños (0.8B, 2B y 4B) y se publica junto al benchmark RecoBench, orientado a recuperación en contextos naturales y perturbados.

La ventana de contexto recomendada por los autores es de aproximadamente 16K tokens, suficiente para procesar documentos completos o conjuntos de chunks contiguos en su orden original. El modelo está entrenado y etiquetado únicamente para inglés, y su licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), post-entrenado con RL para generación de prefijos contextuales |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ~16K tokens recomendados por los autores |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |
| Librería | transformers |
| Tamaño del repo | 1,7 GB |

## Arquitectura y entrenamiento

ConTra-0.8B es un modelo decoder-only de la familia Qwen3.5, con 852.985.920 parámetros, post-entrenado mediante aprendizaje por refuerzo para la tarea específica de generar prefijos contextuales. No se trata de un modelo de embeddings ni de un reranker: es un generador que produce texto corto (el prefijo) a partir de un documento y un chunk objetivo. La model card indica que los tres modelos de la familia (0.8B, 2B y 4B) son generadores Qwen3.5 post-entrenados con RL, y que ConTra-2B obtiene la mejor puntuación media tras reranking en esta release.

El entrenamiento se orienta a una tarea de contextualización: dado un documento con chunks etiquetados y un chunk objetivo, el modelo debe producir únicamente la información necesaria para que ese chunk sea comprensible y recuperable fuera de su documento original. El prompt de sistema instruye explícitamente a no repetir el chunk, no introducir información no soportada y devolver la etiqueta especial `<NO_CONTEXT>` cuando no haga falta contexto adicional. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de SFT, DPO o RLHF adicionales más allá de la mención al RL.

La innovación principal es de diseño de pipeline más que de arquitectura: el prefijo se genera una sola vez en indexación y se reutiliza tanto para el embedding como para el reranking, de forma que el mismo contexto "viaja" con el pasaje. Esto contrasta con los encoders contextuales, que reciben los chunks originales en la fase de reranking.

## Capacidades

- Generación de prefijos contextuales para chunks de documentos, con salida concisa y controlada.
- Detección de chunks que no requieren contexto adicional mediante la etiqueta `<NO_CONTEXT>`.
- Procesamiento de documentos completos o de conjuntos de chunks contiguos en orden original, con marcado explícito del chunk objetivo mediante etiquetas `<CHUNK index="...">` y `<TARGET_CHUNK>`.
- Integración en pipelines de RAG: el texto aumentado (prefijo + chunk) se usa tanto para embedding como para reranking.
- Generación determinista mediante decodificación greedy (`do_sample=False`), adecuada para indexación por lotes.
- Soporte de chat template de Qwen3.5 con modo thinking desactivado (`enable_thinking=False`).
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible; el modelo está especializado en una tarea única de contextualización.

## Casos de uso

- Indexación de bases documentales para RAG: durante la construcción del índice, generar un prefijo por chunk y almacenar el texto aumentado (prefijo + chunk) como representación canónica del pasaje. El modelo es adecuado porque produce el contexto una sola vez y evita recalcularlo en cada consulta.
- Recuperación semántica en corpus con referencias cruzadas: en documentos donde los chunks contienen pronombres o referencias a entidades definidas en otras secciones (por ejemplo, "It will be open from 10 a.m."), el prefijo recupera el antecedente y mejora la recuperabilidad del chunk aislado.
- Reranking con contexto compartido: al reutilizar el mismo prefijo generado en indexación para la fase de reranking, se mantiene coherencia entre embedding y reranker sin coste adicional de generación por consulta.
- Atención al cliente sobre documentación interna: indexar manuales, políticas y FAQs con prefijos contextuales permite que las consultas de usuarios recuperen fragmentos que, sin contexto, serían ambiguos o poco informativos.
- Búsqueda semántica en dominios técnicos y legales: documentos largos con terminología dependiente de secciones previas se benefician de prefijos que explicitan el dominio y el sujeto del chunk.
- Procesamiento por lotes de corpus a gran escala: al ser un modelo de 0,8B, puede ejecutarse en GPUs de consumo para indexar colecciones grandes con coste moderado, generando prefijos de forma determinista.
- Evaluación y benchmarking de pipelines de recuperación: junto con RecoBench, sirve para medir la ganancia de la contextualización por prefijos frente a encoders contextuales y texto original.

## Benchmarks y rendimiento

Resultados reportados en la model card: nDCG@10 macro-promediado tras reranking top-15 con Qwen3-Reranker-4B.

| Metodo | ConTEB | RecoBench |
|---|---:|---:|
| Qwen3-Embedding-4B, texto original | 0.6483 | 0.6373 |
| InSeNT | 0.6381 | 0.5291 |
| PPLX-context-0.6B | 0.7110 | 0.6083 |
| PPLX-context-4B | 0.7310 | 0.6542 |
| Voyage-context-3 | 0.7292 | 0.6636 |
| Voyage-context-4 | 0.7300 | 0.6608 |
| Qwen3.5-0.8B | 0.6531 | 0.6384 |
| Qwen3.5-2B | 0.7585 | 0.6456 |
| Qwen3.5-4B | 0.8110 | 0.6553 |
| Qwen3.5-9B | 0.8279 | 0.6632 |
| ConTra-0.8B | 0.7346 | 0.6471 |
| ConTra-2B | 0.8525 | 0.6692 |
| ConTra-4B | 0.8465 | 0.6669 |

ConTEB promedia ocho tareas. RecoBench promedia cinco colecciones de aplicación y tres condiciones de contexto de NanoBEIR. Los encoders contextuales entregan chunks originales al reranker; los pipelines basados en prefijos entregan prefijo y chunk original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 852.985.920 parámetros, en bfloat16 los pesos ocupan aproximadamente 1,7 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más, incluyendo overhead de activaciones y KV cache para contextos de ~16K tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 para indexación por lotes a mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en GPUs de 8 GB con margen ajustado.
- Opciones de despliegue: transformers (referencia oficial en la model card), y previsiblemente vLLM, TGI o llama.cpp si se generan conversiones, aunque no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ConTEB | RecoBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ConTra-0.8B | 852.985.920 | ~16K recomendado | 0.7346 | 0.6471 | no disponible | Hugging Face |
| ConTra-2B | no disponible | ~16K recomendado | 0.8525 | 0.6692 | no disponible | Hugging Face |
| ConTra-4B | no disponible | ~16K recomendado | 0.8465 | 0.6669 | no disponible | Hugging Face |
| PPLX-context-0.6B | no disponible | no disponible | 0.7110 | 0.6083 | no disponible | no disponible |
| Voyage-context-3 | no disponible | no disponible | 0.7292 | 0.6636 | no disponible | no disponible |

ConTra-0.8B supera a PPLX-context-0.6B en ConTEB (0.7346 frente a 0.7110) y en RecoBench (0.6471 frente a 0.6083), y queda por encima de Voyage-context-3 en ConTEB pero por debajo en RecoBench (0.6471 frente a 0.6636). Dentro de la familia, ConTra-2B es el mejor modelo de la release según los autores.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; su comportamiento en otros idiomas no está documentado.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido. Es un riesgo relevante para producción.
- Es un modelo especializado: no está pensado para generación de texto general, razonamiento, código ni tool calling. Usarlo fuera de la tarea de contextualización puede producir salidas pobres.
- Riesgo de alucinación: el prompt de sistema exige no introducir información no soportada, pero no hay garantía formal de que el prefijo generado no añada detalles incorrectos que contaminen el índice.
- El prefijo se calcula en indexación; si el documento cambia, hay que regenerarlo. No hay mecanismo de actualización incremental documentado.
- La ventana recomendada es de ~16K tokens; documentos más largos requieren trocear en chunks contiguos, lo que puede perder contexto global.
- La calidad depende del chunking: chunks mal delimitados o con fronteras arbitrarias pueden generar prefijos poco útiles.
- Solo hay 330 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria independiente.
- Los benchmarks reportados usan un reranker concreto (Qwen3-Reranker-4B); los resultados pueden variar con otros rerankers o configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJHou1/ConTra-0.8B
- Modelo ConTra-2B: https://huggingface.co/JJHou1/ConTra-2B
- Modelo ConTra-4B: https://huggingface.co/JJHou1/ConTra-4B
- Paper (arXiv): https://arxiv.org/abs/2611.34366
- Repositorio GitHub: https://github.com/SStan1/ConTra-Context-That-Travels
- Dataset RecoBench: https://huggingface.co/datasets/JJHou1/RecoBench
- Página del proyecto: https://sstan1.github.io/ConTra-Context-That-Travels/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
