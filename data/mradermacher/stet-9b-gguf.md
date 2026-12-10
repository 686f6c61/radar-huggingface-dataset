# mradermacher/stet-9b-GGUF

## Resumen

stet-9b es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) especializado en reescritura de texto, edición de prosa y corrección ortotipográfica en inglés. Lo desarrolla el equipo strangelab y esta versión concreta es una cuantización GGUF publicada por mradermacher. El modelo se construye sobre una base Qwen3.5-9B según las etiquetas de la model card, y se afina mediante DPO con adaptadores LoRA/PEFT para una tarea muy concreta: reescribir texto preservando fielmente los hechos del original, evitando el estilo generico de salida de modelo ("anti-slop") y aplicando un ciclo de verificación y reparación.

La relevancia de stet-9b reside en su enfoque de "edición factual": no se limita a parafrasear, sino que busca mantener la cadena de hechos, cifras y matices del texto fuente mientras mejora cadencia, claridad y corrección. Esto lo hace util para pipelines de copyediting, documentación técnica y revisión de prosa donde la fidelidad al original es un requisito duro. La licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF desde Q2_K hasta f16 facilitan su despliegue local.

Al tratarse de una cuantización, el repositorio no aporta información adicional sobre arquitectura interna, contexto o datos de entrenamiento más allá de lo indicado en la model card del modelo base. Los datos no disponibles se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B, según etiquetas de la model card); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); el modelo base en formato HF/safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo base como Qwen3.5-9B (etiquetas qwen3.5 y qwen3.5-9b) y describe el afinamiento como DPO con adaptadores LoRA/PEFT sobre ese modelo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF más allá de la mención a DPO. Las etiquetas del modelo (source-faithful, fact-preservation, factual-editing, anti-slop, verify-and-repair, self-verification, cadence-9b) sugieren que el entrenamiento se orientó a preservar la información factual del texto fuente, eliminar patrones de prosa generica y aplicar un ciclo interno de verificación y reparación de la reescritura.

No se dispone de información sobre innovaciones arquitectónicas específicas (atención lineal, decodificación especulativa, etc.) ni sobre el esquema exacto de atención o tokenizador. Esta versión GGUF es una conversión estática de los pesos del modelo base, sin cuantizaciones ponderadas/imatrix disponibles según el autor de la cuantización.

## Capacidades

- Reescritura y parafraseo de prosa en inglés con preservación de hechos, cifras y matices del texto fuente.
- Copyediting y proofreading: corrección de estilo, cadencia y errores ortotipográficos.
- Edición factual (factual-editing) orientada a no introducir datos nuevos no presentes en el original.
- Modo "anti-slop": reducción de patrones de prosa generica típicos de modelos de lenguaje.
- Ciclo de verificación y reparación (verify-and-repair, self-verification) sobre la propia salida.
- Redacción técnica en inglés (technical-writing) y asistencia de escritura.
- Conversacional (etiqueta conversational) y compatible con endpoints de inferencia (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente multi-paso: no disponible en la información.
- Capacidades multilingües: solo inglés declarado.
- Visión, audio o modo thinking: no disponible en la información.

## Casos de uso

- Copyediting de documentación técnica en inglés: el modelo reescribe párrafos preservando cifras, nombres de API y referencias, lo que encaja en revisiones de docs donde no se puede alterar el contenido factual.
- Revisión de prosa en pipelines editoriales: integrado como paso de reescritura previo a publicación, con foco en cadencia y claridad sin reescribir la sustancia del texto.
- Corrección ortotipográfica y de estilo en artículos largos: adecuado por su orientación a proofreading y a la preservación de la fuente.
- Parafraseo controlado en localización de contenido: útil para generar variantes de un mismo texto manteniendo los hechos, aunque limitado al inglés.
- Asistente de escritura en herramientas de edición: su etiqueta conversational y su compatibilidad con endpoints permiten integrarlo en editores o interfaces de chat.
- Reducción de "slop" en textos generados por otros modelos: puede usarse como paso de post-procesado para humanizar o despojar de muletillas la salida de un LLM previo.
- Verificación de fidelidad en flujos de reescritura: el ciclo verify-and-repair permite usarlo como revisor que detecta y corrige desviaciones respecto al original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 8 GB de VRAM; Q6_K y Q8_0 requieren 10-12 GB; f16 requiere ~18 GB (RTX 4090, A100, H100 o similar).
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más usando cuantizaciones Q4/Q5; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM aparece en las etiquetas del modelo base; TGI no confirmado.
- Latencia y throughput estimados: no disponibles. El autor marca Q4_K_S, Q4_K_M y Q8_0 como "fast, recommended" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| stet-9b (este) | ~8,95B | no disponible | Reescritura fiel y edición factual en inglés | Apache 2.0 | GGUF (repo), HF en base |
| Qwen3.5-9B (base) | ~9B | no disponible | Modelo generalista | según modelo base | HF/safetensors |
| Alternativas de edición/reescritura de 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma tarea en la información proporcionada; la comparación con alternativas específicas de edición factual queda como no disponible.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada en esta ficha; conviene verificarla en el modelo base antes de usarlo con entradas largas.
- Alucinación: aunque el modelo está entrenado para preservar hechos, ningún modelo de lenguaje garantiza fidelidad absoluta; en producción conviene validar cifras y afirmaciones críticas.
- Sesgos: no se documentan sesgos específicos; al derivar de un modelo generalista, puede heredar sesgos de su base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Qwen3.5-9B) por si imponen restricciones adicionales.
- Cuantización: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad; el autor marca Q3_K_M como "lower quality". Para tareas de edición fina se recomienda Q5_K_M o superior.
- Sin cuantizaciones ponderadas/imatrix: el autor indica que no las ha generado, lo que puede afectar la calidad relativa frente a cuantizaciones imatrix de otros modelos.
- Repo con 0 descargas y 1 like en el momento de la consulta: ecosistema y validación comunitaria muy limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/stet-9b-GGUF
- Modelo base: https://huggingface.co/strangelab/stet-9b
- Página de descargas del cuantizador: https://hf.tst.eu/model#stet-9b-GGUF
- Guía de uso de GGUF (referencia del autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
