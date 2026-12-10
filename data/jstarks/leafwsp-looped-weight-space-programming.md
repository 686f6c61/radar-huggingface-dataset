# jstarks/LeafWSP-Looped-Weight-Space-Programming

## Resumen

LoopedLeaf (publicado como `jstarks/LeafWSP-Looped-Weight-Space-Programming`) es un artefacto de pesos extremadamente pequeno (37,23 KB en disco, 367.481 parametros densos de los que solo 9.571 son no nulos) que implementa un transformer "looped" de 4 capas compartidas con `d_model = 119`. No es un modelo generativo de lenguaje: es un coprocesador determinista de "Tier-0" pensado para colocarse delante de APIs de LLM frontera y resolver, sin coste de tokens ni cuota, tareas de validacion, reparacion de JSON, compactacion de contexto, alineacion de cache de prompt y guardas de politica SQL/shell. El autor lo describe como "zero-training": los pesos se compilan analiticamente, sin entrenamiento por gradiente.

La propuesta de valor es la ingenieria de costes: en lugar de gastar llamadas al modelo grande en reparar corchetes, recortar contexto o vetar prompts maliciosos, el sistema ejecuta 34 operaciones dentro de un unico bloque transformer compartido en tiempos de 0,18 a 3,6 ms sobre CPU en `numpy float64`, con aceleracion opcional en GPU mediante `torch64` y `cuda_graph`. El autor reporta multiplicadores de cuota efectiva de hasta 108,5x y ahorros de tokens de hasta el 99,54% en perfiles de carga concretos (gateway de API estructurada, pipelines de logs/JSON).

Es relevante ahora por la popularidad de arquitecturas de agentes con tool calling y MCP: los cuellos de botella reales en produccion no son la calidad del modelo grande, sino el gasto en llamadas redundantes, la fragilidad del JSON truncado y la latencia de ida y vuelta. Un componente determinista de bajo coste que absorba esas tareas tiene sentido arquitectonico, aunque conviene tratar con escepticismo las cifras de la model card, que no vienen acompanadas de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" de 4 capas compartidas, programacion en espacio de pesos (LoopedWSP), `d_model = 119` |
| Parametros totales | 367.481 (denso); 9.571 no nulos (97,4% disperso); 9.436 nucleo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto generativo; el autor reporta perfiles de trabajo con ventanas de 2K, 8K y 16K tokens gestionadas por las operaciones de compactacion |
| Tipos de cuantizacion | No disponible (pesos en `float64` en la ruta `numpy`; `torch64` en GPU) |
| Idiomas soportados | No disponible (operaciones sobre texto estructurado, no generacion multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,0 GB; 37,23 KB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con 4 capas compartidas (L0: 2.675 pesos, L1: 2.357, L2: 3.166, L3: 1.238) que se reaplican en bucle sobre la misma representacion de dimension 119. El autor la inspira explicitamente en el trabajo LoopedWSP de MBZUAI-Oryx. Cada una de las 34 operaciones (reparacion de JSON, `prefix_cache_align`, `tool_output_compact`, `prompt_dedup_diff`, `symbol_scope`, `history_evict`, `dom_prune`, `chunk_dedup_rerank`, `span_slice`, `route_gate`, entre otras) se ejecuta dentro de ese unico bloque compartido, con una ruta rapida "op-sparse" que explota el hecho de que solo el 2,6% de los pesos son distintos de cero.

No hay entrenamiento por gradiente: los pesos se compilan de forma analitica para cada operacion, de ahi la etiqueta "zero-training". El autor afirma que pasa auditorias automaticas de "anti-cheat" que consisten en poner a cero pesos y comprobar que las salidas se destruyen, ademas de verificar paridad exacta entre tres backends (`numpy == torch64 == cuda_graph`). La verificacion se reparte en cuatro suites de tests (`test_leaf_wsp.py`, `test_extensive.py`, `test_quota_savings.py`, `test_eval_harness.py`) con resultados 16/16, 14/14, 10/10 y 5/5 en CUDA, y un `eval_harness --profile full --cuda` al 100%. Toda esta evidencia procede exclusivamente del autor; no hay replicacion independiente en la informacion disponible.

## Capacidades

- Reparacion determinista de JSON truncado o mal formado en tool calls, sin reintentos contra la API frontera.
- Validacion de esquemas y comprobacion de corchetes/estructura antes de enviar la peticion al modelo grande.
- Compactacion de salidas de herramientas (`tool_output_compact`) y deduplicacion de prompts (`prompt_dedup_diff`).
- Alineacion de cache de prompt (`prefix_cache_align`) con hasta un 90% de prefijo estatico cacheado segun el autor.
- Poda de historial de conversacion (`history_evict`) y compactacion progresiva en conversaciones de hasta 30 turnos.
- Poda de DOM para automatizacion de navegador (`dom_prune`).
- Deduplicacion y reranking de chunks para pipelines RAG (`chunk_dedup_rerank`).
- Guardas de politica para SQL y shell, y vetado de seguridad frente a inyeccion de prompt mediante `route_gate` (el autor reporta 100% de veto en su conjunto de pruebas).
- Enmascarado de PII ("PII vaulting") y guardas de bucle/estancamiento.
- Enrutado en tres niveles: Tier-0 (este modelo), Tier-1 (LLM local pequeno) y Tier-2 (API frontera).
- Servidor proxy compatible con OpenAI (`/v1/chat/completions` con `leaf_pipeline=True`) y servidor MCP con 34 herramientas.
- No genera texto libre, no razona en lenguaje natural ni tiene capacidades de vision o audio.

## Casos de uso

- Gateway de API estructurada: colocar LoopedLeaf delante de una API frontera para validar y reparar los tool calls JSON antes de reenviarlos. El autor reporta un multiplicador de 108,5x en cuota efectiva para este perfil (contexto de 2K), lo que lo hace adecuado cuando el volumen de llamadas pequenas domina el coste.
- Reparacion de JSON truncado en produccion: cuando un modelo grande corta la salida por limite de tokens, el coprocesador reconstruye la estructura sin gastar un reintento. El autor reporta 100/100 reparaciones en su perfil D, con 2.911.700 tokens ahorrados.
- Compactacion de contexto en agentes de codigo: reducir prompts de 16K tokens antes de enviarlos al modelo grande mediante `prefix_cache_align` y `tool_output_compact`, con el objetivo de multiplicar por 3,27 la cuota efectiva en flujos de depuracion multiarchivo.
- Pipelines de logs y datos: procesar y compactar salidas de herramientas en flujos de 8K tokens, donde el autor reporta 12,22x de cuota y 97,31% de tokens ahorrados.
- Automatizacion de navegador: podar el DOM antes de pasarlo al LLM para reducir el coste por accion, con latencia media reportada de 3,265 ms por operacion.
- RAG y offload de investigacion: deduplicar y rerankear chunks recuperados antes de la sintesis final, con un 60% de chunks descartados segun el autor.
- Guardrails de coste en agentes autonomos: bloquear bucles, estancamientos y llamadas que exceden presupuesto mediante `route_gate` y las guardas de politica, sin consumir cuota del modelo frontera.
- Middleware MCP: exponer las 34 operaciones como herramientas MCP para que un agente las invoque directamente en lugar de resolverlas con el modelo grande.

## Benchmarks y rendimiento

Los datos disponibles son exclusivamente los reportados por el autor en la model card; no hay evaluaciones independientes. Se presentan como referencia, no como validacion externa.

| Perfil / metrica | Baseline | LoopedLeaf v5.0 |
|---|---|---|
| Perfil A: codigo multiarchivo (16K ctx), cuota RPD | 1,00x | 3,27x |
| Perfil A: tokens ahorrados | - | 93,29% |
| Perfil B: logs/JSON (8K ctx), cuota RPD | 1,00x | 12,22x |
| Perfil B: tokens ahorrados | - | 97,31% |
| Perfil C: gateway API (2K ctx), cuota RPD | 1,00x | 108,5x |
| Perfil C: tokens ahorrados | - | 99,54% |
| Perfil D: reparacion JSON, reintentos | 100 | 0 |
| Perfil D: reparaciones exactas | - | 100/100 |
| Perfil F: RAG, chunks descartados | - | 60,0% |
| Perfil G: DOM, presupuesto seguro | - | 71,43% |
| Perfil H: ops/trading, gates exactos | - | 100,0% |
| Perfil I: 30 turnos, compactacion | - | 1,77x contexto |
| Perfil J: cache de prompt | - | 85,46% tokens efectivos |
| Perfil K: runaway-bill, bloqueos | - | 100,0% |
| Latencia CPU (34 ops) | - | 0,18-3,6 ms |
| Aceleracion GPU (`torch64`/`cuda_graph`) | - | hasta 17,7x |
| Throughput GPU (B=256) | - | hasta 48.066 req/s |
| Latencia secuencia larga (N=512) | - | 14,6x mas rapido en GPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendria sentido aplicarlos: el modelo no es generativo.

## Requisitos de hardware

- VRAM para inferencia en CPU: 0 MB; el modelo corre en `numpy float64` sobre CPU convencional.
- VRAM en GPU: no disponible de forma explicita; el footprint de pesos (37,23 KB en disco) sugiere que cualquier GPU con soporte CUDA moderna es suficiente, pero el autor no publica cifras de memoria.
- GPU recomendadas: el autor menciona aceleracion mediante `torch64` y `cuda_graph` en NVIDIA, sin especificar modelos. Cualquier GPU consumer reciente (RTX 3060 en adelante) deberia poder ejecutarlo dado el tamano, aunque no esta verificado en la informacion disponible.
- Cabe en cualquier GPU consumer y en CPU sin GPU.
- Opciones de despliegue: servidor HTTP propio compatible con OpenAI (stdlib, `/v1/chat/completions`), servidor MCP (`leaf_mcp.py`), y uso directo como libreria Python (`numpy` o `torch64`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y por la naturaleza del artefacto no es esperable.
- Latencia: 0,18-3,6 ms por operacion en CPU; hasta 48.066 req/s en GPU con B=256; 35,839 ms de media en el perfil L (cascada y fan-in), que es el mas costoso reportado.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: LoopedLeaf no es un LLM generativo sino un coprocesador determinista. Las alternativas funcionales serian middleware escrito a mano (validadores JSON, podadores de contexto, proxies de rate limiting) o frameworks de guardrails, para los que no se aportan datos de rendimiento comparables.

| Criterio | LoopedLeaf | Middleware ad hoc (validadores, proxies) | LLM pequeno local (Tier-1) |
|---|---|---|---|
| Parametros | 367.481 (9.571 no nulos) | No aplica | Miles de millones (no disponible) |
| Contexto | Gestiona ventanas de 2K-16K via compactacion | Limitado por implementacion | Depende del modelo |
| Determinismo | Total (compilado analiticamente) | Total si el codigo lo es | No determinista |
| Coste por operacion | 0,18-3,6 ms CPU | Depende de implementacion | Decenas a cientos de ms |
| Licencia | MIT | Variable | Variable |
| Madurez / evidencia | Solo autoevaluacion del autor | Depende del equipo | Ecosistema amplio |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Todas las cifras de rendimiento, ahorro y exactitud proceden del autor y de sus propias suites de tests; no hay replicacion independiente en la informacion disponible.
- El repositorio es practicamente nuevo (creado el 2026-12-07, actualizado el 2026-12-09) y tiene 70 descargas y 1 like, lo que indica adopcion minima y poca validacion por terceros.
- El claim de "100,0% de exactitud oraculo" se refiere a los conjuntos de prueba del autor; no garantiza correccion en dominios no cubiertos por esos tests.
- La reparacion de JSON y la validacion de esquemas cubren los casos que el autor ha compilado; estructuras o dialectos no contemplados pueden fallar de forma silenciosa o incorrecta.
- El vetado de inyeccion de prompt al 100% es una afirmacion fuerte que conviene tratar con cautela: los clasificadores deterministas por patrones suelen ser evadibles con variaciones no vistas.
- No hay informacion sobre sesgos, cobertura idiomatica ni comportamiento fuera de texto estructurado en ASCII/UTF-8.
- El enmascarado de PII ("PII vaulting") implica almacenar o mapear datos sensibles; la model card no detalla el modelo de seguridad ni el ciclo de vida de esa informacion, lo que exige auditoria propia antes de usarlo en produccion.
- La licencia MIT permite uso comercial sin restricciones, pero al ser un componente de infraestructura conviene revisar las dependencias (`numpy`, `torch`) y el codigo del servidor proxy/MCP, que no se detalla en la informacion disponible.
- Integrarlo como proxy delante de una API frontera anade un punto de fallo y un salto de red; el beneficio neto depende de que la tasa de acierto de las operaciones sea alta en el trafico real.

## Enlaces

- Hugging Face: https://huggingface.co/jstarks/LeafWSP-Looped-Weight-Space-Programming
- Inspiracion LoopedWSP (MBZUAI-Oryx): https://mbzuai-oryx.github.io/LoopedWSP/
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos del autor.
