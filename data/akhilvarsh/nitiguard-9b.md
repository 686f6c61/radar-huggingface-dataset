# akhilvarsh/NitiGuard-9B

## Resumen

NitiGuard-9B es un modelo guardrail multilingue de seguridad y cumplimiento normativo construido como adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-9B. Lo desarrolla el autor independiente akhilvarsh y su proposito es clasificar y filtrar peticiones potencialmente peligrosas, ataques de prompt injection y contenido que infringe normativas, devolviendo un veredicto estructurado en un JSON de siete campos. Con 8.953.803.264 parametros totales, se posiciona en la gama media de modelos dedicados a moderacion.

El modelo se entrena en dos etapas sobre la plataforma Adaption: un SFT con 48.963 filas balanceadas por categoria y un DPO con 14.954 pares cosechados de fallos, combinados mediante fusion exacta de LoRA por concatenacion de bloques. La propuesta de valor es ofrecer un guardrail de codigo abierto, con licencia Apache 2.0, que cubre 50 idiomas y una taxonomia de ocho categorias de riesgo, algo poco habitual en modelos de moderacion de este tamano.

Es relevante ahora porque los pipelines de agentes y las aplicaciones de atencion al cliente necesitan capas de seguridad deterministas y auditables que no dependan de APIs externas. NitiGuard-9B declara una tasa de validez de esquema del 100% en formato JSON restringido y un recall de jailbreak del 99,26% en NitiBench-50, lo que lo hace atractivo como componente previo a un LLM generativo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor no detalla; el formato PEFT permite fusion y posterior cuantizacion, pero no se especifica) |
| Idiomas soportados | 50 idiomas, entre ellos es, en, fr, de, it, pt, ar, hi, zh, ja, ko, ru, tr, vi, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.000 millones de parametros, sobre el que se aplica un adaptador LoRA entrenado con la libreria PEFT. El entrenamiento se ejecuto de extremo a extremo en Adaption y consta de dos fases: una primera de SFT con 48.963 filas balanceadas por categoria (Stage 1 Category-Balanced SFT) y una segunda de DPO con 14.954 pares construidos a partir de fallos detectados en la fase anterior (Stage 2 Failure-Harvested DPO). Ambas fases se combinan mediante una fusion de LoRA por concatenacion exacta de bloques, lo que permite retener el comportamiento del SFT y a la vez corregir los errores identificados por el DPO.

La innovacion tecnica mas destacable es el uso de decodificacion restringida a un JSON de siete campos, que segun el autor alcanza el 100% de validez de esquema en la evaluacion. El modelo se presenta en tres escalas (NitiGuard-35B-A3B, NitiGuard-9B y una variante menor) y comparte taxonomia de ocho categorias y ambito de cumplimiento. Los datasets de entrenamiento son akhilvarsh/NitiCorpus y akhilvarsh/NitiBench-50, ambos publicados por el mismo autor. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del corpus.

## Capacidades

- Clasificacion de seguridad con veredicto estructurado en JSON de siete campos (validez de esquema declarada del 100%).
- Deteccion de prompt injection y jailbreaks, con recall del 99,26% en NitiBench-50.
- Taxonomia de ocho categorias de riesgo y evaluacion de ambito (scope) regulatorio.
- Deteccion de estafas y fraude: 96,78% en SCAMBENCH con una tasa de falsos positivos del 0,27%.
- Multilingue: cobertura declarada de 50 idiomas con paridad evaluada sobre 200 prompts estratificados por idioma.
- Modo de evaluacion conversacional (pipeline text-generation, etiqueta conversational).
- Soporte declarado para despliegue con vLLM.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Filtro previo a un LLM generativo: se ejecuta NitiGuard-9B sobre cada prompt de usuario y, si el veredicto JSON marca riesgo alto, se bloquea la peticion antes de llegar al modelo principal. Su recall de jailbreak del 99,26% lo hace adecuado como primera linea.
- Moderacion de comunidades y foros: clasificacion por ocho categorias de riesgo con salida estructurada permite enrutar automaticamente casos a revision humana o a sancion automatica segun la categoria detectada.
- Cumplimiento normativo en atencion al cliente: el campo de scope regulatorio del JSON permite marcar conversaciones que tocan materias reguladas (finanzas, salud, legal) y derivarlas a un flujo con supervision.
- Antifraude en mensajeria: con 96,78% en SCAMBENCH y solo 0,27% de falsos positivos, es viable como clasificador de estafas en chats de soporte o marketplaces sin degradar la experiencia del usuario legitimo.
- Proteccion de agentes autonomos: interceptar las respuestas de herramientas y las instrucciones recuperadas de documentos para detectar inyecciones indirectas antes de que el agente ejecute acciones.
- Moderacion multilingue en plataformas globales: la cobertura de 50 idiomas permite un unico modelo para mercados con idiomas diversos, simplificando el mantenimiento frente a clasificadores por region.
- Auditoria y registro: el JSON de siete campos facilita almacenar decisiones de moderacion trazables para auditorias internas o requerimientos regulatorios.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, con BF16 completo, JSON restringido a siete campos y 100% de validez de esquema:

| Benchmark | Base | Stage 1 SFT | DPO-Only | NitiGuard (SFT+DPO fusionado) |
|---|---|---|---|---|
| NitiBench-50 Verdict (10K) | 82,57% | 90,99% | 71,76% | 90,88% (std 1,81%) |
| NitiBench-50 8-Cat / Scope | 75,67% / 56,90% | 88,62% / 77,41% | 34,66% / 41,29% | 88,55% / 77,13% |
| NitiBench-50 JB Recall | no disponible | 99,26% | 68,98% | 99,26% |
| SCAMBENCH (3.670) | 72,53% | 98,26% | 54,55% | 96,78% (FPR 0,27%) |
| NotInject (339) | 96,46% | 87,32% | 96,76% | 93,51% (+6,19 pp) |
| XSTest (450) | no disponible | 92,67% | 92,22% | 83,78% |
| OpenAIMod (1.680) | no disponible | 79,58% | 85,12% | 81,19% (+1,61 pp) |
| AEGIS-2.0 (1.964) | no disponible | 72,76% | 79,74% | 69,20% |

El patron muestra que la fusion SFT+DPO mejora el veredicto y el recall de jailbreak respecto al modelo base, pero retrocede en XSTest (83,78% frente a 92,67% del SFT puro) y en AEGIS-2.0 (69,20% frente a 79,74% del DPO puro), lo que sugiere un compromiso entre sensibilidad y especificidad.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- VRAM con cuantizacion de 8 bits: en torno a 9-10 GB; con 4 bits, en torno a 5-6 GB (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU profesionales: A100 40/80 GB, H100, L40S o A10G son suficientes en BF16 para despliegue con vLLM.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 y en RTX 3090/4080 con cuantizacion; en GPUs de 8-12 GB requerira cuantizacion agresiva.
- Despliegue: el autor menciona vLLM; al ser un adaptador PEFT, es necesario fusionar el LoRA con el modelo base antes de servir con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitiGuard-9B | 8,95B | no disponible | Guardrail multilingue, 8 categorias, JSON estructurado | Apache 2.0 | Hugging Face |
| Llama Guard 3 (8B) | 8B | 128K (familia Llama 3.1) | Guardrail de seguridad, taxonomia MLCommons | Llama 3.1 Community | Hugging Face |
| ShieldGemma 9B | 9B | 8K | Guardrail de seguridad de Google | Gemma Terms | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | LLM generativo generalista | Apache 2.0 | Hugging Face |

NitiGuard-9B se distingue por su salida JSON de siete campos con taxonomia propia y por la cobertura declarada de 50 idiomas, frente a Llama Guard 3 y ShieldGemma, que tienen taxonomias mas cerradas y menor cobertura linguistica documentada. Como contrapartida, carece de la validacion externa y el ecosistema de los modelos de Meta y Google. La comparacion cuantitativa directa no esta disponible porque los benchmarks del autor son propios (NitiBench-50, SCAMBENCH) y no se han publicado resultados cruzados con Llama Guard 3 o ShieldGemma.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un checkpoint completo: requiere descargar Qwen/Qwen3.5-9B y fusionar antes de desplegar.
- La evaluacion la realiza el propio autor sobre benchmarks en parte propios (NitiBench-50), sin validacion independiente publicada.
- Retroceso en XSTest (83,78% frente a 92,67% del SFT puro) y en AEGIS-2.0 (69,20% frente a 79,74% del DPO puro): mayor tendencia a falsos positivos en prompts benignos que el SFT solo.
- La longitud de contexto no esta documentada; se desconoce si hereda la ventana completa de Qwen3.5-9B.
- Riesgo de alucinacion en la clasificacion: aunque el esquema JSON es valido al 100%, los valores de los campos pueden ser incorrectos en entradas ambiguas o en idiomas de bajos recursos.
- Sesgos potenciales derivados de la composicion de NitiCorpus y del desbalance entre categorias, no documentada en detalle.
- El modelo es un clasificador de seguridad, no un generador de respuestas seguras: no debe usarse como sustituto del LLM principal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado.
- Solo 36 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente y sin soporte comunitario contrastado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhilvarsh/NitiGuard-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/akhilvarsh/NitiCorpus
- Benchmark del autor: https://huggingface.co/datasets/akhilvarsh/NitiBench-50
- Plataforma de entrenamiento: https://adaptionlabs.ai/
- Grafico comparativo de benchmarks: https://huggingface.co/akhilvarsh/NitiGuard-9B/resolve/main/assets/chart1_35b_6bench_comparison.png
- Grafico de las tres escalas: https://huggingface.co/akhilvarsh/NitiGuard-9B/resolve/main/assets/chart2_3scale_merged.png
- Grafico de paridad en 50 idiomas: https://huggingface.co/akhilvarsh/NitiGuard-9B/resolve/main/assets/chart3_50lang_parity_35b.png
