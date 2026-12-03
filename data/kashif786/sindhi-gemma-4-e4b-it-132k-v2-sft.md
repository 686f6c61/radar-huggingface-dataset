# Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft

## Resumen

Sindhi-Gemma-4-E4B-it-132k (v2-SFT) es un modelo de lenguaje de 5.738.630.186 parámetros (5,74B) publicado por el desarrollador independiente Kashif786. Se trata de una adaptación del modelo multimodal `google/gemma-4-E4B-it` de Google, transformado en un modelo exclusivamente de texto mediante la eliminación de los codificadores de visión y audio y la poda de vocabulario. El objetivo es dotar de capacidades de generación de alta calidad en sindhi (escritura perso-árabe de 52 letras), un idioma de bajos recursos, manteniendo al mismo tiempo inglés y urdu.

La innovación principal es la reducción del vocabulario original de 262.144 tokens a 132.608 (131.072 podados más 1.536 subpalabras sindhis añadidas mediante BPE), lo que reduce la fragmentación del sindhi un 24,9% (de 2,238 a 1,681 tokens por palabra) y disminuye la huella de VRAM en BF16 en 4,12 GB (de 14,85 GB a 10,73 GB). El modelo conserva la ventana de contexto de 131.072 tokens del modelo base y está orientado a generación con pureza ortográfica, RAG fundamentado, traducción y tareas clásicas de NLP en sindhi.

El entrenamiento se realizó en dos etapas: un preentrenamiento continuado (CPT) sobre 78,91 millones de tokens de texto sindhi normalizado y un ajuste supervisado (SFT) sobre 6.540 conversaciones de alta pureza. La relevancia actual radica en que ofrece un modelo abierto (licencia Gemma) para un idioma escasamente cubierto, con artefactos complementarios en GGUF para despliegue en CPU y GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Gemma4ForCausalLM`, texto únicamente, podado desde `Gemma4ForConditionalGeneration`) |
| Parametros totales | 5.738.630.186 (5,74B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF `Q8_0`, `Q5_K_M` y `Q4_K_M` en el repo GGUF oficial |
| Idiomas soportados | sindhi (sd), inglés (en), urdu (ur); cobertura preservada de árabe en vocabulario |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 E4B: 42 capas, dimensión oculta de 2.560 y 8 cabezas de atención de consulta con 2 cabezas KV (GQA). El proceso de adaptación elimina los módulos de visión y audio del modelo base y poda el vocabulario de 262.144 a 131.072 tokens conservando la cobertura de inglés, urdu, árabe y sindhi; a continuación se añaden 1.536 subpalabras sindhis de alta frecuencia mediante un tokenizador BPE específico (`Kashif786/gemma-4-132k-sindhi-optimal-tokenizer`), inicializadas por composición de embeddings de subpalabras (`new_token_init_map.json`).

El entrenamiento consta de dos fases. La primera, CPT, emplea 78,91 millones de tokens de texto sindhi normalizado a 52 letras procedentes de los corpus `sindhi-gemma4-nextgen-cpt-corpus` y `Sindhi-Wikipedia-Clean-CPT-2026`. La segunda, SFT, utiliza 6.540 conversaciones sindhis de alta pureza del dataset `sindhi-gemma4-nextgen-sft-v3`, cubriendo RAG fundamentado, abstención ante premisas falsas, seguimiento de instrucciones, resumen, traducción y etiquetado NLP. El coste total de cómputo en H100 fue de 17,94 USD. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de texto en sindhi con pureza ortográfica de 52 letras (100/100 en la prueba OrthoPurity-100, sin fugas de caracteres prohibidos).
- Generación y razonamiento en inglés y urdu, con cobertura de vocabulario preservada para árabe.
- RAG fundamentado (respuestas ancladas a contexto recuperado) con métricas de F1 y recall de palabras clave.
- Abstención ante premisas falsas (false-premise abstention) en escenarios de pregunta-respuesta.
- Seguimiento de instrucciones conversacionales multi-turno.
- Resumen abstracto de texto sindhi.
- Traducción entre sindhi, inglés y urdu.
- Etiquetado y tareas clásicas de NLP (POS, NER u otras tareas de anotación, según los datasets de SFT).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explícita; el modelo cubre RAG de múltiples fragmentos (`MultiChunk-Edge-RAG`).
- Modo thinking, visión o audio: no disponible (el modelo es texto únicamente tras la poda de modalidades).

## Casos de uso

- Atención al cliente en sindhi: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- RAG sobre Wikipedia y corpus sindhis: con un F1 de tokens del 59,25% en WikiRAG-100 y del 69,43% en MultiTask-RAG-QA-80, es adecuado para sistemas de pregunta-respuesta anclados a fuentes recuperadas, incluyendo la abstención cuando el contexto no contiene la respuesta.
- Traducción sindhi-inglés-urdu: útil para organizaciones que necesitan publicar o procesar contenido en sindhi y convertirlo a inglés o urdu, aprovechando la cobertura trilingüe del vocabulario podado.
- Resumen automático de documentos sindhis: aplicable a resúmenes de actas, noticias o artículos, con la advertencia de que las métricas ROUGE-L y ChrF++ son inferiores a las del modelo base (20,89 y 18,28 frente a 23,80 y 26,05), aunque con mayor pureza ortográfica (100/100 frente a 96/100).
- Etiquetado y anotación NLP de corpus sindhis: el SFT incluye tareas de etiquetado, por lo que puede emplearse para preanotar corpus lingüísticos y acelerar la creación de datasets anotados.
- Despliegue en entornos con recursos limitados: la versión GGUF `Q5_K_M` ocupa 4,01 GiB y alcanza 72,6 palabras sindhis por segundo en una L40S, lo que permite servir el modelo en CPU o GPU de consumo para aplicaciones de escritorio o edge.
- Investigación en NLP de bajos recursos: sirve como base para experimentos de poda de vocabulario y extensión de tokenizadores en otros idiomas perso-árabes, dado que el pipeline y los datasets están publicados.

## Benchmarks y rendimiento

Evaluación determinista con decodificación greedy (`temperature=0.0`) en una NVIDIA L40S. Se comparan el modelo base `google/gemma-4-E4B-it` (7,94B) y esta variante (5,74B).

| Benchmark | Métrica | Base E4B (7,94B) | Este modelo (5,74B) | Delta |
|---|---|---|---|---|
| OrthoPurity-100 | Filas puras / fugas prohibidas | 82/100 (26 fugas) | 100/100 (0 fugas) | +18 / -26 |
| WikiRAG-100 | F1 de tokens respondibles | 54,15% | 59,25% | +5,10 |
| MultiTask-RAG-QA-80 | F1 de tokens / recall de palabras clave | 57,50% / 71,25% | 69,43% / 86,25% | +11,93 / +15,00 |
| MultiChunk-Edge-RAG-45 | Tasa de aprobación / filas puras | 100,00% (43/45 puras) | 97,78% (45/45 puras) | -2,22 / +2 puras |
| Instruct-100 | F1 de tokens / filas puras | 44,67% (93/100 puras) | 48,24% (100/100 puras) | +3,57 / +7 puras |
| Summarization-100 | ROUGE-L / ChrF++ / puras | 23,80 / 26,05 (96/100) | 20,89 / 18,28 (100/100) | -2,91 / +4 puras |
| SdQuAD-1860 | F1 de tokens / pureza 52 letras | 22,78% (83,23%) | 26,29% (95,43%) | +3,51 / +12,20 |
| Belebele-900 (sd) | Precisión de comprensión lectora | 65,78% | 65,78% | 0,00 (paridad) |

La model card menciona una suite de 15 benchmarks, pero la información proporcionada se interrumpe en el número 9 (ACL SI...), por lo que el resto de resultados no está disponible. Tampoco se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM en BF16: 10,73 GB de pico, frente a 14,85 GB del modelo base (ahorro de 4,12 GB).
- GGUF `Q5_K_M`: 4,01 GiB, apto para GPU de consumo con 6-8 GB de VRAM y para CPU.
- GGUF `Q4_K_M` y `Q8_0`: disponibles en el repo GGUF oficial; el tamaño de `Q4_K_M` y `Q8_0` no se detalla en la información proporcionada.
- GPU recomendadas: NVIDIA L40S (usada para las evaluaciones), H100 (usada para el entrenamiento). No se especifican requisitos mínimos para A100 o RTX 4090, aunque por tamaño en BF16 (10,73 GB) cabría en una RTX 4090 de 24 GB; en cuantización GGUF cabría en GPUs de 8 GB o menos.
- Despliegue: transformers (formato safetensors del repo principal) y llama.cpp mediante los GGUF oficiales. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Rendimiento: 72,6 palabras sindhis por segundo en L40S con `Q5_K_M`; eficiencia energética de 13,85 J/palabra en BF16 en L40S (frente a 14,44 J/palabra del base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sindhi-Gemma-4-E4B-132k v2-SFT (este) | 5,74B | 131.072 | Sindhi adaptado, texto, vocab podado | Gemma | HF (BF16 y GGUF) |
| google/gemma-4-E4B-it (base) | 7,94B | 131.072 | Multimodal generalista | Gemma | HF |
| Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft | 3,27B | no disponible | Sindhi adaptado, variante compacta | Gemma | HF (BF16 y GGUF) |

No se dispone de datos de benchmarks de la variante E2B ni de otros modelos sindhis comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al modelo base. Frente a este, la variante adaptada mejora en pureza ortográfica, RAG, instrucciones y SdQuAD, pero empeora en resumen (ROUGE-L y ChrF++) y pierde 2,22 puntos de tasa de aprobación en MultiChunk-Edge-RAG.

## Limitaciones y advertencias

- Modelo exclusivamente de texto: la poda elimina visión y audio del modelo base, por lo que no puede procesar imágenes ni audio.
- Riesgo de alucinación: aunque el SFT incluye abstención ante premisas falsas, no hay datos de evaluación específicos de tasa de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada; al entrenarse sobre corpus de Wikipedia y datasets propios, puede heredar sesgos de esas fuentes.
- Cobertura lingüística limitada: el vocabulario podado preserva inglés, urdu, árabe y sindhi, pero degrada o elimina otros idiomas del modelo base.
- Regresión en resumen: las métricas ROUGE-L y ChrF++ caen respecto al base, por lo que no es la mejor opción para tareas de resumen si la fidelidad léxica es prioritaria.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google para modelos Gemma, que imponen restricciones y obligaciones de atribución; conviene revisarlos antes de producción.
- Pureza ortográfica medida en un conjunto propio (OrthoPurity-100); el rendimiento en dominios no cubiertos por el SFT puede diferir.
- El modelo base es `google/gemma-4-E4B-it`, por lo que hereda cualquier limitación de conocimiento y fecha de corte de dicho modelo, no detallada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft
- Versión GGUF: https://huggingface.co/Kashif786/sindhi-gemma-4-E4B-it-132k-v2-sft-GGUF
- Variante compacta E2B (BF16): https://huggingface.co/Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft
- Variante compacta E2B (GGUF): https://huggingface.co/Kashif786/sindhi-gemma-4-E2B-it-132k-v2-sft-GGUF
- Tokenizador sindhi de 132k: https://huggingface.co/Kashif786/gemma-4-132k-sindhi-optimal-tokenizer
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset CPT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-cpt-corpus
- Dataset SFT: https://huggingface.co/datasets/Kashif786/sindhi-gemma4-nextgen-sft-v3
- Corpus Wikipedia sindhi: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-Clean-CPT-2026
- Benchmark RAG multi-fragmento: https://huggingface.co/datasets/Kashif786/Sindhi-MultiChunk-Edge-RAG-45
- Benchmark RAG multitarea: https://huggingface.co/datasets/Kashif786/Sindhi-MultiTask-RAG-QA-80
- Benchmark RAG Wikipedia: https://huggingface.co/datasets/Kashif786/Sindhi-Wikipedia-RAG-Benchmark-100
- Benchmark de instrucciones y pureza: https://huggingface.co/datasets/Kashif786/Sindhi-Instruct-And-Purity-Bench-200
- Benchmark de resumen abstracto: https://huggingface.co/datasets/Kashif786/Sindhi-Abstractive-Summarization-100
