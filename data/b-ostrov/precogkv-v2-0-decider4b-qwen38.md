# B-ostrov/PreCogKV-v2.0-Decider4B-Qwen38

## Resumen

PreCogKV-v2.0-Decider4B-Qwen38 es un adaptador de safetensors de 1,72 GB publicado por el usuario B-ostrov que implementa la tecnica PreCogKV 2.0 (Precognitive KV-Cache Injection & Latent Prefill Teleportation). No es un modelo de lenguaje autonomo, sino un conjunto de pesos que conecta un modelo emisor no causal de 4B parametros (perplexity-ai/pplx-decider-flash-v1.2) directamente con la cache KV cuantizada, el indexador disperso y el estado recurrente GDN de Qwen/Qwen3.8-Flash-Next en llama.cpp. El objetivo es inyectar contextos largos estructurados (esquemas de herramientas, historiales multi-turno) sin reprocesar el prefijo completo.

La relevancia del adaptador radica en su enfoque de comunicacion latente cache-a-cache: en lugar de transmitir texto entre modelos, transfiere estados ocultos y entradas de cache KV, lo que reduce el coste de prefill en escenarios de agentes con prefijos largos (2K a 16K tokens). El autor reporta mejoras medibles en perplejidad sobre documentos retenidos y una tasa de exito del 94,5% en un benchmark en vivo con cuantizacion Q4_K_XL.

El modelo se distribuye bajo licencia Apache 2.0, no redistribuye pesos base (el usuario debe extraer el embedding de su propio GGUF) y esta orientado a entornos de agentes con tool calling, atencion dispersa y comunicacion entre instancias. La model card declara soporte para ingles y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de inyeccion KV-cache sobre transformer hibrido con Gated DeltaNet (base Qwen3.8-Flash-Next); proyector de steering y mapper causal de 8 capas |
| Parametros totales | Aproximadamente 130,8M en el proyector de steering; el resto de componentes suma 1,72 GB en safetensors (desglose por fichero en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prefijos estructurados de 2K a 16K tokens; benchmark retenido a 14.056 tokens |
| Tipos de cuantizacion | Base en UD-Q4_K_XL con cache KV q8_0; pesos del adaptador en safetensors (f16 y bf16 segun componente) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); requiere GGUF del modelo base para extraer token_embd.weight |

## Arquitectura y entrenamiento

El adaptador se compone de varios modulos entrenados de forma separada. El Steering Projector 2.0 (499 MiB, 130,8M parametros) sustituye los tokens virtuales lexicos de la version 1.0 por slots de steering no lexicos [198]*4, con K=16 slots QSA virtuales y sin tocar el estado GDN. El Mapper Trunk 1.0 (764 MiB, congelado) es un tronco causal de 8 capas que traduce los estados ocultos del Decider 4B a las 12 capas QSA del modelo principal y a su indexador disperso. A ello se suman dos cabezas residuales bidireccionales de clave y valor (131 MiB cada una) entrenadas con entropia cruzada conjunta y similitud coseno invariante a escala sobre prefijos universales de 2K a 16K.

El entrenamiento se realizo sobre ocho prefijos largos universales y diversos en dominio (DevOps, SQL, Git, CRM, Cloud, Seguridad, Finanzas) con esquemas de herramientas e historiales multi-turno, sin solapamiento con el catalogo MCP retenido de 43 herramientas y 14K tokens. La model card declara reducciones de perplejidad del 45% en el conjunto retenido LONG14K, del 48% en la clase TOOL y del 23% en tablas DENSE de negativos duros. Se incluye una puerta de retencion GDN aprendida por cabeza (gamma[36, 48], 14 KB) que mezcla el estado inicial recurrente con una media precalculada, y el transporte v2 admite decodificacion especulativa MTP nativa con K=4 en llama.cpp.

## Capacidades

- Inyeccion de cache KV latente: transfiere prefijos estructurados completos al estado interno del modelo principal sin re-tokenizar ni re-procesar el texto.
- Steering no lexico: controla el modo de respuesta (por ejemplo, respuesta directa sin herramientas) mediante slots virtuales, sin filtrar frases en ingles a respuestas en ruso.
- Tool calling: el mapper traduce esquemas de herramientas y produce entradas de cache alineadas con las capas QSA y el indexador disperso del modelo principal.
- Razonamiento multi-paso en agentes: soporta flujos con multiples llamadas a herramientas sobre prefijos largos mantenidos en cache.
- Comunicacion entre instancias: implementa el paradigma cache-to-cache y swarm telepathy descrito en los papers de referencia.
- Extraccion de embeddings local: comando precog-kv extract-embd para obtener token_embd.weight desde el GGUF propio del usuario.
- Compatibilidad con decodificacion especulativa MTP nativa en llama.cpp.
- Capacidades multilingues limitadas a ingles y ruso segun la model card.

## Casos de uso

- Agentes con tool calling sobre catalogos grandes: el adaptador inyecta un esquema de 43 herramientas y su historial como prefijo estructurado de 14K tokens, evitando recalcular el prefill en cada turno y reduciendo la perplejidad del conjunto retenido a 0,021.
- Orquestacion multi-agente con comunicacion latente: un emisor de 4B transmite su estado oculto directamente a la cache del modelo principal, lo que permite coordinacion entre instancias sin serializar texto intermedio.
- Asistentes con contexto documental largo: prefijos de 2K a 16K tokens de documentacion DevOps, SQL o financiera se teleportan a la cache, manteniendo coherencia en conversaciones multi-turno.
- Despliegue en cluster con RDMA: el runtime precog-kv-llama incluye soporte para nodo unico y cluster RDMA, adecuado para servir agentes con prefijos compartidos entre replicas.
- Respuestas directas sin herramientas en entornos rusoparlantes: el steering no lexico elimina las fugas de frases en ingles que ocurrian en la version 1.0, con 0 de 35 fugas en pruebas en vivo.
- Aceleracion de pipelines de inferencia en llama.cpp: la integracion con MTP especulativo alcanza 51,9 tok/s de media y 72,6 tok/s de pico con una tasa de aceptacion de borrador del 64,8%.
- Prototipado de investigacion en comunicacion latente: sirve como implementacion de referencia de las tecnicas de los papers arXiv:2610.15095 y arXiv:2510.03215 sobre modelos Qwen.

## Benchmarks y rendimiento

| Suite | v1.0 / v6 base | v2.0 final | Mejora clave |
|---|---:|---:|---|
| Steering Projector OOD (72 tareas contrafactuales y nativas) | 99,7% (con fugas lexicas) | 72/72 (100,0%) | 0/35 fugas de frases en ingles, cf_nll=0,000, nat_nll=0,000 |
| Mapper base82 (JSON 22 + OOD 24 + TOOL 12 + DENSE 24) | 82/82 (100,0%) | 82/82 (100,0%) | NLL TOOL 0,092 a 0,048 (-48%); NLL DENSE 0,013 a 0,010 (-23%) |
| Retenido LONG14K MCP (24 documentos no vistos tras prefijo de 14.056 tokens) | 23/24 (0,038) | 23/24 (0,021) | -45% de NLL con 0% de solapamiento con el catalogo MCP de 43 herramientas |
| Suite combinada de 106 tareas | 105/106 | 105/106 (99,1%) | Sin regresiones frente a v1.0 |
| En vivo Q4_K_XL (S01..S55, prefix_at=14.056) | No disponible | 52/55 (94,5%) | Nuevo record en vivo del autor |

Los datos proceden de la model card y corresponden a verificacion offline y retenida sobre Qwen3.8-Flash-Next-NVFP4 en hardware Spark GB10. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 1,72 GB en disco; la inferencia requiere ademas el modelo base Qwen3.8-Flash-Next en UD-Q4_K_XL con cache KV q8_0, cuyo consumo depende del tamano del prefijo (hasta 16K tokens).
- GPU recomendadas: el autor reporta pruebas en Spark GB10; para el modelo base cuantizado se recomiendan GPU con al menos 24 GB de VRAM, como RTX 4090, L40S, A100 o H100, segun la longitud de prefijo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas con el modelo base en Q4_K_XL y cache q8_0, siempre que se limite la longitud de prefijo.
- Opciones de despliegue: llama.cpp con el parche del repositorio b-ostrov/precog-kv-llama (nodo unico y cluster RDMA), proxy compatible con OpenAI incluido en el mismo repositorio.
- Latencia y throughput: 51,9 tok/s de media y 72,6 tok/s de pico con MTP especulativo K=4 y 64,8% de tasa de aceptacion de borrador, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreCogKV-v2.0-Decider4B-Qwen38 | Aproximadamente 130,8M en proyector; 1,72 GB total | Prefijos de 2K a 16K | Inyeccion KV latente sobre Qwen3.8-Flash-Next | Apache 2.0 | Hugging Face y GitHub del autor |
| PreCogKV-v1.0-Decider4B-Qwen38 | No disponible | No disponible | Version previa con steering lexico | Apache 2.0 | Hugging Face |
| pplx-decider-flash-v1.2 | 4B (emisor no causal) | No disponible | Modelo emisor de estados ocultos | No disponible | Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | Modelo principal receptor con atencion dispersa y GDN | No disponible | Hugging Face |

No se dispone de datos publicos de benchmarks comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a rol, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen3.8-Flash-Next y el emisor pplx-decider-flash-v1.2, ademas del parche de llama.cpp del autor.
- Los pesos base no se redistribuyen: es necesario extraer token_embd.weight del GGUF propio, lo que anade un paso de preparacion.
- Cobertura linguistica limitada a ingles y ruso; no se declaran otros idiomas.
- Los benchmarks reportados son del autor y se centran en tareas internas (steering, mapper, LONG14K); no hay evaluaciones independientes ni resultados en suites estandar.
- Riesgo de alucinacion y de deriva en la inyeccion latente cuando el prefijo excede el rango entrenado de 16K tokens.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por la comunidad es practicamente nula.
- La licencia Apache 2.0 permite uso comercial, pero el cumplimiento depende tambien de las licencias de los modelos base y del runtime.
- El soporte de cluster RDMA y el proxy OpenAI son componentes del repositorio del autor, sin garantias de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-v2.0-Decider4B-Qwen38
- Version anterior v1.0: https://huggingface.co/B-ostrov/PreCogKV-v1.0-Decider4B-Qwen38
- Repositorio de runtime y parche llama.cpp: https://github.com/b-ostrov/precog-kv-llama
- Modelo emisor: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Modelo base receptor: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper Swarm Telepathy: https://arxiv.org/abs/2610.15095
- Paper Cache-to-Cache (C2C): https://arxiv.org/abs/2510.03215
