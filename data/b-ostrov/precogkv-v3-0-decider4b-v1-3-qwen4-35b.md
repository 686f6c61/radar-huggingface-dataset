# B-ostrov/PreCogKV-v3.0-Decider4B-v1.3-Qwen4-35B

## Resumen

PreCogKV-v3.0-Decider4B-v1.3-Qwen4-35B es un adaptador de safetensors de 710 MB (repo de 0,8 GB) publicado por el usuario B-ostrov que conecta el modelo `perplexity-ai/pplx-decider-flash-v1.3` (4B, emisor no causal) directamente con la caché KV cuantizada y el indexador disperso de `Qwen/Qwen4-35B-A3B` en llama.cpp. No redistribuye pesos base: el autor indica que `token_embd.weight` se extrae localmente del GGUF propio mediante `precog-kv extract-embd`.

La propuesta técnica es la inyección de KV-cache latente ("precognitive KV-cache injection" y "latent prefill teleportation"): un proyector de steering y un mapper causal traducen las capas del Decider a las 10 capas QSA del modelo principal, añadiendo slots KV virtuales al indexador sin texto intermedio. Se apoya en los trabajos citados Swarm Telepathy (arXiv:2610.15095) y Cache-to-Cache / C2C (arXiv:2510.03215).

Es relevante porque plantea una vía alternativa al enrutado clásico por texto para tool calling y razonamiento multi-paso: el Decider decide y el modelo principal actúa o pausa según la confianza. El ecosistema es muy incipiente (13 descargas, 1 like en el momento de la consulta) y requiere un runtime parcheado específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de inyección de KV-cache latente sobre Qwen4-35B-A3B (MoE con capas QSA dispersas y GDN); proyector de steering de 10 capas QSA + mapper causal de 6 bloques (d=1024, 16 cabezas) |
| Parametros totales | No disponible para el adaptador (710 MB en safetensors); el modelo base Qwen4-35B-A3B es de 35B totales según su nombre |
| Parametros activos | No disponible (el modelo base es A3B, ~3B activos según nomenclatura) |
| Longitud de contexto | No disponible de forma explícita; los benchmarks mencionan prefijos de 14K tokens (LONG14K) |
| Tipos de cuantizacion | Modelo base en Q8_0 con MTP y KV en q8_0; el adaptador se distribuye en safetensors (f16/f32 no especificado) |
| Idiomas soportados | Inglés (en) y ruso (ru) en la model card; los tags incluyen también árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); requiere GGUF del modelo base para llama.cpp |

## Arquitectura y entrenamiento

El adaptador se compone de tres ficheros: `precog_projector_v3.0.safetensors` (436 MB), con `TokenKVBase` y `OverrideHead` sobre 10 capas QSA y un ancla no léxica `[198]*4` para el caso sin herramienta, que añade K=16 slots virtuales de KV e indexador; `precog_mapper_v3.0.safetensors` (274 MB), un mapper causal unificado de 6 bloques que traduce 8 capas del Decider más los embeddings del modelo principal a las 10 capas QSA y a factores de decaimiento gamma de GDN de dimensión 30×32; y `precog_consts_v3.0.safetensors` (90 KB), con estadísticas de normalización y priors gamma (`gamma[30,32]`, mínimo 0,795, media 0,896, máximo 0,953).

El autor no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. La innovación declarada es la comunicación latente cache-to-cache: el Decider emite una decisión que se inyecta en las representaciones internas del modelo principal sin pasar por texto, con un mecanismo de confianza que decide entre actuar de inmediato o pausar y estudiar. El runtime necesario es el parche de llama.cpp `b-ostrov/precog-kv-llama` v1.2.1, con soporte para nodo único y clúster RDMA.

## Capacidades

- Tool calling y function calling mediante inyección latente de decisiones del Decider, con un ancla específica para el caso sin herramienta.
- Razonamiento multi-paso y control de bucles de agente (el autor reporta 3/3 en Loop Stop y 2/2 en URL-Guard en su slice de 35 tareas).
- Comunicación latente entre modelos (cache-to-cache) sin texto intermedio, con slots KV virtuales en el indexador disperso.
- Modo de decisión con umbral de confianza: alta confianza implica acción inmediata; baja confianza implica pausa y estudio por parte del modelo principal.
- Soporte multilingüe limitado a inglés y ruso según la model card (el tag de árabe no se refleja en el campo `language`).
- Decodificación especulativa mediante MTP nativo del modelo base dentro del flujo de decodificación latente.
- Ahorro de tokens de razonamiento: el autor reporta 4,6× y 5,2× menos caracteres o tokens de etiquetas think en sus pruebas.

## Casos de uso

- Agentes con tool calling de alta frecuencia: el Decider selecciona la herramienta y el modelo principal ejecuta, reduciendo tokens de razonamiento intermedios; el autor reporta 5,2× menos tokens de think en un slice de 35 tareas con 43 herramientas MCP.
- Automatización de navegador web: el autor documenta una auditoría en Amazon con CDP y dos GPU en paralelo, con 10 turnos frente a 13 del baseline y 50,62 s de tiempo total frente a 52,77 s.
- Enrutado condicional en pipelines de agentes: el umbral de confianza permite decidir entre respuesta directa y pausa de estudio, útil para separar consultas triviales de consultas que requieren razonamiento profundo.
- Reducción de coste de GPU en producción: al inyectar la decisión en la caché KV del modelo principal, se evita un prefill textual completo; el autor reporta 1,24× menos tiempo de GPU del modelo principal (3,04 s frente a 3,77 s).
- Despliegue en clúster con RDMA: el runtime soporta nodo único y clúster; el autor reporta 74,8 tok/s de media y 97,6 tok/s de pico en M3 Ultra con RoCEv2.
- Investigación en comunicación latente entre modelos: el adaptador sirve como implementación reproducible de las ideas de Swarm Telepathy y C2C sobre un modelo MoE cuantizado en llama.cpp.
- Clasificación y formateo estructurado: el autor reporta 158/158 en un Format Gate de 16 dominios fuera de distribución, con 118/118 estructurados mapeados y 40/40 en prosa derivados a bypass.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado | Detalle |
|---|---|---|
| Steering Projector 3.0 (offline OOD, 3 categorías) | 72/72 (100,0 %) | 32/32 natural, 24/24 contrafactual (`cf_nll=0,0020`), 16/16 herramientas zero-shot (`nat_nll=0,0008`), 0 fugas |
| NativeMapperV3 Stage 2 (offline, `doc=600`, `tail=0`) | 102/113 (90,3 %) | +69,9 pp sobre zero-shot (23/113 = 20,4 %); JSON 22/22, TOOL 7/7, DENSE 23/24, LONG14K 23/24 (24/24 sin recorte) |
| Format Gate 3.0 (16 dominios OOD) | 158/158 (100,0 %) | 118/118 estructurados a MAP, 40/40 prosa a BYPASS (0 % de mapeo falso) |
| Auditoría en navegador Amazon (Ardia CDP, 2 GPU) | 100 % (10 vs 13 turnos) | 50,62 s frente a 52,77 s (38,74 s frente a 42,66 s de LLM = 1,10×), 4,6× menos caracteres de etiquetas think, 86,4 % del Decider oculto en paralelo |
| Slice de 35 tareas en vivo (43 herramientas MCP, prefijo 14K) | 33/35 (slice 27/28) | Empata con vanilla (33/35), 1,24× menos GPU del principal (3,04 s vs 3,77 s), 5,2× menos tokens de think (7,3 vs 38,1), 0/35 fugas, 12.813 tokens omitidos |
| MTP nativo dentro de `/internal/swat` (Q8_0 + MTP) | 54,1 % (113/209) | 74,8 tok/s de media y 97,6 tok/s de pico en M3 Ultra MTL0 con Spark MCDMA RoCEv2 RDMA |

## Requisitos de hardware

- El adaptador ocupa 710 MB en disco (repo de 0,8 GB) y no redistribuye pesos base; el modelo base Qwen4-35B-A3B en Q8_0 con KV en q8_0 es el requisito dominante de memoria y VRAM.
- VRAM estimada para el adaptador: no disponible de forma explícita; los 710 MB de safetensors más las estructuras KV virtuales (K=16 slots) sugieren un sobrecoste pequeño frente al modelo base.
- GPU recomendadas: no disponibles de forma explícita; el autor reporta pruebas en M3 Ultra (MTL0) con un nodo Spark y RDMA RoCEv2. No hay datos para A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible; el autor no documenta pruebas en RTX 4090 ni similares.
- Opciones de despliegue: llama.cpp con el parche `b-ostrov/precog-kv-llama` v1.2.1, que incluye runtime, proxy compatible con OpenAI y soporte de clúster RDMA. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 74,8 tok/s de media y 97,6 tok/s de pico en decodificación latente SWAT con MTP sobre M3 Ultra MTL0 y Spark MCDMA RoCEv2; 50,62 s de extremo a extremo en la auditoría de navegador con dos GPU.

## Comparativa con modelos similares

No hay modelos directamente comparables publicados con la misma técnica de inyección latente de KV-cache. Se comparan las alternativas más cercanas por función (enrutado y tool calling sobre un modelo principal).

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreCogKV-v3.0-Decider4B-v1.3-Qwen4-35B | Adaptador 710 MB sobre base 35B-A3B | Prefijos de 14K reportados | Inyección latente de KV-cache del Decider en el modelo principal | Apache 2.0 | Hugging Face, 13 descargas |
| PreCogKV-v2.0-Decider4B-Qwen38 | Adaptador sobre Qwen38 | No disponible | Versión previa con estados GDN de 118 MB | No disponible | Hugging Face |
| PreCogKV-v1.0-Decider4B-Qwen38 | Adaptador sobre Qwen38 | No disponible | Primera versión | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | MoE con QSA dispersa y GDN, sin inyección latente | No disponible en la información | Hugging Face |
| perplexity-ai/pplx-decider-flash-v1.3 | 4B | No disponible | Emisor no causal para decisiones | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Ecosistema muy incipiente: 13 descargas y 1 like en el momento de la consulta; no hay validación independiente de los benchmarks del autor.
- Requiere un runtime parcheado específico (`b-ostrov/precog-kv-llama` v1.2.1) y no funciona con llama.cpp estándar ni con vLLM, Ollama o TGI según la información disponible.
- No redistribuye pesos base: hay que extraer `token_embd.weight` del GGUF propio de Qwen4-35B-A3B, lo que añade un paso de preparación y una dependencia de versión del GGUF.
- Idiomas limitados a inglés y ruso en la model card; el tag de árabe no está respaldado por el campo `language`. No hay evaluación multilingüe publicada.
- Los benchmarks son mayoritariamente offline y de un único autor; el slice en vivo de 35 tareas empata con vanilla (33/35), no lo supera.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo ni tasas de alucinación.
- La licencia Apache 2.0 del adaptador no cubre necesariamente los pesos base de Qwen4-35B-A3B ni del Decider, cuyas licencias no se detallan en la información disponible.
- La técnica depende de umbrales de confianza del Decider; no se documentan curvas de calibración ni comportamiento ante dominios muy alejados de los 16 evaluados en el Format Gate.
- El contexto máximo del modelo base no está especificado; los 14K de los benchmarks son prefijos de prueba, no una garantía de ventana máxima.

## Enlaces

- Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-v3.0-Decider4B-v1.3-Qwen4-35B
- Runtime y parche de llama.cpp: https://github.com/b-ostrov/precog-kv-llama
- Modelo base Decider: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release previa v2.0: https://huggingface.co/B-ostrov/PreCogKV-v2.0-Decider4B-Qwen38
- Release previa v1.0: https://huggingface.co/B-ostrov/PreCogKV-v1.0-Decider4B-Qwen38
- Paper Swarm Telepathy: https://arxiv.org/abs/2610.15095
- Paper Cache-to-Cache (C2C): https://arxiv.org/abs/2510.03215
