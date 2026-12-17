# anonymouscode/instinct-reranker-2b

## Resumen

Instinct-Reranker-2B es un modelo de reranking pointwise obtenido mediante un ajuste fino con LoRA (fusionado en los pesos) sobre Qwen/Qwen3.5-2B, un checkpoint multimodal de 2.274.069.824 parámetros. Lo publica el usuario `anonymouscode` como copia anónima para revisión, con licencia Apache-2.0 y pipeline `text-ranking`. Su función es puntuar pares consulta-documento devolviendo la probabilidad de que el documento satisfaga la consulta bajo una instrucción de tarea, lo que permite ordenar candidatos o filtrarlos con un umbral (por ejemplo, P(yes) ≥ 0,5).

El modelo resuelve el problema clásico de la segunda etapa en pipelines de recuperación de información: dado un conjunto de pasajes recuperados por un retriever, reordenarlos por relevancia real. La particularidad es que la tarea se define mediante un prompt con etiquetas `<Instruct>`, `<Query>` y `<Document>`, de modo que el mismo checkpoint puede adaptarse a distintos criterios de relevancia (búsqueda web, refutación de afirmaciones, etc.) sin reentrenar. El contexto efectivo de documento está limitado a 2.048 tokens, longitud usada en entrenamiento y evaluación.

Es relevante ahora porque los rerankers basados en LLM de ~2B ofrecen un compromiso entre calidad de ordenación y coste de inferencia, y este checkpoint reutiliza un modelo base reciente (Qwen3.5-2B) con licencia permisiva. No obstante, la ficha del autor es mínima y no aporta datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B); no se detalla en la model card |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens de documento (truncado en entrenamiento y evaluación); contexto total del base no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bfloat16; el ejemplo usa `dtype=torch.bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 4,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un checkpoint multimodal `image-text-to-text` de 2.274.069.824 parámetros, y se ajusta mediante LoRA fusionado en los pesos para convertirlo en un reranker pointwise. La inferencia se realiza con `AutoModelForCausalLM` y `AutoTokenizer` de `transformers`, aplicando la plantilla de chat del modelo base con `enable_thinking=False`. El prompt sigue la estructura: mensaje de sistema que exige responder solo "yes" o "no", y mensaje de usuario con `<Instruct>`, `<Query>` y `<Document>`.

La puntuación se obtiene de la distribución de logits en la última posición: se calcula la log-verosimilitud de los tokens que representan "yes"/"Yes" y "no"/"No", se aplica `logsumexp` sobre cada conjunto y se devuelve `sigmoid(yes - no)`, es decir, P(yes | yes o no). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del ajuste LoRA y el formato de prompt con instrucción.

## Capacidades

- Reranking pointwise de documentos: devuelve P(yes) por par consulta-documento para ordenar o filtrar candidatos.
- Definición de relevancia mediante instrucción: el campo `<Instruct>` permite cambiar el criterio (búsqueda web, refutación de afirmaciones, etc.).
- Salida binaria controlada: el modelo está entrenado para responder "yes" o "no", lo que facilita la extracción de probabilidad.
- Procesamiento por lotes: el ejemplo oficial tokeniza varios documentos con padding a la izquierda y una sola pasada.
- Solo texto: la model card indica explícitamente "Text only, although the base checkpoint is multimodal".
- Modo thinking desactivado en el ejemplo (`enable_thinking=False`); no se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reordenación en búsqueda web: tras un retriever inicial (BM25 o denso), el modelo puntúa cada pasaje con la instrucción "Given a web search query, retrieve relevant passages that answer the query" y se ordenan por P(yes), mejorando la precisión en el top-k.
- Filtrado con umbral en RAG: en un pipeline de generación aumentada, se descartan los documentos con P(yes) < 0,5 antes de construir el contexto, reduciendo ruido y alucinaciones del generador.
- Verificación de afirmaciones (fact-checking): usando una instrucción del tipo "Given a claim, find documents that refute the claim", el modelo selecciona evidencias que refutan o apoyan una afirmación.
- Búsqueda en bases documentales internas: adaptando la instrucción a dominios concretos (normativa, documentación técnica), se reordena el top-50 recuperado por un buscador corporativo.
- Enrutado de preguntas frecuentes: dado un conjunto de respuestas candidatas, se elige la que maximiza P(yes) para la consulta del usuario, con un coste de inferencia bajo por ser un modelo de 2B.
- Evaluación de calidad de pares consulta-documento: el score P(yes) puede usarse como métrica automática para auditar datasets de entrenamiento o resultados de un retriever.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16 los 2.274.069.824 parámetros ocupan aproximadamente 4,5 GB de pesos, más overhead de activaciones y KV cache; se estima un rango de 6-8 GB para lotes pequeños con documentos de hasta 2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3070/4060 Ti 8 GB en adelante); A100, H100 o L40S para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con bfloat16; con cuantización a 8 bits o 4 bits (no documentada por el autor) cabría en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` es la vía documentada; al ser un modelo de arquitectura Qwen y pesos safetensors, es compatible con frameworks estándar (vLLM, TGI) aunque el autor no los menciona; llama.cpp/Ollama requerirían conversión a GGUF no disponible en el repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Instinct-Reranker-2B | 2.274.069.824 | 2.048 tokens de documento | Reranking pointwise con instrucción | Apache-2.0 | Hugging Face (`anonymouscode/instinct-reranker-2b`) |
| Qwen/Qwen3.5-2B (base) | 2.274.069.824 | no disponible | Generación multimodal image-text-to-text | Apache-2.0 (según el modelo) | Hugging Face |
| Rerankers cross-encoder de ~2B basados en Qwen | no disponible | no disponible | Reranking | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la única comparación posible es estructural con el modelo base Qwen3.5-2B, del que hereda arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base, es previsible que arrastre sus sesgos, pero no hay evidencia en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre, sino una probabilidad yes/no, por lo que el riesgo se traslada a falsos positivos o negativos en la relevancia; no hay calibración publicada.
- Limitación de contexto: los documentos de más de 2.048 tokens se truncan, lo que puede degradar la puntuación en pasajes largos.
- Solo texto: no aprovecha la capacidad multimodal del checkpoint base.
- Idiomas: no se especifican; el prompt de ejemplo está en inglés y no hay garantía de rendimiento en castellano.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B.
- Estado del artefacto: es una "anonymous copy for review", con 37 descargas y 0 likes, sin documentación de entrenamiento ni evaluación; no es un checkpoint validado para producción.
- Sin cuantizaciones publicadas ni integración documentada con servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/anonymouscode/instinct-reranker-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
