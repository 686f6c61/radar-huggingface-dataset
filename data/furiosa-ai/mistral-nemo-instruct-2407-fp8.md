# furiosa-ai/Mistral-Nemo-Instruct-2407-FP8

## Resumen

Mistral-Nemo-Instruct-2407-FP8 es la variante cuantizada en FP8 del modelo Mistral NeMo Instruct 2407, un transformer denso autorregresivo de 12.247.782.400 parametros (~12B) desarrollado conjuntamente por Mistral AI y NVIDIA para generacion de texto en estilo asistente. Esta publicacion concreta, alojada por furiosa-ai, empaqueta los pesos FP8 de RedHatAI junto con un Furiosa Executable Bundle (FXB) para ejecutar el modelo sobre aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM.

El modelo base esta orientado a generacion de texto conversacional no razonadora, con plantilla de chat que admite mensajes de sistema, usuario y asistente. La cuantizacion FP8 de RedHatAI aplica cuantizacion estatica a los pesos lineales de los bloques Transformer y cuantizacion dinamica por token a las activaciones durante la inferencia, manteniendo la cache KV en 16 bits; el resultado es una huella de memoria reducida respecto al modelo en BF16, relevante para despliegues con VRAM limitada o para hardware de inferencia especializado.

Su interes practico radica en que el mismo checkpoint puede servirse tanto en el stack de FuriosaAI (con paralelismo tensorial de 16 PEs repartidos en dos tarjetas RNGD) como en frameworks convencionales como vLLM, SGLang o Transformers, exponiendo una API compatible con OpenAI. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral NeMo, transformer denso autorregresivo |
| Parametros totales | 12.247.782.400 (~12B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 estatico en pesos lineales; activaciones FP8 dinamicas por token; cache KV en 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32.6 GB) |
| Modelo base | RedHatAI/Mistral-Nemo-Instruct-2407-FP8 (derivado de mistralai/Mistral-Nemo-Instruct-2407) |
| Libreria / motor | furiosa-llm (Furiosa Executable Bundle); tambien vLLM, SGLang y Transformers |
| Hardware objetivo | FuriosaAI RNGD (2 tarjetas, tensor-parallel de 16 PEs) |
| Entrada / salida | Texto / texto |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso autorregresivo de la familia Mistral NeMo, desarrollado conjuntamente por Mistral AI y NVIDIA y afinado para instrucciones (Instruct 2407). No es un modelo de mezcla de expertos: todos los parametros (~12,25B) participan en cada paso de inferencia. La variante publicada aqui parte del checkpoint FP8 de RedHatAI, que cuantiza los pesos lineales de los bloques Transformer a FP8 estatico y aplica cuantizacion dinamica por token a las activaciones en tiempo de ejecucion, sin calibracion offline; la cache KV permanece en precision de 16 bits.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste de instrucciones. La model card tampoco describe innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras) mas alla de la propia cuantizacion FP8 y del empaquetado FXB para FuriosaAI RNGD, que permite ejecutar el modelo con un tensor-parallel de 16 PEs distribuido en dos tarjetas RNGD (8 PEs por tarjeta).

## Capacidades

- Generacion de texto conversacional en estilo asistente, con plantilla de chat que soporta mensajes de sistema, usuario y asistente.
- Modelo no razonador: no emplea modo de pensamiento ni etiquetas think, y no requiere parser de razonamiento en el servidor.
- Soporte de tool calling / function calling a traves de Furiosa-LLM (parsers y opciones de tool-choice documentados en la guia del servidor).
- Servido mediante API compatible con OpenAI en Furiosa-LLM (`furiosa-llm serve`), lo que facilita la integracion con clientes y orquestadores existentes.
- Capacidades multilingues limitadas: la model card declara unicamente ingles (`en`).
- No se declaran capacidades de vision, audio ni multimodalidad.
- No se documentan en la informacion disponible capacidades especificas de agentes o razonamiento multi-paso mas alla del soporte generico de tool calling.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno en ingles con roles de sistema, usuario y asistente, y puede desplegarse tras una API compatible con OpenAI para integrarse en backends de chat existentes.
- Asistentes internos de documentacion y soporte tecnico: con 12B parametros y cuantizacion FP8, puede servirse en dos tarjetas RNGD para responder consultas de empleados con latencia controlada y sin salir del perimetro de la infraestructura propia.
- Integracion de tool calling en flujos de automatizacion: el soporte de function calling de Furiosa-LLM permite conectar el modelo a APIs internas (consultas a bases de datos, ticketing, CRM) mediante parsers configurados en el servidor.
- Generacion de codigo asistida en entornos de desarrollo: el modelo base Mistral NeMo esta orientado a tareas de generacion de texto y codigo; en su variante FP8 puede servir como asistente de autocompletado o explicacion de codigo en pipelines internos.
- Prototipado rapido de aplicaciones LLM: al exponer una API compatible con OpenAI, los equipos pueden sustituir llamadas a APIs externas por este modelo autoalojado sin reescribir el codigo cliente.
- Evaluacion de hardware FuriosaAI RNGD: el FXB incluido permite medir rendimiento y latencia reales de un modelo de 12B en aceleradores RNGD con tensor-parallel de 16 PEs, como paso previo a decisiones de despliegue.
- Clasificacion y extraccion de informacion en ingles: tareas de resumen, extraccion de entidades o etiquetado sobre textos en ingles, aprovechando la ventana de contexto del modelo base (no documentada en esta ficha) y el menor consumo de memoria del formato FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 32.6 GB en safetensors. Con pesos FP8 (~12,25 GB) y cache KV en 16 bits, el consumo real dependera de la longitud de contexto y del tamano de lote, datos no documentados aqui.
- GPU recomendadas: no se indican GPU convencionales; el hardware objetivo declarado es FuriosaAI RNGD, con 2 tarjetas por instancia (tensor-parallel de 16 PEs, 8 PEs por tarjeta).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada. El checkpoint es FP8 y la model card no documenta ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve`, API compatible con OpenAI), vLLM, SGLang y Transformers (segun la model card, para esos frameworks debe consultarse la model card upstream de RedHatAI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/Mistral-Nemo-Instruct-2407-FP8 | ~12,25B (denso) | no disponible | FP8 (pesos estaticos, activaciones dinamicas) | Apache 2.0 | Hugging Face, motor Furiosa-LLM y vLLM/SGLang/Transformers |
| RedHatAI/Mistral-Nemo-Instruct-2407-FP8 | ~12,25B (denso) | no disponible | FP8 | Apache 2.0 | Hugging Face (checkpoint upstream del que deriva este) |
| mistralai/Mistral-Nemo-Instruct-2407 | ~12,25B (denso) | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan contrastarlo con otras familias. La diferencia entre esta publicacion y la de RedHatAI es el empaquetado FXB y el soporte de Furiosa-LLM sobre RNGD; el checkpoint de pesos es el mismo.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Modelo no razonador: no dispone de modo de pensamiento; tareas que requieran cadenas de razonamiento largas pueden degradarse frente a modelos con modo thinking.
- Riesgo de alucinacion: como todo LLM generativo, puede producir contenido factualmente incorrecto; no se documentan tasas de alucinacion.
- Sesgos: no se proporciona informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Longitud de contexto: no disponible en la informacion proporcionada; debe consultarse la model card upstream antes de disenar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia en el despliegue.
- Dependencia de hardware: el FXB esta pensado para FuriosaAI RNGD; para GPU convencionales debe usarse el checkpoint upstream de RedHatAI con vLLM, SGLang o Transformers, cuya compatibilidad no se detalla aqui.
- La cuantizacion FP8 puede introducir degradacion de calidad frente al modelo en BF16; no se publican evaluaciones comparativas en la informacion disponible.
- El repositorio tiene pocas descargas (249) y 0 likes en el momento de la consulta; conviene verificar mantenimiento y soporte antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/furiosa-ai/Mistral-Nemo-Instruct-2407-FP8
- Modelo upstream (RedHatAI): https://huggingface.co/RedHatAI/Mistral-Nemo-Instruct-2407-FP8
- Modelo original (Mistral AI): https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- FuriosaAI: https://furiosa.ai
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guia del servidor Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Tool calling en Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
