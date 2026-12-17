# agbalu/Jugurtha-2-9B

## Resumen

Jugurtha-2-9B es un modelo de lenguaje causal de tipo transformer desarrollado por el usuario agbalu, especializado en cabilio (taqbaylit, código `kab`, escritura latina) y presentado como un modelo fundacional soberano para una lengua de bajos recursos. Es la segunda generación y una ampliación sustancial de Jugurtha-4B, pasando de 4,2B a 8,95B de parámetros en la torre de texto (9.653.104.368 parámetros totales según los metadatos del Hub). El modelo se distribuye en formato transformers/safetensors con licencia Apache 2.0 y soporta también inglés y francés.

La propuesta principal es ofrecer generación nativa en cabilio con razonamiento encadenado (chain-of-thought) en taqbaylit, además de traducción bidireccional cabilio-inglés/francés y clasificación de temas. Según la model card, supera el 80% de precisión en SIB-200 (80,81% en 7-shot) y alcanza 49,45 chrF++ / 27,86 BLEU en `kab→eng` y 30,80 chrF++ / 7,62 BLEU en `eng→kab` sobre FLORES+, con una brecha ortográfica de 0,00 en escritura bereber latina canónica.

Su relevancia actual radica en que cubre un nicho poco atendido: modelos abiertos con competencia real en una lengua amazigh de bajos recursos, manteniendo además competencia en inglés y francés (BPC de 0,993 y 1,258 en datos reservados, según el autor), lo que evita el olvido catastrófico de conocimiento general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal LM (familia `qwen3_5` según los tags del Hub) |
| Parámetros totales | 9.653.104.368 (metadatos del Hub); 8.953.803.264 en la torre de texto según la model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | cabilio (`kab`, escritura latina), inglés (`en`), francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamaño del repo 19,3 GB |

## Arquitectura y entrenamiento

La model card describe un transformer causal estándar (causal LM), cargable con `transformers` sin necesidad de `trust_remote_code`, en precisión BF16 y con `device_map="auto"`. Los tags del Hub apuntan a la familia de arquitectura `qwen3_5` y a la modalidad `image-text-to-text`, aunque la model card se centra en la torre de texto de 8,95B parámetros y no detalla componentes de visión ni datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible).

La innovación destacada por el autor es la integración de una plantilla de sistema soberana en taqbaylit dentro del tokenizador (identidad, pureza lingüística y barreras anti-alucinación), junto con un modo de razonamiento dual conmutable por petición mediante `enable_thinking`, que produce razonamiento paso a paso en cabilio dentro de etiquetas think. También se reporta una brecha ortográfica de 0,0000 entre texto normalizado y bruto, es decir, generación nativa en escritura bereber latina canónica (`ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ`) sin deriva fonémica.

## Capacidades

- Generación de texto conversacional en cabilio, inglés y francés.
- Razonamiento paso a paso en taqbaylit mediante modo thinking conmutable (`enable_thinking`).
- Traducción bidireccional cabilio ↔ inglés y, según el uso previsto declarado, también con francés.
- Clasificación de temas en cabilio (evaluada en SIB-200).
- Comprensión lectora, respuesta a preguntas y resumen en cabilio.
- Explicaciones culturales y asistencia conversacional multi-turno.
- Retención multilingüe de conocimiento general en inglés y francés (BPC bajo en datos reservados según el autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo thinking cubre razonamiento interno.
- Capacidades de visión o audio: no disponible (el tag `image-text-to-text` aparece en el Hub, pero la model card no las describe).

## Casos de uso

- Traducción cabilio-inglés en producción editorial: el modelo alcanza 49,45 chrF++ / 27,86 BLEU en FLORES+ `kab→eng`, adecuado para borradores de traducción de contenidos culturales o administrativos que luego revisa un hablante nativo.
- Traducción inglés-cabilio asistida: con 30,80 chrF++ / 7,62 BLEU en `eng→kab`, sirve como primera pasada para localización de materiales educativos o señalética, con revisión humana obligatoria por el BLEU moderado.
- Clasificación temática de noticias en cabilio: con 80,81% de precisión en SIB-200 (7-shot) sobre 7 categorías, puede integrarse en pipelines de etiquetado y moderación de contenido en medios en taqbaylit.
- Asistente conversacional en cabilio: la plantilla de sistema soberana integrada en el tokenizador permite desplegar un chatbot con identidad lingüística consistente y barreras anti-alucinación sin ingeniería de prompts adicional.
- Tutoría y explicaciones culturales: el modo thinking en taqbaylit facilita respuestas razonadas paso a paso para consultas educativas sobre lengua y cultura amazigh.
- Resumen y comprensión lectora de documentos en cabilio: útil para resumir artículos o transcripciones en una lengua con pocos recursos herramientas NLP.
- Investigación en NLP de bajos recursos: como modelo abierto Apache 2.0 con benchmarks publicados (SIB-200, FLORES+), sirve de base para fine-tuning y evaluación comparativa en lenguas bereberes.
- Preservación lingüística digital: generación de texto ortográficamente canónico (brecha ortográfica 0,00) para corpus y materiales de referencia en escritura bereber latina.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark / tarea | Métrica | Jugurtha-4B (gen 1) | Jugurtha-2-9B (gen 2) | Ganancia |
|---|---|---:|---:|---|
| SIB-200 (`kab_Latn`, 7-shot) | Accuracy (azar 14,29%) | 73,74% | 80,81% | +7,07% |
| FLORES+ `kab → eng` | chrF++ / BLEU (5-shot) | 46,17 / 23,79 | 49,45 / 27,86 | +3,28 chrF++ / +4,07 BLEU |
| FLORES+ `eng → kab` | chrF++ / BLEU (5-shot) | 28,77 / 6,73 | 30,80 / 7,62 | +2,03 chrF++ / +0,89 BLEU |
| FLORES+ brecha ortográfica | chrF++ (normalizado − bruto) | 0,00 | 0,0000 | Escritura bereber latina canónica nativa |
| Torre de texto | Parámetros entrenables | 4.205.751.296 | 8.953.803.264 | +112,9% |
| Cabilio reservado | Bits por carácter (2.000 docs) | 1,578 | 1,587 | Perplejidad 9,38 en 240k caracteres |
| Inglés reservado | Bits por carácter (832 docs) | — | 0,993 | Perplejidad 17,99 |
| Francés reservado | Bits por carácter (2.691 docs) | — | 1,258 | Perplejidad 24,76 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks generales de razonamiento o código.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18-20 GB solo para pesos (9,65B parámetros × 2 bytes), más overhead de activaciones y caché KV; el repo ocupa 19,3 GB.
- En cuantización de 8 bits: alrededor de 10-11 GB de VRAM; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamaño de parámetros; el autor no publica cuantizaciones GGUF).
- GPU recomendadas: A100 40GB/80GB o H100 para BF16 con contexto amplio; RTX 4090 (24 GB) puede ejecutar BF16 con `device_map="auto"` en contextos moderados.
- GPU de consumo: cabe en RTX 3090/4090 en BF16 ajustando el contexto; en tarjetas de 8-12 GB requeriría cuantización de 4-8 bits no publicada por el autor.
- Opciones de despliegue: `transformers` con PyTorch en BF16 y `device_map="auto"` (soporte oficial); vLLM, llama.cpp, Ollama o TGI: no confirmado en la información disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con inference endpoints del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento en cabilio |
|---|---|---|---|---|---|
| Jugurtha-2-9B | 9,65B totales (8,95B torre de texto) | no disponible | kab, en, fr | Apache 2.0 | SIB-200 80,81%; FLORES+ kab→eng 27,86 BLEU |
| Jugurtha-4B | 4,2B | no disponible | kab, en, fr | no disponible en la información | SIB-200 73,74%; FLORES+ kab→eng 23,79 BLEU |
| Modelos multilingües generalistas (p. ej. familia Qwen/Llama) | variable | variable | decenas de idiomas | variable | Sin cobertura específica de cabilio documentada en esta ficha |

La comparativa se limita a la generación anterior del mismo autor, ya que no se dispone de datos de otros modelos abiertos con evaluación publicada en cabilio en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse con cautela hasta su reproducción independiente.
- El BLEU de `eng→kab` (7,62) es bajo en términos absolutos: la generación en dirección inglés-cabilio requiere revisión humana en producción.
- La model card declara que el modelo no es adecuado para diagnóstico médico, orientación farmacológica ni asesoramiento legal vinculante.
- Riesgo de alucinación: aunque el autor menciona barreras anti-alucinación en la plantilla de sistema, no se publican tasas de alucinación medidas.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con documentos largos sin pruebas previas.
- Cobertura lingüística limitada a tres idiomas (kab, en, fr); el rendimiento fuera de ellos no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El tag `image-text-to-text` del Hub sugiere componentes multimodales no documentados en la model card; conviene verificar antes de asumir capacidades de visión.
- El tamaño del repo (19,3 GB) y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware de consumo sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Jugurtha-2-9B
- Generación anterior: https://huggingface.co/agbalu/Jugurtha-4B
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
