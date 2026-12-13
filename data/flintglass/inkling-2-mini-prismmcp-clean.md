# flintglass/Inkling-2-Mini-PrismMCP-Clean

## Resumen

Inkling-2-Mini-PrismMCP-Clean es un ajuste fino por LoRA SFT (r=32) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El objetivo del ajuste es especializar al modelo en flujos de trabajo con el Model Context Protocol (MCP): llamada a herramientas, function calling, cadenas multi-paso y recuperación de errores en entornos de agentes. El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismMCP-Agent-Corpus, con licencia Apache-2.0 y sin mezclar datasets de terceros con licencias más restrictivas.

El modelo se distribuye en BF16 con licencia Apache-2.0, lo que permite uso comercial sin las ataduras de licencias de tipo CC BY o propietarias. El repositorio ocupa 54,9 GB, coherente con pesos BF16 de un modelo de tamaño medio, aunque el número exacto de parámetros no está verificado. La relevancia actual reside en que ofrece un modelo abierto y permisivo para construir agentes que interactúan con herramientas externas, un nicho dominado por modelos propietarios o con licencias menos flexibles.

La evaluación publicada por el autor sobre el conjunto de test PrismMCP-Agent (1.144 pasos multi-turno) muestra una tasa de acierto global del 57,17 % frente al 43,18 % del modelo base, con una reducción del 59,6 % en tokens generados de media (77,6 frente a 192,0). Las mejoras más marcadas se dan en recuperación de errores y reintentos (+20,97 puntos) y en cadenas de herramientas multi-paso (+16,82 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de thinkingmachines/Inkling-2-Mini); ajuste LoRA SFT con r=32 |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF Q4_K_M, Q6_K, Q8_0 y mmproj en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en flintglass/Inkling-2-Mini-PrismMCP-Clean-GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura del base thinkingmachines/Inkling-2-Mini (transformer, segun los tags del repositorio) y se ajusta mediante LoRA SFT con rango 32. El entrenamiento se realizó exclusivamente sobre flintglass/PrismMCP-Agent-Corpus, un conjunto de trayectorias MCP multi-turno 100 % sintéticas y con licencia Apache-2.0. El autor declara explícitamente cero uso de Salesforce xLAM y de OpenCodeInstruct (CC BY 4.0), lo que preserva la pureza de la licencia del resultado.

El checkpoint publicado corresponde a la época 2, seleccionada estrictamente sobre validation.jsonl (512 pasos, mejor validación 49,80 %). La evaluación se realizó con temperatura 0,0, max_tokens 512, reasoning_effort 0,0 y cero errores de API, tanto para el base como para el ajustado. El corpus impone cero solapamiento entre trayectorias de test, aunque los splits de train, validación y test provienen del mismo pipeline sintético, lo que el autor señala como advertencia de distribución.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogos multi-turno.
- Llamada a herramientas y function calling en el marco del Model Context Protocol (MCP).
- Cadenas de herramientas multi-paso (multi_step_tool_chain) con planificación secuencial.
- Despacho paralelo de herramientas (parallel_tool_dispatch).
- Recuperación de errores y reintentos (error_recovery_retry) ante fallos de herramientas.
- Síntesis de JSON estructurado (structured_json_synthesis) como salida de las llamadas.
- Abstención y solicitud de aclaración (abstention_clarification) cuando falta información.
- Capacidad multimodal declarada de forma implícita: el repo GGUF incluye un fichero mmproj, lo que sugiere soporte de entrada visual en el modelo base (no confirmado en la model card).
- No se documenta modo de razonamiento extendido ni soporte de audio.

## Casos de uso

- Atención al cliente con agentes: el modelo gestiona conversaciones multi-turno y decide cuándo invocar herramientas de consulta de pedidos o CRM, con una tasa de acierto del 57,17 % en el benchmark MCP del autor y un consumo medio de solo 77,6 tokens por paso, lo que abarata el coste por interacción.
- Orquestación de agentes en producción: su especialización en cadenas multi-paso (60,06 % de acierto) lo hace adecuado para pipelines donde el agente debe encadenar varias llamadas a APIs antes de responder.
- Integración en plataformas MCP: al estar entrenado sobre trayectorias MCP sintéticas, encaja directamente en servidores y clientes que implementan este protocolo, reduciendo el trabajo de prompt engineering.
- Automatización de tareas con reintentos: la mejora de +20,97 puntos en recuperación de errores lo hace útil en entornos donde las herramientas fallan de forma intermitente y el agente debe reintentar o reformular la llamada.
- Generación de JSON estructurado para backends: la mejora de +16,09 puntos en structured_json_synthesis permite usarlo como capa de extracción de datos que devuelve objetos JSON validables.
- Despliegue en hardware de consumo: las cuantizaciones GGUF Q4_K_M, Q6_K y Q8_0 permiten ejecutarlo en estaciones de trabajo con GPU consumer mediante llama.cpp u Ollama, sin depender de infraestructura cloud.
- Asistentes internos con requisitos de licencia estrictos: al ser Apache-2.0 en su totalidad (pesos y datos de entrenamiento), puede integrarse en productos comerciales sin obligaciones de atribución adicionales más allá de la licencia.

## Benchmarks y rendimiento

Evaluación sobre PrismMCP-Agent (test.jsonl, n = 1.144 pasos MCP multi-turno), temperatura 0,0, max_tokens 512, reasoning_effort 0,0:

| Modelo | Tasa de acierto global | Aciertos / Total | Tokens medios |
|---|---:|---:|---:|
| Inkling-2-Mini-PrismMCP-Clean (Ep 2) | 57,17 % (+13,99 pts) | 654/1144 | 77,6 (-59,6 %) |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 43,18 % | 494/1144 | 192,0 |

Desglose por habilidad MCP:

| Habilidad | Pasos | Base | Ajustado | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 98,47 % | 96,95 % | -1,52 pts |
| error_recovery_retry | 267 | 32,96 % | 53,93 % | +20,97 pts |
| multi_step_tool_chain | 333 | 43,24 % | 60,06 % | +16,82 pts |
| parallel_tool_dispatch | 152 | 36,84 % | 42,11 % | +5,27 pts |
| structured_json_synthesis | 261 | 29,50 % | 45,59 % | +16,09 pts |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen exclusivamente del conjunto sintético del autor, por lo que deben interpretarse como una medida interna de la mejora del ajuste, no como un indicador absoluto de calidad frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa, ya que el número de parámetros no está verificado. El repo BF16 ocupa 54,9 GB, lo que da una cota superior del orden de decenas de GB para los pesos completos.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el tamaño del repo sugiere que no cabe en una sola GPU consumer en BF16.
- GPU consumer: las cuantizaciones GGUF (Q4_K_M, Q6_K, Q8_0) están pensadas para ejecución en llama.cpp u Ollama; Q4_K_M es la opción más viable en GPUs con 16-24 GB de VRAM (RTX 4090, RTX 3090, etc.), aunque la viabilidad exacta depende del recuento real de parámetros.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16 en servidor; el repo incluye fichero mmproj para el pipeline multimodal en llama.cpp.
- Latencia y throughput: no disponibles. El benchmark del autor reporta 77,6 tokens medios por paso frente a 192,0 del base, lo que implica una reducción del 59,6 % en coste de generación por interacción.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la información proporcionada. El único punto de referencia directo es el modelo base:

| Modelo | Parámetros | Contexto | Acierto PrismMCP-Agent | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismMCP-Clean | no disponible | no disponible | 57,17 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | 43,18 % | según modelo base (no confirmada en esta ficha) | Hugging Face |

Para alternativas de la misma categoría (modelos pequeños especializados en tool calling y agentes) no hay datos de benchmarks comparables en la información disponible.

## Limitaciones y advertencias

- El ajuste se entrenó únicamente en inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Los benchmarks proceden de un corpus sintético generado por el propio autor; los splits de train, validación y test comparten pipeline, lo que puede inflar las métricas respecto a tráfico real. El autor lo advierte explícitamente.
- La habilidad de abstención y aclaración empeora ligeramente (-1,52 puntos) tras el ajuste; en escenarios donde la prudencia ante información incompleta sea crítica, conviene evaluar este comportamiento.
- El despacho paralelo de herramientas solo mejora +5,27 puntos y se queda en 42,11 % de acierto, por debajo de otras habilidades; no es fiable como orquestador paralelo en producción sin validación adicional.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la model card.
- El número de parámetros y la longitud de contexto no están verificados; cualquier estimación de VRAM o coste debe validarse empíricamente antes de dimensionar infraestructura.
- Aunque la licencia es Apache-2.0, conviene revisar la licencia del modelo base thinkingmachines/Inkling-2-Mini para confirmar que no impone restricciones adicionales sobre el derivado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismMCP-Clean
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismMCP-Clean-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
