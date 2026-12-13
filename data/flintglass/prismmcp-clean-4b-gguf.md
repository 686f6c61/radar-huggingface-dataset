# flintglass/PrismMCP-Clean-4B-GGUF

## Resumen

PrismMCP-Clean-4B-GGUF es la distribucion en formato GGUF del modelo flintglass/PrismMCP-Clean-4B, un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) especializado en el protocolo MCP (Model Context Protocol) y en llamadas a funciones dentro de flujos de agente multirretorno. Lo desarrolla Flintglass Labs y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Su proposito es mejorar la fiabilidad de los agentes que interactuan con herramientas externas: seleccion de herramientas, encadenamiento de pasos, recuperacion ante errores y sintesis de JSON estructurado.

La relevancia de esta ficha esta en su enfoque: no es un modelo generalista, sino un ajuste fino sobre Qwen/Qwen3.5-4B orientado a tareas de function calling y MCP, con un corpus propio (flintglass/PrismMCP-Agent-Corpus) y una evaluacion centrada en la tasa de exito de pasos multirretorno. Frente al modelo base, el ajuste incrementa la tasa de acierto global en 11,89 puntos porcentuales y reduce el consumo medio de tokens en un 28,4%, lo que lo hace interesante para despliegues de agentes con presupuesto de contexto y latencia ajustados.

El repositorio GGUF incluye tres cuantizaciones verificadas (Q4_K_M, Q5_K_M y Q8_0) generadas con llama.cpp, pensadas para inferencia local y en servidores sin GPU de gran capacidad. El modelo solo declara soporte de ingles, un dato importante a la hora de evaluar su idoneidad en productos en castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); pesos BF16 en el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,2 mil millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con el corpus flintglass/PrismMCP-Agent-Corpus, orientado a trayectorias de agente con llamadas a herramientas MCP. La model card indica que se selecciono el checkpoint de la epoca 3 estrictamente sobre el conjunto de validacion (512 pasos, tasa de acierto del 49,02%), y que la evaluacion final se realizo sobre el modelo fusionado en BF16 antes de la cuantizacion. No se detalla el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion principal no es arquitectonica sino de ajuste: el modelo incorpora un comportamiento de agente mas disciplinado, con especial mejora en la sintesis de JSON estructurado (+20,69 puntos) y en la abstención con aclaracion (+11,45 puntos). La evaluacion se realizo con decodificacion greedy determinista (temperature=0.0, max_tokens=384, enable_thinking=False) y una funcion verify_tool_calls() que comprueba la validez de las llamadas. La model card menciona etiquetas think del modelo base, pero la evaluacion publicada se ejecuto con el modo de pensamiento desactivado.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de formato chat.
- Function calling y tool calling en el contexto del protocolo MCP: seleccion de herramienta, construccion de argumentos y emision de llamadas validas.
- Encadenamiento de multiples pasos de herramienta (multi_step_tool_chain) con tasas de acierto superiores al modelo base.
- Despacho paralelo de herramientas (parallel_tool_dispatch).
- Recuperacion ante errores y reintentos (error_recovery_retry).
- Abstención y solicitud de aclaracion cuando la peticion es ambigua (abstention_clarification).
- Sintesis de JSON estructurado para respuestas de herramientas y resultados intermedios.
- Razonamiento multi-paso dentro de un bucle de agente.
- Capacidades multilingues limitadas: solo declara ingles.
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito en esta distribucion.

## Casos de uso

- Orquestacion de agentes MCP en produccion: el modelo puede actuar como planificador que decide que herramienta invocar en cada turno y con que argumentos, apoyandose en su tasa de acierto del 56,99% en pasos multirretorno y en su capacidad de encadenar llamadas.
- Integracion con servidores MCP y clientes tipo llama.cpp: al publicarse en GGUF, se puede desplegar en entornos locales o de borde donde no hay GPU de datacenter, manteniendo el formato de llamadas a herramientas.
- Automatizacion de pipelines de datos: la mejora de +20,69 puntos en structured_json_synthesis lo hace adecuado para transformar respuestas de APIs en JSON valido dentro de flujos ETL.
- Asistentes de soporte tecnico con acceso a herramientas: puede decidir cuando pedir aclaracion al usuario (96,95% en abstention_clarification) en lugar de inventar una llamada, lo que reduce errores en atencion al cliente.
- Agentes de recuperacion ante fallos: su rendimiento en error_recovery_retry (54,68%) permite reintentar llamadas fallidas o reformular argumentos sin intervencion humana en tareas de monitorizacion.
- Despacho paralelo en sistemas de busqueda federada: puede emitir varias llamadas a herramientas en paralelo (42,11% de acierto) para consultar varias fuentes y consolidar resultados.
- Prototipado rapido de agentes en estaciones de trabajo: con cuantizacion Q4_K_M cabe en GPUs de consumo y permite iterar sobre disenos de herramientas sin coste de API.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo fusionado en BF16, evaluado con decodificacion greedy identica (temperature=0.0, max_tokens=384, enable_thinking=False) sobre 1144 pasos de prueba en 469 trayectorias.

| Modelo | Modo de evaluacion | Aciertos / Total | Tasa de acierto | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | Greedy identico (max=384) | 516 / 1144 | 45,10% | 101,3 |
| flintglass/PrismMCP-Clean-4B | Greedy identico (max=384) | 652 / 1144 | 56,99% | 72,5 |
| Delta frente al base | — | +136 | +11,89 pts | -28,8 (-28,4%) |

Desglose por habilidad MCP (n = 1144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean-4B | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 85,50% | 96,95% | +11,45 pts |
| error_recovery_retry | 267 | 43,45% | 54,68% | +11,23 pts |
| multi_step_tool_chain | 333 | 49,25% | 57,66% | +8,41 pts |
| parallel_tool_dispatch | 152 | 36,18% | 42,11% | +5,93 pts |
| structured_json_synthesis | 261 | 26,44% | 47,13% | +20,69 pts |

Referencias no ajustadas con la misma funcion verify_tool_calls() sobre n = 1144:

| Modelo de referencia | Tasa de acierto | Tokens medios |
|---|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 50,35% (576 / 1144) | 94,3 |
| Qwen/Qwen3.8-27B (base) | 46,07% (527 / 1144) | 102,1 |

No se han publicado resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M en torno a 2,5-3 GB de pesos mas overhead de contexto; Q5_K_M en torno a 3-3,5 GB; Q8_0 en torno a 4,5-5 GB. El repositorio completo ocupa 10,3 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M (RTX 3060, RTX 4060, RTX 4070); para Q8_0 se recomienda 8-10 GB (RTX 4070 Ti, RTX 4080). En datacenter, A100 o H100 no son necesarias por tamano, pero permiten mayor paralelismo y throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y servidores compatibles con la API de OpenAI mediante llama.cpp; no se documenta soporte verificado en vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo confirma que Q4_K_M paso una prueba de humo con llama-cli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de acierto MCP (n=1144) | Licencia | Formato |
|---|---|---:|---:|---|---|
| flintglass/PrismMCP-Clean-4B | 4,2 B | no disponible | 56,99% | Apache-2.0 | GGUF, safetensors BF16 |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 45,10% | no disponible en esta ficha | safetensors |
| Qwen/Qwen3.6-35B-A3B (base) | 35 B (MoE) | no disponible | 50,35% | no disponible en esta ficha | safetensors |
| Qwen/Qwen3.8-27B (base) | 27 B | no disponible | 46,07% | no disponible en esta ficha | safetensors |

La comparativa se limita a los datos publicados por el autor en la model card. No se dispone de informacion sobre otros modelos especializados en MCP con los que contrastar.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; su uso en castellano no esta validado y puede degradar la calidad de las llamadas y de las aclaraciones.
- Riesgo de alucinacion en argumentos de herramientas: aunque la sintesis JSON mejora, un 52,87% de los pasos de structured_json_synthesis aun fallan en la evaluacion publicada.
- El despacho paralelo de herramientas es la habilidad con menor tasa de acierto (42,11%), por lo que no es recomendable como unico mecanismo en flujos criticos.
- La evaluacion se realizo con decodificacion greedy y sin modo de pensamiento; el rendimiento con sampling o con etiquetas think activadas no esta documentado.
- No se detalla la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El modelo se distribuye como cuantizaciones GGUF generadas por un tercero (flintglass); la calidad de la cuantizacion solo se verifico con una prueba de humo en Q4_K_M.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base Qwen/Qwen3.5-4B antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-4B-GGUF
- Modelo base en BF16: https://huggingface.co/flintglass/PrismMCP-Clean-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
