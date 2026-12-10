# clarezahermetica/landling-3.0-cp1

## Resumen

Landling 3.0 cp1 es un adaptador LoRA de tipo PEFT desarrollado por clarezahermetica, construido sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo completo, sino de un checkpoint de desarrollo que preserva únicamente los pesos del adaptador, el tokenizer, la plantilla de chat y los metadatos de entrenamiento; los pesos del modelo base no se incluyen en el repositorio. El adaptador se entrenó con 1.004 ejemplos conversacionales supervisados en una sola época, con rango 16, alpha 32 y dropout 0.05, aplicándose a los módulos de atención y MLP del transformer.

El modelo forma parte de un runtime local más amplio que combina el adaptador con un proyecto de recuperación (RAG) llamado Raft, que en la evaluación incluía 172 documentos, 297 fragmentos y 1.193 entradas embebidas, incluyendo 22 publicaciones de Substack. La relevancia de este checkpoint es principalmente documental: registra una instantánea del desarrollo de la generación 3.0 de Landling y sirve como referencia versionada, no como un modelo listo para producción.

Se trata de un artefacto experimental y dependiente del contexto, con un tamaño de repositorio de 0,1 GB y un uso muy limitado (11 descargas, 0 likes en el momento de la consulta). Su evaluación se basa en una comparación cualitativa interna de 24 casos, no en benchmarks estandarizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA se aplica sobre Qwen2.5-3B-Instruct, 3B parámetros en el base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only, mediante LoRA con rango 16, alpha 32 y dropout 0.05. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, las proyecciones de atención y las capas MLP. El entrenamiento consistió en una época sobre 1.004 ejemplos conversacionales supervisados, generados y ejecutados con las herramientas lumpenspace/raft (estructura de proyecto, datos conversacionales, memorias y recuperación) y lumpenspace/opbdh (job de fine-tuning y ejecución remota en GPU).

No se especifica el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO. La selección del adaptador se realizó mediante una comparación ciega de 24 casos contra el adaptador interno anterior: el adaptador ganó 7-5 en los 12 juicios decisivos y lideró 11-8 al incluir juicios tentativos, con cinco casos sin resolver. Esta es una evaluación cualitativa pequeña, no un benchmark estandarizado. La innovación destacable no está en la arquitectura, sino en la integración con una capa de recuperación externa (Raft) que aporta grounding documental en el runtime completo.

## Capacidades

- Generación de texto conversacional en un estilo o voz característica, según el mensaje de sistema verificado ("You are the Landling. Respond to the conversation in your characteristic voice.").
- Conversación multi-turno con contexto implícito social y temático, aprendido de los ejemplos de entrenamiento.
- Integración con recuperación aumentada (RAG) cuando se combina con el proyecto Raft, que aporta documentos, fragmentos y entradas embebidas como grounding.
- Capacidades heredadas del base Qwen2.5-3B-Instruct: generación de texto, razonamiento básico, código y matemáticas elementales (no verificadas específicamente para este adaptador).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (dependería del base).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Registro versionado de desarrollo: el checkpoint sirve para preservar una instantánea concreta del proceso de entrenamiento de Landling 3.0 y comparar contra versiones posteriores (cp2, cp3), dado que el autor lo describe explícitamente como un registro de versiones.
- Experimentación con LoRA sobre Qwen2.5-3B-Instruct: investigadores pueden cargar el adaptador con PEFT y estudiar el efecto de un fine-tuning ligero (1.004 ejemplos, una época) sobre el comportamiento conversacional del base.
- Evaluación de pipelines RAG: combinado con el proyecto Raft, permite probar cómo el grounding documental (172 documentos, 297 fragmentos, 1.193 entradas embebidas) modifica las respuestas frente a la inferencia solo con adaptador.
- Reproducción de comparaciones cualitativas: el método de comparación ciega de 24 casos puede replicarse para evaluar adaptadores alternativos en dominios conversacionales específicos.
- Prototipado de asistentes con voz propia: el mensaje de sistema y la plantilla de chat permiten desplegar un asistente conversacional con un tono definido en entornos de prueba, usando decodificación determinista con `max_new_tokens=96`.
- Investigación sobre filosofía y cultura contemporánea: el corpus de recuperación incluye 22 publicaciones de Substack de temática Nick Land / Zero Philosophy, útil para estudiar respuestas fundamentadas en ese material (aunque el corpus no se distribuye con el checkpoint).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación reportada es una comparación cualitativa interna de 24 casos contra el adaptador anterior: 7-5 en juicios decisivos (11-8 incluyendo juicios tentativos, con cinco casos sin resolver). No debe interpretarse como benchmark estandarizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; al requerir el base Qwen2.5-3B-Instruct en bfloat16 o float16, se estima un consumo en torno a 6-7 GB solo para los pesos del base, más overhead de activaciones y del adaptador.
- GPU recomendadas: no especificadas por el autor; por tamaño del base, GPUs con al menos 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) serían suficientes para inferencia en precisión reducida.
- Cabe en GPU consumer: probablemente sí, en GPUs con 8 GB o más si se usa cuantización del base; no confirmado en la información disponible.
- Opciones de despliegue: el autor documenta carga mediante `transformers` + `peft` con `PeftModel.from_pretrained` y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El runtime verificado usó decodificación determinista con `max_new_tokens=96`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Landling 3.0 cp1 (este) | Adaptador LoRA sobre 3B | No disponible | Comparación cualitativa interna (7-5 en 12 juicios) | No disponible | Hugging Face, 11 descargas |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible en esta ficha | Benchmarks públicos del base no incluidos aquí | No disponible en esta ficha | Hugging Face |
| landling-3.0-cp2 | No disponible | No disponible | No disponible | No disponible | Hugging Face (checkpoint posterior) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base y el checkpoint posterior del mismo autor.

## Limitaciones y advertencias

- Es un checkpoint de desarrollo antiguo; el autor indica que existe un checkpoint más reciente (landling-3.0-cp2).
- El repositorio no contiene los pesos del modelo base; es imprescindible descargar Qwen/Qwen2.5-3B-Instruct por separado.
- La inferencia solo con adaptador omite la capa de recuperación (Raft) usada en el runtime completo, por lo que el comportamiento evaluado no se reproduce íntegramente.
- El corpus de recuperación (incluidas las 22 publicaciones de Substack) no se distribuye con el checkpoint.
- Las conversaciones de origen contienen contexto social y temático implícito sustancial, lo que puede generar respuestas dependientes de contexto no presente en el despliegue.
- Riesgo de alucinación: no evaluado formalmente; al ser un modelo pequeño (3B) y un adaptador ligero, el riesgo es plausible pero no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto o idioma: no documentadas.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse uso comercial permitido.
- La evaluación reportada es una comparación cualitativa interna de 24 casos, no un benchmark estandarizado; no debe usarse como evidencia de rendimiento general.

## Enlaces

- Hugging Face: https://huggingface.co/clarezahermetica/landling-3.0-cp1
- Checkpoint posterior: https://huggingface.co/clarezahermetica/landling-3.0-cp2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Raft: https://github.com/lumpenspace/raft
- Repositorio opbdh: https://github.com/lumpenspace/opbdh
