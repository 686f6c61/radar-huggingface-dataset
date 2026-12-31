# HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-RL

## Resumen

Dakota1890-RL es un ajuste fino de Qwen3.6-35B-A3B (arquitectura MoE de 35.107 millones de parametros totales, con la nomenclatura A3B indicando aproximadamente 3.000 millones de parametros activos por token) publicado por el usuario HarleyCooper. El modelo esta especializado en linguistica historica de la lengua dakota usando como fuente el diccionario y la gramatica de Stephen Return Riggs de 1852 y 1890. El checkpoint corresponde al paso 40 (step_40) de una segunda etapa de aprendizaje por refuerzo con GRPO respaldado por verificadores, sobre un SFT previo del mismo autor.

El problema que aborda es el de lenguas de bajos recursos: el modelo combina recuperacion de diccionario mediante tool calling (lookup_entry) con generacion en libro cerrado de morfologia y gramatica historica dakota. Es relevante ahora porque documenta resultados medidos en familias de palabras estrictamente fuera de entrenamiento (exact match del 50,0 % en colocacion de marcadores pronominales, 98,0 % en recuperacion multi-turno con MCP lookup_entry y 56,4 % en restauracion exacta de silabas y acentos) junto con el aviso explicito de que la generacion sin herramienta de recuperacion lexica tiene un recall de glosas raras del 2,0-2,5 %.

La licencia es Apache 2.0, los idiomas declarados son dak y en, y el tamano del repositorio (70,2 GB, 26 shards safetensors en BF16) implicita que el despliegue practico requiere GPU de 80 GB o cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen3.5/Qwen3.6 (tag qwen3_5_moe), transformer mezcla de expertos |
| Parametros totales | 35.107.181.936 |
| Parametros activos | aproximadamente 3.000 millones por token (sufijo A3B); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en BF16) |
| Idiomas soportados | dak (dakota), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (26 shards, BF16); libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B en la revision 345d467b117d1fd5eda9b879a5988de9ae5f47a7, una arquitectura MoE con 35.107 millones de parametros totales y aproximadamente 3.000 millones activos por token. Se distribuye con la clase AutoModelForImageTextToText y soporta entrada image-text-to-text ademas de generacion de texto, heredada del modelo base. La primera etapa fue un SFT de 240 pasos (checkpoint intermedio step_120 usado como inicializacion, y version completa publicada como Qwen3.6-35B-A3B-Dakota1890-SFT). La segunda etapa, que produce este checkpoint, es RL con GRPO respaldado por verificadores ("verifiers.v1" 0.1.3), ejecutado en Prime Intellect sobre 16x H100 80GB, con un entrenamiento de pesos completos en BF16.

Los datos provienen del dataset HarleyCooper/riggs1890-lexicon-graph, derivado de los textos publicados en dominio publico de Stephen R. Riggs (1852 y 1890), con particionado por familias de palabras (word-family partition) para garantizar que la evaluacion se haga sobre familias estrictamente fuera de entrenamiento. El pipeline se presenta como "leak-free" en dos etapas. La innovacion tecnica principal es la combinacion de RL con recompensa verificada y un bucle multi-turno de function calling (herramienta lookup_entry, hasta 3 llamadas) para forzar recuperacion lexica fundamentada en lugar de generacion de memoria; segun la model card, el checkpoint step_40 se eligio como el mejor equilibrado entre las capacidades de libro cerrado y las de recuperacion con herramienta. No se detalla la composicion exacta del dataset, el numero de tokens ni si hubo DPO o RLHF adicional fuera del GRPO.

## Capacidades

- Generacion de texto en dakota historico (ortografia de Riggs, 1890) e ingles.
- Function calling / tool use: herramienta lookup_entry para consultar el diccionario Riggs 1890 en bucle multi-turno de hasta 3 llamadas, incluyendo encadenado de raiz derivada (2-hop y 3-hop).
- Recuperacion de diccionario con diccionario en formato MCP (segun tags y model card): 98,0 % exact match global y 100,0 % en 2-hop sobre test fuera de entrenamiento, con 0,0 % de respuestas no fundamentadas.
- Razonamiento gramatical en libro cerrado: colocacion de marcadores pronominales (wa, ya, ma, ni) segun Riggs Grammar §§48/55 con 50,0 % exact match en familias de palabras retenidas.
- Morfologia y acentuacion: 56,4 % de restauracion exacta de silabas y acentos, 17,6 % de recuperacion exacta de raiz en libro cerrado.
- Modo de pensamiento desactivable: los ejemplos de uso requieren enable_thinking=False; no se documenta el comportamiento con thinking activado.
- Capacidad image-text-to-text heredada del modelo base (declarada en tags y en la clase de carga), aunque no se describe su evaluacion en el texto de la model card.
- Multilingue limitado: solo dak y en declarados.

## Casos de uso

- Consulta lexica y definicion de terminos dakota: usaria el modelo en modo tool calling con lookup_entry antes de responder, porque el recall de glosas raras en libro cerrado es del 2,0-2,5 % y el modelo esta entrenado para no adivinar (0,0 % de respuestas sin fundamentar en la evaluacion).
- Analisis de palabras derivadas: encadenar hasta 3 consultas (palabra -> "derived from" -> raiz) aprovechando el 100,0 % de exact match en 2-hop, para producir fichas lexicas con trazabilidad de la pagina fuente.
- Verificacion de ortografia y acentuacion historica: usar el modelo como corrector o proponente de silabacion y acentos en textos de Riggs 1890, con revision humana obligatoria dado el 56,4 % de exact match.
- Extraccion de paradigmas gramaticales: consultas morfologicas puntuales (por ejemplo, insertar "wa" en una forma dada) para construir conjuntos de paradigmas con el 50,0 % de acierto en marcadores pronominales y fase de revision posterior.
- Construccion de grafos lexicos: el dataset riggs1890-lexicon-graph y la herramienta lookup_entry encajan en pipelines que enlazan entradas, raices y derivados para investigacion de linguistica historica.
- Evaluacion de modelos para lenguas de bajos recursos: usar este checkpoint como referencia reproducible (particion por familias, verificador GRPO) para comparar estrategias de tool use frente a generacion pura.
- Asistente de investigacion con fuentes citadas: integrar el modelo en un asistente interno que siempre llame a la herramienta y cite la entrada de diccionario, evitando ha'hablar de memoria sobre vocabulario dakota.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, sobre familias de palabras "test" estrictamente no vistas. No se proporcionan comparaciones numericas con modelos de terceros (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica (test no visto) | Resultado |
|---|---|
| Exact match en colocacion de marcadores pronominales (Riggs Grammar §§48/55; wa, ya, ma, ni) | 50,0 % (+8,3 puntos frente a Stage 1 SFT) |
| Exact match global en recuperacion MCP lookup_entry multi-turno | 98,0 % |
| Exact match 2-hop en recuperacion MCP lookup_entry | 100,0 % |
| Respuestas no fundamentadas (sin tool) | 0,0 % |
| Restauracion exacta de silabas y acentos | 56,4 % |
| Recuperacion exacta de raiz en libro cerrado | 17,6 % |
| Recall de glosas raras sin herramienta (libro cerrado) | 2,0-2,5 % (0 % exact match) |

## Requisitos de hardware

- VRAM estimada: en BF16 con 35.107 millones de parametros se necesita del orden de 70 GB solo para pesos, mas cache KV y activaciones MoE; practicamente obliga a GPU de 80 GB por instancia.
- GPU recomendadas: H100 80GB (configuracion usada en entrenamiento, 16x H100 80GB) y A100 80GB; no se documenta despliegue en GPUs de 24-48 GB sin cuantizacion.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16 sin cuantizacion agresiva o descarga de pesos a CPU; no se publican variantes GGUF ni cuantizaciones listas para usar.
- Despliegue: transformers con AutoModelForImageTextToText, dtype bfloat16, device_map="auto" y attn_implementation="sdpa" (patron documentado); el tag endpoints_compatible indica compatibilidad con endpoints gestionados; existen demos en Hugging Face Spaces con ZeroGPU. vLLM, llama.cpp, Ollama o TGI no estan mencionados en la informacion disponible y su soporte para este modelo concreto no esta confirmado.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

No hay datos comparativos publicados con modelos alternativos dentro de la informacion disponible. La referencia interna es el SFT de la etapa 1 (Qwen3.6-35B-A3B-Dakota1890-SFT), y las diferencias documentadas son las siguientes.

| Aspecto | Dakota1890-RL (step_40) | Dakota1890-SFT (step_240, Stage 1) |
|---|---|---|
| Etapa de entrenamiento | GRPO con verificadores (RL) | SFT supervisado |
| Marcadores pronominales (exact match) | 50,0 % | 41,7 % implicito (-8,3 puntos) |
| Recuperacion con lookup_entry | 98,0 % global / 100,0 % 2-hop | no disponible |
| Modelo base | Qwen/Qwen3.6-35B-A3B | Qwen/Qwen3.6-35B-A3B |
| Licencia | Apache 2.0 | Apache 2.0 |
| Formato | safetensors BF16, 26 shards | safetensors BF16 |

No se dispone de comparaciones con otros modelos especializados en dakota o en lenguas indigenas de bajos recursos en la busqueda proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion alto en libro cerrado: la model card indica que puede producir grafias, glosas, analisis gramaticales y citas de pagina plausibles pero incorrectas; recomienda verificar cada salida contra la pagina impresa del archivo.
- Prohibicion practica de definir palabras sin herramienta: sin lookup_entry, el recall de glosas raras es del 2,0-2,5 %, por lo que toda consulta de significado lexico o de raiz debe ir acompanada de la herramienta.
- Linguistica historica y dominios de bajos recursos: el entrenamiento se limita a textos de dominio publico de Riggs (1852 y 1890); no cubre dakota contemporaneo hablado.
- Gobernanza y legitimidad: es un checkpoint experimental sin aval de comunidades; los hablantes contemporaneos de dakota y sus comunidades son la autoridad sobre el uso vivo, y el modelo no incorpora bucle de retroalimentacion de hablantes.
- Idiomas: solo dak y en declarados; el comportamiento fuera de esos idiomas no esta evaluado.
- Contexto y thinking: la longitud de contexto no esta documentada y los ejemplos de uso desactivan el modo de pensamiento; no hay datos sobre rendimiento con thinking activado.
- Despliegue: 70,2 GB en BF16 sin cuantizaciones publicadas, lo que excluye GPU de consumo en la practica y limita el uso a infraestructura de 80 GB o endpoints gestionados.
- Licencia: Apache 2.0 permite uso comercial, pero la model card deja claro que no debe usarse como fuente autoritativa sobre la lengua dakota viva.
- Trazabilidad de la evaluacion: los resultados publicados provienen del propio autor y no se acompanan de detalle de hiperparametros ni de codigo de evaluacion en la informacion disponible; las cifras de esta ficha se refieren solo al checkpoint step_40.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-RL
- SFT etapa 1: https://huggingface.co/HarleyCooper/Qwen3.6-35B-A3B-Dakota1890-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset: https://huggingface.co/datasets/HarleyCooper/riggs1890-lexicon-graph
- Repositorio del pipeline: https://github.com/HarleyCoops/Dakota1890
- Configuraciones y registro de ejecuciones: https://github.com/HarleyCoops/Dakota1890/tree/main/experiments/prime_full_pipeline
- Entorno de entrenamiento: https://app.primeintellect.ai/dashboard/environments/harleycooper/dakota1890-full-pipeline
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/HarleyCooper/Dakota1890-Qwen
