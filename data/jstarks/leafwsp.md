# jstarks/LeafWSP

## Resumen

LoopedLeaf (publicado como `jstarks/LeafWSP`) es un artefacto de pesos safetensors de 37 KB que el autor presenta como un transformer "looped" programado en espacio de pesos (Looped Weight-Space Programming), entrenado de forma analitica sin descenso de gradiente. No es un modelo de lenguaje generativo: es un coprocesador determinista de "Tier-0" pensado para colocarse delante de APIs de LLM frontera y resolver tareas acotadas (reparacion de JSON, validacion de esquemas, poda de contexto, alineacion de cache de prompt, guardas de bucles, enmascarado de PII, comprobaciones de politica SQL/shell) sin consumir cuota del modelo grande.

La arquitectura declarada es un bloque transformer compartido de 4 capas con `d_model = 119`, 9.571 pesos no nulos (de 367.481 densos, un 97,4 % de esparsidad), ejecutable en CPU con numpy float64 y acelerable en GPU via torch64 y CUDA graphs. El autor lo inspira en el trabajo LoopedWSP de MBZUAI-Oryx y lo empaqueta con un proxy compatible con `/v1/chat/completions` y un servidor MCP de 34 herramientas.

Es relevante en el nicho de la orquestacion de agentes: propone desplazar operaciones deterministas fuera del modelo frontera para multiplicar la cuota efectiva de peticiones por dia y reducir tokens de entrada. Conviene tratarlo con cautela: las cifras de rendimiento provienen exclusivamente de la model card del autor, no hay benchmarks independientes ni informacion sobre datos de entrenamiento en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (4 capas compartidas, `d_model = 119`), programacion en espacio de pesos (WSP), sin entrenamiento por gradiente |
| Parametros totales | 367.481 (forma densa); 9.571 pesos no nulos (97,4 % esparsidad) |
| Parametros activos | no disponible (no es MoE; el termino "activos" no aplica) |
| Longitud de contexto | no disponible (perfiles de trabajo citados de 2K, 8K y 16K tokens, sin limite formal declarado) |
| Tipos de cuantizacion | no disponible; ejecucion en numpy float64 y torch64 (precision doble), sin variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (operaciones sobre texto estructurado, no generacion libre) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,0 GB; huella en disco declarada de 37,23 KB) |

## Arquitectura y entrenamiento

El modelo se describe como un transformer con cuatro capas compartidas en bucle (`L0: 2675`, `L1: 2357`, `L2: 3166`, `L3: 1238` pesos no nulos; 9.436 en el nucleo y 9.571 en total). La innovacion declarada es la programacion en espacio de pesos: en lugar de ajustar pesos por descenso de gradiente, el autor compila analiticamente cada peso para que el bloque compartido implemente 34 operaciones deterministas distintas. El modelo es, por tanto, un programa con forma de red neuronal, no un modelo entrenado con corpus.

No se especifica numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF/DPO; el autor afirma explicitamente "zero gradient training". La verificacion se apoya en suites de tests (`test_leaf_wsp.py`, `test_extensive.py`, `test_quota_savings.py`, `test_eval_harness.py`) y en una comprobacion de "anti-cheat" que consistiria en poner a cero pesos y observar la perdida de salida, ademas de paridad exacta entre backends numpy, torch64 y cuda_graph. Tambien se mencionan rutas rapidas de esparsidad por operacion y aceleracion con CUDA graphs para lotes grandes.

## Capacidades

- Ejecucion determinista de 34 operaciones sobre texto estructurado en una sola pasada del bloque compartido.
- Reparacion automatica de JSON truncado o mal formado (perfil D: 100/100 reparaciones sin reintentos de API).
- Validacion de esquemas y de llamadas a herramientas (tool-call validation) antes de enviarlas al modelo frontera.
- Alineacion de cache de prompt (`prefix_cache_align`, 90 % de prefijo estatico cacheado segun el autor).
- Compactacion y deduplicacion de contexto: `tool_output_compact`, `prompt_dedup_diff`, `history_evict`, `chunk_dedup_rerank`, `span_slice`, `dom_prune`.
- Guardas de bucle y estancamiento (loop/stall guards) y puerta de seguridad `route_gate` con enrutado en tres niveles (Tier-0 local, Tier-1 LLM local, Tier-2 API frontera).
- Enmascarado y boveda de PII (PII vaulting) y comprobaciones de politica para SQL y shell.
- Puertas de confianza en cascada y coalescencia de fan-in en gateways de modelos baratos.
- Servidor MCP nativo con 34 herramientas y proxy compatible con OpenAI (`/v1/chat/completions` con `leaf_pipeline=True`).
- No soporta generacion de texto libre, razonamiento abierto, codigo generativo, matematicas, vision ni audio.

## Casos de uso

- Reparacion de JSON en produccion: interceptar respuestas de tool-calling truncadas por limite de tokens y repararlas localmente en 0,18-3,6 ms antes de reintentar contra la API, eliminando reintentos costosos (el autor reporta 0 reintentos frente a 100 en su perfil D).
- Gateway de API con control de cuota: situar el proxy delante de un endpoint frontera para validar esquemas, deduplicar prompts y alinear caches, de modo que las peticiones que no requieren el modelo grande no consuman cuota (perfil C: 108,5x de cuota efectiva declarada).
- Pipeline de logs y datos: compactar y deduplicar salidas de herramientas y fragmentos de log antes de enviarlos al LLM, reduciendo tokens de entrada en pipelines ETL con contexto de 8K (perfil B: 97,31 % de tokens ahorrados segun el autor).
- Agentes de IDE y programacion multiarchivo: podar contexto y alinear prefijos estaticos para que el agente de codigo mantenga sesiones largas sin agotar la ventana ni la cuota (perfil A, contexto de 16K).
- Automatizacion de navegador y DOM: aplicar `dom_prune` para recortar el arbol DOM antes de pasarlo al modelo de vision o de texto, con presupuesto de contexto controlado (perfil G: 71,43 % de DOM recortado).
- Guardarrailes de agentes y control de coste: bloquear bucles infinitos, llamadas repetidas y desbordamientos de presupuesto mediante las guardas de estancamiento y el gobernador de cuota (perfil K: 100 % de bloqueos declarados).
- Cumplimiento y privacidad: enmascarar PII en prompts y salidas dentro del proxy antes de que el texto salga hacia un proveedor externo, con la boveda de PII integrada.
- Orquestacion MCP: exponer las 34 operaciones como herramientas MCP para que un agente las invoque de forma explicita en lugar de delegar en el LLM frontera.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor en la model card; no hay evaluacion independiente. Se reproducen tal cual, sin validacion externa.

| Perfil | Metrica declarada | Valor declarado |
|---|---|---|
| A: codigo multiarchivo (16K ctx) | Cuota RPD / tokens ahorrados | 3,27x / 93,29 % |
| B: logs y JSON (8K ctx) | Cuota RPD / tokens ahorrados | 12,22x / 97,31 % |
| C: gateway de API (2K ctx) | Cuota RPD / tokens ahorrados | 108,5x / 99,54 % |
| D: reparacion de JSON truncado | Reintentos de API | 100 -> 0 |
| F: RAG e investigacion | Latencia media | 2,764 ms |
| G: automatizacion DOM | Latencia media | 3,265 ms |
| H: ops y trading | Latencia media | 1,48 ms |
| I: compactacion de 30 turnos | Ahorro de entrada | 43,53 % |
| J: cache de prompt e IDE | Tokens efectivos | 85,46 % |
| K: guardarrailes de agente | Bloqueos | 100 % |
| L: cascada de modelos baratos | Coalescencia | 50 % |

Rendimiento de ejecucion declarado: 0,18-3,6 ms por operacion en CPU; hasta 17,7x mas rapido en GPU con torch64/cuda_graph; 14,6x mas rapido con `N=512`; hasta 48.066 req/s con `B=256`. Preambulo de benchmarks clasicos (MMLU, HumanEval, GSM8K): no aplica, el modelo no es generativo.

## Requisitos de hardware

- VRAM: 0 MB en CPU (ejecucion numpy float64); en GPU, el peso en precision doble ocupa del orden de decenas de KB mas el estado de CUDA graphs, despreciable frente a cualquier modelo de lenguaje.
- CPU: cualquier x86-64 o ARM con numpy moderno; el autor reporta latencias sub-milisecond por operacion.
- GPU: cualquier NVIDIA compatible con CUDA graphs y torch float64 (A100, H100, RTX 4090, L4, etc.); el cuello de botella sera el lanzamiento de kernels, no la memoria.
- Cabe holgadamente en cualquier GPU de consumo, e incluso en entornos sin GPU.
- Despliegue: servidor HTTP stdlib compatible con OpenAI (`/v1/chat/completions`), servidor MCP (`leaf_mcp.py`), integracion como middleware en un gateway existente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Throughput declarado: hasta 48.066 req/s con lote de 256 en GPU; en CPU, del orden de cientos a miles de operaciones por segundo segun la operacion.

## Comparativa con modelos similares

No hay modelos comparables directos en el ecosistema open source: no es un LLM, sino un coprocesador determinista. Se compara con las alternativas funcionales que cubren el mismo hueco en un pipeline de agentes.

| Alternativa | Naturaleza | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopedLeaf (`jstarks/LeafWSP`) | Transformer WSP determinista | 9.571 no nulos | no disponible | MIT | 34 operaciones, 0 MB VRAM, sin generacion |
| Modelo frontera via API (GPT, Claude, Gemini) | LLM generativo | no disponible | 128K-1M tipico | propietaria | Resuelve las mismas tareas con coste y latencia de API |
| LLM local pequeno (p. ej. 4B, tipo `fintan4b` citado por el autor) | LLM generativo | ~4B | 8K-128K | variable | Usado como Tier-1 en el enrutado del autor; coste de VRAM y latencia mayores |
| Reglas y expresiones regulares a medida | Codigo determinista | n/a | n/a | MIT | Cubre reparacion de JSON y validacion, pero no poda semantica ni alineacion de cache |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona de forma abierta y no responde preguntas. Usarlo como LLM daria resultados invalidos.
- Todas las cifras de rendimiento, ahorro y exactitud provienen de la model card del autor; no hay benchmarks independientes ni replicacion externa publicada.
- El repositorio tiene 70 descargas y 1 like en el momento de la consulta; la madurez y el mantenimiento del proyecto no estan contrastados.
- La afirmacion de "entrenamiento cero" y de pesos compilados analiticamente no viene acompanada de documentacion del proceso de compilacion en la informacion disponible.
- No se documentan sesgos, pero al operar sobre texto estructurado puede propagar sesgos presentes en los datos que procesa (por ejemplo, en el enrutado o en la seleccion de fragmentos).
- Riesgo de falso positivo en las guardas de politica SQL/shell y en el enrutado: un veto incorrecto puede degradar la experiencia del agente; requiere validacion en el dominio propio.
- No hay informacion sobre idiomas soportados; las heuristicas de texto podrian comportarse de forma distinta en castellano que en ingles.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantias ni soporte del autor.
- La dependencia de numpy float64 y de CUDA graphs limita la portabilidad a entornos con esas librerias; en produccion conviene fijar versiones.
- El proxy compatible con OpenAI debe auditarse antes de exponerlo: maneja PII y decisiones de enrutado con impacto en coste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/LeafWSP
- Trabajo de referencia LoopedWSP (MBZUAI-Oryx): https://mbzuai-oryx.github.io/LoopedWSP/
- No se han encontrado en la informacion disponible otros enlaces a papers, blogs, repositorios o demos del autor.
