# furiosa-ai/gpt-oss-120b

## Resumen

`furiosa-ai/gpt-oss-120b` es un paquete de despliegue publicado por FuriosaAI que empaqueta el modelo de pesos abiertos `openai/gpt-oss-120b` junto con un Furiosa Executable Bundle (FXB) para ejecutarlo sobre aceleradores FuriosaAI RNGD mediante la librería Furiosa-LLM. No es un modelo nuevo: es una redistribución optimizada del modelo base de OpenAI, con los pesos de los expertos cuantizados en MXFP4, el mismo formato en el que se distribuye upstream.

El modelo subyacente es un transformer autorregresivo de tipo Mixture-of-Experts (MoE) orientado a razonamiento de alta profundidad, con soporte nativo de tool calling y un formato de respuesta propio (harmony) que separa la cadena de razonamiento de la respuesta final. El repositorio está pensado para producción en hardware RNGD, con una estrategia de paralelismo de tensor de 32 PEs que se mapea a cuatro tarjetas RNGD (8 PEs por tarjeta).

Su relevancia radica en que permite ejecutar un modelo de razonamiento de gran tamaño en un stack de inferencia alternativo al de GPUs convencionales, manteniendo la licencia Apache 2.0 del modelo original y una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo Mixture-of-Experts (GPT-OSS) |
| Parametros totales | No disponible en la informacion proporcionada (el identificador del modelo indica 120b, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 en los pesos de los expertos MoE; atencion, router y embeddings en mayor precision (8-bit segun las etiquetas del repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, mas Furiosa Executable Bundle (FXB) para Furiosa-LLM |
| Entrada / salida | Texto / texto |
| Motor de inferencia soportado | Furiosa-LLM |
| Hardware soportado | FuriosaAI RNGD |
| Tamano del repositorio | 254,9 GB |
| Libreria | furiosa-llm |
| Modelo base | openai/gpt-oss-120b |

## Arquitectura y entrenamiento

La arquitectura es un transformer autorregresivo de mezcla de expertos (MoE) denominado GPT-OSS. Los pesos de los expertos MoE estan cuantizados en MXFP4, mientras que la atencion, el router y los embeddings se mantienen en mayor precision. El modelo emite sus respuestas en el formato harmony, que separa explicitamente la cadena de pensamiento (etiquetas think) de la respuesta final, y lleva soporte nativo para tool calling y para un parametro `reasoning_effort` configurable por peticion con tres niveles: `low`, `medium` y `high`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del formato harmony y la cuantizacion MXFP4 de los expertos. El paquete de FuriosaAI anade como capa propia el FXB y la estrategia de paralelismo de tensor de 32 PEs sobre cuatro tarjetas RNGD.

## Capacidades

- Generacion de texto conversacional y de proposito general con enfasis en razonamiento de alta profundidad.
- Modo de razonamiento explicito: el modelo produce primero una cadena de pensamiento y despues la respuesta final, con profundidad controlable mediante `reasoning_effort` (`low`, `medium`, `high`).
- Deteccion automatica del formato harmony en Furiosa-LLM, que extrae el razonamiento sin necesidad de flag `--reasoning-parser`.
- Soporte de tool calling / function calling mediante el parser `openai`, con opciones de `tool_choice`: `auto`, `required`, `none` o seleccion de una funcion concreta.
- Compatibilidad con la API de Chat Completions de OpenAI a traves del servidor `furiosa-llm serve`.
- Separacion del razonamiento en campos dedicados: `message.reasoning` en modo no streaming y `delta.reasoning` en streaming.
- Soporte de streaming en tool calling segun la documentacion de Furiosa-LLM.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se mencionan capacidades de vision, audio ni otros modos distintos del texto.

## Casos de uso

- Razonamiento complejo en produccion: el modelo esta disenado para casos de alto razonamiento; se puede invocar con `reasoning_effort: "high"` en tareas de analisis, planificacion o resolucion de problemas donde la cadena de pensamiento intermedia aporte trazabilidad.
- Agentes con tool calling: integrado mediante el parser `openai` en el servidor Furiosa-LLM, el modelo puede decidir cuando llamar a funciones externas (`tool_choice: "auto"`) o forzar una llamada (`"required"`), lo que lo hace adecuado para pipelines de agentes multi-paso.
- Asistentes conversacionales con API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar directamente con clientes como el SDK de OpenAI sin cambios en el codigo de integracion.
- Servicios de inferencia sobre hardware RNGD: el FXB permite desplegar el modelo en cuatro tarjetas FuriosaAI RNGD con paralelismo de tensor de 32 PEs, util en entornos que no dependen de GPUs NVIDIA.
- Analisis con razonamiento auditable: al devolver el razonamiento en un campo separado (`reasoning`), es posible registrar la cadena de pensamiento para auditoria o depuracion sin mezclarla con la respuesta al usuario.
- Control de coste por peticion: el parametro `reasoning_effort` permite degradar a `low` en consultas simples y subir a `high` solo en las que lo requieran, ajustando el consumo de computo por solicitud.
- Evaluacion y comparacion de implementaciones: al seguir la convencion recomendada por OpenAI para el campo `reasoning`, sirve para verificar la conformidad de implementaciones de gpt-oss en distintos motores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: FuriosaAI RNGD, con una estrategia de paralelismo de tensor de 32 PEs que se mapea a cuatro tarjetas RNGD (8 PEs por tarjeta).
- VRAM estimada: no disponible. El tamano del repositorio es de 254,9 GB, pero la informacion proporcionada no detalla requisitos de memoria por tarjeta.
- GPU recomendadas: no aplica; el paquete FXB esta orientado a aceleradores RNGD. La model card indica que el mismo modelo puede ejecutarse en vLLM, SGLang y Transformers, pero no especifica GPUs concretas.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `furiosa-llm serve openai/gpt-oss-120b` (servidor en el puerto 8000 por defecto), con flags `--enable-auto-tool-choice` y `--tool-call-parser openai` para tool calling. Alternativamente, vLLM, SGLang y Transformers segun la model card upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/gpt-oss-120b | No disponible (identificador 120b, no verificado) | No disponible | No disponible | Apache 2.0 | Hugging Face, motor Furiosa-LLM sobre RNGD |
| openai/gpt-oss-120b | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers |
| Alternativas de misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa documentada es con el modelo base `openai/gpt-oss-120b`: comparten arquitectura, pesos y licencia, y se diferencian en el motor de inferencia y el hardware objetivo (Furiosa-LLM sobre RNGD frente a vLLM, SGLang o Transformers). No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer comparaciones cuantitativas con otros modelos.

## Limitaciones y advertencias

- Idiomas: la model card solo declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos: no se proporciona informacion sobre sesgos conocidos.
- Alucinacion: no se proporciona informacion especifica; como modelo de razonamiento generativo, la cadena de pensamiento no garantiza la veracidad de la respuesta final.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `openai/gpt-oss-120b` y de Furiosa-LLM.
- Dependencia de hardware: el FXB esta ligado a FuriosaAI RNGD; fuera de ese hardware hay que recurrir al modelo upstream y a otros motores.
- El campo `reasoning` no forma parte de la especificacion de la API de OpenAI; solo aparece en respuestas con contenido de razonamiento y acceder a el en otro caso lanza `AttributeError`.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir del identificador del modelo.
- No se dispone de datos de contexto maximo, latencia ni throughput, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/gpt-oss-120b
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-120b/blob/main/LICENSE
- FuriosaAI: https://furiosa.ai
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- Guia de tool calling: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html
- Opciones de tool choice: https://developer.furiosa.ai/latest/en/furiosa_llm/toolcalling.html#tool-choice-options
- Repositorio del formato harmony: https://github.com/openai/harmony
- Cookbook de OpenAI sobre verificacion de implementaciones de gpt-oss: https://developers.openai.com/cookbook/articles/gpt-oss/verifying-implementations#chat-completions
