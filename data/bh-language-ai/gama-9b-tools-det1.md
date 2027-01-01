# BH-Language-AI/gama-9b-tools-det1

## Resumen
GAMA-9B Tools (det1) es un modelo de lenguaje de ~9.000 millones de parametros entrenado desde cero por BH-Language-AI, especializado en invocacion determinista de herramientas (tool calling / function calling) para las lenguas BCS (bosnio, croata, serbio) e ingles. Se presenta como un ajuste fino del checkpoint `gama-9b-chat-cont` sobre un conjunto SFT especifico de 2.100 filas de tareas deterministas (`det_tool_sft_v1`), con una arquitectura propia `BsLlmForCausalLM` de 136 capas, dimension oculta 2304 y 18 cabezas de atencion.

El problema que aborda es la fiabilidad exacta en la generacion de llamadas a herramientas sobre tareas calculables (calculos de IVA, suma de fechas, conversion de unidades, porcentajes, eliminacion de diacriticos y validacion de JSON). En su benchmark interno de 200 tareas, el modelo alcanza un 100,0% tanto en llamada a herramienta valida como en resultado ejecutado exacto, frente al 96,5% / 92,5% de un modelo hermano de 2,4B y el 0% del checkpoint base de chat.

Es relevante ahora porque propone una via poco habitual: modelo from-scratch para BCS, licencia Apache-2.0 y una arquitectura propia, orientado a enrutar tareas deterministas a un especialista en lugar de depender de un modelo generalista. Su ventana de contexto es corta (1024 tokens) y no dispone todavia de cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BsLlmForCausalLM` (transformer decoder-only, 136 capas, hidden 2304, 18 cabezas, RoPE) |
| Parametros totales | ~9,0B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (sin GGUF publicado; pesos en bf16) |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | pytorch/safetensors (repo de 17,9 GB, `torch_dtype="bfloat16"`) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only propio, implementado en `modeling_bs_llm.py` y `configuration_bs_llm.py`, con 136 capas, dimension oculta de 2304, 18 cabezas de atencion, embeddings rotatorios (RoPE) y un vocabulario de 65.536 tokens. Requiere `trust_remote_code=True` para cargarse con `transformers`.

El entrenamiento es from-scratch y el checkpoint se deriva de `gama-9b-chat-cont` mediante ajuste fino supervisado de 350 pasos sobre `det_tool_sft_v1` (2.100 filas), con tasa de aprendizaje 3e-6, batch 2, acumulacion 2 y un unico nodo. No se detalla en la informacion disponible la composicion del dataset base, el numero de tokens de preentrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades
- Tool calling y function calling en formato `<tool_call>{"name","arguments"}</tool_call>` con seis firmas de herramienta definidas en el prompt de sistema.
- Ejecucion determinista de tareas calculables: calculo de PDV/IVA, `date_add`, conversion de unidades, porcentajes, eliminacion de diacriticos y validacion de JSON.
- Generacion de texto en bosnio, croata, serbio e ingles.
- Bucle de herramientas con validacion de esquema (ELIZA-BOX) y hasta 2 reintentos.
- Generacion de texto general y estilo chat cosido del checkpoint padre (rendimiento moderado: 60,6 punteado frente a 61,7 del padre).
- Instrucciones de rechazo: 100,0% en la familia REFUSE del benchmark interno.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Enrutador de calculo de IVA en aplicaciones de facturacion BCS: el modelo recibe la base imponible y el tipo, emite la llamada a herramienta y devuelve el importe con impuesto, con ejecucion determinista (pdv 60/60 en el benchmark interno).
- Gestion de fechas y vencimientos: `date_add` permite calcular fechas de vencimiento, plazos contractuales o programaciones sobre el turno de usuario sin que el modelo tenga que hacer aritmetica de fechas en tokens.
- Conversion de unidades y porcentajes en herramientas de comercio o logistica: al delegar el calculo en un ejecutor, se evitan errores aritmeticos de un modelo generativo.
- Normalizacion y limpieza de texto BCS: eliminacion de diacriticos (25/25 en la familia de diacriticos) para indexacion, busqueda o matching de registros.
- Validacion de JSON en pipelines de integracion: `json_check` como paso previo a la envio de payloads a APIs internas, con reintentos ante fallo de esquema.
- Asistente de atencion al cliente en BCS con base documental (RAG): dado que el conocimiento factual es bajo (7,1% en FACT), se combina con recuperacion para responder y derivar los calculos al especialista de herramientas.

## Benchmarks y rendimiento

| Evaluacion | Metrica | GAMA-9B det1 | 2.4B det4 | 9B base chat (cont) |
|---|---|---:|---:|---:|
| Benchmark deterministico (200 tareas) | llamada valida | 200/200 (100,0%) | 193/200 (96,5%) | no disponible |
| Benchmark deterministico (200 tareas) | resultado exacto | 200/200 (100,0%) | 185/200 (92,5%) | 0/200 (0,0%) |
| Rubrica general (360 tareas) | micro / macro | 218/360 = 60,6 / 60,6 | no disponible | 222/360 = 61,7 / 63,1 |

Desglose por familia en el benchmark deterministico: pdv 60/60, date_add 30/30, convert 30/30, percent 30/30, diacritics 25/25, json_check 25/25.

Desglose de la rubrica general del checkpoint: LIST 35,0 · IDENT 66,7 · REFUSE 100,0 · FACT 7,1 · DIACR 79,2 · COPY 91,7 · TOOL 35,0 · BIZ 70,0.

Los datos proceden de evaluaciones internas del autor, no de leaderboards de terceros, y con decodificacion greedy.

## Requisitos de hardware
- VRAM estimada: ~18 GB en bf16 para pesos (repo de 17,9 GB); el pico real depende de la implementacion de atencion y del tamaño de lote.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bf16; en GPUs de consumo, una RTX 4090 (24 GB) resulta justa para bf16 sin cuantizacion.
- Cuantizacion: el autor indica que no hay GGUF disponible, por lo que no se puede desplegar comodamente en GPUs de consumo con menos de 24 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`. No se documenta soporte en vLLM, TGI, llama.cpp ni Ollama; la arquitectura personalizada complica el soporte en servidores de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Restriccion practica: con contexto maximo de 1024 tokens, la ventana limita prompts de sistema largos y conversaciones multi-turno extensas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GAMA-9B Tools (det1) | ~9,0B | 1024 | 200/200 deterministico; 60,6 rubrica general | Apache-2.0 | Hugging Face (repo 17,9 GB) |
| GAMA 2.4B (det4) | ~2,4B (no confirmado) | no disponible | 193/200 y 185/200 | no disponible | Mencionado en la model card del autor |
| GAMA-9B chat (cont) | ~9,0B | 1024 | 222/360 = 61,7/63,1; 0/200 deterministico | Apache-2.0 (misma familia) | Checkpoint padre |
| Alternativas BCS de talla similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Conocimiento factual bajo (7,1% en FACT): no debe usarse para preguntas abiertas sin RAG.
- Rubrica general mediocre (60,6): el modelo sacrifica calidad de chat y TOOL por el 100% deterministico, por lo que conviene enrutar solo tareas calculables.
- Contexto maximo de 1024 tokens: restringe prompts de sistema largos, historiales multi-turno y documentos extensos.
- Arquitectura personalizada: requiere `trust_remote_code=True` y ejecucion de codigo del repositorio del autor; revisar `modeling_bs_llm.py` y `configuration_bs_llm.py` antes de desplegar.
- Sin cuantizaciones GGUF publicadas: dificulta el despliegue en hardware de gama media y consumer.
- Los resultados son mediciones internas con decodificacion greedy; no hay validacion independiente ni ranking de terceros.
- Repo de 17,9 GB y numero de descargas y likes igual a 0 en el momento de la consulta: disponibilidad ecosistema limitada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo declara cobertura solo de bs, hr, sr y en; el comportamiento fuera de esas lenguas no esta documentado.
- Sin informacion publicada sobre sesgos ni evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/gama-9b-tools-det1
- Repositorio de codigo y datos: https://github.com/gamai-io/gama-models
- Checkpoint padre: `BH-Language-AI/gama-9b-chat-cont` (referenciado en la model card; URL no incluida en la informacion disponible)
