# B-ostrov/PreCogKV-v1.0-Decider4B-Qwen38

## Resumen

PreCogKV-v1.0-Decider4B-Qwen38 es un adaptador de safetensors de 1,72 GB publicado por el usuario B-ostrov que implementa PreCogKV 1.0 (Precognitive KV-Cache Injection & Latent Prefill Teleportation). No es un modelo de lenguaje completo, sino un conjunto de proyectores y cabezas residuales que conectan un emisor de 4B no causal (perplexity-ai/pplx-decider-flash-v1.2) con la caché KV cuantizada y el indexador disperso de Qwen/Qwen3.8-Flash-Next en llama.cpp.

El objetivo es la comunicacion latente entre modelos: el "Decider" observa la peticion, decide con alta o baja confianza y, si la confianza es alta, inyecta directrices directamente en las representaciones internas del modelo "Main" (Qwen3.8) sin generar texto intermedio. Esto elimina el coste de tokens de razonamiento y reduce el uso de GPU del modelo principal en escenarios de tool calling y agentes.

La relevancia actual radica en que propone un mecanismo de prefill por teleportacion de caché KV y comparticion de estado latente entre modelos heterogeneos, inspirado en Swarm Telepathy (arXiv:2610.15095) y Cache-to-Cache / C2C (arXiv:2510.03215). El repositorio tiene 47 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de inyeccion de cache KV (proyector + tronco causal de 8 capas + cabezas residuales K/V) sobre Qwen3.8-Flash-Next con indexador disperso QSA |
| Parametros totales | 130,8M en el proyector de steering; tamano total del bundle 1,72 GB (desglose por fichero en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base Qwen3.8 se usa en Q4_K_XL con KV en q8_0; el adaptador se distribuye en safetensors (f16 presumiblemente) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PreCogKV 1.0 se compone de cinco artefactos: un Steering Projector (523 MB, 130,8M parametros con TokenKVBase y OverrideHead) que anade K=16 slots virtuales QSA KV+Indexer sin tocar texto ni GDN (26,9 ms en MPS); un Mapper Trunk de 8 capas causales (801 MB) que traduce los estados ocultos del Decider de 4B a las 12 capas QSA de Main y a su indexador disperso; dos cabezas residuales bidireccionales de clave y valor (137 MB cada una) condicionadas por 8 capas del Decider y los embeddings de tokens de Main; y un fichero de constantes y priors GDN (118 MB) con estadisticas de normalizacion y estados S_mean y conv RS_R-* de 36 capas.

El mecanismo se apoya en comunicacion latente cache-a-cache: el Decider evalua la confianza y, si es alta, el proyector inyecta la decision como slots KV virtuales en la cache de Main, evitando generar tokens de pensamiento. Si la confianza es baja, Main pausa y estudia por su cuenta. El adaptador no redistribuye pesos base: el usuario extrae token_embd.weight en f16 de su propio GGUF de Qwen3.8 con `precog-kv extract-embd` en unos 2 segundos. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Inyeccion de decisiones en la cache KV de un modelo Main sin generar texto intermedio (latent prefill teleportation).
- Tool calling y function calling con seleccion de herramientas zero-shot (12/12 herramientas nuevas en la evaluacion del proyector).
- Enrutamiento estructurado en 12 dominios en ingles y ruso mas JSON (478/479 en el mapper).
- Gate de formato: distingue entre entrada estructurada (MAP) y prosa (BYPASS) con 0% de falsos positivos en la evaluacion reportada.
- Soporte de agentes multi-paso y escenarios MCP con hasta 43 herramientas en 7 escenarios.
- Reduccion de tokens de razonamiento (hasta 11,7x menos en el benchmark Heavy MCP).
- Comunicacion latente en cluster mediante el runtime precog-kv-llama con soporte RDMA.
- Idiomas: ingles y ruso.

## Casos de uso

- Atencion al cliente con agentes: el Decider clasifica la intencion y, con alta confianza, inyecta la decision directamente en Main, reduciendo la latencia y el coste de tokens de razonamiento en conversaciones multi-turno.
- Orquestacion de tool calling en produccion: con 12/12 herramientas nuevas resueltas zero-shot, el adaptador permite anadir herramientas sin reentrenar y enrutar llamadas en pipelines de agentes.
- Enrutamiento estructurado de peticiones: el Format Gate separa entradas JSON/estructuradas de prosa libre con 0% de falsos mapeos, util para preprocesado en APIs.
- Despliegue en cluster con llama.cpp: el runtime precog-kv-llama permite modo single y cluster con RDMA, adecuado para servir Main y Decider en nodos separados.
- Reduccion de coste de GPU en inferencia agentica: el benchmark Heavy MCP reporta 3,79x menos GPU de Main y 2,59x mas rapidez de computo, relevante para entornos con presupuesto de VRAM limitado.
- Soporte bilingue en ingles y ruso: util para asistentes y agentes en mercados de habla rusa o inglesa con necesidad de enrutamiento estructurado.
- Aceleracion de prefill en produccion: la teleportacion de cache KV reduce el coste de inicializacion de contexto (ctx_init 10x mas rapido en el slice de transporte v2).

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (Q4_K_XL, KV q8_0):

| Suite | Puntuacion | Resultado clave |
|---|---:|---|
| Steering Projector 1.0 (7 categorias OOD) | 342/343 (99,7%) | 12/12 herramientas nuevas zero-shot, 12/12 contrafactuales, 20/20 no_tool_cf, 26,9 ms MPS |
| Structured Mapper 1.0 (12 dominios EN+RU + JSON) | 478/479 (99,8%) | 118/118 (100%) en 12 dominios estructurados no vistos, 360/361 JSON (0 GB kNN) |
| Format Gate 1.0 (16 dominios OOD) | 158/158 (100%) | 118/118 estructurado a MAP, 40/40 prosa a BYPASS (0% falso map) |
| Heavy MCP Battle (7 escenarios, 43 herramientas) | 7/7 (100%) | 3,79x menos GPU de Main (8,6 s vs 32,6 s), 2,59x mas rapido de computo (12,6 s), 11,7x menos tokens de pensamiento |
| 250-Task Live Benchmark (8 pistas, EN+RU) | 236/250 (94,4%) | 1,95x computo global (6,21 s vs 12,15 s), 2,72x Live MCP, 2,22x Chains, 1,56x Struct, 327.778 tokens omitidos, 0 hijacks |
| Transport v2 Engine Slice (28 tareas, 8 pistas) | 26/28 (92,9%) | 2,80x vs main_think (8,04 s vs 22,55 s), 3,92x menos GPU de Main, ctx_init 10x mas rapido, 0 ficheros en disco en el proyector |

## Requisitos de hardware

- VRAM estimada: el bundle ocupa 1,72 GB en disco; en memoria requiere ademas el modelo Main (Qwen3.8-Flash-Next en Q4_K_XL con KV q8_0) y el Decider de 4B. No se especifica VRAM total en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; la evaluacion del proyector se hizo en MPS (Apple Silicon) con 26,9 ms por operacion, y el runtime soporta modo cluster con RDMA.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del adaptador (1,72 GB) sugiere que si, pero depende del Main y del Decider.
- Opciones de despliegue: llama.cpp (con el parche precog-kv-llama v1.0.0), proxy compatible con OpenAI, modo single y modo cluster. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: en el slice de transporte v2, 8,04 s vs 22,55 s de main_think (2,80x); en Heavy MCP, 12,6 s de computo vs 32,6 s.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de comunicacion latente KV en la informacion proporcionada. Las referencias metodologicas son Swarm Telepathy (arXiv:2610.15095) y Cache-to-Cache / C2C (arXiv:2510.03215), pero no se aportan datos comparativos de rendimiento entre ellas y PreCogKV 1.0.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PreCogKV-v1.0-Decider4B-Qwen38 | 130,8M en proyector; bundle 1,72 GB | no disponible | apache-2.0 | Hugging Face + GitHub |
| Swarm Telepathy (referencia) | no disponible | no disponible | no disponible | paper arXiv |
| Cache-to-Cache / C2C (referencia) | no disponible | no disponible | no disponible | paper arXiv |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3.8-Flash-Next y pplx-decider-flash-v1.2, ademas del runtime precog-kv-llama y un GGUF de Qwen3.8 para extraer embeddings.
- Idiomas limitados a ingles y ruso; no hay soporte declarado de castellano.
- Los benchmarks son autoinformados por el autor y no se han verificado de forma independiente en la informacion disponible.
- Dependencia fuerte de llama.cpp y de un parche concreto (v1.0.0); cambios en el runtime pueden romper la compatibilidad.
- El autor no documenta sesgos conocidos, tasas de alucinacion ni comportamiento fuera de los dominios evaluados.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.8 y el Decider tienen sus propias licencias que deben verificarse por separado.
- El repositorio tiene muy poca traccion (47 descargas, 1 like) y fue creado el 2026-12-06; madurez y mantenimiento no estan garantizados.
- No se detalla el proceso de entrenamiento ni los datos usados, lo que dificulta evaluar la generalizacion fuera de los benchmarks reportados.

## Enlaces

- Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-v1.0-Decider4B-Qwen38
- GitHub runtime: https://github.com/b-ostrov/precog-kv-llama
- Modelo base Main: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base Decider: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Paper Swarm Telepathy: https://arxiv.org/abs/2610.15095
- Paper Cache-to-Cache / C2C: https://arxiv.org/abs/2510.03215
