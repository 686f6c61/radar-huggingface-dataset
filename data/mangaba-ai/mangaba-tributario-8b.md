# mangaba-ai/Mangaba-Tributario-8B

## Resumen

Mangaba-Tributario-8B es un adaptador LoRA en portugués brasileño especializado en derecho tributario de Brasil, publicado por Mangaba AI. Se construye sobre el modelo base Qwen3-8B y cubre la Reforma Tributaria del consumo (IBS, CBS e Imposto Seletivo), el CTN, el ICMS (Ley Kandir), el Simples Nacional y la EC 132/2023. El objetivo es que contables, abogados fiscalistas y analistas tributarios obtengan respuestas fundamentadas, con cita exacta de artículo y norma, a partir de fragmentos recuperados de un corpus de búsqueda.

El repositorio contiene además una versión v5 (diciembre de 2026) en la carpeta `v5/`, entrenada sobre Qwen3.5-9B con ejemplos que incluyen los fragmentos recuperados. La evaluación oficial (60 preguntas fuera de entrenamiento, juez Mangaba Titan 122B) sitúa al adaptador raíz en un 78 % de respuestas correctas con búsqueda, frente al 38 % del Qwen3-8B base con la misma búsqueda.

El modelo no funciona de forma aislada: está diseñado para operar en un pipeline RAG con `bge-m3` y `bge-reranker-v2-m3`, y sin los fragmentos correctos la calidad cae de forma significativa. El adaptador raíz suma 0,6 GB en el repositorio, lo que hace viable su despliegue sobre el modelo base con vLLM en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (r=32, α=64) sobre Qwen3-8B; variante v5 sobre Qwen3.5-9B |
| Parametros totales | Base Qwen3-8B (8B); el adaptador LoRA añade una fracción menor (repo: 0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | No disponible (distribución en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Portugués de Brasil (pt / pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) sobre Qwen3-8B. El entrenamiento del adaptador raíz se hizo en dos etapas: primero, LoRA r=32/α=64 en todas las proyecciones lineales durante 3 épocas, con preguntas y respuestas generadas a partir de cada artículo y la recuperación del texto por número de artículo; segundo, 1 época adicional en la que la pregunta se acompaña de fragmentos recuperados (mezclando el pasaje correcto con otros similares) para enseñar al modelo a responder desde los fragmentos y citar el rótulo exacto. Se realizó en 2× NVIDIA L40S, en servidores de Mangaba en Brasil.

La versión v5 (carpeta `v5/`) se entrena sobre Qwen3.5-9B con LoRA r=32/α=64 en las proyecciones de atención y MLP de la torre de lenguaje, 2 épocas y aproximadamente 4 000 ejemplos con fragmentos recuperados. El corpus de búsqueda asociado (`busca/corpus/`) contiene artículos y embeddings generados con `bge-m3`, empleando además `bge-reranker-v2-m3` en la búsqueda. Los datos de entrenamiento provienen del dataset `mangaba-ai/mangaba-especialistas-legislacao`.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, orientada a preguntas sobre derecho tributario.
- Respuesta grounded sobre fragmentos recuperados de un corpus de búsqueda (RAG).
- Cita de artículo y norma: el modelo tiende a incluir el rótulo exacto del artículo (p. ej. "art. X da LC 214/2025").
- Razonamiento de tipo instructivo heredado de Qwen3-8B; se recomienda desactivar el modo thinking (`enable_thinking: false` en los kwargs del chat template).
- Multilingüismo limitado al portugués; no se promete cobertura de otros idiomas.
- No hay soporte declarado de vision, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- **Atención fiscal interna**: un asistente en un despacho o área fiscal que responde a preguntas tipo "¿qué alícuota aplica al IBS en 2027 según la LC 214/2025?" consultando primero el corpus recuperado y luego generando la respuesta con cita del artículo. Aprovecha la ventana de búsqueda y la precisión de citas (95 % de artículo correcto en la evaluación oficial).
- **Generación de borradores de memorándums fiscales**: el modelo redacta explicaciones sobre la Reforma Tributaria (IBS, CBS, Imposto Seletivo) con referencias normativas, que después un abogado revisa. La precisión en cita de norma (100 % en evaluación oficial) reduce el trabajo de localización de la norma.
- **Formación técnica en despachos**: base para responder preguntas del equipo junior sobre el CTN, ICMS y Simples Nacional, devolviendo el fragmento normativo original. Adecuado por la citación de artículo y norma y por la cobertura exacta del Planalto a 19/10/2026.
- **Asistencia a contables en el Simples Nacional**: aclarar dudas sobre la LC 123/2006 y su aplicación práctica a pequeños contribuyentes. El modelo puede responder a partir de fragmentos de los artículos pertinentes de la propia ley.
- **Análisis preliminar de casos con requisito de fundamentación**: primero se hace una búsqueda vectorial sobre el corpus vigente (`bge-m3`, con reordenación por `bge-reranker-v2-m3`) y el adaptador redacta la respuesta con citas, como paso previo a una revisión humana profesional.
- **Integración como LoRA en un endpoint vLLM**: el adaptador se sirve con `vllm serve Qwen/Qwen3-8B --enable-lora --lora-modules tributario=...` y se expone a través de una API que comparte el modelo base con otros adaptadores de la línea de especialistas sectoriales, reduciendo el coste de servir varios dominios.

## Benchmarks y rendimiento

Los resultados siguientes están declarados por el autor en el model-index y la model card. El juez evaluador es Mangaba Titan 122B; la evaluación usa 60 preguntas fuera de entrenamiento del dominio.

Adaptador raíz (Qwen3-8B):

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Tributario 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 38 % | 78 % |
| Correcta y con el artículo exacto | 0 % | 32 % | 75 % |
| Cita el artículo correcto | 3 % | 88 % | 95 % |
| Cita la norma correcta | 5 % | 97 % | 100 % |
| Nota media de contenido (1-5) | 1,00 | 3,10 | 4,30 |

Versión v5 (Qwen3.5-9B), misma búsqueda y mismo juez:

| Métrica | Base 9B + búsqueda | Mangaba Tributario 8B + búsqueda | Mangaba Tributario v5 + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 4 o 5 de 5) | 50 % | 72 % | 78 % |
| Cita el artículo correcto | 95 % | 95 % | 93 % |

No hay otros benchmarks (MMLU, HumanEval, GSM8K, etc.) publicados en la información disponible.

## Requisitos de hardware

- El adaptador raíz (LoRA PEFT) se sirve sobre Qwen3-8B. El peso del adaptador es de 0,6 GB; el base Qwen3-8B ocupa del orden de 16 GB en bf16, por lo que la inferencia completa cabe en GPUs consumer de 24 GB (RTX 3090/4090) con el base en bf16 y sin cuantizar.
- En GPUs de menor VRAM (16 GB, por ejemplo RTX 4080/5080) se puede servir con el base cuantizado (aunque el repositorio no publica cuantizaciones propias; habría que cuantizar el base por separado).
- Para la v5 sobre Qwen3.5-9B se requiere presumiblemente un escalón más de VRAM (≈18 GB en bf16); no hay cifras oficiales publicadas.
- Despliegue recomendado: vLLM con `--enable-lora`, `--max-lora-rank 32`, `--lora-modules tributario=...`, y `chat_template_kwargs={"enable_thinking": false}`. Otras opciones: llama.cpp o Ollama con el base Qwen3-8B y adaptador LoRA, si se convierte el adaptador a formato compatible; no obstante, el autor solo documenta vLLM.
- Entrenamiento original: 2× NVIDIA L40S.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base / tamaño | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Tributario-8B | Adaptador LoRA sobre Qwen3-8B (8B) | Heredada del base (no disponible) | Apache 2.0 | Derecho tributario brasileño | HF (mangaba-ai) |
| Mangaba-Tributario v5 | Adaptador LoRA sobre Qwen3.5-9B (9B) | Heredada del base (no disponible) | Apache 2.0 | Derecho tributario brasileño, con fragmentos en entrenamiento | Carpeta `v5/` del mismo repo |
| Qwen3-8B (base) | Transformer decoder-only, 8B | No disponible en la info | Apache 2.0 | Generalista multilingüe | HF (Qwen/Qwen3-8B) |
| Qwen3.5-9B (base v5) | Transformer decoder-only, 9B | No disponible en la info | Apache 2.0 | Generalista multilingüe | HF (Qwen/Qwen3.5-9B) |

En la evaluación oficial, con la misma búsqueda, el adaptador raíz mejora al Qwen3-8B de 38 % a 78 % en respuestas correctas y de 32 % a 75 % en respuestas correctas con artículo exacto. La v5 sobre Qwen3.5-9B eleva el base del 50 % al 78 % en respuestas correctas pero reduce ligeramente la precisión de cita de artículo (95 %→93 %).

## Limitaciones y advertencias

- Sin los fragmentos correctos en la búsqueda, la calidad degrada de forma marcada; el modelo debe tratarse como un componente de un pipeline RAG, no como un asistente general.
- Normas infralegales, jurisprudencia y actos administrativos no están en la base; el corpus cubre únicamente texto vigente del Planalto a fecha 19/10/2026 (EC 132/2023, LC 214/2025, CTN, LC 87/1996, LC 123/2006).
- No sustituye el parecer profesional de un abogado o contador; las respuestas deben revisarse antes de uso en producción.
- Riesgo de alucinación en preguntas ajenas al dominio tributario o cuando la búsqueda no devuelve el artículo pertinente, como muestran los resultados del base sin búsqueda (0 % de respuestas correctas).
- El corpus legislativo se ha congelado a una fecha concreta; cualquier cambio normativo posterior no se refleja.
- Licencia Apache 2.0 sobre el modelo base Qwen3-8B; el propio adaptador se distribuye como Apache 2.0. No obstante, la model card indica que la propiedad intelectual del ajuste y los pesos resultantes corresponde a Mangaba AI, que a la fecha de publicación está en constitución con titularidad a nombre del fundador hasta la apertura del CNPJ.
- La evaluación se ha declarado no verificada (`verified: false` en el model-index) y usa un juez propio del autor (Mangaba Titan 122B), por lo que debe leerse como métricas autoinformadas.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Tributario-8B
- Colección Especialistas sectoriales 8B: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: mangaba-ai/mangaba-especialistas-legislacao (https://huggingface.co/datasets/mangaba-ai/mangaba-especialistas-legislacao)
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://www.mangaba.ia.br
- Búsqueda asociada: bge-m3 y bge-reranker-v2-m3 de BAAI (https://huggingface.co/BAAI/bge-m3 y https://huggingface.co/BAAI/bge-reranker-v2-m3)
