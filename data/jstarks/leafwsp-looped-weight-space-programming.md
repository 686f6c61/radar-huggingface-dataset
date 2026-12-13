# jstarks/LeafWSP-Looped-Weight-Space-Programming

## Resumen

LoopedLeaf (publicado como `jstarks/LeafWSP-Looped-Weight-Space-Programming`) es un artefacto de pesos safetensors de 671.164 parametros totales (15.735 pesos no nulos, un 97,66 % de esparsidad) que el autor describe como un transformer "loopado" de 4 capas con `d_model = 141`, programado analiticamente en el espacio de pesos (Weight-Space Programming) sin entrenamiento por gradiente. No es un modelo generativo de lenguaje: es un coprocesador determinista de "Tier-0" pensado para ejecutarse delante de APIs de LLM frontera y resolver, en CPU y en el orden de milisegundos, operaciones auxiliares como reparacion de JSON truncado, validacion de esquemas, triaje de trazas y fallos de CI, compactacion de logs, alineacion de cache de prompt o gates de politica SQL/shell.

La propuesta es reducir consumo de cuota y tokens de APIs caras descargando esas operaciones a un artefacto de 48,58 KB que cabe en memoria y no requiere GPU. El autor reporta 56 operaciones ejecutadas dentro de un unico bloque transformer compartido, con latencias de 0,24 a 3,46 ms en CPU (numpy float64) y exactitud verificada contra un oraculo del 100 % en los perfiles que documenta. La inspiracion declarada es el trabajo LoopedWSP de MBZUAI-Oryx.

Es relevante ahora porque el patron de "cascada de modelos" (enrutar tareas triviales a modelos pequenos o a programas deterministas y reservar el modelo frontera para lo dificil) se ha consolidado como estrategia de control de costes en agentes. LoopedLeaf se posiciona como el escalon mas barato de esa cascada, con proxy compatible con OpenAI (`/v1/chat/completions`) y soporte MCP. Conviene tratar las cifras de la model card como afirmaciones del autor, no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer loopado (4 capas compartidas, `d_model = 141`), programado en espacio de pesos (LoopedWSP); sin entrenamiento por gradiente |
| Parametros totales | 671.164 |
| Parametros activos | 15.735 pesos no nulos (97,66 % de esparsidad); no es MoE |
| Longitud de contexto | No disponible (el autor cita ventanas de trabajo de 2K, 8K y 16K en sus perfiles de evaluacion, pero no se declara una longitud de contexto formal) |
| Tipos de cuantizacion | No disponible; ejecucion en `numpy float64` y `torch64` / `cuda_graph` segun el autor |
| Idiomas soportados | No disponible (el modelo no es generativo de lenguaje natural; opera sobre texto estructurado, codigo, JSON, logs y SQL/shell) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `safetensors`); repo de 0,0 GB, artefacto de 48,58 KB |

## Arquitectura y entrenamiento

La arquitectura es un transformer loopado: un unico bloque de 4 capas que se reaplica iterativamente (weight sharing entre iteraciones) con dimension de modelo 141. La innovacion central es el "Weight-Space Programming": los pesos no se obtienen por descenso de gradiente sino que se compilan analiticamente para implementar 56 operaciones deterministas dentro de ese bloque compartido. El autor afirma que auditorias automaticas de "weight-zeroing" (poner a cero pesos y comprobar que las salidas se destruyen) confirman que las operaciones dependen realmente de los pesos y no de logica externa, y que existe paridad exacta entre tres backends (`numpy == torch64 == cuda_graph`).

No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO, porque no hay entrenamiento supervisado en el sentido habitual. El autor cita como referencia el trabajo LoopedWSP de MBZUAI-Oryx. Entre los elementos tecnicos destacables estan el uso de grafos CUDA para acelerar lotes (`B=256`, hasta 28.119,5 req/s segun el autor), la ejecucion en CPU sin VRAM y un enrutador de tres niveles (`route_gate`) que decide entre Tier-0 (LoopedLeaf), Tier-1 (LLM local pequeno) y Tier-2 (API frontera), con veto de seguridad declarado del 100 % frente a prompt injection.

## Capacidades

- Ejecucion determinista de 56 operaciones auxiliares sobre texto estructurado, codigo y datos, sin generacion libre de lenguaje.
- Reparacion de JSON truncado y de tool calls incompletos (`Profile D`: de 100 reintentos de API a 0).
- Validacion y minificacion de esquemas, empaquetado de deltas de conversacion y compactacion de salidas de herramientas.
- Triaje de trazas y fallos: `py_traceback_slice`, `pytest_failure_triage`, `log_trace_cluster_fold`, `import_call_graph_slice`.
- Fusiones de tres vias (3-way merge), triaje de diffs de PR y de pipelines de CI polyglot.
- Alineacion de cache de prompt (`prefix_cache_align`), deduplicacion de prompts (`prompt_dedup_diff`) y eviccion de historial (`history_evict`).
- Poda de DOM para automatizacion de navegador (`dom_prune`) y deduplicacion/reranking de chunks para RAG (`chunk_dedup_rerank`, `span_slice`).
- Comprobaciones de politica SQL y shell.
- Enrutamiento en cascada de tres niveles con gates de politica y control de presupuesto.
- Proxy compatible con OpenAI (`/v1/chat/completions`) y soporte nativo de MCP.
- Sin soporte declarado de tool calling generativo, agentes multi-paso por si mismo ni capacidades multimodales: actua como componente dentro de un agente, no como el agente.

## Casos de uso

- Reparacion de tool calls truncados en produccion: cuando un LLM frontera devuelve un JSON incompleto por limite de tokens, LoopedLeaf lo repara en menos de 4 ms en CPU, evitando reintentos contra la API y el consumo de cuota asociado. Es adecuado porque la operacion es determinista y verificable.
- Gateway de API estructurada: validacion de esquemas, minificacion y normalizacion de payloads antes de enviarlos al modelo caro, con el autor reportando hasta 217 veces de extension de cuota efectiva en su perfil de 2K de contexto.
- Triaje de CI y debugging: procesar tracebacks de Python, fallos de pytest y diffs de PR para extraer solo el fragmento relevante antes de consultar al LLM, reduciendo el volumen de tokens de entrada.
- Compactacion de logs y datos de pipeline: agrupar y plegar lineas de log repetitivas en pipelines de observabilidad, con el autor reportando un 99,73 % de tokens ahorrados en su perfil de 8K.
- RAG y research: deduplicar y rerankear chunks recuperados y recortar spans antes de la sintesis final, reduciendo el coste por consulta.
- Automatizacion de navegador: podar el DOM antes de pasarlo a un agente, manteniendo el presupuesto de contexto bajo control.
- Guardrails y control de coste de agentes: bloquear acciones peligrosas o fuera de presupuesto en el enrutador Tier-0 antes de que lleguen al modelo frontera.
- Alineacion de cache de prompt en IDE y agentes: reordenar y estabilizar prefijos para maximizar aciertos de cache del proveedor.

## Benchmarks y rendimiento

Los datos disponibles son afirmaciones del autor en la model card, sin verificacion independiente. Se reproducen tal cual:

| Perfil | Metrica reportada | Valor |
|---|---|---|
| A: coding multiarchivo (16K) | Extension de cuota (RPD) | 9,23x |
| B: logs/JSON/data pipeline (8K) | Extension de cuota (RPD) | 36,67x |
| C: gateway de API estructurada (2K) | Extension de cuota (RPD) | 217,0x |
| D: reparacion de JSON truncado | Reintentos de API | de 100 a 0 |
| F: RAG y research | Latencia media | 2,755 ms |
| G: automatizacion de navegador | Latencia media | 3,191 ms |
| H: ops, trading y quota-governor | Latencia media | 1,441 ms |
| I: compactacion rolling de 30 turnos | Ahorro de entrada | 43,53 % |
| J: cache de prompt e IDE | Tokens efectivos ahorrados | 85,46 % |
| M: debug Python y pytest | Tokens de traza ahorrados | 85,66 % |
| P: sesion proxy `--autopilot` | Slot Tier-0 | 50,0 % (5,448 ms) |
| Q: CI polyglot y diffs de PR | Tokens CI/diff ahorrados | 89,11 % |
| R: cascada de tres niveles | Descarga a Tier-0/1 | 80,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendrian sentido para este artefacto.

## Requisitos de hardware

- VRAM: 0 MB en CPU; el artefacto ocupa 48,58 KB en disco y se ejecuta en `numpy float64`.
- GPU: opcional. El autor reporta aceleracion de hasta 9,6x con `torch64` y grafos CUDA en secuencias largas (`N~512`) y lotes altos (`B=256`, hasta 28.119,5 req/s). No especifica modelos de GPU concretos.
- GPU de consumo: irrelevante para el caso base; cualquier GPU NVIDIA con soporte CUDA puede acelerar el camino opcional.
- Despliegue: se distribuye como proxy compatible con OpenAI y servidor MCP; el autor menciona ejecucion en CPU pura y backends numpy/torch/CUDA graph. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia: 0,24 a 3,46 ms por operacion en CPU segun el autor; el perfil de cascada de tres niveles reporta 42,659 ms de media por incluir llamadas a modelos de niveles superiores.

## Comparativa con modelos similares

No hay modelos comparables directos en el catalogo habitual de Hugging Face: LoopedLeaf no es un LLM generativo sino un coprocesador determinista. Las alternativas funcionales serian:

| Alternativa | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopedLeaf (este modelo) | Transformer loopado programado en espacio de pesos | 671.164 totales / 15.735 no nulos | No disponible | MIT | 56 operaciones deterministas, CPU, 48,58 KB |
| LLM pequeno local (p. ej. modelos de 1-4B) | Transformer decoder generativo | Miles de millones | 4K-128K | Variable | Mas flexible, mucho mas costoso y no determinista |
| Reglas y parsers escritos a mano | Codigo determinista | N/A | N/A | N/A | Misma funcion para operaciones concretas, sin capa de transformer |
| Modelo frontera via API | LLM generativo | No publico | 128K-1M | Propietaria | Mayor calidad general, coste y latencia muy superiores |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona de forma abierta y no responde preguntas generales. Usarlo fuera de sus 56 operaciones no tiene sentido.
- Las cifras de rendimiento, ahorro y exactitud son afirmaciones del autor en la model card; no se ha localizado verificacion independiente.
- La model card esta redactada en tono promocional (insignias, multiplicadores de cuota) y contiene afirmaciones fuertes ("100,0 % exacto", "anti-cheat verificado") que conviene validar en el propio entorno antes de adoptarlas en produccion.
- No se documentan sesgos, porque el artefacto no aprende de datos; el riesgo esta en que las operaciones deterministas fallen de forma silenciosa ante entradas fuera de distribucion.
- No se declara longitud de contexto formal ni idiomas soportados; el comportamiento con texto no ingles o con estructuras atipicas no esta documentado.
- Dependencia de la API compatible con OpenAI y de MCP: cambios en esos protocolos pueden romper la integracion del proxy.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias transitivas (numpy, torch) y el cumplimiento de las licencias de los modelos frontera con los que se combine.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos; verificar la vigencia de la version v7.0 antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/LeafWSP-Looped-Weight-Space-Programming
- Referencia citada por el autor (LoopedWSP, MBZUAI-Oryx): https://mbzuai-oryx.github.io/LoopedWSP/
