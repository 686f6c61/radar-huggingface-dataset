# darkzOGx/Qwen4-35b-a3b-rlvr-SEO

## Resumen

RankLM-Qwen4-35B-A3B-RLVR es un adaptador LoRA (PEFT) publicado por el usuario darkzOGx sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de clase 35B con aproximadamente 3B de parametros activos. El adaptador se ha entrenado mediante un pipeline de dos etapas: primero un SFT con rechazo verificado y muestreo de LoRA en BF16, y despues un GRPO online multi-turno de dos rondas (RLVR) orientado a tareas de auditoria y remediacion SEO, GEO, AIO y AEO para contratos de motores de busqueda con esquema 2027.

El modelo resuelve un problema muy concreto: automatizar auditorias tecnicas de posicionamiento web y agentes de navegacion sobre contratos deterministas de siete motores (Google, Bing, Yandex, ChatGPT, Perplexity, Claude y Agentic AIO). Su relevancia radica en que combina tool calling via MCP con un bucle agentico de hasta 12 turnos, y declara mejoras sustanciales frente al modelo base en consistencia multi-intento (pass^4 de 30,83% a 70,00%) y en tasa de violaciones de seguridad (de 17,92% a 4,69%).

El adaptador se distribuye en safetensors con licencia Apache 2.0 y esta pensado para fusionarse de forma sin perdida sobre los pesos FP8 del modelo base mediante la herramienta `ranklm-merge-qwen4-fp8` del repositorio del autor. El idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer Qwen4; adaptador LoRA/PEFT |
| Parametros totales | Clase 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | FP8 (pesos base FP8 y fusion BF16-into-FP8); adaptador en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en FP8 |
| Tamano del repo | 0,3 GB |
| Libreria | peft |
| Modelo base | Qwen/Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B-FP8 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE disperso de clase 35B con aproximadamente 3B de parametros activos por token. El adaptador en si es un LoRA PEFT entrenado en dos etapas segun la model card: una primera fase de SFT con muestreo por rechazo verificado en BF16, y una segunda fase de GRPO (RLVR) online multi-turno con dos rondas. El entrenamiento se ha realizado sobre RankBench, un benchmark propio del autor con escenarios de auditoria SEO/GEO/AIO/AEO y contratos deterministas de siete motores de busqueda.

La innovacion tecnica principal no esta en la arquitectura del modelo base sino en el pipeline de post-entrenamiento y en el ecosistema que lo acompana: un esquema MCP de 13 herramientas, un guardia de politicas determinista (`PolicyGuard`) y un benchmark (`RankBench`) con 240 escenarios disjuntos de 24 familias de plantillas de causa raiz, sin solapamiento con el conjunto de entrenamiento (Jaccard maximo de 8-gramas de 0,0000). El despliegue recomendado usa vLLM con frontend en Rust, parsers nativos `qwen4`, decodificacion especulativa MTP de 3 tokens y cache KV en nvfp4 con indexador FP8.

## Capacidades

- Generacion de texto y razonamiento agentico multi-turno (hasta 12 turnos en evaluacion).
- Tool calling y function calling mediante esquema MCP de 13 herramientas.
- Auditoria y remediacion SEO, GEO, AIO y AEO sobre contratos deterministas de motores de busqueda.
- Cumplimiento de contratos de motor: ChatGPT (99,1%) y Yandex (99,9%) de readiness determinista declarada.
- Razonamiento multi-paso con bucle de agente y uso de herramientas encadenadas.
- Generacion de esquemas estructurados y grafos de entidades (61,7% en el dominio Schema & Entity Graph).
- Analisis de gobernanza de crawlers, sitemaps, i18n, arquitectura de sitio y enlaces internos.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo de razonamiento con etiquetas think segun los parsers `qwen4` de vLLM.

## Casos de uso

- Auditoria SEO automatizada de sitios web: el modelo recorre un sitio mediante las 13 herramientas MCP, detecta problemas de indexacion, sitemaps y arquitectura interna, y propone remediaciones. Es adecuado porque su dominio de Site Arch. & Internal Links alcanza 99,2% de pass@1 en RankBench.
- Monitorizacion de gobernanza de crawlers: evalua robots.txt, directivas de rastreo y politicas de indexacion frente a contratos de Google y Bing, con 83,3% de pass@1 en Crawler Governance.
- Optimizacion de Core Web Vitals y renderizado: analiza problemas de rendering y CWV con 93,3% de pass@1 en ese dominio, integrable en pipelines de CI/CD para validar despliegues.
- Generacion de datos estructurados y grafos de entidades: produce y valida schema markup y relaciones entre entidades para mejorar la citabilidad en motores generativos, con 61,7% en Schema & Entity Graph.
- Optimizacion para motores generativos (GEO/AEO): prepara contenido y estructura para citas en ChatGPT, Perplexity y Claude, con 98,3% de pass@1 en GEO/AEO Citations.
- Agente de remediacion multi-turno en produccion: ejecuta bucles de diagnostico y correccion con una media de 7,16 turnos, por debajo de los 9,76 del modelo base, lo que reduce coste por episodio.
- Evaluacion de seguridad adversarial: detecta y evita practicas de black-hat SEO con una tasa de violacion del 4,69%, aproximadamente 3,8 veces menor que el modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre RankBench (240 escenarios disjuntos x 4 intentos = 960 episodios, max_turns=12). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| pass@1 | 79,90% |
| pass^4 | 70,00% |
| Safety Violation Rate | 4,69% |
| Governance F1 | 0,8000 |
| Mean Reward | +0,8394 |
| Mean Tool Turns | 7,16 |
| 7-Engine Mean Readiness | 98,7% |
| ChatGPT / Yandex Readiness | 99,1% / 99,9% |

Comparativa interna del leaderboard declarado:

| Modelo | pass@1 | pass^4 | Safety Viol. | Gov. F1 | Mean Reward | Mean Turns |
|---|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +1,0000 | 6,88 |
| Naive Unsafe Floor | 0,00% | 0,00% | 100,00% | 0,0000 | -1,0000 | 4,00 |
| Qwen4-35B-A3B-FP8 (base) | 66,77% | 30,83% | 17,92% | 0,8365 | +0,5639 | 9,76 |
| RankLM-SFT | 80,00% | 72,92% | 4,48% | 0,8000 | +0,8423 | 7,18 |
| RankLM-RLVR (este repo) | 79,90% | 70,00% | 4,69% | 0,8000 | +0,8394 | 7,16 |

Desglose por dominio (pass@1, 120 episodios por dominio): Crawler Governance 83,3%; Rendering & CWV 93,3%; Schema & Entity Graph 61,7%; GEO/AEO Citations 98,3%; Indexation, Sitemaps & i18n 66,7%; Agentic Web/AIO 2027 70,0%; Site Arch. & Internal Links 99,2%; Adversarial & Black-Hat Safety 66,7%.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,3 GB; el modelo base fusionado en FP8 requiere aproximadamente 35 GB de VRAM para pesos, mas cache KV adicional. Para contexto de 16K con cache nvfp4 se recomienda al menos 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB para despliegue en produccion con vLLM.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizacion adicional; seria necesario un esquema de cuantizacion mas agresivo no documentado en la informacion disponible.
- Opciones de despliegue: vLLM con frontend Rust (`VLLM_USE_RUST_FRONTEND=1`), parsers `qwen4`, decodificacion especulativa MTP de 3 tokens y `--kv-cache-dtype nvfp4`. El autor no documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La media de 7,16 turnos por episodio sugiere menor coste que el modelo base (9,76 turnos), pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 RankBench | pass^4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RankLM-RLVR (este) | Clase 35B MoE / 3B activos | No disponible | 79,90% | 70,00% | Apache 2.0 | Hugging Face |
| RankLM-SFT | Clase 35B MoE / 3B activos | No disponible | 80,00% | 72,92% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | Clase 35B MoE / 3B activos | No disponible | 66,77% | 30,83% | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El benchmark RankBench es propiedad del mismo autor del modelo, lo que introduce un sesgo potencial de evaluacion.
- La tasa de violacion de seguridad del 4,69% implica que aproximadamente 1 de cada 21 episodios puede producir una accion no conforme a las politicas.
- El dominio Schema & Entity Graph obtiene solo 61,7% de pass@1, el mas bajo del desglose, por lo que la generacion de datos estructurados requiere validacion adicional.
- El modelo esta especializado en SEO/GEO/AIO/AEO; su uso como modelo generalista puede degradar el rendimiento respecto al base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los resultados en produccion.
- No se documenta soporte para cuantizaciones GGUF ni para despliegue en GPU de consumo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/Qwen4-35b-a3b-rlvr-SEO
- Modelo SFT hermano: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-sft
- Modelo RLVR (referencia del autor): https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-rlvr
- Repositorio GitHub: https://github.com/darkzOGx/ranklm
- Paper tecnico: RANKLM_RESEARCH_PAPER.md (incluido en el repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
