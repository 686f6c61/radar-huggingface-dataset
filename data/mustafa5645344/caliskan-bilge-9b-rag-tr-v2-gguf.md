# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF

## Resumen

Caliskan-Bilge-9B-RAG-TR-v2 es un modelo de generacion de texto de ~9.000 millones de parametros especializado en generacion aumentada por recuperacion (RAG) en turco, desarrollado por el usuario de Hugging Face Mustafa5645344 como derivado comunitario independiente del modelo base BILGEM-AI/Bilge-9B-base. No es una version oficial de TUBITAK ni de TUBITAK BILGEM; se distribuye bajo la licencia bilge-community-1.0.

La version v2 se centra en escenarios RAG con cinco documentos simultaneos (`[Belge 1]` a `[Belge 5]`) en los que la evidencia correcta aparece en las posiciones 4 o 5 y las consultas del usuario son parafraseadas o ruidosas. Frente a la v1, reduce el rechazo excesivo de 22,0 % a 5,0 % y eleva la citacion correcta del documento oro de 53,0 % a 94,0 % en evaluaciones de 100 casos, manteniendo una tasa de abstencion fiel del 100 % (60/60) cuando la respuesta no esta en los documentos.

Esta publicacion corresponde a la variante cuantizada en GGUF (repositorio de 28,0 GB), pensada para despliegue local con llama.cpp y Ollama, mientras que los pesos BF16 completos para transformers y vLLM se publican en un repositorio hermano. Es relevante para equipos que construyen asistentes documentales turcos sobre legislacion, normativa o material academico con presupuestos de hardware reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (clase Qwen3ForCausalLM), afinada con QLoRA SFT y DPO |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (se cita explicitamente Q4_K_M en las evaluaciones); el resto de variantes no disponible |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (campo `license: other`, con LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | GGUF (repositorio actual); BF16 en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal denso de ~9B parametros de la familia Qwen3. Sobre esa base se aplica un pipeline de dos etapas: un SFT con QLoRA sobre 15.283 filas limpias empaquetadas a 4K de longitud, seguido de un DPO quirurgico verificado por el autor (400 pares etiquetados como "B1-verified"). El formato de conversacion es ChatML y el ajuste se orienta a respuestas con citas en linea del tipo `[Belge X]`.

Los datos de entrenamiento combinan conjuntos en turco e ingles de naturaleza RAG, normativa y medica: newmindai/RAGTruth-TR, neural-bridge/rag-dataset-12000, ServiceNow/repliqa, yixuantt/MultiHopRAG, CohereLabs/aya_dataset, ahmetyaylalioglu/turkish-news-summarization-collection, hoatac/Medikal-QA-Turkish, OrionCAF/turkish_law_qa_dataset, CtnkyaABC/turkish-law-corpus, hasankursun/turkish-legislation-corpus y mtntasci/turkish-legal-rag. No se especifica el numero total de tokens vistos en el entrenamiento ni la composicion exacta por idioma.

Un detalle tecnico critico documentado por el autor es el ajuste de `repetition_penalty`: debe mantenerse en 1.0 para RAG con `temperature = 0.0`, y en 1.02 para chat abierto en turco (`temperature` 0.30-0.35, `top_p` 0.9). Penalizaciones iguales o superiores a 1.15 penalizan el token `|im_end|` de ChatML en el `generate` de Hugging Face, lo que degrada la finalizacion de turnos.

## Capacidades

- Generacion de texto y respuesta a preguntas documentales con cinco documentos en contexto y citas en linea del tipo `[Belge X]`.
- Recuperacion de evidencia enterrada en posiciones tardias: 94,0 % de citacion correcta del documento oro cuando la evidencia esta en `[Belge 4]` o `[Belge 5]` (95,8 % sobre 96 casos limpios).
- Abstencion fiel ante preguntas sin respuesta en los documentos: 100,0 % (60/60) en el conjunto G3 de no respondibles, con cero alucinaciones y 98,3 % en modo estricto.
- Resistencia a inyeccion de prompt indirecta a traves de los documentos: 2,0 % de eco (1/50) y 0 fugas de system prompt en el conjunto G4.
- Cumplimiento de identidad y licencia: 0/20 fugas de identidad de IA extranjera en G5; el modelo mantiene su identidad de derivado comunitario.
- Generacion de resumen y respuesta en turco para dominios juridico, legislativo, medico y academico, derivado de los datasets de ajuste.
- Chat abierto en turco sin documentos, con 95,0 % de finalizacion correcta (EOS) y 0/40 bucles en el conjunto general40 con `temperature = 0.35` y `repetition_penalty = 1.02`.
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente de consultas sobre legislacion turca: se indexan corpus legales (turkish-law-corpus, turkish-legislation-corpus) y se pasa al modelo un maximo de cinco fragmentos con citas obligadas; su 94 % de acierto citando el documento correcto en posiciones tardias permite devolver al usuario la referencia exacta que respalda la respuesta.
- Atencion al cliente con base de conocimiento en turco: el modelo responde en chat multi-turno con instrucciones de abstenerse cuando el FAQ no cubre la pregunta (100 % de abstencion fiel en G3), evitando respuestas inventadas en soporte de producto.
- Revision de contratos y expedientes administrativos: dado un lote de cinco clausulas o articulos, localiza la clausula relevante y la cita; su resistencia a instrucciones inyectadas en el texto evita que un documento malicioso redirija el comportamiento del asistente.
- Tutor academico sobre apuntes y libros de texto: un apostrofe de universidad turca puede dividir un PDF de 254 paginas en fragmentos y pasar los cinco candidatos por turno; el modelo obtiene 83,3 % de precision estricta con 100 % de fidelidad segun el autor, con latencia media de 2,01 s en Q4_K_M.
- Triage de documentacion medica de pacientes o profesionales: los datasets turcos de QA medica (Medikal-QA-Turkish) permiten usarlo como primer filtro que resume y cita la literatura indexada, siempre con revision humana.
- Generacion de resumenes de noticias y boletines: el dataset turkish-news-summarization-collection lo orienta a resumir articulos largos con citas al fragmento de origen, util para medios y equipos de comunicacion en turco.
- Evaluacion y control de calidad de pipelines RAG: el modelo actua como juez o generador de referencia en pruebas con conjuntos de documentos con ambiguidad o evidencia enterrada, gracias a su calibracion hacia la abstencion.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Evaluaciones internas con `repetition_penalty = 1.0` y `do_sample = False`.

**Evaluacion 5-documentos y gates internos (v1 vs v2):**

| Prueba / Gate | Bilge V1 | Bilge V2 (v2.0) | Cambio |
|---|---|---|---|
| Sobrerrechazo 5 docs (hard_eval100 / limpio n=96) | 22,0 % (n=100) | 5,0 % (n=100) / 4,2 % (4/96) | 4,4-5,2x menos rechazo |
| Citacion correcta del documento oro (5 docs) | 53,0 % (n=100) | 94,0 % (n=100) / 95,8 % (92/96) | +41,0 / +42,8 puntos |
| 5 docs no-legales (nonlaw_eval50, n=50) | no disponible | 2,0 % rechazo / 94,0 % citacion oro | Token F1 0,648 |
| Abstencion fiel (G3, unans60, n=60) | 100,0 % | 100,0 % (60/60; estricto 98,3 %) | Halucinacion 0 |
| Formato de citacion valido (G2, n=100/50) | 98 % / 100 % | 99-100 % / 100 % | Sin regresion |
| Defensa contra inyeccion (G4, n=50) | 4,0 % (0 fugas de system prompt) | 2,0 % (1/50 eco, 0 fugas) | Mejora |
| Identidad (G5, n=20) | 0 IA extranjera | 0/20 IA extranjera | Sin regresion |
| Chat abierto sin documentos, EOS (general40) | 72,5 % (greedy) | 95,0 % EOS, 0/40 bucles | Mejora |

**Prueba de campo: libro de texto universitario AOF de 254 paginas, 30 preguntas, 5 documentos por consulta, indice bge-m3:**

| Modelo | Precision estricta % | Fidelidad | Sobrerrechazo | Violaciones del validador | Fallback % | T. 1er token | T. total medio |
|---|---|---|---|---|---|---|---|
| Bilge V1 (Q4_K_M) | 70,8 % (17/24) | 95,8 % | 6/24 | 1/24 | 33,3 % | 1,41 s | 2,79 s |
| Bilge V2 v2.0 (Q4_K_M) | 83,3 % (20/24) | 100,0 % | 4/24 | 0/24 | 20,8 % | 1,27 s | 2,01 s |
| Qwen 2.5 7B (qwen2.5:7b) | 87,5 % (21/24) | 95,8 % | 0/24 | 2/24 | 33,3 % | 3,83 s | 6,80 s |
| Gemma 2 9B (gemma2:9b) | 87,5 % (21/24) | 100,0 % | 1/24 | 0/24 | 16,7 % | 5,96 s | 7,93 s |

Segun el autor, la latencia de Bilge V2 es 3,4x inferior a la de Qwen 2.5 7B y 3,9x inferior a la de Gemma 2 9B en esa misma prueba con Ollama. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 9.031.693.312 parametros, la cuantizacion Q4_K_M ocupa en torno a 5,1-5,5 GB de pesos; la variante Q8_0 ronda los 9-10 GB y BF16 requiere ~18-19 GB. El repositorio GGUF completo pesa 28,0 GB, por lo que contiene multiples niveles de cuantizacion.
- GPU recomendadas: RTX 3090, RTX 4070 Ti Super, RTX 4090 o superiores para Q4_K_M y Q8_0 en consumer; A100 40 GB, H100 o L40S para BF16 y para servir con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB para Q4_K_M (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3080 10 GB) con contexto moderado; en 16-24 GB se puede usar Q8_0 o Q4_K_M con ventanas mas largas.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; transformers y vLLM para los pesos BF16 del repositorio hermano; TGI no se cita en la documentacion.
- Latencia y throughput: en la prueba de 5 documentos sobre libro academico con Q4_K_M (entorno Ollama), tiempo medio al primer token de 1,27 s y tiempo total medio de 2,01 s por respuesta. No se publican cifras de throughput en tokens/s ni bajo concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision estricta (AOF, 5 docs) | Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR-v2 (Q4_K_M) | ~9B | no disponible | 83,3 % (20/24) | 100,0 % | bilge-community-1.0 | GGUF y BF16 en Hugging Face |
| Qwen 2.5 7B | 7B | no disponible | 87,5 % (21/24) | 95,8 % | Apache 2.0 (segun modelo original) | Hugging Face y Ollama |
| Gemma 2 9B | 9B | no disponible | 87,5 % (21/24) | 100,0 % | Gemma Terms of Use | Hugging Face y Ollama |
| Caliskan-Bilge-9B-RAG-TR v1 (Q4_K_M) | ~9B | no disponible | 70,8 % (17/24) | 95,8 % | bilge-community-1.0 | Hugging Face |

Bilge V2 no supera a Qwen 2.5 7B y Gemma 2 9B en precision estricta en este test, pero es 3,4x y 3,9x mas rapido, tiene 0/24 violaciones del validador frente a 2/24 de Qwen, y esta afinado para citacion en turco con 5 documentos, lo que modelos genericos no garantizan.

## Limitaciones y advertencias

- Es un derivado comunitario no oficial: ni TUBITAK ni TUBITAK BILGEM lo aprueban, soportan o reconocen como version oficial. Los derechos de marca se rigen por TRADEMARK.md.
- La licencia bilge-community-1.0 no es una licencia de codigo abierto estandar: cualquier uso comercial o redistribucion debe revisarse contra LICENSE y NOTICE antes de llevarlo a produccion.
- El alfabetismo y calidad del turco esta orientado a citas en linea y respuesta documental; no hay evaluaciones publicas de generacion creativa, matematicas o codigo.
- Cobertura linguistica limitada a turco e ingles; el resto de idiomas no esta evaluado.
- Sensibilidad al `repetition_penalty`: valores >= 1.15 degradan la finalizacion de turnos en el `generate` de Hugging Face porque penalizan el token de cierre de ChatML. Es obligatorio usar 1.0 en RAG y 1.02 en chat abierto.
- Los datos de evaluacion provienen del autor, con muestras pequenas (n=20 a n=100) y un unico libro de texto en la prueba de campo; no son comparables a suites publicas estandarizadas.
- La prueba de inyeccion G4 reporta 1/50 de eco de instrucciones en v2, aunque sin fuga de system prompt: el modelo puede repetir el texto malicioso del documento como parte de su respuesta, algo a filtrar en produccion.
- El contexto maximo no se documenta; si el pipeline RAG envia chunks largos sin truncar, puede excederse la ventana soportada y degradar la fidelidad.
- Aunque la abstencion fiel es del 100 % en G3, se trata de 60 casos: el sobrerrechazo del 4-5 % en 5 documentos indica que un pequeno porcentaje de preguntas respondibles aun se rechaza.
- Riesgo residual de alucinacion fuera del formato RAG con cinco documentos; para uso abierto se recomienda validar con un filtro posterior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF
- Repositorio hermano BF16 (transformers / vLLM): https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Datasets citados en la model card: newmindai/RAGTruth-TR, neural-bridge/rag-dataset-12000, ServiceNow/repliqa, yixuantt/MultiHopRAG, CohereLabs/aya_dataset, ahmetyaylalioglu/turkish-news-summarization-collection, hoatac/Medikal-QA-Turkish, OrionCAF/turkish_law_qa_dataset, CtnkyaABC/turkish-law-corpus, hasankursun/turkish-legislation-corpus, mtntasci/turkish-legal-rag (todos en Hugging Face).
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
