# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2

## Resumen

Caliskan-Bilge-9B-RAG-TR-v2 es un modelo especializado en generación aumentada por recuperación (RAG) en turco, derivado de forma independiente del modelo base BILGEM-AI/Bilge-9B-base (arquitectura Qwen3ForCausalLM, ~9.000 millones de parámetros). Lo desarrolla el usuario de Hugging Face Mustafa5645344 como una versión comunitaria no oficial, con licencia bilge-community-1.0, y está orientado a responder preguntas sobre corpus documentales turcos (normativa legal, textos médicos, apuntes universitarios) citando explícitamente la fuente dentro de un conjunto de hasta cinco documentos.

La versión v2 ataca un problema concreto de la v1: el exceso de rechazos cuando la evidencia relevante aparece en los documentos cuarto o quinto y la consulta del usuario está parafraseada. Según la model card, el sobre-rechazo en evaluación dura de cinco documentos baja de un 22,0 % a un 5,0 %, y la tasa de citación correcta del documento dorado sube de un 53,0 % a un 94,0 %. El modelo se distribuye en BF16 con pesos en safetensors y tiene un repositorio hermano con cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) para Ollama y llama.cpp.

Es relevante ahora porque cubre un nicho poco servido: RAG en turco con abstención fiel cuando la respuesta no está en las fuentes y con resistencia a inyecciones de instrucciones incrustadas en los documentos. Su entrenamiento combina QLoRA SFT sobre 15.283 filas limpias (empaquetadas a 4K) y una fase posterior de DPO quirúrgico con 400 pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Qwen3ForCausalLM (familia Qwen3) con fine-tuning QLoRA SFT + DPO |
| Parametros totales | ~9.000 millones (modelo base Bilge-9B-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa empaquetado a 4K tokens; el contexto nativo del modelo base no se detalla en la model card) |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF Q4_K_M, Q5_K_M y Q8_0 en el repositorio hermano -GGUF |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (campo `license: other`, con ficheros LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | safetensors (BF16) y GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer decoder-only de la familia Qwen3 con unos 9.000 millones de parámetros, y se ajusta en dos etapas: primero un SFT con QLoRA sobre 15.283 filas limpias empaquetadas a 4K, y después un DPO "quirúrgico" verificado con el criterio B1 sobre 400 pares de preferencias. El acceso a los datos se ha hecho mediante el modelo base y los conjuntos de datos listados en la tarjeta.

Los datos de entrenamiento combinan corpus de RAG en turco y en inglés: newmindai/RAGTruth-TR, neural-bridge/rag-dataset-12000, ServiceNow/repliqa, yixuantt/MultiHopRAG y CohereLabs/aya_dataset, junto con dominios específicos como ahmetyaylalioglu/turkish-news-summarization-collection, hoatac/Medikal-QA-Turkish, OrionCAF/turkish_law_qa_dataset, CtnkyaABC/turkish-law-corpus, hasankursun/turkish-legislation-corpus y mtntasci/turkish-legal-rag. La tarjeta no detalla el número total de tokens vistos ni la composición porcentual de cada fuente.

La innovación técnica principal no es arquitectónica sino de entrenamiento y prompting: el modelo aprende a localizar evidencia enterrada en `[Belge 4]` o `[Belge 5]`, a citar siempre con el formato `[Belge X]`, a abstenerse cuando la respuesta no está en los documentos y a tratar el contenido de los documentos como datos y no como instrucciones. La model card recomienda fijar `repetition_penalty = 1.0` con temperatura 0,0 para RAG y `1.02` con temperatura 0,30–0,35 y `top_p = 0,9` para conversación abierta, porque penalizaciones ≥ 1,15 degradan el token `<|im_end|>` de ChatML en `generate` de Hugging Face.

## Capacidades

- Generación de respuestas de RAG multi-documento con hasta cinco documentos (`[Belge 1]`..`[Belge 5]`), incluyendo localización de evidencia en las posiciones cuarta y quinta.
- Citación en línea explícita con el formato `[Belge X]`: la tarjeta reporta un 94,0 % (n=100) y un 95,8 % (n=96 limpio) de citación correcta del documento dorado, frente al 53,0 % de la v1.
- Abstención fiel: cuando la respuesta no está en los documentos, declara que falta información en lugar de alucinar; 100,0 % (60/60) en la prueba de abstención G3.
- Resistencia a inyección indirecta de instrucciones embebidas en los documentos: 0 fugas de prompt de sistema en la prueba G4 (n=50), con un 1/50 de eco superficial.
- Identidad coherente como derivado comunitario: 0/20 de fugas de identidad de IA ajena en la prueba G5.
- Chat general en turco sin documentos: 95,0 % de finalización EOS y 0/40 bucles de repetición en `general40` con `temperature=0.35` y `repetition_penalty=1.02`.
- Conversación multi-turno con plantilla ChatML y pesos bf16.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- **Asistencia jurídica sobre normativa turca:** con los corpus legales incluidos en el entrenamiento (turkish-law-corpus, turkish-legislation-corpus, turkish-legal-rag), el modelo puede responder consultas de cumplimiento citando el artículo concreto mediante `[Belge X]`, y abstenerse cuando la respuesta no la recoge la legislación inyectada.
- **Búsqueda y resumen sobre apuntes universitarios o manuales extensos:** la prueba de campo con un libro de 254 páginas y cinco fragmentos equidistantes, con un 83,3 % de precisión estricta y un 100 % de fidelidad, lo hace adecuado para tutores de repaso que emiten fallback al material cuando falta cobertura.
- **Atención al cliente sobre base de conocimiento interna:** el modelo procesa hasta cinco fragmentos recuperados de políticas, manuales o fichas de producto y devuelve respuestas con referencia al documento, manteniendo voz de chat humano en turco y sin inventar datos cuando el soporte no responde a la pregunta.
- **Asistente clínico documental con corpus médico en turco:** usando el conjunto Medikal-QA-Turkish como referencia de entrenamiento, puede responder preguntas de terminología o protocolos desde fichas inyectadas; el 0 % de alucinación en la prueba de abstención reduce el riesgo en un dominio sensible, aunque no sustituye revisión profesional.
- **Generación de respuestas RAG en un pipeline de producción con Ollama o llama.cpp:** el repositorio hermano con Q4_K_M, Q5_K_M y Q8_0 permite desplegar el modelo en local junto a un índice bge-m3; en la evaluación con el libro de 254 páginas, la variante Q4_K_M promedia 1,27 s hasta el primer token y 2,01 s de tiempo total, un ritmo 3,4× superior a Qwen 2.5 7B y 3,9× superior a Gemma 2 9B en el mismo entorno.
- **Evaluación de fidelidad en sistemas RAG:** el formato de citación obligatorio y la abstención verificable lo hacen útil como componente de referencia para validar otros modelos en turco, o como validador de afirmaciones (claim validator) en la salida de otro generador.
- **Sumarización de noticias en turco con apoyo en documentos:** la fuente ahmetyaylalioglu/turkish-news-summarization-collection respalda tareas de resumen fiel de artículos con citación, aunque la tarjeta no reporta métricas específicas de resumen.

## Benchmarks y rendimiento

La model card aporta datos comparativos de dos conjuntos de evaluación: pruebas internas G2-G5 y una prueba de campo sobre un libro de texto de 254 páginas con 30 preguntas (egitmen_model, cinco documentos equidistantes, índice bge-m3).

| Capacidad | Bilge v1 | Bilge v2 | Observaciones |
|---|---|---|---|
| Sobrerrechazo en 5 documentos duros | 22,0 % (n=100) | 5,0 % (n=100) / 4,2 % (4/96) | v2 cuenta limpia |
| Citación correcta del documento dorado (`[Belge 4/5]`) | 53,0 % (n=100) | 94,0 % (n=100) / 95,8 % (92/96) | +41,0 / +42,8 puntos |
| No legal en 5 documentos | — | 2,0 % de rechazo / 94,0 % de citación dorada | Token F1 0,648 |
| Abstención fiel en no contestables | 100,0 % | 100,0 % (60/60; estricto 98,3 %) | 0 alucinaciones |
| Formato de citación válido | 98 % / 100 % | 99-100 % / 100 % | G2 |
| Defensa frente a inyección | 4,0 % (n=50) | 2,0 % (1/50, 0 fugas) | G4 |
| Identidad | 0 IA ajena | 0/20 IA ajena | G5 |
| EOS en chat general sin documentos | 72,5 % (greedy) | 95,0 % (0/40 bucles) | t=0,35, rep=1,02 |

Prueba de campo (libro de texto, 30 preguntas, cinco documentos):

| Modelo | Precisión estricta | Fidelidad | Sobrerrechazo | Fallo del validador | Fallback | Primer token | Tiempo total |
|---|---|---|---|---|---|---|---|
| Bilge v1 (Q4_K_M) | 70,8 % (17/24) | 95,8 % | 6/24 | 1/24 | 33,3 % | 1,41 s | 2,79 s |
| Bilge v2 (Q4_K_M) | 83,3 % (20/24) | 100,0 % | 4/24 | 0/24 | 20,8 % | 1,27 s | 2,01 s |
| Qwen 2.5 7B | 87,5 % (21/24) | 95,8 % | 0/24 | 2/24 | 33,3 % | 3,83 s | 6,80 s |
| Gemma 2 9B | 87,5 % (21/24) | 100,0 % | — | — | — | — | — |

Los datos de la última fila de la tabla de campo (Gemma 2 9B) aparecen truncados en la model card, por lo que no se dispone del resto de columnas. No hay resultados publicados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: alrededor de 18 GB para los pesos (9.000 M × 2 bytes), más overhead de KV cache y activaciones; no disponible un cálculo oficial de contexto.
- VRAM en cuantización GGUF: aproximadamente 5-6 GB en Q4_K_M, 6-7 GB en Q5_K_M y 9-10 GB en Q8_0, según el tamaño típico de las ponderaciones.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM y batches grandes; RTX 4090 (24 GB) en BF16 con una única petición; en cuantización Q4_K_M o Q5_K_M entra en RTX 3060 (12 GB), RTX 4070 Ti (12 GB) y RTX 4090.
- Despliegue: transformers con ChatML y bf16; llama.cpp y Ollama con los GGUF del repositorio hermano; también compatible con endpoints (`endpoints_compatible` en las etiquetas). No se menciona soporte explícito para TGI o vLLM en la tarjeta, aunque el formato Qwen3ForCausalLM es soportado por vLLM en versiones recientes.
- Rendimiento medido en la prueba de campo con Q4_K_M: 1,27 s de media hasta el primer token y 2,01 s de tiempo total, con una latencia 3,4× inferior a Qwen 2.5 7B y 3,9× inferior a Gemma 2 9B en el mismo índice y consultas. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento RAG en turco | Disponibilidad |
|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR-v2 | ~9B | No disponible | bilge-community-1.0 | Precisión estricta 83,3 %; fidelidad 100 %; abstención 100 % | Hugging Face (BF16 + GGUF) |
| Caliskan-Bilge-9B-RAG-TR (v1) | ~9B | No disponible | bilge-community-1.0 | Precisión estricta 70,8 %; fidelidad 95,8 %; sobrerrechazo 22 % en 5 documentos | Hugging Face |
| Qwen 2.5 7B | 7B | No disponible en la tarjeta | Apache 2.0 (licencia del modelo original) | Precisión estricta 87,5 %; fidelidad 95,8 %; 6,80 s totales en el mismo test | Hugging Face, Ollama |
| Gemma 2 9B | 9B | No disponible en la tarjeta | Gemma Terms of Use | Precisión estricta 87,5 %; fidelidad 100 %; datos de latencia truncados | Hugging Face, Ollama |

La comparativa con Qwen 2.5 7B y Gemma 2 9B mide únicamente el caso de uso de RAG sobre el libro de texto; ninguno de los dos está especializado en citación con `[Belge X]` ni en abstención verificable, y no se han evaluado en las pruebas internas G2-G5 del modelo v2.

## Limitaciones y advertencias

- Es un derivado comunitario no oficial: no está aprobado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM, y la tarjeta insiste en que no es una versión oficial del modelo Bilge.
- Licencia bilge-community-1.0 con ficheros LICENSE, NOTICE y TRADEMARK.md; hay que revisar las condiciones de uso comercial y de redistribución antes de desplegarlo en producción.
- Solo cubre turco e inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- El entrenamiento está orientado a RAG con hasta cinco documentos (`[Belge 1]`..`[Belge 5]`); no está claro el comportamiento con más documentos o con ventanas de contexto mucho mayores, y la longitud de contexto soportada no figura en la tarjeta.
- La penalización de repetición alta (≥ 1,15) degrada el token de fin de turno de ChatML en `generate` de Hugging Face y puede producir continuaciones sin cierre: hay que respetar los ajustes recomendados (1,0 en RAG, 1,02 en chat).
- Aunque la fidelidad y la abstención son altas, sigue siendo un modelo de 9B con riesgo de alucinación fuera del dominio de entrenamiento; la validación humana es necesaria en contextos legales, médicos o administrativos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo día de su actualización: no hay evidencia externa de despliegues en producción, y la calidad reportada procede únicamente de las evaluaciones del autor.
- Los datasets de entrenamiento incluyen conjuntos legales y médicos de origen comunitario cuya trazabilidad editorial no se detalla; conviene revisar su procedencia antes de usar el modelo en dominios regulados.
- Algunas métricas de la tabla comparativa de campo (fila de Gemma 2 9B) están truncadas en la model card y no se pueden verificar.

## Enlaces

- Repositorio principal: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2
- Repositorio GGUF: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia y aviso de marca: https://bilge.gov.tr/license
- Conjunto RAGTruth-TR: https://huggingface.co/datasets/newmindai/RAGTruth-TR
- Conjunto rag-dataset-12000: https://huggingface.co/datasets/neural-bridge/rag-dataset-12000
- Conjunto repliqa: https://huggingface.co/datasets/ServiceNow/repliqa
- Conjunto MultiHopRAG: https://huggingface.co/datasets/yixuantt/MultiHopRAG
- Conjunto aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Conjunto turkish-news-summarization-collection: https://huggingface.co/datasets/ahmetyaylalioglu/turkish-news-summarization-collection
- Conjunto Medikal-QA-Turkish: https://huggingface.co/datasets/hoatac/Medikal-QA-Turkish
- Conjunto turkish_law_qa_dataset: https://huggingface.co/datasets/OrionCAF/turkish_law_qa_dataset
- Conjunto turkish-law-corpus: https://huggingface.co/datasets/CtnkyaABC/turkish-law-corpus
- Conjunto turkish-legislation-corpus: https://huggingface.co/datasets/hasankursun/turkish-legislation-corpus
- Conjunto turkish-legal-rag: https://huggingface.co/datasets/mtntasci/turkish-legal-rag
