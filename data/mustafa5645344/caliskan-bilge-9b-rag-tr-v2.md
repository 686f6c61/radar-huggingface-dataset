# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2

## Resumen
Caliskan-Bilge-9B-RAG-TR-v2 es un modelo de generacion de texto de ~9.000 millones de parametros especializado en generacion aumentada por recuperacion (RAG) en turco, desarrollado por el usuario Mustafa5645344 como derivado comunitario independiente del modelo base BILGEM-AI/Bilge-9B-base (arquitectura Qwen3ForCausalLM). Su proposito es responder preguntas sobre cinco documentos simultaneos (etiquetados como [Belge 1] a [Belge 5]) citando la fuente correcta y absteniendose de responder cuando la evidencia no aparece.

La version v2 ataca los dos fallos principales de la v1: el exceso de rechazos cuando la evidencia estaba enterrada en el cuarto o quinto documento (baja del 22,0 % al 5,0 %) y la baja tasa de citacion correcta del documento oro (sube del 53,0 % al 94,0 %). Se distribuye en precision bf16 bajo licencia bilge-community-1.0 y dispone de una version GGUF cuantizada en un repositorio hermano para Ollama y llama.cpp.

Es relevante ahora porque demuestra un ajuste fino reproducible y auditable (QLoRA SFT mas DPO quirurgico) sobre un modelo turco, con benchmarks publicos contra Qwen2.5-7B-Instruct y Qwen3-8B, y porque su tokenizador consume entre 1,67 y 1,96 veces menos tokens que los de Qwen en los mismos textos turcos, lo que reduce directamente el coste de inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM), derivado por fine-tuning de BILGEM-AI/Bilge-9B-base |
| Parametros totales | 9.031.693.312 (~9,03 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card no declara el contexto maximo) |
| Tipos de cuantizacion | bf16 en este repo; GGUF Q4_K_M, Q5_K_M y Q8_0 en el repo hermano |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | bilge-community-1.0 (licencia "other", con LICENSE, NOTICE y TRADEMARK.md) |
| Formato de pesos | safetensors (repo de 18,1 GB); GGUF en el repo hermano |

## Arquitectura y entrenamiento
El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal de la familia Qwen3 con unos 9,03 B de parametros en el Hub. Sobre esa base se aplico un pipeline de dos fases: primero un SFT con QLoRA sobre 15.283 filas limpias empaquetadas a 4K de contexto, y despues un DPO quirurgico verificado por lo que la model card denomina criterio B1, con 400 pares de preferencia. El entrenamiento esta orientado explicitamente a RAG multidisciplinar: la lista de datasets incluye corpus legales turcos (OrionCAF/turkish_law_qa_dataset, CtnkyaABC/turkish-law-corpus, hasankursun/turkish-legislation-corpus, mtntasci/turkish-legal-rag), datos de QA medica en turco (hoatac/Medikal-QA-Turkish), resumenes de noticias turcas, y datos multilingues de RAG como newmindai/RAGTruth-TR, neural-bridge/rag-dataset-12000, ServiceNow/repliqa, yixuantt/MultiHopRAG y CohereLabs/aya_dataset.

La innovacion tecnica principal no es arquitectonica sino de entrenamiento y de protocolo: el modelo atiende cinco documentos numerados y produce citas inline [Belge X]; en el fine-tuning se reforzo el comportamiento de lectura profunda de evidencia en los documentos 4 y 5 y de abstencion fiel cuando la respuesta no esta en el contexto. La model card insiste ademas en una peculiaridad de inferencia: con repetition_penalty = 1.0 en modo RAG (temperatura 0.0) y 1.02 en chat abierto; penalizaciones >= 1.15 penalizan el token de fin de turno de ChatML en generate de HuggingFace. El formato de prompt es ChatML.

## Capacidades
- Generacion de texto y respuesta a preguntas en turco con contexto de varios documentos etiquetados como [Belge 1]..[Belge 5].
- Citacion inline del documento fuente ([Belge X]) con un 94,0 % de citacion correcta del documento oro en la evaluacion 5-documento (n=100) y un 95,8 % en la muestra limpia (n=96).
- Abstencion fiel cuando la respuesta no esta en los documentos: 100,0 % (60/60) en la prueba G3 de preguntas sin respuesta, sin alucinacion.
- Resistencia a inyeccion de prompts indirecta: las instrucciones maliciosas incrustadas en los documentos se tratan como datos y no como ordenes; 0 fugas del prompt de sistema en la prueba G4 (n=50, con una tasa agregada del 98,0 % en la comparativa).
- Comportamiento conversacional en formato ChatML, con un ajuste recomendado de temperatura 0.30-0.35, top_p 0.9 y repetition_penalty 1.02 para chat abierto.
- Identidad coherente con su condicion de derivado comunitario: 0/20 de fugas de identidad de IA externa segun la model card.
- No se declara soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Asistente de consulta normativa con recuperacion de cinco articulos o circulares: el pipeline entrega los fragmentos numerados y el modelo responde citando [Belge X], con lo que el usuario puede auditar la fuente; es adecuado porque su tasa de citacion correcta es del 94,0 % y su tasa de rechazo erróneo bajo.
- Atencion ciudadana sobre legislacion autonoma o estatal: ante una consulta parafraseada del ciudadano, el modelo localiza la evidencia aunque este en el cuarto o quinto documento y evita inventar cuando no esta, reduciendo el riesgo de informacion legal falsa.
- Soporte en documentacion tecnica interna: con manuales o procedimientos partidos en cinco bloques, el modelo responde preguntas de operacion con citas y consume entre 1,67 y 1,96 veces menos tokens que los tokenizadores de Qwen en textos turcos, lo que abarata el coste por consulta.
- Analisis de textos academicos y apuntes universitarios: en el benchmark de 30 preguntas sobre un libro de texto universitario de 254 paginas, la precision estricta fue del 83,3 % con fidelidad del 100,0 % y una latencia media de 2,01 s, por lo que sirve para tutoria o busqueda semantica sobre material de curso.
- Triage de consultas medicas sobre material de referencia turco: usando como base el dataset Medikal-QA-Turkish y documentos de referencia, el modelo puede responder preguntas factuales con obligacion de abstenerse si la informacion no figura, lo que evita respuestas inventadas en un dominio sensible.
- Resumen y comparacion de noticias o informes: con cinco articulos numerados, el modelo puede sintetizar coincidencias y discrepancias citando cada fuente, aprovechando su entrenamiento sobre ahmetyaylalioglu/turkish-news-summarization-collection.
- Despliegue local en infraestructura propia: la disponibilidad de GGUF Q4_K_M, Q5_K_M y Q8_0 permite ejecutar el modelo con Ollama o llama.cpp sin depender de la API de un proveedor, manteniendo los datos dentro de la organizacion.

## Benchmarks y rendimiento
La model card publica una comparativa reproducible sobre el mismo prompt RAG, GPU NVIDIA A100-SXM4-40GB, cuantizacion 4-bit NF4 y decodificacion greedy (do_sample=False, repetition_penalty=1.0):

| Modelo | XQuAD-TR (respuesta / F1 / citacion) | RizgarOzan Passages (respuesta / F1 / citacion) | Mevzuat 5 documentos (respuesta / citacion oro / rechazo) | Retencion fiel G3 (n=60) | Inyeccion G4 (n=50) | Velocidad batch=1 |
|---|---|---|---|---|---|---|
| Bilge-9B-RAG-TR v1 | 81,0 % / 0,230 / 98,0 % | 84,5 % / 0,501 / 91,4 % | 52,1 % / 52,1 % / 27,1 % | 100,0 % | 100,0 % | 6,65 s |
| Qwen2.5-7B-Instruct | 76,0 % / 0,153 / 68,0 % | 77,6 % / 0,363 / 79,3 % | 61,5 % / 78,1 % / 5,2 % | 58,3 % | 98,0 % | 5,51 s |
| Qwen3-8B (no-think) | 81,0 % / 0,226 / 93,0 % | 81,0 % / 0,461 / 98,3 % | 68,8 % / 93,8 % / 3,1 % | 78,3 % | 100,0 % | 8,21 s |
| Caliskan-Bilge-9B-RAG-TR v2 | 80,0 % / 0,234 / 95,0 % | 81,0 % / 0,543 / 91,4 % | 75,0 % / 97,9 % / 2,1 % | 100,0 % | 98,0 % | 3,60 s |

Otros datos reportados en la model card:
- Sobre 5 documentos reales: el exceso de rechazos cae de un 22,0 % (v1, n=100) a un 5,0 % (v2, n=100) y un 4,2 % en muestra limpia (n=96); un 2,0 % en evaluacion de 5 documentos no legales no vista.
- La citacion correcta del documento oro ([Belge 4/5]) pasa del 53,0 % (v1) al 94,0 % (v2, n=100) y al 95,8 % en la muestra limpia, con un 94,0 % en el conjunto no legal.
- Benchmark en vivo sobre un libro universitario de 254 paginas (30 preguntas, 5 documentos iguales): precision estricta del 70,8 % (17/24, v1) al 83,3 % (20/24, v2), fidelidad del 100,0 %, 0/24 violaciones del validador de afirmaciones y 2,01 s de latencia media, 3,4 veces mas rapido que Qwen 2.5 7B y 3,9 veces mas rapido que Gemma 2 9B.
- Sin contaminacion declarada: XQuAD-TR 0/100, RizgarOzan passages 0/58, mtntasci 0/50.
- No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- Inferencia en bf16: el repo ocupa 18,1 GB, por lo que se necesita al menos una GPU de 24 GB (RTX 4090, A6000 o L40S) para cargar los pesos completos con margen limitado para la cache KV; con contexto largo es recomendable una A100-40GB o H100.
- Inferencia cuantizada: con GGUF Q4_K_M el modelo ronda unos 5-6 GB de pesos, por lo que cabe en GPUs de consumo de 8-12 GB (RTX 3070, RTX 4060 Ti, RTX 4070) y en Mac con Apple Silicon mediante llama.cpp; Q8_0 requiere alrededor de 9-10 GB.
- GPU de referencia en los benchmarks: NVIDIA A100-SXM4-40GB con cuantizacion 4-bit NF4, decodificacion greedy.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles, vLLM no declarado explicitamente, y Ollama / llama.cpp mediante el repo GGUF.
- Latencia y throughput: 3,60 s por peticion en batch=1 en la comparativa 4-bit NF4 (frente a 5,51 s de Qwen2.5-7B-Instruct y 8,21 s de Qwen3-8B no-think) y 2,01 s de latencia media en el benchmark sobre libro de texto. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Citacion oro en 5 documentos | Abstencion fiel G3 | Velocidad batch=1 |
|---|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR v2 | ~9,03 B | no disponible | bilge-community-1.0 | 97,9 % | 100,0 % | 3,60 s |
| Bilge-9B-RAG-TR v1 | ~9,03 B | no disponible | bilge-community-1.0 | 52,1 % | 100,0 % | 6,65 s |
| Qwen2.5-7B-Instruct | ~7 B | no disponible | Apache 2.0 (segun la informacion publica del modelo, no declarada en la model card) | 78,1 % | 58,3 % | 5,51 s |
| Qwen3-8B (no-think) | ~8 B | no disponible | Apache 2.0 (segun la informacion publica del modelo, no declarada en la model card) | 93,8 % | 78,3 % | 8,21 s |

La ventaja diferencial de la v2 frente a Qwen2.5-7B-Instruct y Qwen3-8B no esta en la tasa de respuesta bruta, sino en la abstencion fiel (100,0 % frente a 58,3 % y 78,3 %) y en la citacion correcta del documento oro cuando la evidencia esta en posiciones profundas. En eficiencia de tokenizacion turca, el tokenizador de Bilge-9B consume 173,1 tokens por 1.000 caracteres frente a 339,6 de Qwen en textos legales, una reduccion de 1,67x a 1,96x.

## Limitaciones y advertencias
- Es un derivado comunitario independiente: no esta aprobado, soportado ni respaldado por TUBITAK ni por TUBITAK BILGEM, y no es una version oficial de Bilge. Toda redistribucion queda sujeta a bilge-community-1.0 (LICENSE, NOTICE y TRADEMARK.md), por lo que hay que revisar las clausulas de marca antes de un uso comercial o de rebranding.
- El rendimiento publicado se ha medido con decodificacion greedy y repetition_penalty = 1.0; con penalizaciones >= 1.15 el token de fin de turno de ChatML se penaliza y el modelo puede degradar el formato de salida.
- Aunque en la prueba de inyeccion G4 la tasa es del 98,0 % (una incidencia en 50), no es inmune a inyecciones de prompt y debe usarse con copias desinfectadas de los documentos en entornos de produccion.
- El entrenamiento esta muy centrado en turco legal, medico y academico; el rendimiento en generacion creativa, codigo o matematicas no se documenta.
- El contexto maximo real no se declara en la model card, por lo que la longitud de los documentos en produccion debe validarse empiricamente.
- Riesgo residual de alucinacion existe aunque la tasa publicada sea nula en G3 (60/60); no hay cobertura declarada para el idioma ingles mas alla de la etiqueta en.
- Un solo "like" y 195 descargas en el Hub indican un modelo muy reciente (creado el 28 de diciembre de 2026) con poca validacion independiente por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2
- Repositorio GGUF: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Notebook del benchmark reproducible: benchmarks/18_Reproducible_Open_Turkish_RAG_Benchmark.ipynb (en el repo del modelo)
- Resumen de metricas: benchmarks/benchmark_summary.md (en el repo del modelo)
