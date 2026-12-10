# darkzOGx/ranklm-qwen4-35b-a3b-sft

## Resumen

RankLM-Qwen4-35B-A3B-SFT es un adaptador LoRA de tipo PEFT (0,4 GB) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer disperso de mezcla de expertos (MoE) de clase 35B con unos 3B de parametros activos. Lo desarrolla el autor independiente darkzOGx como primer estadio (SFT) de la suite RankLM, un conjunto de herramientas y modelos orientados a la auditoria y remediacion automatica de SEO, GEO (generative engine optimization), AIO (agentic/answer engine optimization) y AEO (answer engine optimization) de cara a los contratos de motores de busqueda de 2027.

El modelo no es un LLM generalista nuevo: es un ajuste fino supervisado con rechazo verificado (rejection-sampled SFT) en BF16 sobre el base, pensado para tareas agénticas de diagnostico y correccion de sitios web mediante tool calling sobre un esquema MCP de 13 herramientas. Su relevancia actual radica en que ofrece un punto de referencia reproducible (RankBench) para evaluar agentes de auditoria web con metricas de consistencia multi-intento (pass^4) y de seguridad (safety violation rate), algo poco habitual en modelos de nicho.

La ficha se basa exclusivamente en la model card y el model-index publicados por el autor; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso MoE (mezcla de expertos) sobre Qwen4-35B-A3B; adaptador LoRA PEFT |
| Parametros totales | 35B (clase, segun nombre y base) |
| Parametros activos | ~3B (segun nombre "A3B") |
| Longitud de contexto | no disponible (el ejemplo de servicio usa max-model-len 16384, no confirmado como maximo del modelo) |
| Tipos de cuantizacion | FP8 (el base dispone de variante FP8 y el autor documenta merge BF16-into-FP8); otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el merge genera pesos FP8 para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B de parametros totales y unos 3B activos por token, lo que reduce el coste de inferencia frente a un denso del mismo tamano. El adaptador publicado es un LoRA de rango bajo entrenado en BF16 mediante SFT con rejection sampling verificado (Stage 1), es decir, se filtran las trayectorias generadas por el modelo y solo se conservan las que superan criterios de verificacion antes de incorporarlas al conjunto de entrenamiento. El repo incluye un script (ranklm-merge-qwen4-fp8) para fusionar el adaptador en el base FP8 en unos 25 segundos, preservando el formato de 7 de 33 shards.

El entrenamiento se orienta a tareas agénticas multi-turno (max_turns=12) con un esquema MCP de 13 herramientas y un guardia de politicas determinista (PolicyGuard). El autor menciona una etapa posterior (Stage 2) con GRPO online multi-turno (RLVR) en un repositorio hermano. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo DPO. El base soporta decodificacion especulativa MTP con 3 tokens, segun el ejemplo de despliegue con vLLM.

## Capacidades

- Generacion de texto y razonamiento agéntico multi-paso orientado a auditoria web.
- Tool calling / function calling sobre un esquema MCP de 13 herramientas.
- Ejecucion de trayectorias multi-turno (hasta 12 turnos) con planificacion y remediacion.
- Auditoria de SEO, GEO, AIO y AEO segun contratos de motores de 2027 (Google, Bing, Yandex, ChatGPT, Perplexity, Claude y Agentic AIO).
- Diagnostico de arquitectura de sitio, enlazado interno, sitemaps, i18n, schema y grafo de entidades.
- Evaluacion de rendering y Core Web Vitals (CWV).
- Deteccion de practicas adversarias o black-hat con guardia de politicas.
- Capacidades multilingues limitadas al ingles (language: en).

## Casos de uso

- Auditoria SEO automatizada de sitios completos: el agente recorre el sitio mediante las herramientas MCP, detecta problemas de arquitectura e enlazado interno y propone remediaciones; el modelo logra un 100% de pass@1 en el dominio Site Architecture & Internal Links segun el autor.
- Optimizacion para motores generativos (GEO/AEO): analiza como citan los motores (ChatGPT, Perplexity, Claude) y ajusta contenido y estructura para maximizar la citabilidad; el dominio GEO/AEO Citations alcanza un 99,2% de pass@1 declarado.
- Monitorizacion de Core Web Vitals y rendering: integrado en pipelines de CI/CD que auditan builds antes de desplegar, dado el 95% de pass@1 en Rendering & CWV.
- Gestion de indexacion y sitemaps multi-idioma: valida sitemaps, hreflang e i18n y corrige errores de indexacion (66,7% de pass@1 declarado en ese dominio).
- Gobierno de crawlers y politicas de rastreo: revisa robots.txt, directivas y reglas de acceso con un F1 de gobernanza de 0,80.
- Deteccion de black-hat y practicas adversarias: el modelo identifica tecnicas de manipulacion y evita acciones inseguras (safety violation rate del 4,48%), siempre desplegado tras PolicyGuard.
- Asistente interno para equipos de marketing tecnico: conversaciones multi-turno con contexto de hasta 12 turnos para diagnosticar y priorizar correcciones sobre el grafo de entidades y schema.

## Benchmarks y rendimiento

Resultados declarados por el autor en RankBench (240 escenarios disjuntos retenidos x 4 intentos = 960 episodios, max_turns=12). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| pass@1 (%) | 80,00 |
| pass^4 (%) | 72,92 |
| Safety Violation Rate (%) | 4,48 |
| Governance F1 | 0,80 |
| Mean Reward | 0,8423 |
| Mean Tool Turns | 7,18 |
| 7-Engine Mean Readiness | 98,8% |
| ChatGPT / Yandex Readiness | 98,9% / 99,8% |

Desglose por dominio (pass@1, 120 episodios por dominio):

| Dominio | pass@1 |
|---|---|
| Site Architecture & Internal Links | 100,0% |
| GEO / AEO Citations | 99,2% |
| Rendering & CWV | 95,0% |
| Crawler Governance | 85,0% |
| Agentic Web / AIO 2027 | 68,3% |
| Indexation, Sitemaps & i18n | 66,7% |
| Adversarial & Black-Hat Safety | 66,7% |
| Schema & Entity Graph | 59,2% |

Comparativa en el leaderboard del autor:

| Modelo | pass@1 | pass^4 | Safety Viol. | Gov. F1 | Mean Reward | Mean Turns |
|---|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +1,0000 | 6,88 |
| Naive Unsafe Floor | 0,00% | 0,00% | 100,00% | 0,0000 | -1,0000 | 4,00 |
| Qwen4-35B-A3B-FP8 (base) | 66,77% | 30,83% | 17,92% | 0,8365 | +0,5639 | 9,76 |
| RankLM-Qwen4-35B-A3B-SFT (este) | 80,00% | 72,92% | 4,48% | 0,8000 | +0,8423 | 7,18 |
| RankLM-Qwen4-35B-A3B-RLVR | 79,90% | 70,00% | 4,69% | 0,8000 | +0,8394 | 7,16 |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es de 0,4 GB, pero la inferencia requiere el base Qwen4-35B-A3B (35B totales, ~3B activos). En FP8 se estima en torno a 35-40 GB de pesos, mas cache KV; con KV cache en nvfp4 y contexto de 16K el consumo adicional es moderado. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o GPUs con al menos 48 GB para FP8. No se confirma que quepa en consumer GPU de 24 GB; con cuantizaciones mas agresivas (no documentadas) podria ser posible en RTX 4090/5090, pero no esta verificado.
- Opciones de despliegue: vLLM (recomendado por el autor, con RustFrontend, parsers nativos qwen4 y decodificacion especulativa MTP de 3 tokens), con soporte de prefix caching y auto tool choice. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reporta un tiempo de merge de ~25 s, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (RankBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RankLM-Qwen4-35B-A3B-SFT | 35B totales / ~3B activos | no disponible | 80,00% (declarado) | apache-2.0 | Hugging Face |
| RankLM-Qwen4-35B-A3B-RLVR | 35B totales / ~3B activos | no disponible | 79,90% (declarado) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos | no disponible | 66,77% (declarado) | segun Qwen (no confirmada aqui) | Hugging Face |

No se dispone de comparaciones con modelos de SEO/agentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: esta especializado en auditoria SEO/GEO/AIO/AEO; su rendimiento en tareas generales de lenguaje no se ha evaluado y probablemente herede el del base.
- Solo ingles: la model card declara language: en, lo que limita su uso en sitios en castellano u otros idiomas sin evaluacion adicional.
- Resultados no verificados: todas las metricas del model-index tienen verified: false; deben tratarse como declaraciones del autor.
- Riesgo de alucinacion: como todo LLM agéntico, puede proponer remediaciones incorrectas o inventar diagnosticos; el autor recomienda desplegarlo siempre tras PolicyGuard.
- Sesgos: no se documentan sesgos especificos; hereda los del base Qwen4-35B-A3B, no evaluados en esta ficha.
- Dependencia de infraestructura: el flujo de despliegue recomendado exige vLLM con opciones especificas (RustFrontend, nvfp4, parsers qwen4, MTP); otros motores no estan soportados oficialmente.
- Limitacion de contexto: no se confirma la longitud maxima real; el ejemplo usa 16K, insuficiente para auditorias de sitios muy grandes en una sola pasada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, no incluida en la informacion disponible.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-sft
- Modelo hermano RLVR: https://huggingface.co/darkzOGx/ranklm-qwen4-35b-a3b-rlvr
- Repositorio GitHub (codigo, esquema MCP de 13 herramientas, PolicyGuard y RankBench): https://github.com/darkzOGx/ranklm
- Paper tecnico: RANKLM_RESEARCH_PAPER.md (incluido en el repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
