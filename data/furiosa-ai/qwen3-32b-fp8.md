# furiosa-ai/Qwen3-32B-FP8

## Resumen

Qwen3-32B-FP8 es la version cuantizada en FP8 del modelo denso Qwen3-32B de 32.762.123.264 parametros, publicado originalmente por el equipo Qwen y redistribuido por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para ejecutarlo sobre aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM. El modelo es un transformer causal con grouped-query attention y una caracteristica diferencial: es un modelo de razonamiento hibrido que alterna entre un modo de pensamiento (que emite una cadena de razonamiento antes de la respuesta final) y un modo sin pensamiento para dialogo general eficiente, todo dentro del mismo conjunto de pesos.

Su relevancia actual radica en dos factores. Primero, la cuantizacion FP8 estatica con bloques de 128 reduce el peso en memoria aproximadamente a la mitad respecto a BF16, lo que permite servir un modelo de 32.8B en hardware de inferencia especializado. Segundo, la integracion con Furiosa-LLM ofrece una API compatible con OpenAI, parser de razonamiento `qwen3` y parser de tool calling `hermes`, lo que facilita su adopcion en pipelines de agentes y function calling sin reescribir clientes existentes.

La licencia Apache 2.0 permite uso comercial sin restricciones de peso, y el modelo tambien puede ejecutarse en vLLM, SGLang y Transformers usando el repositorio upstream `Qwen/Qwen3-32B-FP8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) con grouped-query attention |
| Parametros totales | 32.762.123.264 (32,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 estatico en pesos (bloques de 128); activaciones en FP8 dinamico (per-token / per-block); KV cache en 16 bits |
| Idiomas soportados | No disponible (la model card indica soporte multilingue sin enumerar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, mas Furiosa Executable Bundle (FXB) para RNGD |
| Entrada / salida | Texto / Texto |
| Hardware soportado | FuriosaAI RNGD (tensor-parallel de 32 PEs, 4 tarjetas RNGD); tambien vLLM, SGLang y Transformers |
| Estrategia de paralelismo | Tensor-parallel de 32 PEs en 4 tarjetas RNGD (8 PEs por tarjeta) |
| Tamano del repositorio | 114,7 GB |
| Libreria | furiosa-llm |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 32,8B parametros con grouped-query attention, perteneciente a la serie Qwen3. No es un modelo MoE: todos los parametros participan en cada paso de inferencia, lo que simplifica el despliegue pero implica un coste computacional por token mayor que el de un MoE de tamano activo equivalente. La cuantizacion FP8 aplicada por el autor upstream es de grano fino con tamano de bloque 128 en los pesos, y en tiempo de ejecucion las activaciones se cuantizan dinamicamente a FP8 por token y por bloque, mientras que la KV cache permanece en 16 bits para preservar precision en el contexto.

La innovacion tecnica principal es el modo de razonamiento hibrido: el modelo puede emitir una cadena de pensamiento antes de la respuesta final (modo thinking, activado por defecto) o responder directamente (modo non-thinking), conmutando por peticion mediante el parametro `enable_thinking` en `chat_template_kwargs`. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible en los datos consultados. El repositorio redistribuido por FuriosaAI no reentrena el modelo: empaqueta los pesos upstream en un Furiosa Executable Bundle para RNGD.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat.
- Razonamiento en modo thinking: emite cadena de pensamiento antes de la respuesta final, orientada a matematicas, codigo y problemas complejos.
- Conmutacion de modo thinking por peticion mediante `enable_thinking` en `chat_template_kwargs`, o como valor por defecto del servidor con `--default-chat-template-kwargs`.
- Tool calling / function calling mediante el parser `hermes`, activado con `--enable-auto-tool-choice --tool-call-parser hermes`.
- Capacidades de agente y razonamiento multi-paso, segun indica la model card.
- Soporte multilingue (idiomas concretos no enumerados en la informacion disponible).
- Separacion del contenido de razonamiento en un campo `reasoning` de la respuesta (convencion compatible con OpenAI Agents SDK, vLLM y otros), tanto en streaming (`delta.reasoning`) como sin streaming (`message.reasoning`).
- API compatible con OpenAI expuesta por Furiosa-LLM en `/v1/chat/completions`.
- No se mencionan capacidades de vision, audio ni multimodalidad: el modelo es texto a texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con modo thinking desactivable para respuestas rapidas de bajo coste, y puede activar el razonamiento solo en consultas complejas, reduciendo latencia media sin sacrificar calidad en los casos dificiles.
- Generacion de codigo en produccion: con tool calling via parser `hermes` y modo thinking para tareas de depuracion o diseno de algoritmos, puede integrarse en pipelines de CI/CD como asistente de revision o generacion de parches.
- Agentes autonomos con herramientas: la combinacion de razonamiento multi-paso y function calling permite construir agentes que planifican, invocan APIs y verifican resultados dentro de un bucle controlado por el cliente.
- Analisis matematico y financiero asistido: el modo thinking por defecto favorece la resolucion de problemas de varios pasos, util en calculo de riesgos, validacion de formulas o generacion de informes cuantitativos.
- Despliegue en hardware FuriosaAI RNGD: organizaciones con aceleradores RNGD pueden servir el modelo con tensor-parallel de 32 PEs en 4 tarjetas usando Furiosa-LLM, con separacion nativa del razonamiento y soporte de herramientas.
- Migracion de clientes OpenAI existentes: al exponer una API compatible con OpenAI, los clientes actuales pueden apuntar a `http://localhost:8000/v1` cambiando solo la URL base y el nombre del modelo, sin reescribir la logica de integracion.
- Evaluacion comparativa de cuantizacion FP8: el modelo sirve como referencia para medir perdida de calidad frente a BF16 en tareas de razonamiento, con la ventaja de que la KV cache en 16 bits reduce el impacto en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio FuriosaAI no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput; solo describe la configuracion de despliegue y la API. Para resultados de referencia del modelo base habria que consultar la model card upstream de `Qwen/Qwen3-32B-FP8`, que no forma parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en FP8, el peso ocupa aproximadamente 32,8 GB (32,8B parametros a 1 byte por parametro), mas la KV cache en 16 bits y los buffers de activacion. El tamano del repositorio (114,7 GB) incluye artefactos adicionales y no refleja la huella de inferencia.
- GPU recomendadas: el destino principal es FuriosaAI RNGD, con tensor-parallel de 32 PEs repartidos en 4 tarjetas RNGD (8 PEs por tarjeta). En GPUs convencionales, el modelo puede servirse con vLLM, SGLang o Transformers sobre aceleradores con soporte FP8, aunque la model card no detalla configuraciones concretas de GPU.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo en la informacion disponible; un modelo de 32,8B en FP8 requiere del orden de 33 GB solo para pesos, por encima de la VRAM de tarjetas consumer habituales de 24 GB.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve Qwen/Qwen3-32B-FP8 --reasoning-parser qwen3`), vLLM, SGLang y Transformers segun la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/Qwen3-32B-FP8 | 32,8B denso | No disponible | FP8 estatico (bloques 128) | Apache 2.0 | Hugging Face, Furiosa-LLM, vLLM, SGLang, Transformers |
| Qwen/Qwen3-32B-FP8 (upstream) | 32,8B denso | No disponible | FP8 estatico (bloques 128) | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers |
| Qwen/Qwen3-32B (BF16) | 32,8B denso | No disponible | BF16 | Apache 2.0 | Hugging Face |

La diferencia entre el repositorio de FuriosaAI y el upstream `Qwen/Qwen3-32B-FP8` es el empaquetado: FuriosaAI anade el Furiosa Executable Bundle (FXB) y la integracion con Furiosa-LLM y RNGD, mientras que los pesos cuantizados son los mismos. Frente a la version BF16, la FP8 reduce la huella de pesos aproximadamente a la mitad a cambio de una posible perdida de precision no cuantificada en la informacion disponible. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; como todo modelo de lenguaje entrenado con datos web, cabe esperar sesgos de dominio y culturales no medidos aqui.
- Riesgo de alucinacion: no se cuantifica en la model card; el modo thinking puede reducir errores en tareas de razonamiento, pero no elimina la generacion de contenido factual incorrecto.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible en la informacion consultada y los idiomas soportados no se enumeran, por lo que no se puede garantizar cobertura de idiomas concretos sin verificar el modelo upstream.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia; no hay restricciones de peso adicionales documentadas.
- Dependencia de hardware para el bundle: el FXB incluido en este repositorio esta pensado para FuriosaAI RNGD; para otros aceleradores hay que usar los pesos upstream con vLLM, SGLang o Transformers.
- Campo `reasoning` no estandar: la model card advierte de que el campo `reasoning` no forma parte de la especificacion de la API de OpenAI y solo aparece en respuestas con contenido de razonamiento; acceder a el en otros casos lanza `AttributeError`.
- Modo thinking activado por defecto: si no se desactiva, el modelo emite cadena de pensamiento en cada peticion, lo que incrementa el numero de tokens generados y la latencia; conviene configurar `--default-chat-template-kwargs` si el caso de uso no lo requiere.
- Precision FP8: la cuantizacion de pesos y activaciones puede degradar tareas sensibles a precision numerica; no hay evaluacion publicada en este repositorio que lo cuantifique.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-32B-FP8
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-32B-FP8
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-32B-FP8/blob/main/LICENSE
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guia de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Web de FuriosaAI: https://furiosa.ai
