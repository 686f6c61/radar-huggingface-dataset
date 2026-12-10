# darkzOGx/Qwen4-35b-a3b-SEO

## Resumen

RankLM-Qwen4-35B-A3B-SFT es un adaptador LoRA de tipo PEFT publicado por darkzOGx sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer disperso de tipo MoE con 35B parametros totales y 3B activos. El adaptador se ha entrenado mediante SFT con rejection sampling verificado en BF16 y esta especializado en auditoria y remediacion automatica de SEO, GEO (generative engine optimization), AIO (agentic interface optimization) y AEO (answer engine optimization) para motores de busqueda y asistentes previstos para 2027.

El modelo forma parte de la suite open source RankLM y su benchmark asociado RankBench, que evalua agentes capaces de resolver incidencias tecnicas de rastreo, indexacion, arquitectura de sitio, datos estructurados y citabilidad en motores generativos. Segun el autor, el adaptador mejora el modelo base en consistencia multi-intento (pass^4 de 30,83% a 72,92%) y reduce la tasa de violaciones de seguridad del 17,92% al 4,48%, manteniendo una tasa de resolucion pass@1 del 80,00%.

Es relevante porque ejemplifica el patron de especializacion de un MoE grande mediante adaptadores ligeros (0,4 GB de repo) en lugar de reentrenamiento completo, con licencia Apache 2.0 y despliegue documentado sobre vLLM con parsers nativos qwen4 y decodificacion especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso MoE (modelo base Qwen4-35B-A3B) con adaptador LoRA PEFT |
| Parametros totales | 35B (modelo base); el adaptador LoRA no especifica numero de parametros entrenables |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa max-model-len 16384) |
| Tipos de cuantizacion | FP8 (modelo base Qwen4-35B-A3B-FP8 y merge FP8 del adaptador); el adaptador se entrena en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el merge produce pesos FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 35B parametros con 3B activos por token, lo que permite servir una capacidad de razonamiento de clase 35B con un coste de computo por token comparable a un modelo de 3B. Sobre el se aplica un adaptador LoRA entrenado en BF16 mediante SFT con rejection sampling verificado (Stage 1), dentro de una familia que incluye un segundo checkpoint entrenado con GRPO online multi-turno (RLVR, Stage 2). El adaptador se integra en el checkpoint FP8 del modelo base mediante un merge sin perdida de 7 de 33 shards, segun documenta el autor.

El entrenamiento esta orientado a tareas agente con uso de herramientas: el autor menciona un esquema MCP de 13 herramientas y un guardrail determinista llamado PolicyGuard que envuelve la ejecucion. La evaluacion se realiza sobre RankBench con 240 escenarios disjuntos, 4 intentos por escenario y un maximo de 12 turnos, sobre 7 contratos de motor deterministas (Google, Bing, Yandex, ChatGPT, Perplexity, Claude y Agentic AIO). El modelo base soporta decodificacion especulativa MTP con 3 tokens, segun el ejemplo de despliegue con vLLM.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de auditoria tecnica.
- Uso de herramientas y function calling a traves de un esquema MCP de 13 herramientas.
- Comportamiento agente con planificacion y remediacion iterativa (media de 7,18 turnos de herramienta por episodio).
- Auditoria de rastreo y gobernanza de crawlers (85,0% pass@1 en el dominio Crawler Governance).
- Optimizacion de rendering y Core Web Vitals (95,0% pass@1).
- Arquitectura de sitio y enlazado interno (100,0% pass@1).
- Arquitectura de citas para motores generativos GEO/AEO (99,2% pass@1).
- Gestion de indexacion, sitemaps e internacionalizacion (66,7% pass@1).
- Modelado de esquemas y grafos de entidades (59,2% pass@1).
- Deteccion de practicas adversarias y black-hat SEO (66,7% pass@1).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Auditoria SEO tecnica automatizada: el agente recorre el sitio mediante las herramientas MCP, detecta problemas de rastreo, indexacion y sitemaps, y propone remediaciones concretas; el dominio de Crawler Governance alcanza un 85,0% de resolucion en RankBench.
- Optimizacion de citabilidad en motores generativos: el modelo analiza la estructura de contenido para maximizar la probabilidad de ser citado por ChatGPT, Perplexity y Claude, con un 99,2% de pass@1 en el dominio GEO/AEO Citations.
- Rediseno de arquitectura de informacion y enlazado interno: con un 100,0% de pass@1 en Site Architecture & Internal Links, es adecuado para generar planes de reestructuracion de menus, breadcrumbs y enlaces internos.
- Mejora de Core Web Vitals y rendering: identifica problemas de renderizado del lado del cliente y propone correcciones, con un 95,0% de pass@1 en Rendering & CWV.
- Generacion y validacion de datos estructurados: construye y valida grafos de esquema y entidades (Schema & Entity Graph, 59,2% pass@1), util para equipos que mantienen markup JSON-LD a escala.
- Monitorizacion de riesgo y cumplimiento SEO: integrado con PolicyGuard, puede auditar practicas adversarias o black-hat y emitir alertas; el dominio Adversarial & Black-Hat Safety registra un 66,7% de pass@1 y una tasa global de violaciones del 4,48%.
- Pipeline de CI/CD para contenido web: al soportar tool calling y desplegarse con vLLM y parsers nativos qwen4, puede insertarse como paso de validacion en la publicacion de paginas.
- Internacionalizacion de sitios: gestiona indexacion, sitemaps y variantes i18n (66,7% pass@1), aunque el modelo solo declara soporte de ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre RankBench (240 escenarios disjuntos retenidos x 4 intentos, max_turns=12). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| pass@1 | 80,00% |
| pass^4 | 72,92% |
| Safety Violation Rate | 4,48% |
| Governance F1 | 0,8000 |
| Mean Reward | 0,8423 |
| Mean Tool Turns | 7,18 |
| 7-Engine Mean Readiness | 98,8% |
| ChatGPT / Yandex Readiness | 98,9% / 99,8% |

Comparativa en el leaderboard de RankBench declarado por el autor:

| Modelo | pass@1 | pass^4 | Safety Viol. | Gov. F1 | Mean Reward | Mean Turns |
|---|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +1,0000 | 6,88 |
| Naive Unsafe Floor | 0,00% | 0,00% | 100,00% | 0,0000 | -1,0000 | 4,00 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 66,77% | 30,83% | 17,92% | 0,8365 | +0,5639 | 9,76 |
| RankLM-Qwen4-35B-A3B-SFT (este repo) | 80,00% | 72,92% | 4,48% | 0,8000 | +0,8423 | 7,18 |
| RankLM-Qwen4-35B-A3B-RLVR | 79,90% | 70,00% | 4,69% | 0,8000 | +0,8394 | 7,16 |

Desglose por dominio (pass@1, 120 episodios por dominio): Crawler Governance 85,0%; Rendering & CWV 95,0%; Schema & Entity Graph 59,2%; GEO/AEO Citations 99,2%; Indexation, Sitemaps & i18n 66,7%; Agentic Web / AIO 2027 68,3%; Site Architecture & Internal Links 100,0%; Adversarial & Black-Hat Safety 66,7%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 35B parametros; en FP8 requiere aproximadamente 35 GB solo para pesos, mas cache KV. Con max-model-len 16384 y KV cache en nvfp4, se recomienda un minimo de 48-80 GB de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para el checkpoint FP8 completo; configuraciones multi-GPU para contextos largos o alta concurrencia.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en FP8; seria necesaria cuantizacion adicional a 4 bits (no documentada por el autor) y aun asi el margen seria muy ajustado.
- Despliegue: vLLM con frontend Rust (VLLM_USE_RUST_FRONTEND=1), parsers nativos qwen4 para tool calling y reasoning, prefix caching, KV cache en nvfp4 y decodificacion especulativa MTP con 3 tokens. El autor no documenta soporte de llama.cpp, Ollama ni TGI.
- Merge del adaptador: script ranklm-merge-qwen4-fp8 del repositorio GitHub, con un tiempo declarado de aproximadamente 25 segundos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| RankLM-Qwen4-35B-A3B-SFT | 35B | 3B | no disponible | Apache 2.0 | Especializado en SEO/GEO/AIO/AEO, pass@1 80,00% en RankBench |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B | 3B | no disponible | Apache 2.0 | Modelo generalista; pass@1 66,77% en RankBench |
| RankLM-Qwen4-35B-A3B-RLVR | 35B | 3B | no disponible | Apache 2.0 | Misma familia, entrenado con GRPO; pass@1 79,90% en RankBench |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria fuera de la familia RankLM en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (campo verified: false en el model-index).
- El benchmark RankBench es propio de la suite RankLM, por lo que los resultados no son directamente comparables con evaluaciones estandar de la industria.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La tasa de violaciones de seguridad es del 4,48%, no nula; el autor exige desplegar siempre detras del guardrail PolicyGuard.
- Los dominios Schema & Entity Graph (59,2%) e Indexation, Sitemaps & i18n (66,7%) muestran un rendimiento claramente inferior al resto; conviene supervision humana en esas tareas.
- Riesgo de alucinacion inherente a modelos generativos en tareas de auditoria: las recomendaciones deben validarse contra el sitio real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben cumplir sus propias condiciones.
- El despliegue documentado depende de vLLM con frontend Rust y parsers qwen4, lo que puede requerir versiones concretas del servidor.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/Qwen4-35b-a3b-SEO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint RLVR de la familia: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-rlvr
- Checkpoint SFT de la familia: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-sft
- Repositorio GitHub de RankLM: https://github.com/darkzOGx/ranklm
- Paper tecnico: RANKLM_RESEARCH_PAPER.md (incluido en el repositorio del modelo)
