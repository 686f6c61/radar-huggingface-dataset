# BH-Language-AI/bs-chat-2.4b-rag-v3

## Resumen

`bs-chat-2.4b-rag-v3` es un modelo de lenguaje de 2,41 mil millones de parámetros desarrollado por BH-Language-AI, entrenado desde cero para las lenguas bosnia, croata y serbia (BCS). Se especializa como lector extractivo para sistemas de generación aumentada por recuperación (RAG): responde únicamente a partir del texto proporcionado, adjunta la cita exacta del fragmento utilizado y se abstiene explícitamente cuando la respuesta no está en el contexto suministrado.

El modelo parte de la serie `bs-chat-2.4b-v1` y se ha ajustado con supervisión (SFT) sobre 29.000 filas del conjunto DocQA-BHS, construido a partir de fragmentos de Wikipedia en bosnio y croata. La arquitectura es un transformer denso de 34 capas con dimensión oculta 2304 y una ventana de contexto de 1024 tokens, con tokenizador propio `bs-65k` de vocabulario 65.536.

Su relevancia radica en que cubre un nicho poco atendido —RAG fiable en lenguas BCS— con comportamiento de citación y abstención entrenado explícitamente, algo poco común en modelos pequeños. Publica resultados internos en DocQA-BHS (76,5 % de acierto conjunto en dev200 y 81,6 % en sealed250) y se distribuye bajo licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (clase personalizada `BsLlmForCausalLM`), 34 capas, dimensión oculta 2304 |
| Parametros totales | 2.316.987.648 (2,41B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (bf16), con código personalizado `modeling_bs.py` / `modeling_bs_llm.py` |
| Vocabulario | 65.536 (tokenizador `bs-65k`) |
| Tamaño del repositorio | 4,6 GB |
| Modelo base | BH-Language-AI/bs-chat-2.4b-v1 |

## Arquitectura y entrenamiento

El modelo es un transformer denso entrenado desde cero para BCS, con 34 capas, dimensión oculta 2304 y ventana de contexto de 1024 tokens. Se inicializa a partir de la serie SFT `bs-chat-2.4b` (`sft_chat_2p4b_v2/final.pt`), que hereda la arquitectura de `bs-chat-2.4b-v1`. El tokenizador es propio (`bs-65k`, vocabulario de 65.536 entradas) y el código de modelado se distribuye con el repositorio mediante `trust_remote_code`.

El ajuste específico para RAG se realizó sobre 29.000 filas: 20.000 ejemplos respondibles (pregunta, respuesta literal y cita del fragmento), 5.000 no respondibles con la cadena de abstención `Nema odgovora u tekstu.` y 4.000 de replay conversacional con anclaje (`chat_v21_balans`). El corpus fuente son 570.950 fragmentos limpios de Wikipedia en bosnio y croata bajo CC-BY-SA-4.0; las respuestas son subcadenas literales del texto suministrado. El entrenamiento consistió en 1.200 pasos con batch 2 × acumulación 2 × 8 GCD, secuencia de 1024, LR 3e-5 con programación WSD (warmup 50), precisión bf16 y supervisión del token EOS como objetivo (añadida respecto a la versión v1). Se ejecutó en LUMI MI250X (8 GCD por nodo, solo particiones GPU) con PyTorch/FSDP/PEFT. No se incluyó DPO: según el autor, no mejoró la abstención (67,5 % en dev) y no se publicó.

## Capacidades

- Generación de texto extractiva en bosnio, croata y serbio.
- Respuesta anclada a un fragmento de contexto: devuelve la frase literal de la respuesta seguida de la cita `[<chunk_id>]`.
- Abstención explícita cuando la respuesta no está en el texto: emite exactamente `Nema odgovora u tekstu.` sin cita.
- Formato de prompt fijo con instrucciones en serbocroata (rol `Korisnik`, cabecera `ID`, `Pitanje`, `Tekst` y rol `Asistent`).
- Citación exacta del identificador de fragmento proporcionado en la cabecera.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), visión, audio ni capacidades multimodales.
- No está diseñado para chat general ni para conocimiento cerrado (closed-book).

## Casos de uso

- Atención al cliente sobre base documental propia: el modelo responde preguntas frecuentes extrayendo la frase literal del fragmento recuperado y adjuntando `[chunk_id]`, lo que permite auditar cada respuesta contra la fuente. Es adecuado porque su comportamiento de citación está entrenado y verificado (96,0 % en sealed250).
- Búsqueda documental con trazabilidad en administraciones públicas de Bosnia, Croacia o Serbia: integrado detrás de un recuperador híbrido (BM25 + embeddings) y un verificador determinista de citas, ofrece respuestas con referencia exacta al párrafo, requisito habitual en entornos regulados.
- Asistente de consulta sobre normativa o documentación interna: con fragmentos de hasta ~650 tokens y 1–3 chunks recuperados por consulta, el modelo extrae la cláusula relevante y la cita; la ventana de 1024 tokens obliga a trocear documentos en unidades pequeñas.
- Verificación de afirmaciones (fact-checking) contra un corpus controlado: el modelo sirve como lector que confirma o rechaza si una afirmación aparece en el texto suministrado, con abstención explícita cuando no hay evidencia.
- Pipeline de QA sobre Wikipedia BCS: dado que el corpus de entrenamiento son fragmentos de Wikipedia en bosnio y croata, el modelo encaja de forma natural como lector en un sistema de preguntas y respuestas sobre esa enciclopedia.
- Filtro de alucinaciones en cadenas RAG existentes: colocado como segunda etapa tras un recuperador, el modelo sustituye a un LLM general para tareas de extracción literal, reduciendo el riesgo de respuestas inventadas gracias a su política de abstención entrenada.
- Evaluación de recuperadores: al devolver la cita `[chunk_id]` y abstenerse cuando el fragmento no contiene la respuesta, puede usarse para medir la precisión del recuperador en un conjunto de consultas BCS.

## Benchmarks y rendimiento

Resultados publicados por el autor en DocQA-BHS (benchmark interno, no de terceros). Decodificación greedy, `max_new=128`. La métrica conjunta exige que la respuesta aparezca en la salida y que `[chunk_id]` sea exacto en ítems respondibles; en no respondibles exige `Nema odgovora u tekstu.` sin `[ID]`.

| Conjunto | Ítems | Conjunto respuesta+cita % | Respuesta ok | Cita ok | Abstención ok (no respondibles) |
|---|---:|---:|---:|---:|---:|
| dev200 | 200 (120 resp. + 80 no resp.) | 76,5 % (101/101/120) | 101/120 | 120/120 (100 %) | 52/80 (65,0 %) |
| sealed250 | 250 (150 resp. + 100 no resp.) | 81,6 % (113/114/144) | 114/150 | 144/150 (96,0 %) | 91/100 (91,0 %) |

Referencias comparativas del propio autor:

| Modelo | dev conjunto % | sealed conjunto % | Abstención sealed |
|---|---:|---:|---:|
| bs-chat-2.4b base (antes de SFT RAG) | no disponible | 0,4 % | 1/100 |
| bs-chat-2.4b-rag-v1 | 67,0 % | 81,2 % | 85/100 |
| bs-chat-2.4b-rag-v3 | 76,5 % | 81,6 % | 91/100 |

No se han publicado resultados de benchmarks de terceros (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,6–5 GB para los pesos (2,41B × 2 bytes) más overhead de activaciones y KV cache; en torno a 6–8 GB en la práctica con `device_map="auto"`.
- En cuantización de 8 bits: ~2,5–3 GB de pesos; en 4 bits: ~1,5–2 GB, más overhead.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090). En entornos de servidor, A100, H100, L40S o MI250X son sobradas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16/fp16 y en tarjetas de 6 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado por el autor); al ser un transformer denso estándar con código personalizado, la integración con vLLM, TGI, llama.cpp u Ollama no está documentada y requeriría portar el código de modelado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks de terceros ni comparativas publicadas frente a otros modelos en la información disponible. A continuación se comparan características estructurales con alternativas de tamaño y propósito cercanos.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---:|---:|---|---|---|
| bs-chat-2.4b-rag-v3 | 2,41B | 1024 | bs, hr, sr | CC-BY-SA-4.0 | RAG extractivo con cita y abstención |
| bs-chat-2.4b-rag-v1 | 2,41B | 1024 | bs, hr, sr | CC-BY-SA-4.0 | Versión anterior, sin supervisión de EOS |
| bs-chat-2.4b-v1 | 2,41B | 1024 | bs, hr, sr | no disponible en la información | Chat general BCS, sin especialización RAG |
| Modelos multilingües generales de ~2–3B (p. ej. familia Qwen o Llama) | ~2–3B | 4096–32768 | decenas de idiomas | variables | Chat general; cobertura BCS desigual y sin citación entrenada |

La ventaja diferencial de `bs-chat-2.4b-rag-v3` es el comportamiento de citación y abstención entrenado específicamente para BCS; su desventaja principal frente a modelos generales de tamaño similar es la ventana de contexto de 1024 tokens y la ausencia de capacidades de chat general o razonamiento multi-paso.

## Limitaciones y advertencias

- Modelo estrictamente extractivo: las respuestas son subcadenas literales del texto suministrado; no sintetiza ni realiza razonamiento multi-paso.
- Límite de un fragmento y 1024 tokens: requiere un recuperador externo (por ejemplo Qdrant o BM25 híbrido) y troceado pequeño-a-grande; el modelo nunca ve el resto del corpus.
- Abstención no calibrada: las abstenciones falsas en ítems respondibles de dev fueron del 31 % (52/80 en no respondibles, 101/120 en respondibles), mientras que en sealed la abstención alcanzó el 91 %; conviene colocar un verificador determinista de puntuación de rerank o de cita antes y después del modelo.
- Sin chat general ni conocimiento cerrado: fuera de alcance; para esas tareas debe usarse un modelo de chat general.
- Benchmark interno: DocQA-BHS es del propio autor, no una clasificación de terceros; sealed250 (n=250) tiene una incertidumbre de aproximadamente ±5 puntos porcentuales y sesgo de selección.
- Licencia CC-BY-SA-4.0: share-alike y atribución obligatorias; el corpus de Wikipedia en bosnio y croata también es CC-BY-SA-4.0 y debe atribuirse a sus contribuyentes.
- Requiere `trust_remote_code=True` por el código de modelado personalizado (`modeling_bs.py`, `modeling_bs_llm.py`), lo que implica ejecutar código del repositorio.
- Riesgo de alucinación reducido por diseño en tareas de extracción, pero no eliminado: el verificador de citas es recomendable en producción.
- Cobertura lingüística limitada a bs, hr y sr; no se ha evaluado en otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-rag-v3
- Modelo base: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-v1
- Versión anterior: https://huggingface.co/BH-Language-AI/bs-chat-2.4b-rag-v1
- Evidencias de evaluación en el repositorio: `eval/eval_docqa_2p4b_rag_v3_dev.json` y `eval/eval_docqa_2p4b_rag_v3_sealed.json`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
