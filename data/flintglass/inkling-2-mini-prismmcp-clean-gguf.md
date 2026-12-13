# flintglass/Inkling-2-Mini-PrismMCP-Clean-GGUF

## Resumen

Inkling-2-Mini-PrismMCP-Clean-GGUF es la distribucion en formato GGUF del modelo ajustado flintglass/Inkling-2-Mini-PrismMCP-Clean, publicado por Flintglass Labs. Se trata de un ajuste fino orientado a flujos de trabajo de agentes multi-turno que utilizan el protocolo MCP (Model Context Protocol), pensado para ejecutarse localmente en llama.cpp, Ollama y LM Studio. El modelo parte de una base denominada Inkling-2-Mini y ha sido afinado sobre el corpus PrismMCP-Agent-Corpus.

El modelo cuenta con 26.070.385.152 parametros (aproximadamente 26.000 millones) en precision completa, lo que lo situa en la categoria de modelos medianos-grandes que requieren cuantizacion para su despliegue en hardware de consumo. La distribucion GGUF incluye cuatro variantes de cuantizacion (Q4_K_M, Q6_K y Q8_0, ademas de un proyector multimodal mmproj en BF16), lo que sugiere soporte de vision aunque la model card no lo detalla explicitamente.

La relevancia de esta ficha radica en su enfoque: no es un modelo generalista, sino un ajuste especializado en tool calling y razonamiento por pasos dentro de entornos MCP. El autor reporta una mejora de 13,99 puntos porcentuales en la tasa de exito sobre la base sin ajustar en su benchmark interno PrismMCP-Agent, con una reduccion del 59,6 por ciento en tokens medios por paso, lo que indica mayor eficiencia y concision en la resolucion de tareas agenticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 26.070.385.152 (aprox. 26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (16,28 GB), Q6_K (21,88 GB), Q8_0 (25,91 GB); proyector mmproj en BF16 (0,60 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio); el modelo base se distribuye presumiblemente en safetensors, aunque no se confirma |
| Modelo base | flintglass/Inkling-2-Mini-PrismMCP-Clean |
| Dataset de ajuste | flintglass/PrismMCP-Agent-Corpus |
| Tamano del repositorio | 69,4 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini (tipo de atencion, numero de capas, dimensiones ocultas, uso de GQA o MLA, etc.). Por el recuento de parametros (26,07 mil millones) y la presencia de un proyector multimodal mmproj, cabe inferir que se trata de un transformer multimodal, pero el autor no especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones. Tampoco se indica la longitud de contexto nativa ni el numero de tokens de entrenamiento.

El ajuste fino se realizo sobre el corpus PrismMCP-Agent-Corpus, un dataset propio de Flintglass Labs orientado a trayectorias de agente con llamadas a herramientas bajo el protocolo MCP. La model card menciona que las metricas se midieron sobre el modelo BF16 con LoRA, lo que sugiere que el ajuste se llevo a cabo mediante LoRA (Low-Rank Adaptation) sobre la base Inkling-2-Mini. No se especifica si hubo fases de RLHF, DPO o preference tuning adicionales.

La innovacion principal del ajuste es la especializacion en eficiencia agentica: el modelo reduce el consumo medio de tokens por paso de 192,0 a 77,6 (una disminucion del 59,6 por ciento) manteniendo una tasa de exito superior, lo que indica que el entrenamiento priorizo respuestas concisas y correctas en lugar de cadenas de razonamiento largas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Tool calling y function calling orientado al protocolo MCP (Model Context Protocol), con enfasis en la seleccion correcta de herramientas y la construccion de argumentos.
- Razonamiento agentico multi-paso: el benchmark interno evalua pasos secuenciales de agente (1.144 pasos), lo que indica capacidad para planificar y ejecutar acciones encadenadas.
- Capacidades multimodales: la presencia del fichero mmproj-Inkling-2-Mini-BF16.gguf sugiere soporte de entrada visual, aunque la model card no lo documenta ni detalla que tipos de imagen acepta.
- Eficiencia en tokens: el ajuste reduce drasticamente la verbosidad en tareas de agente, lo que favorece despliegues con limites de contexto ajustados.
- Compatibilidad con llama.cpp, Ollama y LM Studio para inferencia local.
- No se documentan capacidades especificas de matematicas, generacion de codigo general o modos de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Orquestacion de agentes MCP en local: el modelo puede gestionar conversaciones multi-turno donde cada turno implica seleccionar una herramienta MCP, construir sus argumentos y procesar el resultado. Su ajuste especifico en este protocolo lo hace adecuado para entornos de desarrollo que prueban servidores MCP sin depender de APIs en la nube.
- Automatizacion de escritorio y sistemas con Ollama: al distribuirse en GGUF y ser compatible con Ollama, permite desplegar un agente local que interactua con herramientas del sistema (ficheros, terminal, APIs internas) en maquinas con GPU de consumo, manteniendo los datos en el dispositivo.
- Asistentes de IDE con tool calling: integrado en llama.cpp o LM Studio, puede actuar como backend de un asistente que invoca herramientas de analisis estatico, ejecucion de tests o busqueda en documentacion, beneficiandose de su bajo consumo de tokens por paso para reducir latencia.
- Evaluacion y desarrollo de pipelines de agentes: el benchmark PrismMCP-Agent permite comparar el comportamiento del modelo frente a la base sin ajustar, por lo que es util como referencia en investigacion sobre eficiencia de agentes y diseno de trayectorias.
- Prototipado de integraciones MCP en produccion: con licencia Apache-2.0, se puede incorporar en productos comerciales internos que requieran un agente local con llamadas a herramientas, sin costes de licencia ni envio de datos a terceros.
- Procesamiento de documentos con entrada visual: si se confirma el soporte multimodal a traves del proyector mmproj, podria emplearse para extraer informacion de capturas o diagramas y desencadenar acciones mediante herramientas, aunque esta capacidad no esta documentada y requeriria validacion previa.
- Entornos con restricciones de privacidad: al ejecutarse integramente en local con cuantizaciones Q4_K_M o Q6_K, es apto para sectores regulados donde no se permite enviar contexto a APIs externas.

## Benchmarks y rendimiento

El autor publica un unico benchmark interno sobre el conjunto PrismMCP-Agent (n = 1.144 pasos, evaluacion en BF16):

| Modelo | Tasa de exito global | Pasos superados / total | Tokens medios por paso |
|---|---:|---:|---:|
| Inkling-2-Mini-PrismMCP-Clean (BF16) | 57,17% (+13,99 pts) | 654/1144 | 77,6 (-59,6%) |
| Inkling-2-Mini (base sin ajustar) | 43,18% | 494/1144 | 192,0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras corresponden al modelo BF16 con LoRA; las cuantizaciones GGUF solo se verificaron con pruebas de humo mediante llama-cli, sin metricas de calidad publicadas para cada variante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB para Q4_K_M, 22-23 GB para Q6_K y 26-27 GB para Q8_0, incluyendo overhead de contexto y cache KV (el contexto no esta documentado, por lo que la estimacion asume ventanas moderadas).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX A6000 para las variantes Q6_K y Q8_0 con contexto amplio; RTX 4090 (24 GB) puede alojar Q4_K_M con holgura y Q6_K de forma ajustada.
- GPU de consumo: Q4_K_M cabe en RTX 4090, RTX 3090 (24 GB) y, con contexto reducido, en GPUs de 16 GB como RTX 4080 o 4070 Ti Super; Q8_0 requiere 32 GB o mas y no cabe en GPUs de consumo actuales.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama y LM Studio segun la model card. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor solo reporta tokens medios por paso en el benchmark (77,6 frente a 192,0 de la base), lo que sugiere menor latencia por turno en tareas de agente, pero no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de referencia es la base sin ajustar del mismo autor:

| Modelo | Parametros | Contexto | Tasa de exito (PrismMCP-Agent) | Tokens medios/paso | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-PrismMCP-Clean (GGUF) | 26,07 mil M | no disponible | 57,17% (BF16) | 77,6 | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (base sin ajustar) | no disponible | no disponible | 43,18% | 192,0 | no disponible | Referenciado en la model card |

Para el resto de alternativas de la misma categoria (modelos de ~26 mil millones con soporte de tool calling y despliegue local), la informacion disponible no permite establecer una comparacion con datos verificables.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar conversaciones multi-turno largas o trayectorias de agente con historial extenso.
- Benchmark unico y propietario: la unica metrica publicada proviene de un benchmark interno del propio autor (PrismMCP-Agent), sin validacion externa ni comparacion con estandares de la industria; debe interpretarse con cautela.
- Calidad de las cuantizaciones: solo se verificaron con pruebas de humo en llama-cli; no hay datos de degradacion de calidad para Q4_K_M, Q6_K o Q8_0 en tareas de agente.
- Capacidad multimodal no documentada: la presencia del fichero mmproj sugiere vision, pero el autor no describe el formato de entrada ni el rendimiento; no debe asumirse en produccion sin validacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, especialmente en la construccion de argumentos de herramientas; se recomienda validacion estricta de esquemas y confirmacion humana en acciones irreversibles.
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad o robustez.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base y el dataset de ajuste podrian tener condiciones adicionales no reflejadas; conviene verificar la ficha del modelo base antes de un despliegue comercial.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (13 de diciembre de 2026), lo que indica ausencia de validacion por parte de la comunidad.
- Dependencia de llama.cpp/Ollama: no se menciona soporte para motores de inferencia de alto rendimiento como vLLM o TGI, lo que limita el despliegue en entornos de servidor a gran escala.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismMCP-Clean-GGUF
- Modelo base: https://huggingface.co/flintglass/Inkling-2-Mini-PrismMCP-Clean
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Perfil del autor: https://huggingface.co/flintglass
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
