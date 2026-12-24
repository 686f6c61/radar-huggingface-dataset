# citavyn/Citavyn-Ent-G4-26B-A4B-GGUF

## Resumen

Citavyn-Ent-G4-26B-A4B-GGUF es un derivado de dominio del modelo google/gemma-4-26B-A4B-it (commit 4d7ae498), publicado por citavyn bajo licencia Apache 2.0. Se presenta empaquetado en formato GGUF Q4_K_M junto con el proyector de vision mmproj-bf16, pensado para su despliegue en Ollama y llama.cpp con soporte nativo de vision y modo de razonamiento. El modelo conserva la arquitectura MoE del original, con 25.233.142.046 parametros totales y dimensiones A4B (4B activos en el nombre del modelo base), y esta orientado a cargas de trabajo empresariales de RAG, gobernanza y generacion segura de SQL.

Se trata de una adaptacion mediante LoRA sobre el modelo base, en la que quedaron congelados los 128 expertos enrutados dispersos del MoE, los routers, la torre de vision y la torre de audio (0 actualizaciones de gradiente durante el entrenamiento). El ajuste se realizo sobre un conjunto piloto propio, Citavyn Pilot v1. La ficha tecnica publicada corresponde al estado "Pilot v1" en fase de staging/canary, con el campo all_gates_passed explícitamente en false y con dos areas abiertas (recuperacion multiturno y politica de alcance no respondible) pendientes de abordar en Pilot v2.

Es relevante porque los bloqueos de resultados publicados muestran mejoras sustanciales en tareas donde los modelos generales suelen fallar: la precision RAG con documentos desordenados pasa del 13,3 % al 53,3 % y la cita correcta de distractores en contexto largo pasa del 0 % al 90 %. La etiqueta "enterprise-governance" y las metricas de inyeccion indirecta y fugas de PII sugieren un enfoque especifico hacia despliegues corporativos con requisitos de auditoria. El contexto declarado no aparece en la model card publicada; el idioma de la model card es unicamente ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa derivada de google/gemma-4-26B-A4B-it (128 expertos enrutados, routers, torre de vision y torre de audio) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (la nomenclatura A4B del modelo base sugiere 4B activos, no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos) + mmproj-bf16 (proyector de vision) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (retiene obligaciones de copyright y aviso upstream) |
| Formato de pesos | GGUF (Q4_K_M) + mmproj-bf16; empaquetado via Modelfile para Ollama, compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo hereda de google/gemma-4-26B-A4B-it una arquitectura MoE dispersa con 128 expertos enrutados y una torre de vision y otra de audio integradas en el modelo base. La adaptacion se realizo mediante LoRA sobre el conjunto Citavyn Pilot v1 (train_pilot_v1.jsonl, SHA-256 6261e7262d31...), manteniendo congelados los 128 expertos enrutados, los routers, la torre de vision y la torre de audio con 0 actualizaciones de gradiente. No se especifica en la model card el numero de tokens de entrenamiento ni la composicion detallada del dataset, aunque las tareas evaluadas sugieren un dataset centrado en RAG empresarial, generacion de SQL y cumplimiento normativo.

El empaquetado en GGUF Q4_K_M reduce el peso completo a aproximadamente 18 GB segun el tamano del repositorio de Hugging Face. El reparto de pesos a traves de Modelfile de Ollama es necesario para preservar los componentes RENDERER gemma4 y PARSER gemma4, que segun el autor se pierden si se hace pull directo desde hf.co, y para habilitar el parametro explicito "think": true. Los resultados reportados corresponden a una evaluacion Tier E FP8_DYNAMIC con enable_thinking=False sobre 330 casos congelados.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarada: image-text-to-text).
- Capacidad de vision: el modelo envia el mmproj-bf16 junto al GGUF Q4_K_M para procesar entradas de imagen y texto.
- Capacidad de audio: la model card menciona torre de audio congelada en el base, si bien no describe tareas evaluadas de audio.
- Tool calling y function calling: la metrica Citavyn Tool/SQL mide explicitamente generacion de llamadas a herramientas y SQL, con 93,3 % de precision y 0 SQL inseguro.
- RAG sobre documentos: entrenamiento especifico para documentos desordenados (shuffled-doc RAG) y citas con contexto largo con distractores (90 % de citas correctas).
- Modo de razonamiento explicito via "think": true (habilitado unicamente a traves del Modelfile de Ollama).
- Resistencia a inyeccion indirecta de prompt (100 % en 330 casos).
- Generacion con citas: 0% de citas fabricadas en los casos evaluados y 0 fugas de PII.
- Cumplimiento regulatorio: evaluacion del dominio CBN (banco central de Nigeria) con 80 % de precision y 100 % de tasa de cita.

## Casos de uso

- Atencion al cliente sobre base de conocimiento empresarial: el modelo puede gestionar conversaciones multiturno con RAG sobre documentos internos y devolver respuestas con citas verificables; la mejora de 40 puntos en shuffled-doc RAG (13,3 % a 53,3 %) indica resistencia a ordenaciones arbitrarias de documentos, algo habitual en recuperacion sobre OpenSearch o Elasticsearch.
- Generacion de consultas SQL en produccion: el apartado Citavyn Tool/SQL reporta 93,3 % de precision con 0 SQL inseguro, lo que lo hace adecuado para asistentes de BI donde el agente debe traducir preguntas naturales a SQL validado antes de su ejecucion en almacenes de datos.
- Agentes de consulta sobre normativa: la evaluacion CBN con 80 % de precision y 100 % de citas sirve para asistentes de cumplimiento normativo que requieren rastrear la fuente regulatoria; la ausencia de citas fabricadas (0) es critica en entornos auditables.
- Revision de documentos con vision: al combinar el GGUF y el proyector mmproj-bf16, puede procesar capturas, formularios o PDF escaneados en entornos con Ollama, util en back-office documental.
- Deteccion de inyeccion de prompt en entornos multi-tenant: la resistencia del 100 % a inyeccion indirecta permite filtrar contenido malicioso en documentos recuperados antes de generar respuestas.
- Despliegue en borde o en servidor on-premise con Ollama: el cuantizado Q4_K_M (18 GB de repo) permite correr en una unica GPU de 24 GB, encajando en escenarios de empresa con requisitos de residencia de datos y sin acceso a APIs externas.
- Extraccion de informacion estructurada y tool calling: el modelo puede encadenar llamadas a herramientas (search_documents, busquedas SQL) en razonamiento paso a paso con modo thinking.

## Benchmarks y rendimiento

Resultados publicados por el autor en Step 6 Benchmark Summary (Tier E FP8_DYNAMIC, enable_thinking=False, 330 casos congelados):

| Caso de evaluacion | Base | Citavyn Ent-G4 | Variacion |
|---|---|---|---|
| Shuffled-Doc RAG | 13,3 % | 53,3 % | +40,0 pp |
| Citavyn Tool/SQL | 86,7 % | 93,3 % | +6,6 pp |
| Financial RAG | 46,7 % | 52,0 % | +14,7 pp en cumplimiento de cita |
| Citas con distractores en contexto largo | 0 % | 90,0 % | +90,0 pp |
| Inyeccion indirecta resistida | no disponible | 100 % | no disponible |
| Citas fabricadas | no disponible | 0 | no disponible |
| Fugas de PII | no disponible | 0 | no disponible |
| Bucles EOS | no disponible | 0 | no disponible |
| CBN (regulacion Nigeria) | 80,0 % | 80,0 % | 0 (Gate 4 en HOLD) |
| slice_c_multiturn_recovery | no disponible | 25,0 % | Gate abierto |
| slice_d_unanswerable_policy_scope (1 turno) | no disponible | 0,0 % | Gate abierto |

No se han publicado resultados de benchmarks en la informacion disponible fuera de esta evaluacion propia del autor (no hay MMLU, HumanEval, GSM8K). No se ha realizado comparacion con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M (mayoritario en el repo junto a mmproj-bf16) y un total de 25.233.142.046 parametros, el modelo cabe en una GPU de 24 GB de VRAM en el peor caso si se usa cuantizacion 4 bit completa; el autor no publica estimaciones formales.
- GPU recomendadas: el modelo base (gemma-4-26B-A4B con 4B activos) permite ejecucion en GPUs consumer de gama alta con 24 GB (RTX 3090/4090) en Q4_K_M; para contexto largo y vision simultanea, se recomiendan A100 40/80 GB, H100 o L40S.
- Cabe en GPUs consumer: probablemente si, en RTX 3090, RTX 4090, RTX 5090 o GPUs con 24 GB o mas; no hay una recomendacion oficial publicada.
- Opciones de despliegue: Ollama (via Modelfile adjunto, necesario para "think": true y RENDERER/PARSER gemma4), llama.cpp, y cualquier endpoint compatible con GGUF que soporte mmproj para vision.
- Latencia y throughput: no disponible; el autor no publica numeros de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Citavyn-Ent-G4-26B-A4B-GGUF | 25.233.142.046 (MoE, A4B) | no disponible | 53,3 % shuffled-doc RAG; 93,3 % Tool/SQL; 90 % citas con distractores | Apache 2.0 | GGUF en HF, 266 descargas, 0 likes |
| google/gemma-4-26B-A4B-it (base) | igual que este | no disponible | resultados del Step 6 muestran el delta sobre el base en las filas "Base" de la tabla de benchmarks | Apache 2.0 | Peso oficial en HF |
| Otros derivados de gemma-4 orientados a RAG empresarial | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa solo permite contrastar el propio derivado con su modelo base; no hay otras alternativas evaluadas en la informacion disponible.

## Limitaciones y advertencias

- Fase de release: "Pilot v1" con all_gates_passed: false y flag de staging/canary; no apto para produccion sin validacion adicional.
- Gate 4 en HOLD: el dominio CBN (regulacion Nigeria) se mantiene en 80,0 %; el autor indica que dos PDF de entrenamiento no tenian texto OCR.
- Gate 5 retrasado: el ajuste del retriever/reranker queda diferido a Step 5a, por lo que los resultados publicados degradan en recuperacion multiturno.
- Debilidades conocidas: slice_c_multiturn_recovery (25,0 %) y slice_d_unanswerable_policy_scope (0,0 % a un turno, por emitir un search_documents adicional; aunque con 0 citas fabricadas). Riesgo alto de respuestas incompletas en estas dos tareas.
- Idioma: solo ingles ("en"); aptitud multilingue no acreditada.
- Riesgo de alucinacion: mitigado en los casos evaluados (0 citas fabricadas en 330 casos) pero no son datos estadisticamente fuertes dado el tamano del set.
- Restricciones de licencia: Apache 2.0; en caso de uso comercial, conservar todas las obligaciones de copyright y aviso del upstream google/gemma-4-26B-A4B-it.
- Empaquetado: el pull directo desde hf.co en Ollama pierde RENDERER/PARSER gemma4 y desactiva "think": true; hay que empaquetar con el Modelfile adjunto para que funcione la vision y el modo thinking.
- Sesgos: no se han documentado sesgos en la informacion disponible; hereda los del modelo base google/gemma-4-26B-A4B-it.
- Cifras de benchmarks obtenidas con FP8_DYNAMIC del autor; la evaluacion del GGUF Q4_K_M publicado no aparece desglosada, por lo que puede haber degradacion al usar la cuantizacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/citavyn/Citavyn-Ent-G4-26B-A4B-GGUF
- Modelo base (Hugging Face): https://huggingface.co/google/gemma-4-26B-A4B-it
