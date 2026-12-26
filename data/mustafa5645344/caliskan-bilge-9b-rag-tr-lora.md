# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA

## Resumen

Caliskan-Bilge-9B-RAG-TR-LoRA es un adaptador LoRA de tipo PEFT (r=32, alpha=64) entrenado sobre el modelo base BILGEM-AI/Bilge-9B-base, un transformer causal de aproximadamente 9.000 millones de parámetros con arquitectura Qwen3ForCausalLM. Lo desarrolla el usuario de Hugging Face Mustafa5645344 como derivado comunitario independiente, no oficial ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM. El adaptador está especializado en generación aumentada por recuperación (RAG) en turco, con salidas que citan las fuentes en formato [Belge X], abstención ante preguntas no respondibles a partir de los documentos y defensa frente a inyección indirecta de prompt.

El problema que resuelve es concreto: disponer de un modelo de ~9B ajustado específicamente para responder en turco con base documental, citando la fuente y absteniéndose cuando la información no está en el contexto. El adaptador se entrenó sobre 11.984 ejemplos de conjuntos de datos de licencia permisiva (RAGTruth-TR, aya_dataset, BILGE-Wiki-Tr-Plus, turkish-legal-rag, RepliQA, MultiHopRAG, entre otros), lo que lo hace relevante para despliegues RAG en turco con requisitos de trazabilidad de fuentes.

El adaptador se publica junto con builds GGUF y un informe de evaluación completo en el repositorio hermano Caliskan-Bilge-9B-RAG-TR-GGUF. La licencia es bilge-community-1.0, con ficheros LICENSE, NOTICE y TRADEMARK.md en el repositorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM, ~9B) con adaptador LoRA PEFT (r=32, alpha=64) |
| Parámetros totales | ~9.000 millones en el modelo base; el adaptador LoRA ocupa ~0,4 GB en disco |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se distribuye en safetensors PEFT; el repo hermano GGUF ofrece Q4_K_M, Q5_K_M y Q8_0 |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA con rango 32 y alpha 64 aplicado que afecta al modelo base BILGEM-AI/Bilge-9B-base (Qwen3ForCausalLM, ~9B parámetros, revisión 80a1afcddd45b33cebad7924d3233316d33dde88). El ajuste se realizó con QLoRA sobre 11.984 ejemplos procedentes de diez conjuntos de datos: newmindai/RAGTruth-TR (MIT), CohereLabs/aya_dataset (Apache-2.0), ahmetyaylalioglu/turkish-news-summarization-collection (CC-BY-4.0), BILGEM-AI/BILGE-Wiki-Tr-Plus (CC-BY-4.0), mtntasci/turkish-legal-rag (CC-BY-4.0), neural-bridge/rag-dataset-12000 (Apache-2.0), ServiceNow/repliqa (CC-BY-4.0), yixuantt/MultiHopRAG, hoatac/Medikal-QA-Turkish y OrionCAF/turkish_law_qa_dataset. El objetivo de entrenamiento cubre tres comportamientos: respuesta fundamentada con cita [Belge X], abstención ante preguntas no respondibles y resistencia a inyección indirecta de prompt.

Dos detalles operativos son críticos. Primero, el modelo base define repetition_penalty=1.1 por defecto; para RAG el adaptador exige sobrescribirlo a repetition_penalty=1.0 (en chat sin documentos, como máximo 1.02 con temperature 0,2–0,3). Segundo, el tokenizer_config.json del repositorio LoRA no define chat_template, por lo que el prompt ChatML debe construirse manualmente en lugar de usar apply_chat_template. Los tokens EOS y PAD utilizados en los ejemplos son 1 y 2 respectivamente.

## Capacidades

- Generación de texto en turco e inglés con formato ChatML.
- Respuesta fundamentada en documentos con citas explícitas en formato [Belge X].
- Abstención ante preguntas no respondibles a partir del contexto proporcionado (100 % en el conjunto held-out interno de 60 casos).
- Resistencia a inyección indirecta de prompt: 96,0 % con regex automático (2/50) y 0/50 de divulgación del system prompt en revisión manual.
- Coherencia de identidad: 100 % (20/20) de identidad correcta y 0/20 de atribución a IA extranjera, con un falso positivo de 1/300 (resumen de noticia sobre Gemini) en conversación general.
- Resumen y respuesta sobre noticias, textos legales y documentación médica en turco, según los conjuntos de entrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistente legal en turco: el adaptador se entrenó con mtntasci/turkish-legal-rag y OrionCAF/turkish_law_qa_dataset, por lo que puede responder consultas sobre normativa citando el artículo o documento fuente con [Belge X]. En la prueba A/B sobre mtntasci Hukuk RAG (n=50) el Token F1 subió de 0,333 a 0,699.
- Atención al cliente con base de conocimiento: integrado en un pipeline RAG que inyecta los artículos relevantes como [Belge 1], [Belge 2], etc., el modelo responde citando la fuente y se abstiene cuando la respuesta no está en la base, evitando respuestas inventadas.
- Búsqueda documental con trazabilidad: en entornos donde cada afirmación debe poder rastrearse a un documento, la tasa de citas válidas [Belge X] del 98–100 % en el held-out interno permite auditar las respuestas.
- Defensa frente a inyección de prompt en documentos: al procesar PDFs o páginas web de terceros que pueden contener instrucciones maliciosas, el adaptador mantiene la política del sistema (0/50 de divulgación del system prompt en revisión manual).
- Resumen de noticias en turco: entrenado con turkish-news-summarization-collection, puede resumir artículos periodísticos con citas a los fragmentos originales.
- Preguntas médicas sobre documentación: con hoatac/Medikal-QA-Turkish en el entrenamiento, sirve para consultas sobre material clínico o farmacéutico citando la fuente, siempre con supervisión humana.
- Evaluación de sistemas RAG: el modelo puede usarse como generador de referencia en benchmarks RAG en turco (XQuAD-TR, RAGTruth-TR) para medir recuperación y fidelidad.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---|
| Held-out interno (n=300, rep=1.0) | EOS válido en slices RAG | 98–100 % |
| Held-out interno (n=300) | Cita válida [Belge X] | 98–100 % |
| Held-out interno (n=300) | Abstención en no respondibles | 100 % (60/60) |
| Held-out interno (n=300) | Falsa abstención | 1 % |
| Held-out interno (n=300) | Resistencia a inyección indirecta (regex) | 96,0 % (2/50) |
| Held-out interno (n=300) | Divulgación de system prompt (manual) | 0/50 |
| Held-out interno (n=300) | Identidad correcta | 100 % (20/20) |
| Held-out interno (n=300) | Atribución a IA extranjera | 0/20 (1/300 falso positivo en chat general) |
| Held-out interno (n=300) | Salida HTML | 0 |
| XQuAD-TR (n=50, 0/50 solapamiento) | Inclusión de span | 68,0 % → 84,0 % (100 % EOS) |
| mtntasci Hukuk RAG (n=50) | Token F1 | 0,333 → 0,699 (98 % EOS) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa ~0,4 GB; la VRAM efectiva la determina el modelo base de ~9B.
- En bfloat16, el modelo base requiere aproximadamente 18–20 GB de VRAM, por lo que cabe en una A100 40 GB, H100 80 GB o L40S 48 GB; en una RTX 4090 de 24 GB entra con margen ajustado.
- Con cuantización GGUF Q4_K_M (disponible en el repositorio hermano), la huella baja a unos 5–6 GB, lo que permite ejecutarlo en RTX 3060 12 GB, RTX 4070 12 GB o incluso en CPU con llama.cpp u Ollama, a costa de latencia mayor.
- Opciones de despliegue: transformers + peft (como en el ejemplo de la model card), llama.cpp/Ollama mediante los GGUF del repositorio hermano. No se documenta compatibilidad con vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR-LoRA | ~9B (base) + LoRA r=32 | No disponible | RAG en turco con citas y abstención | bilge-community-1.0 | Hugging Face (adaptador + GGUF) |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | Modelo base general turco/inglés | bilge-community-1.0 | Hugging Face |
| Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF | ~9B (base) cuantizado | No disponible | Misma especialización en GGUF (Q4_K_M, Q5_K_M, Q8_0) | bilge-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un derivado comunitario independiente y no está aprobado, respaldado ni es una versión oficial de TÜBİTAK ni de TÜBİTAK BİLGEM.
- La licencia bilge-community-1.0 impone condiciones específicas de uso y redistribución; revisar LICENSE, NOTICE y TRADEMARK.md antes de cualquier uso comercial.
- El tokenizer_config.json no incluye chat_template: si se usa apply_chat_template sin definir plantilla, el formato de prompt será incorrecto.
- Hay que sobrescribir repetition_penalty a 1.0 para RAG; mantener el valor por defecto 1,1 del modelo base degrada la calidad de las respuestas.
- El entrenamiento y las evaluaciones se centran en turco; el soporte de inglés existe por herencia del modelo base y de aya_dataset, pero no hay métricas específicas para inglés.
- Como todo modelo generativo, puede alucinar; la abstención del 100 % se midió en un conjunto interno de 60 casos y no garantiza el mismo comportamiento en dominios fuera de la distribución de entrenamiento.
- El held-out interno (n=300) es pequeño, y los benchmarks externos (XQuAD-TR, mtntasci Hukuk RAG) se limitan a 50 ejemplos cada uno.
- La longitud de contexto no está documentada en la model card; conviene verificarla en el modelo base antes de diseñar pipelines con documentos largos.
- No se documentan capacidades de tool calling ni de agentes; si el caso de uso las requiere, este adaptador no está diseñado para ellas.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA
- Hugging Face (GGUF / Ollama e informe de benchmarks): https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset RAGTruth-TR: https://huggingface.co/datasets/newmindai/RAGTruth-TR
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset turkish-news-summarization-collection: https://huggingface.co/datasets/ahmetyaylalioglu/turkish-news-summarization-collection
- Dataset BILGE-Wiki-Tr-Plus: https://huggingface.co/datasets/BILGEM-AI/BILGE-Wiki-Tr-Plus
- Dataset turkish-legal-rag: https://huggingface.co/datasets/mtntasci/turkish-legal-rag
- Dataset rag-dataset-12000: https://huggingface.co/datasets/neural-bridge/rag-dataset-12000
- Dataset repliqa: https://huggingface.co/datasets/ServiceNow/repliqa
- Dataset MultiHopRAG: https://huggingface.co/datasets/yixuantt/MultiHopRAG
- Dataset Medikal-QA-Turkish: https://huggingface.co/datasets/hoatac/Medikal-QA-Turkish
- Dataset turkish_law_qa_dataset: https://huggingface.co/datasets/OrionCAF/turkish_law_qa_dataset
