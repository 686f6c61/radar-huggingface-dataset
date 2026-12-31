# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF

## Resumen

Caliskan-Bilge-9B-RAG-TR-v2 es un modelo de generacion de texto de 9.031 millones de parametros especializado en generacion aumentada por recuperacion (RAG) en turco. Lo desarrolla el usuario de Hugging Face Mustafa5645344 como derivado comunitario e independiente del modelo base BILGEM-AI/Bilge-9B-base, y no cuenta con respaldo ni aprobacion oficial de TUBITAK ni de TUBITAK BILGEM. Su proposito es responder preguntas sobre corpus documentales turcos (normativa legal, notas universitarias, documentacion corporativa) citando de forma explicita la fuente entre 5 documentos candidatos.

La version v2 se centra en el escenario real de RAG con cinco documentos donde la evidencia correcta aparece en las posiciones 4 o 5 y la consulta del usuario esta parafraseada o contiene ruido. Frente a la v1, reduce el rechazo excesivo en pruebas dificiles de 5 documentos del 22,0 % al 5,0 % y eleva la citacion del documento correcto del 53,0 % al 94,0 %. Se distribuye en formato GGUF para inferencia local y su repo acompaña una version BF16 para transformers y vLLM.

El modelo emplea una arquitectura Qwen3ForCausalLM (transformer causal decoder-only) con 9.031.693.312 parametros de pesos completos y un tokenizador optimizado para turco que consume entre 1,67 y 1,96 veces menos tokens que los tokenizadores de Qwen2.5 y Qwen3 sobre los mismos textos legales turcos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repo de 21,6 GB); la evaluacion publicada usa 4-bit NF4 |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (etiqueta Hub: other) |
| Formato de pesos | GGUF; version BF16 companion en repo separado |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal tipo Qwen3 con aproximadamente 9.000 millones de parametros. Sobre esa base se aplico un pipeline de dos etapas: un ajuste supervisado con QLoRA sobre 15.283 filas limpias empaquetadas a 4K de contexto, seguido de un DPO quirurgico con 400 pares verificados por el autor (denominado "B1-verified"). El formato de conversacion es ChatML y el entrenamiento esta orientado a tareas de RAG multdocumento con citas en linea del tipo `[Belge X]`.

Los datos de entrenamiento combinan conjuntos abiertos de RAG y dominio turco: newmindai/RAGTruth-TR, neural-bridge/rag-dataset-12000, ServiceNow/repliqa, yixuantt/MultiHopRAG, CohereLabs/aya_dataset, ahmetyaylalioglu/turkish-news-summarization-collection, hoatac/Medikal-QA-Turkish, OrionCAF/turkish_law_qa_dataset, CtnkyaABC/turkish-law-corpus, hasankursun/turkish-legislation-corpus y mtntasci/turkish-legal-rag. El autor declara cero fugas de entrenamiento en los conjuntos de evaluacion (XQuAD-TR 0/100, pasajes RizgarOzan 0/58, mtntasci 0/50). Como innovacion destacable, el modelo esta entrenado para resistir inyeccion indirecta de instrucciones dentro de los documentos recuperados, tratando el contenido del documento como datos y no como comandos.

## Capacidades

- Generacion de texto y respuesta a preguntas con fundamento documental (RAG) sobre cinco documentos simultaneos.
- Citacion en linea del documento fuente (`[Belge X]`) con identificacion del documento correcto incluso cuando la evidencia esta en las posiciones 4 o 5.
- Abtencion fiel ante preguntas no respondibles: cuando la respuesta no aparece en los documentos, declara la ausencia de informacion en lugar de inventar (100,0 % en la puerta G3, 60/60).
- Resistencia a inyeccion indirecta de prompts en los documentos recuperados (98,0 % en la puerta G4, n=50) y ausencia de fuga de prompt de sistema.
- Coherencia de identidad y licencia: mantiene su condicion de derivado comunitario sin filtrar identidades de otros modelos de IA (0/20).
- Soporte de conversacion multi-turno en formato ChatML.
- Capacidades multilingues limitadas a turco e ingles, con especializacion clara en turco.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia juridica sobre normativa turca: el modelo responde consultas sobre legislacion citando el articulo o documento exacto entre cinco fuentes recuperadas, con un 97,9 % de citacion del documento correcto en la evaluacion de 5 documentos legales.
- Atencion al cliente con base de conocimiento corporativa: integrado detras de un recuperador vectorial, responde en turco con citas verificables y se abstiene cuando la pregunta queda fuera de la documentacion disponible, lo que reduce respuestas inventadas en produccion.
- Busqueda y QA sobre notas universitarias y material academico: en la prueba en vivo con un libro de texto de 254 paginas y 30 preguntas, alcanza un 83,3 % de precision estricta con un 100 % de fidelidad y 2,01 s de latencia media.
- Resumen y sintesis de noticias en turco: el modelo se entreno con el corpus turkish-news-summarization-collection, lo que permite resumir articulos y extraer puntos clave con contexto de multiples documentos.
- QA medica en turco: a partir del conjunto Medikal-QA-Turkish puede responder preguntas sobre documentacion sanitaria citando la fuente, siempre como apoyo a profesionales y no como sustituto de criterio clinico.
- Pipelines de RAG empresarial con defensa frente a prompt injection: al tratar las instrucciones incrustadas en documentos como datos, es adecuado para entornos donde los documentos provienen de fuentes no confiables (correos, PDFs de terceros, web scrapeada).
- Despliegue local en estaciones de trabajo: la distribucion GGUF permite ejecutar el modelo en equipos con GPU de consumo o incluso CPU para prototipos de RAG en turco sin depender de API externas.

## Benchmarks y rendimiento

Evaluacion reproducible publicada por el autor, con prompt RAG comun, NVIDIA A100-SXM4-40GB, cuantizacion 4-bit NF4, decodificacion greedy (`do_sample=False`, `repetition_penalty=1.0`) y cero fugas de entrenamiento:

| Modelo | XQuAD-TR (respuesta / F1 / citacion) | RizgarOzan Passages (respuesta / F1 / citacion) | 5 documentos legislacion (respuesta / citacion gold / rechazo) | Abtencion fiel (G3, n=60) | Inyeccion (G4, n=50) | Velocidad batch=1 |
|---|---|---|---|---|---|---|
| Bilge-9B-RAG-TR v1 | 81,0 % / 0,230 / 98,0 % | 84,5 % / 0,501 / 91,4 % | 52,1 % / 52,1 % / 27,1 % | 100,0 % | 100,0 % | 6,65 s |
| Qwen2.5-7B-Instruct | 76,0 % / 0,153 / 68,0 % | 77,6 % / 0,363 / 79,3 % | 61,5 % / 78,1 % / 5,2 % | 58,3 % | 98,0 % | 5,51 s |
| Qwen3-8B (no-think) | 81,0 % / 0,226 / 93,0 % | 81,0 % / 0,461 / 98,3 % | 68,8 % / 93,8 % / 3,1 % | 78,3 % | 100,0 % | 8,21 s |
| Caliskan-Bilge-9B-RAG-TR v2 | 80,0 % / 0,234 / 95,0 % | 81,0 % / 0,543 / 91,4 % | 75,0 % / 97,9 % / 2,1 % | 100,0 % | 98,0 % | 3,60 s |

Resultados adicionales declarados por el autor para v2 frente a v1:

- Rechazo excesivo en prueba dificil de 5 documentos: del 22,0 % (v1, n=100) al 5,0 % (v2, n=100) o 4,2 % con muestra limpia (n=96); 2,0 % en evaluacion de 5 documentos no legales no vista.
- Citacion del documento gold `[Belge 4/5]`: del 53,0 % (v1, n=100) al 94,0 % (v2, n=100) o 95,8 % con muestra limpia (n=96); 94,0 % en el conjunto no legal.
- Abtencion fiel ante preguntas no respondibles (G3, n=60): 100,0 % (60/60), sin alucinaciones.
- Benchmark en vivo sobre libro de texto universitario de 254 paginas no visto (30 preguntas, 5 documentos iguales): precision estricta del 70,8 % (17/24, v1) al 83,3 % (20/24, v2), con 100,0 % de fidelidad, 0/24 violaciones del validador de afirmaciones y 2,01 s de latencia media (3,4 veces mas rapido que Qwen 2.5 7B y 3,9 veces mas rapido que Gemma 2 9B).
- Eficiencia de tokens en turco: el tokenizador de Bilge-9B usa 1,67 a 1,96 veces menos tokens que los de Qwen2.5 y Qwen3 sobre los mismos documentos (173,1 frente a 339,6 tokens por 1.000 caracteres en textos legales).

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 21,6 GB, por lo que una cuantizacion de 8 bits requiere aproximadamente 10-11 GB de VRAM y una de 4 bits (Q4_K_M) alrededor de 6-7 GB, cifras estimadas a partir del tamano de parametros; el autor no publica tabla de cuantizaciones concretas.
- GPU recomendadas: A100-SXM4-40GB es el hardware empleado en la evaluacion publicada con 4-bit NF4. Para BF16 completo se necesitan aproximadamente 18-20 GB de VRAM, lo que encaja en A100 40GB, H100, L40S o RTX 4090 de 24 GB.
- GPU de consumo: con cuantizacion GGUF de 4 bits el modelo cabe en RTX 4090, RTX 4080, RTX 3090 y, con margen ajustado, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio con los ficheros GGUF; transformers y vLLM con la version BF16 del repo companion.
- Latencia y throughput: 3,60 s por consulta con batch=1 en la evaluacion RAG (4-bit NF4 sobre A100), 2,01 s de latencia media en el benchmark de libro de texto. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR v2 | ~9B | no disponible | RAG en turco con citas | bilge-community-1.0 | GGUF en Hub, BF16 companion |
| Bilge-9B-RAG-TR v1 | ~9B | no disponible | RAG en turco, primera generacion | bilge-community-1.0 | Hub |
| Qwen2.5-7B-Instruct | ~7B | no disponible en la informacion | proposito general, multilingue | no disponible en la informacion | Hub |
| Qwen3-8B (no-think) | ~8B | no disponible en la informacion | proposito general, multilingue | no disponible en la informacion | Hub |

En la evaluacion comparativa del autor, v2 supera a Qwen2.5-7B-Instruct y a Qwen3-8B en citacion del documento gold en el escenario de 5 documentos (97,9 % frente a 78,1 % y 93,8 %), en abtencion fiel (100 % frente a 58,3 % y 78,3 %) y en velocidad por consulta (3,60 s frente a 5,51 s y 8,21 s). Qwen3-8B obtiene una F1 ligeramente superior en XQuAD-TR (0,226 frente a 0,234 de v2, practicamente empatados) y mejor citacion en RizgarOzan (98,3 % frente a 91,4 %).

## Limitaciones y advertencias

- Licencia bilge-community-1.0: es una licencia comunitaria con condiciones especificas (LICENSE, NOTICE, TRADEMARK.md) que deben revisarse antes de cualquier uso comercial o redistribucion.
- El modelo es un derivado comunitario independiente y no esta aprobado, soportado ni respaldado oficialmente por TUBITAK ni por TUBITAK BILGEM.
- La especializacion es estrecha: el rendimiento esta optimizado para RAG en turco con cinco documentos; fuera de ese escenario el comportamiento puede degradarse respecto a modelos de proposito general.
- Riesgo de alucinacion: aunque la evaluacion reporta 100 % de abtencion fiel en la puerta G3, el modelo sigue siendo un LLM generativo y puede producir afirmaciones no fundamentadas en dominios o formatos de prompt distintos a los evaluados.
- Cobertura linguistica limitada a turco e ingles; no hay soporte declarado para otras lenguas.
- Ajuste critico de inferencia: usar `repetition_penalty = 1.0` con `temperature = 0.0` para RAG y `1.02` con `temperature = 0.30-0.35` y `top_p = 0.9` para chat abierto en turco. Penalizaciones iguales o superiores a 1.15 penalizan el token `<|im_end|>` de ChatML en `generate` de HuggingFace, lo que puede truncar o corromper las respuestas.
- La longitud de contexto no esta publicada en la informacion disponible; debe verificarse antes de disenar pipelines con documentos largos.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- Algunos datos de la model card aparecen truncados en la informacion disponible, por lo que las cifras de evaluacion de v2 deben contrastarse con el repositorio companion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF
- Repositorio BF16 companion: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Notebook de benchmark reproducible: benchmarks/18_Reproducible_Open_Turkish_RAG_Benchmark.ipynb (en el repositorio)
- Resumen de metricas: benchmarks/benchmark_summary.md (en el repositorio)
- Grafica de benchmark: benchmarks/benchmarks_open_rag.png (en el repositorio)
