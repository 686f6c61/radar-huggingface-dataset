# kazu1215/qwen35-rag-pilot

## Resumen

`kazu1215/qwen35-rag-pilot` es un modelo de lenguaje en japonés obtenido mediante ajuste fino con LoRA sobre `Qwen/Qwen3.5-0.8B`, posteriormente fusionado con el modelo base. Lo publica el usuario kazu1215 y se describe explícitamente como un prototipo experimental orientado a tareas de RAG: su propósito es validar el flujo completo de ajuste fino y sustitución del modelo en un sistema existente. El autor indica que la versión final del proyecto es `kazu1215/qwen35-rag-main` y que este piloto se conserva únicamente como registro del experimento.

El modelo está especializado en responder preguntas cortas fundamentadas en documentos de Wikipedia en japonés, con el material de contexto obtenido mediante el mismo sistema de recuperación usado en producción. No está pensado para chat general. Con unos 853 millones de parámetros y heredando la arquitectura de Qwen3.5-0.8B, su interés ahora mismo es doble: por un lado sirve como referencia metodológica para construir pipelines de RAG en japonés con presupuesto muy bajo de cómputo; por otro, es un caso claro de modelo especializado y de nicho con poca adopción (39 descargas, 0 likes en el momento de la consulta).

No se dispone de datos sobre longitud de contexto, cuantizaciones soportadas ni licencia del propio artefacto, por lo que esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (detalle interno no disponible) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Japonés (ja) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y se ha ajustado mediante LoRA, con posterior fusión de los adaptadores sobre los pesos base. El autor indica que el ajuste se realizó para tareas de RAG en japonés con respuestas cortas y fundamentadas. No se especifican hiperparámetros del LoRA (rango, alpha, épocas), ni el número de tokens de entrenamiento, ni si hubo fases adicionales de RLHF o DPO.

El dataset de entrenamiento se construyó a partir de JSQuAD, accesible a través de JGLUE y distribuido bajo CC BY-SA 4.0. Los ejemplos se elaboraron de forma mecánica: para cada pregunta del conjunto se recuperaron documentos con el mismo sistema de búsqueda usado en producción y se seleccionaron los pasajes que contenían la respuesta literal, usándolos como contexto de referencia. Esta construcción orienta el modelo hacia un formato concreto de pregunta + pasaje + respuesta breve, en lugar de hacia instrucciones generales.

## Capacidades

- Respuesta a preguntas cortas en japonés basadas en fragmentos de contexto (pregunta + pasaje -> respuesta).
- Extracción de respuestas literales presentes en el contexto suministrado, típico de ajuste fino sobre SQuAD/JSQuAD.
- Formato de uso orientado a pipelines de RAG con uno o varios documentos como entrada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo reason in (etiquetas think) ni razonamiento explícito.
- No se documenta multimodalidad (visión, audio) ni soporte multilingüe más allá del japonés.
- No se documenta capacidad de agentes ni de razonamiento multi-paso.

## Casos de uso

- Búsqueda de respuestas sobre Wikipedia en japonés: el modelo recibe una pregunta y los pasajes recuperados del índice y devuelve una respuesta breve. Es el escenario para el que fue específicamente entrenado, dados los datos usados (JSQuAD con contexto recuperado).
- Validación de pipelines de RAG end-to-end: como el autor lo describe como piloto experimental, sirve como punto de partida para probar la integración entre retriever, reranker y generador antes de pasar al modelo final `qwen35-rag-main`.
- Chatbots de soporte interno sobre documentación japonesa: si el corpus es de estilo enciclopédico y las respuestas esperadas son cortas y verificables, el modelo puede consumir los fragmentos recuperados y producir respuestas concisas.
- Educación o formación: generación de respuestas cortas justificadas por un pasaje, útil en contextos donde se requiere la fuente explícita en japonés.
- Benchmark de bajo coste para RAG japonés: sirve para comparar configuraciones de recuperación (top-k, chunking, reranker) con un generador de 0,8 mil millones de parámetros que corre en una sola GPU asequible.
- Generación asistida de FAQ: a partir de documentación en japonés, se pueden recuperar fragmentos relevantes y obtener respuestas candidatas para revisión humana; el modelo asume que el pasaje contiene la respuesta.
- Reproducción del flujo de ajuste fino con LoRA: al estar documentados el modelo base y el origen de los datos (JSQuAD vía JGLUE), el artefacto es replicable como caso de estudio para desarrolladores que quieran montar un RAG japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia, un modelo de ~853 M de parámetros en bfloat16/fp16 ocupa del orden de 1,7 GB solo en pesos, más el estado KV.
- GPU recomendadas: no disponibles. Por tamaño, es viable en GPUs consumidoras con 8 GB o más de VRAM (por ejemplo, RTX 3060, RTX 3070, RTX 4060 Ti, RTX 4090).
- Cabe en consumer GPU: previsiblemente sí, en GPUs con al menos 8 GB de VRAM en fp16, y con menos si se cuantiza (aunque el autor no publica variantes GGUF ni cuantizaciones).
- Opciones de despliegue: no disponibles; al publicarse solo safetensors y con arquitectura basada en Qwen3.5-0.8B, los runners que soporten Qwen3.5 (transformers, vLLM, TGI) son las vías esperables, pero no está confirmado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kazu1215/qwen35-rag-pilot | 852.985.920 | No disponible | No disponible | Hugging Face, 39 descargas | Prototipo experimental para RAG en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | No disponible en la ficha | Hugging Face | Modelo generalista sobre el que se ajusta este artefacto |
| kazu1215/qwen35-rag-main | No disponible | No disponible | No disponible | Hugging Face | Versión final del proyecto, según el autor |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que no está pensado para chat general; fuera del formato pregunta + pasaje + respuesta corta, el comportamiento no está garantizado.
- Modelo en japonés únicamente; no se documenta soporte de otros idiomas, incluido el castellano.
- Riesgo de alucinación: no se publican métricas de faithfulness ni de exact match; la generación puede combinar información aunque el pasaje no contenga la respuesta.
- El entrenamiento se hizo sobre JSQuAD (Wikipedia en japonés) con contexto recuperado por el sistema del autor; su distribución fuera de ese dominio puede degradar rápidamente.
- La licencia del artefacto no está indicada en la ficha; aunque el dataset JSQuAD es CC BY-SA 4.0, no se puede asumir que los pesos resultantes compartan esa licencia.
- Es un piloto experimental: el autor recomienda usar la versión `qwen35-rag-main` para cualquier uso real.
- Adopción muy baja (39 descargas, 0 likes); no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- No se documentan configuraciones de cuantización, plantillas de prompt ni parámetros recomendados de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kazu1215/qwen35-rag-pilot
- Versión final indicada por el autor: https://huggingface.co/kazu1215/qwen35-rag-main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JSQuAD (JGLUE): no disponible enlace directo en la información proporcionada
