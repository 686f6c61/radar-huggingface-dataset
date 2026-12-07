# mangaba-ai/Mangaba-Juridico-8B

## Resumen

Mangaba Jurídico 8B es un adaptador LoRA sobre el modelo base Qwen3-8B, desarrollado por Mangaba AI (Brasil), especializado en derecho brasileño civil, procesal y de consumo. Resuelve un problema concreto: que un modelo de 8B parámetros responda consultas jurídicas citando el artículo y la norma exactos, apoyándose en una base de recuperación (RAG) construida sobre el texto vigente del Planalto. El adaptador se entrena para responder a partir de los fragmentos recuperados, no solo con conocimiento paramétrico, lo que reduce la alucinación normativa cuando la recuperación acierta.

El modelo cubre cuatro cuerpos normativos: CPC (Lei 13.105/2015), CDC (Lei 8.078/1990), Código Civil (Lei 10.406/2002) y Lei dos Juizados Especiais (Lei 9.099/1995). Está pensado para despachos de contencioso en masa y departamentos jurídicos que necesitan citas verificables en portugués de Brasil. El repositorio es un adaptador PEFT (0,4 GB) que requiere cargar el base Qwen3-8B por separado.

La relevancia actual está en el enfoque: en lugar de un fine-tuning masivo sobre corpus jurídico sin control, el autor combina un LoRA de rango 32 con una etapa de entrenamiento específica para "responder por los fragmentos" y citar la etiqueta exacta. Es un patrón replicable para dominios regulados donde la trazabilidad de la cita importa tanto como la respuesta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Portugues de Brasil (pt, pt-br) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica con rango 32 y alpha 64 sobre todas las proyecciones lineales del Qwen3-8B, durante 3 épocas en una primera etapa. En esa fase los datos son pares pregunta-respuesta generados por artículo, con recuperación del texto de cada artículo por su número. La segunda etapa añade una época en la que la pregunta va acompañada de fragmentos recuperados, incluyendo el dispositivo correcto mezclado con fragmentos similares, para enseñar al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta del artículo.

El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba en Brasil. La base de recuperación usa embeddings bge-m3 y reranker bge-reranker-v2-m3 de BAAI. El corpus se recogió del texto vigente del Planalto el 19/10/2026. No se documentan fases de RLHF ni DPO; el ajuste es supervisado sobre datos sintéticos y recuperados.

## Capacidades

- Generación de texto jurídico en portugués de Brasil con citación de artículo y norma.
- Respuesta condicionada a fragmentos recuperados (patrón RAG), con instrucción explícita de citar la etiqueta exacta del dispositivo.
- Razonamiento sobre derecho civil, procesal civil, derecho del consumidor y juizados especiais.
- Modo de pensamiento desactivable: la model card recomienda `chat_template_kwargs={"enable_thinking": false}` en vLLM.
- Integración con pipeline de búsqueda propio (corpus en `busca/corpus/` con embeddings bge-m3).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a portugués; no se documenta soporte de otros idiomas.
- Visión y audio: no disponibles.

## Casos de uso

- Atención al cliente jurídica de primer nivel: el modelo responde consultas de consumidores citando el artículo del CDC aplicable, siempre que el pipeline RAG recupere el fragmento correcto; adecuado porque el entrenamiento de la etapa 2 le enseña a responder por fragmentos y no de memoria.
- Contencioso en masa: generación de borradores de escritos y respuestas repetitivas en juizados especiais, donde la cita exacta de la Lei 9.099/1995 y del CPC agiliza la revisión del abogado.
- Asistencia a departamentos jurídicos internos: consultas internas sobre plazos y trámites procesales, con la ventaja de que el modelo cita la norma y el artículo para verificación humana.
- Enriquecimiento de bases de conocimiento legales: uso del adaptador para etiquetar y resumir artículos y sentencias con referencia normativa, apoyado en el corpus de recuperación.
- Formación y docencia jurídica: generación de preguntas y respuestas de estudio sobre los cuatro cuerpos normativos cubiertos, con cita verificable.
- Automatización de triaje de consultas: clasificación y primera respuesta a consultas entrantes en un despacho, derivando a un abogado cuando la recuperación no encuentra fragmento relevante.
- Evaluación comparativa de pipelines RAG jurídicos: el modelo sirve como referencia de calidad de citación frente al Qwen3-8B base, con métricas publicadas.

## Benchmarks y rendimiento

Evaluación del autor sobre 60 preguntas fuera del conjunto de entrenamiento, con Mangaba Titan 122B como juez:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Jurídico 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 45% | 77% |
| Correcta y con el artículo exacto | 0% | 23% | 78% |
| Cita el artículo correcto | 0% | 83% | 83% |
| Cita la norma correcta | 47% | 97% | 97% |
| Nota media de contenido (1–5) | 1,07 | 3,50 | 4,23 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste marginal sobre el base Qwen3-8B; en FP16 el base requiere aproximadamente 16 GB, y en cuantización de 4 bits alrededor de 5-6 GB. Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: el autor entrenó en 2× NVIDIA L40S; para inferencia con vLLM se recomienda una GPU con al menos 24 GB (L40S, A100, H100) para servir el base en FP16 junto al adaptador.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB (RTX 3090, RTX 4090) con cuantización del base; el adaptador en sí es pequeño (0,4 GB).
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules juridico=mangaba-ai/Mangaba-Juridico-8B`; también es viable cargar el adaptador con PEFT sobre transformers. No se documenta soporte en llama.cpp u Ollama para el adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Jurídico 8B | 8B (base) + LoRA | no disponible | Derecho brasileño con RAG | apache-2.0 | Hugging Face con acceso restringido (gated) |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | Generalista | apache-2.0 | Abierto en Hugging Face |
| Modelos jurídicos en portugués de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros adaptadores jurídicos en portugués no está disponible en la información proporcionada. El único contraste documentado es frente al Qwen3-8B base, con y sin búsqueda, en la tabla de benchmarks.

## Limitaciones y advertencias

- Sin el fragmento correcto en la recuperación, la calidad cae mucho; el propio autor lo señala como límite principal.
- Normas infralegales y jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un dictamen profesional; la model card lo advierte explícitamente.
- El acceso al repositorio está restringido (gated): requiere registro con nombre, empresa, cargo, correo, WhatsApp, país y uso previsto, con consentimiento LGPD.
- La licencia apache-2.0 se declara en los metadatos, pero la model card reclama propiedad intelectual del ajuste y de los pesos resultantes a Mangaba AI, con titularidad provisional en el fundador hasta la constitución del CNPJ; conviene revisar esta discrepancia antes de un uso comercial.
- El modelo solo responde en portugués de Brasil; no se documenta soporte de otros idiomas.
- Riesgo de alucinación de artículos o normas cuando la recuperación falla o devuelve fragmentos similares; el entrenamiento de la etapa 2 mitiga pero no elimina este riesgo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La evaluación se hizo con 60 preguntas y un juez automático (Mangaba Titan 122B), sin validación humana publicada.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Juridico-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Web de Mangaba AI: https://mangaba.ia.br
- Embeddings bge-m3 (BAAI): no se proporciona enlace directo en la información disponible
- Reranker bge-reranker-v2-m3 (BAAI): no se proporciona enlace directo en la información disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
