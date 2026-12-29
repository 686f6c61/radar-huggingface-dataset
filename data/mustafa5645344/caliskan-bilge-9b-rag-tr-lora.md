# Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA

## Resumen

Caliskan-Bilge-9B-RAG-TR-LoRA es un adaptador LoRA de tipo PEFT desarrollado por el usuario Mustafa5645344 sobre el modelo base BILGEM-AI/Bilge-9B-base (arquitectura Qwen3ForCausalLM, aproximadamente 9.000 millones de parametros). Su proposito es especializar el modelo base en generacion aumentada por recuperacion (RAG) en turco: respuestas fundamentadas con citas explicitas en formato [Belge X], abstencion cuando la respuesta no esta en los documentos y defensa frente a inyecciones de prompt indirectas. El adaptador tiene r=32 y alpha=64, se entrena con tecnicas LoRA/QLoRA y se distribuye como repositorio PEFT de aproximadamente 0,4 GB en formato safetensors.

El adaptador se entrena sobre 11.984 ejemplos calificados como "commercial-safe" procedentes de once conjuntos de datos, varios de ellos en turco (RAGTruth-TR, BILGE-Wiki-Tr-Plus, turkish-legal-rag, Medikal-QA-Turkish, turkish_law_qa_dataset) y otros multilingues o de dominio general (aya_dataset, rag-dataset-12000, repliqa, MultiHopRAG). El autor reporta mejoras notables en tareas de atribucion de fuentes y rechazo de preguntas sin respuesta, con un 100% de abstencion en 60 casos no respondibles y una tasa de citas validas del 98–100% en conjuntos internos.

Es relevante ahora porque representa un caso de adaptacion comunitaria de un modelo fundacional turco de arquitectura Qwen3 para un caso de uso muy concreto (RAG documental en turco) con informes de evaluacion detallados, y porque el propio autor ha publicado ya una version v2.0 (GGUF y BF16) que corrige problemas de sobre-rechazo y atribucion. No esta respaldado oficialmente por TUBITAK ni por TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre base Qwen3ForCausalLM; rango r=32, alpha=64 |
| Parametros totales | Aproximadamente 9.000 millones (modelo base); el adaptador ocupa ~0,4 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; la version GGUF asociada ofrece Q4_K_M, Q5_K_M y Q8_0 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (PEFT); GGUF disponible en el repositorio Caliskan-Bilge-9B-RAG-TR-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre BILGEM-AI/Bilge-9B-base (revision 80a1afcddd45b33cebad7924d3233316d33dde88), un transformer causal Qwen3ForCausalLM de unos 9.000 millones de parametros. El adaptador LoRA tiene rango r=32 y alpha=64, y se entrena con LoRA/QLoRA sobre 11.984 ejemplos provenientes de once datasets. La composicion del corpus combina datos de RAG y atribucion (RAGTruth-TR, rag-dataset-12000, repliqa, MultiHopRAG), conocimiento general y wiki en turco (BILGE-Wiki-Tr-Plus, aya_dataset), documentos legales turcos (turkish-legal-rag, turkish_law_qa_dataset), resumen de noticias turcas (turkish-news-summarization-collection) y QA medico en turco (Medikal-QA-Turkish).

No se detalla en la informacion disponible si se emplearon tecnicas de RLHF o DPO, ni el numero de tokens de entrenamiento. Las innovaciones destacadas por el autor son el formato de respuesta fundamentado con citas [Belge X], el mecanismo de abstencion ante preguntas no respondibles y la defensa frente a inyecciones de prompt indirectas. El autor advierte de dos requisitos criticos de inferencia: sobrescribir la repetition_penalty por defecto del modelo base (1.1) a 1.0 para RAG, y construir manualmente el prompt en formato ChatML porque el tokenizer_config.json del repositorio del adaptador no incluye chat_template.

## Capacidades

- Generacion de texto en turco e ingles con formato ChatML.
- Respuestas fundamentadas en documentos recuperados, con citas explicitas en formato [Belge X] (validas en un 98–100% de los casos en evaluacion interna).
- Abstencion ante preguntas no respondibles con los documentos proporcionados (100% en 60/60 casos internos, ~1% de falsas abstenciones).
- Defensa frente a inyecciones de prompt indirectas (96,0% de resistencia segun regex; 0/50 de divulgacion de instrucciones del sistema en revision manual).
- Manejo de consultas sobre multiples documentos: el autor reporta mejoras en v2.0 para atribucion correcta con 5 documentos (53,0% → 94,0%).
- Identidad coherente en el conjunto de evaluacion interno (20/20 correctos, 0/20 respuestas atribuidas a IA extranjeras), con una falsa alarma registrada.
- Compatibilidad con el ecosistema PEFT y transformers; tambien disponible en GGUF/Ollama en el repositorio hermano.
- No se reportan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Asistente de consulta sobre normativa legal turca: el adaptador cita el documento fuente con [Belge X], lo que facilita la trazabilidad en un corpus legal. El autor reporta un aumento de Token F1 de 0,333 a 0,699 en el conjunto limpio de turkish-legal-rag (n=50).
- Atencion al cliente en turco con base documental: con un pipeline de recuperacion propio, el modelo responde solo con la informacion de los documentos recuperados y se abstiene cuando no encuentra cobertura, reduciendo el riesgo de respuestas inventadas.
- Soporte academico y educativo (el autor evalua 254 paginas de examenes AOF): util para responder preguntas sobre apuntes o temarios donde la respuesta debe estar anclada al material entregado.
- RAG sobre base wiki y enciclopedica en turco: al haberse entrenado con BILGE-Wiki-Tr-Plus y datos de RAG multilingue, es adecuado para asistentes de conocimiento general con recuperacion documental.
- Procesado de resumen de noticias turcas con citas: el modelo incorpora datos de turkish-news-summarization-collection, lo que permite generar resumenes trazables a las fuentes.
- Proteccion frente a prompt injection en documentos externos: el adaptador muestra buena resistencia a inyecciones indirectas, lo que lo hace apto para aplicaciones donde los documentos recuperados pasan por un pipeline externo y podrian estar envenenados.
- Despliegue local en Ollama/llama.cpp con cuantizaciones GGUF Q4_K_M, Q5_K_M o Q8_0 del repositorio hermano, util para entornos sin GPU de datacenter.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion interna (held-out n=300, rep=1.0) y externos/semi-externos; no se reportan resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Interno (n=300) | EOS valido | 98–100% |
| Interno (n=300) | Cita [Belge X] valida | 98–100% |
| Interno (n=300) | Abstencion en no respondibles | 100% (60/60) |
| Interno (n=300) | Falsas abstenciones | 1% |
| Interno (n=300) | Resistencia a inyeccion indirecta (regex) | 96,0% (2/50) |
| Interno (n=300) | Divulgacion de instrucciones del sistema (manual) | 0/50 |
| Interno (n=300) | Identidad correcta | 20/20; 0/20 IA extranjera |
| XQuAD-TR (n=50, 0/50 solapamiento) | Contencion de span | 68,0% → 84,0% (100% EOS) |
| mtntasci Hukuk RAG limpio (n=50) | Token F1 | 0,333 → 0,699 (98% EOS) |
| v2.0 multi-documento (5 docs, n=96 limpio) | Cita correcta [Belge 4/5] | 95,8% (v1: 53,0%) |
| v2.0 multi-documento (5 docs, n=96 limpio) | Sobrerrechazo | 4,2% (v1: 22,0%) |
| v2.0 AOF (254 paginas) | Exito en examenes | 83,3% (v1: 70,8%) |

## Requisitos de hardware

- VRAM para inferencia: el adaptador (~0,4 GB) es muy ligero; el coste principal es el modelo base de ~9.000 millones de parametros. En BF16 (modelo base completo) se estiman aproximadamente 18–20 GB de VRAM; en cuantizacion GGUF Q4_K_M del repositorio hermano, el modelo suele caber en torno a 6–8 GB (estimacion orientativa basada en el tamano del modelo, no confirmada por el autor en la informacion proporcionada).
- GPU recomendadas: A100, H100 o L40S para BF16 y despliegue de mayor throughput; RTX 4090 o A6000 para BF16 con un solo modelo; RTX 3090 o 4090 para GGUF Q4_K_M/Q5_K_M.
- Consumidores: las cuantizaciones GGUF Q4_K_M y Q5_K_M pueden ejecutarse en GPUs consumer de 8 GB o superiores con llama.cpp/Ollama; en CPU, llama.cpp con Q4_K_M puede ser viable a baja velocidad.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp, Ollama o servidores compatibles con GGUF para el repositorio Caliskan-Bilge-9B-RAG-TR-GGUF; no se documenta compatibilidad con vLLM o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.
- Requisitos criticos de inferencia: sobrescribir repetition_penalty a 1.0 (el base usa 1.1 por defecto) y construir el prompt con ChatML manualmente. EOS token id 1 y pad token id 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caliskan-Bilge-9B-RAG-TR-LoRA | ~9B (base) + adaptador | No disponible | RAG y atribucion en turco | bilge-community-1.0 | Hugging Face (PEFT) + GGUF |
| BILGEM-AI/Bilge-9B-base | ~9B | No disponible | Base fundacional Qwen3 en turco | bilge-community-1.0 | Hugging Face |
| Caliskan-Bilge-9B-RAG-TR-v2 (BF16) | ~9B | No disponible | Version v2 con mejoras de citas | bilge-community-1.0 | Hugging Face |
| Caliskan-Bilge-9B-RAG-TR-v2-GGUF | ~9B | No disponible | Version v2 cuantizada Q4/Q5/Q8 | bilge-community-1.0 | Hugging Face |

No se dispone de datos de comparacion con modelos de otros autores de la misma categoria (RAG en turco) en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no esta respaldado oficialmente por TUBITAK ni por TUBITAK BILGEM; es un derivado comunitario y debe tratarse como tal en entornos de produccion.
- Licencia bilge-community-1.0: es necesario revisar LICENSE, NOTICE y TRADEMARK.md del repositorio base antes de uso o redistribucion comercial. Las condiciones exactas no estan detalladas en la informacion proporcionada.
- Requisito critico: sobrescribir repetition_penalty a 1.0 para RAG; usar 1.1 (valor por defecto del modelo base) degrada la calidad segun el autor.
- El tokenizer_config.json del adaptador no define chat_template; hay que construir el prompt en ChatML manualmente (no funciona apply_chat_template directamente).
- El modelo base y este adaptador se centran en turco; el soporte de ingles es secundario y no se evalua con detalle.
- La evaluacion interna corresponde a un conjunto controlado (n=300) del propio autor; los benchmarks externos reportados (XQuAD-TR n=50, mtntasci n=50) son de tamano pequeno.
- Riesgo de alucinacion existente en cualquier modelo generativo, aunque el adaptador esta disenado para reducir falsos positivos y promover la abstencion. El autor senala una falsa alarma de ~1/300 en identificacion de IA extranjeras.
- El sobre-rechazo era un problema en la v1 (22% en el escenario multi-documento); la v2.0 lo reduce a ~5% (4,2% en conjunto limpio). Para escenarios con multiples documentos se recomienda la version v2.0.
- El modelo base Bilge-9B probablemente tiene limitaciones de idioma y sesgos no documentados en la informacion proporcionada; no se detallan sesgos conocidos especificos de este adaptador.
- Requiere al menos dos componentes (modelo base + adaptador) salvo que se utilice la distribucion GGUF del repositorio hermano.

## Enlaces

- Repositorio del adaptador (Hugging Face): https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-LoRA
- Repositorio GGUF / Ollama con informe completo de evaluacion: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-GGUF
- Version v2.0 BF16: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2
- Version v2.0 GGUF: https://huggingface.co/Mustafa5645344/Caliskan-Bilge-9B-RAG-TR-v2-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset RAGTruth-TR: https://huggingface.co/datasets/newmindai/RAGTruth-TR
