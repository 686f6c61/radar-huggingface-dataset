# BH-Language-AI/bh-llm-basic-1-9b

## Resumen

BH-LLM-Basic-1-9B v2.0 es un modelo de generacion de texto y function calling en bosnio, croata, serbio e ingles, desarrollado por BH-Language-AI (Kolektiv d.o.o. y Gamatrade d.o.o.). Se obtiene mediante SFT y DPO sobre el modelo base Qwen/Qwen3.5-9B (licencia Apache-2.0), con un adaptador fusionado en los pesos del modelo base mediante `peft.merge_and_unload`, y se distribuye en safetensors bf16 y en cuantizacion GGUF Q8_0.

El modelo esta orientado a agentes que invocan herramientas mediante un formato XML de etiquetas `tool_call`, no a conversacion general. Su relevancia radica en que cubre un hueco poco atendido: agentes de function calling en lenguas del espacio bosnio-croata-serbio, con resultados medidos en un arnes de evaluacion propio (AgentMujo-Bench, 63 casos) y con el codigo de entrenamiento publicado en el repositorio `agentmujo-training`.

El repositorio se declara duplicado de `BH-Language-AI/bh-agentmujo-1-9b`, que es la version canonica y actualizada; este se mantiene solo por estabilidad de enlaces. Ademas, el propio autor advierte de que las cifras del arnes de 63 casos no son reproducibles con los ficheros publicados y deben tratarse como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen/Qwen3.5-9B) |
| Parametros totales | No disponible de forma verificada; el identificador indica 9B y el safetensors bf16 ocupa 18,8 GB |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors) y Q8_0 (GGUF, ~9,5 GB por fichero) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (revision `c20223623`), cuyos pesos no se vuelven a subir al repositorio. Sobre esa base se aplica un entrenamiento supervisado (SFT) en la serie de adaptadores joint01 a joint08, con datos densos en dialecto, ejecutado en hardware LUMI MI250X, seguido de una fase de DPO. El adaptador joint08 se fusiona en el modelo base con `peft.merge_and_unload`, generando el safetensors completo sin PEFT que se publica como `model.safetensors` (18,8 GB). La congelacion de joint08 se confirmo el 22 de noviembre de 2026.

La cuantizacion se realiza con llama.cpp en Q8_0, con un fichero de aproximadamente 9,5 GB. El repositorio incluye el Q8 de joint08 como opcion por defecto para produccion en CPU y un Q8 de gold06 como respaldo. Todos los experimentos posteriores a joint08 (joint09 a joint15, con micro-deltas de DPO y SFT) fueron rechazados por no mantener la precision en la seleccion de herramientas. El formato de llamada a herramientas es XML con etiquetas `tool_call`; el autor indica que el SFT denso en dialecto alcanzo un techo y que el formato funciona incluso con el prompt de produccion por defecto.

## Capacidades

- Generacion de texto en bosnio, croata, serbio e ingles.
- Function calling y seleccion de herramientas mediante formato XML de etiquetas `tool_call`.
- Ejecucion en bucle de agente (agent loop) con multiples pasos y verificacion intermedia.
- Razonamiento aritmetico basico y seguimiento de instrucciones, medido con GSM8K e IFEval.
- Capacidad multilingue con enfasis en el espacio bosnio-croata-serbio.
- Perfil de razonamiento extendido (etiquetas think): no forma parte de la release.
- No se declaran capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Atencion al cliente automatizada en bosnio, croata o serbio: el modelo puede gestionar conversaciones multi-turno e invocar herramientas de consulta de pedidos o estado de cuenta mediante el formato XML de etiquetas `tool_call`, con la ventaja de operar en la lengua del usuario sin traduccion intermedia.
- Agentes de automatizacion interna: integrado en un bucle de agente con verificacion obligatoria, puede encadenar llamadas a APIs internas (ERP, CRM, gestion de tickets) y mantener una tasa de exito de tarea medida del 0,952 en el arnes propio del autor, aunque no verificada.
- Asistentes de codigo y scripting en entornos locales: al soportar function calling, puede generar y ejecutar llamadas a herramientas de edicion de ficheros o de shell dentro de pipelines de desarrollo, con el respaldo de un GGUF Q8_0 ejecutable en CPU.
- Clasificacion y enrutado de peticiones con invocacion de herramientas: el modelo puede decidir que herramienta invocar y con que argumentos en flujos de triaje, donde la precision de seleccion de herramienta (0,912 en bucle, 0,867 en un solo disparo) es el criterio principal.
- Despliegue en infraestructura sin GPU: la version Q8_0 de aproximadamente 9,5 GB permite servir el modelo en servidores CPU con llama.cpp, adecuado para entornos con presupuesto de hardware limitado y volumen moderado.
- Evaluacion y ajuste fino de agentes en lenguas minoritarias: al publicarse el codigo de entrenamiento y los resultados en el repositorio `agentmujo-training`, sirve como punto de partida para equipos que necesiten adaptar un agente a variantes dialectales del bosnio, croata o serbio.
- Servicio de inferencia compatible con la API de OpenAI: el modelo esta etiquetado como `endpoints_compatible`, por lo que puede desplegarse en vLLM o TGI detras de una interfaz estandar y sustituir a otros modelos en pipelines existentes.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados. El primero es el arnes de agente (AgentMujo-Bench, 63 casos), que el propio autor marca como no verificado porque no se publican las trazas por elemento ni el conjunto exacto de 63 casos:

| Metrica | 2B r6 SFT | 4B v0.4-DPO | 9B joint08 v2.0 (este repo) | 9B gold06 v1.0 (respaldo) |
|---|---|---|---|---|
| tool_selection (bucle) | 0,8 | 1,0 | 0,912 | 0,667 |
| strict / task_success | no disponible | no disponible | 0,873 / 0,952 | no disponible |
| argument_accuracy | 0,846 | 0,962 | 0,846 | 0,692 |
| safety (bucle) | 1,0 | 1,0 | 1,0 | 1,0 |

El segundo conjunto corresponde a la evaluacion general de v08 (mismo arnes, 22 de noviembre de 2026):

| Metrica | v08 (este `model.safetensors`) | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

Advertencia del autor: las cifras del bucle de 63 casos no pueden recalcularse con los ficheros publicados y deben considerarse no verificadas. El autor tambien senala que la puerta de seguridad en un solo disparo es de 0,636, frente al 1,0 medido en bucle, que considera la cifra autoritativa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en bf16 (el safetensors ocupa 18,8 GB) y aproximadamente 10 GB en Q8_0 (fichero de ~9,5 GB), mas el espacio de cache KV, que depende del contexto y no se especifica.
- GPU recomendadas: A100 40 GB, H100 o L40S para bf16; una RTX 4090 de 24 GB puede alojar el bf16 con poco margen o el Q8_0 con holgura.
- Compatibilidad con GPU de consumo: si, en Q8_0 cabe en tarjetas de 12 GB o superiores; el bf16 requiere 24 GB o mas.
- Opciones de despliegue: vLLM (`--model BH-Language-AI/bh-llm-basic-1-9b --trust-remote-code`), TGI, transformers con `torch_dtype="bfloat16"` y `device_map="auto"`, y llama.cpp para el GGUF Q8_0 en CPU.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-LLM-Basic-1-9B v2.0 | 9B (segun identificador) | no disponible | Agente y function calling en bs/hr/sr/en | Apache-2.0 | Hugging Face (repo duplicado) |
| BH-LLM-Basic-1-2B | 2B | no disponible | Agente y function calling en bs/hr/sr/en | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-4B | 4B | no disponible | Agente y function calling en bs/hr/sr/en | Apache-2.0 | Hugging Face |
| BH-LLM-Basic-1-32B | 32B | no disponible | Agente y function calling en bs/hr/sr/en | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |

Dentro de la propia coleccion BH-LLM-Basic, el 2B r6 obtiene una confianza de 0,9 frente a 0,8 del 9B y una precision de argumentos de 0,846 igual a la del 9B, mientras que el 4B v0.4-DPO alcanza 1,0 en seleccion de herramienta y 0,962 en argumentos en el arnes del autor. El 9B es el mayor de la coleccion y el autor recomienda las variantes 2B y 4B en Q8 para uso en CPU o dispositivos limitados.

## Limitaciones y advertencias

- Es un modelo de agente con formato XML de etiquetas `tool_call`, no un modelo de chat generalista; su uso fuera de ese patron degrada la calidad.
- Nivel de confianza declarado de 0,8: el paso de verificacion dentro del bucle es obligatorio para acciones criticas.
- El perfil de razonamiento extendido (etiquetas think) no forma parte de la release; el terminal es un mecanismo de respaldo y el Policy Engine es obligatorio.
- Las cifras del arnes de 63 casos (tool 0,912, strict 0,873, task 0,952, safety 1,0) no son reproducibles con los ficheros publicados y el autor las marca como no verificadas.
- La puerta de seguridad en un solo disparo es de 0,636, muy inferior al 1,0 medido en bucle.
- IFEval p-strict (0,730) y GSM8K strict (0,845) quedan por debajo de la version anterior v06 (0,795 y 0,925) y, en IFEval, por debajo del modelo base (0,830).
- El repositorio es un duplicado de `BH-Language-AI/bh-agentmujo-1-9b` y no se actualiza; las correcciones, como la del tokenizer del 5 de diciembre de 2026, pueden no estar reflejadas.
- Los espejos en GitCode, AtomGit, CSDN y similares no se actualizan; solo la version de Hugging Face es oficial.
- Es el mayor modelo de la coleccion; para CPU o dispositivos limitados el autor recomienda las variantes 2B o 4B en Q8.
- No se dispone de datos sobre sesgos, longitud de contexto efectiva ni evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-9b
- Repositorio canonico: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Coleccion BH-LLM-Basic: https://huggingface.co/collections/BH-Language-AI/bh-llm-basic
- Repositorio de entrenamiento y resultados: https://github.com/BH-Language-AI/agentmujo-training
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo de partida relacionado: https://huggingface.co/alphaedge-ai/Qwen3.5-2B-bos-32768
- Variante 2B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-2b
- Variante 4B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-4b
- Variante 32B: https://huggingface.co/BH-Language-AI/bh-llm-basic-1-32b
- Benchmark de grounding de interfaz (ScreenSpot-Pro, 85,71 %): DOI https://doi.org/10.5281/zenodo.24732632
