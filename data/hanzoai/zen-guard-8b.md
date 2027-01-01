# hanzoai/zen-guard-8b

## Resumen

Zen Guard (Safety Classifier) es un clasificador de seguridad y moderacion de contenido de pesos abiertos, desarrollado conjuntamente por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite independiente de especialistas Zen LM. La version publicada en el repositorio `hanzoai/zen-guard-8b` es una distribucion "Hanzo AI Edition" de tipo enterprise y agentic derivada por fine-tuning del modelo maestro canonico `zenlm/zen-guard-8b`, pensada para su uso en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo resuelve un problema concreto de infraestructura: disponer de un guardrail de contenido desacoplado del LLM generador, capaz de ejecutarse tanto antes como despues del decode (moderacion de prompt y de salida). Aunque los metadatos del Hub lo etiquetan con la pipeline `text-generation` y con `AutoModelForCausalLM` en el ejemplo de uso, la model card lo describe explicitamente como clasificador de seguridad y policy guardrail, con tags de `text-classification` y `content-classification`.

Su relevancia actual radica en que se distribuye bajo Apache-2.0, con pesos en safetensors y compatibles con el stack habitual de `transformers` y con endpoints, lo que permite desplegarlo sin licencias restrictivas en pipelines de moderacion de produccion. Los metadatos del Hub reportan 5.779.996.672 parametros de pesos completos y un tamano de repositorio de 11,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `granite` en metadatos; ejemplo de uso con `AutoModelForCausalLM`) |
| Parametros totales | 5.779.996.672 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos de metadatos: pipeline declarada `text-generation`; biblioteca `transformers`; tamano del repositorio 11,6 GB; modelo base `zenlm/zen-guard-8b` con relacion `finetune`; 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 1 de enero de 2027.

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si es un transformer denso, un modelo con mezcla de expertos ni ninguna variante hibrida. Los metadatos del Hub incluyen la etiqueta `granite`, lo que apunta a una base de la familia Granite, pero no se publica en la informacion disponible el numero de capas, dimension de hidden, cabezas de atencion ni tipo de normalizacion. Lo unico numerico es el recuento de parametros de pesos completos (5.779.996.672) y el hecho de que el ejemplo oficial de carga utiliza `AutoModelForCausalLM` con `torch_dtype="auto"` y `device_map="auto"`.

Respecto al entrenamiento, se conoce unicamente que se trata de un fine-tuning sobre `zenlm/zen-guard-8b` con relacion `base_model_relation: finetune`. No se publican el numero de tokens de entrenamiento, la composicion del dataset, si se emplearon tecnicas de RLHF, DPO o ajuste supervisado, ni si hubo etapas de calibracion especificas para clasificacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La funcion declarada del modelo es la de clasificador especializado de seguridad para moderacion previa y posterior a la generacion, en la linea de los otros modelos de la familia citados en la card (Zen Guard, Zen Guard Gen 8B y Zen Guard Stream).

## Capacidades

- Clasificacion de seguridad y moderacion de contenido: etiquetado de prompts y de respuestas generadas frente a politicas de contenido.
- Uso como guardrail de entrada (pre-generation) y de salida (post-generation) en pipelines de LLM.
- Clasificacion de contenido generico orientada a seguridad, segun los tags `safety`, `moderation` y `content-classification`.
- Integracion con el stack `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer`, y compatibilidad con endpoints declarada en los tags (`endpoints_compatible`).
- Soporte conversacional segun el tag `conversational`; no se detalla el formato de prompt de clasificacion.
- Capacidad multilingue: limitada al ingles, segun el campo `language` de la model card.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo de pensamiento (etiquetas think), vision, audio ni generacion de codigo como capacidades del modelo.

## Casos de uso

- Filtrado de prompts en una pasarela de API: el clasificador se invoca antes de reenviar la peticion al LLM principal y bloquea o marca aquellas entradas que incumplen la politica, reduciendo el coste de inferencia del modelo grande en peticiones que serian rechazadas de todas formas.
- Moderacion de salidas de un chatbot: tras generar la respuesta, se pasa el texto por Zen Guard para detectar contenido no permitido antes de devolverlo al usuario, con la ventaja de que la logica de politica queda separada del modelo conversacional y puede actualizarse de forma independiente.
- Moderacion de contenido generado por usuarios en plataformas UGC: comentarios, publicaciones o mensajes directos se clasifican en lote mediante `device_map="auto"` y pesos safetensors, integrándose en un pipeline asincrono de Redis o Kafka.
- Auditoria retroactiva de conversaciones: al ser un modelo separado y de pesos abiertos, puede ejecutarse en la infraestructura propia del equipo para reclasificar historicos sin enviar datos sensibles a terceros, algo relevante en entornos con requisitos de residencia de datos.
- Guardrail dentro de un agente autonomo: el clasificador actua como capa de seguridad en cada paso del bucle del agente, inspeccionando tanto las instrucciones que se inyectan como las acciones o textos que el agente propone antes de ejecutarlas.
- Base para fine-tuning especifico de dominio: al publicarse bajo Apache-2.0 y con relacion de fine-tuning explicita respecto a `zenlm/zen-guard-8b`, un equipo puede reentrenar el modelo sobre taxonomias propias de moderacion (por ejemplo, terminologia de un sector regulado) sin restricciones de licencia comercial.
- Evaluacion comparativa de clasificadores de seguridad: sirve como referencia en pruebas A/B junto a otros guardrails, dado que se puede desplegar en una GPU de gama alta con cuantizacion o en varias GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1, AUC ni tablas comparativas frente a otros clasificadores de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 11,6 GB solo de pesos para 5.779.996.672 parametros (unos 2 bytes por parametro), mas overhead de activaciones y KV cache, por lo que conviene reservar entre 14 y 16 GB.
- VRAM en cuantizacion de 8 bits: alrededor de 6 GB de pesos; en 4 bits, aproximadamente 3 GB. No obstante, los tipos de cuantizacion concretos no estan documentados por el autor.
- GPU recomendadas para despliegue sin cuantizar: A100 40 GB, H100 80 GB, L40S o A6000. Tambien cabe en una RTX 4090 de 24 GB en BF16 si el batch es pequeno.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 sin cuantizar; con cuantizacion de 8 o 4 bits podria entrar en GPUs de 8 a 12 GB, aunque no se han publicado verificaciones.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForCausalLM` y `device_map="auto"`. Los tags indican `endpoints_compatible`. No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama, y el repositorio no lista pesos GGUF, por lo que la ruta practise es transformers o un servidor compatible con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hanzoai/zen-guard-8b | 5.779.996.672 | no disponible | apache-2.0 | Hugging Face, safetensors | Edicion Hanzo de zenlm/zen-guard-8b; solo ingles |
| zenlm/zen-guard-8b | no disponible | no disponible | apache-2.0 | Hugging Face | Modelo maestro canonico del que deriva |
| zenlm/zen-guard-gen-8b | no disponible | no disponible | no disponible | Hugging Face | Variante de la misma familia citada en la card |
| zenlm/zen-guard-stream | no disponible | no disponible | no disponible | Hugging Face | Variante orientada a stream citada en la card |

No se dispone de datos de benchmarks ni de especificaciones completas de las alternativas de la misma familia en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. No se comparan modelos de terceros por ausencia de datos verificables.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente ingles (`en`), por lo que su comportamiento en castellano u otros idiomas no esta garantizado ni documentado.
- Confusion de tarea: el pipeline del Hub es `text-generation` y el ejemplo usa `AutoModelForCausalLM`, mientras que la card describe un clasificador de seguridad. Conviene verificar el formato de prompt y la interpretacion de las salidas antes de integrarlo en produccion.
- Riesgo de alucinacion: al cargarse como modelo causal de lenguaje, pueden aparecer generaciones libres si no se restringe la tarea al formato de clasificacion esperado.
- Sesgos: no se documenta la composicion del dataset de fine-tuning, por lo que no es posible evaluar sesgos por dominio, demografia o tipo de contenido.
- Cobertura de politicas: no se publica la taxonomia de categorias de moderacion ni umbrales recomendados; el equipo debe calibrados por su cuenta.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse los terminos de `LICENSE` y `NOTICE` del repositorio, incluidos los avisos de atribucion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, con creacion y actualizacion el mismo dia; se trata de un artefacto recien publicado y sin validacion comunitaria.
- Procedencia: la edicion Hanzo es un fine-tuning derivado del modelo maestro de terceros; los cambios respecto al original no se detallan.
- Para produccion: al tener un tamano de unos 5.800 millones de parametros, el coste de ejecutar el guardrail en cada peticion es no trivial comparado con clasificadores de menor tamano, por lo que conviene medir latencia y evaluar batching.

## Enlaces

- [hanzoai/zen-guard-8b en Hugging Face](https://huggingface.co/hanzoai/zen-guard-8b)
- [Modelo base zenlm/zen-guard-8b](https://huggingface.co/zenlm/zen-guard-8b)
- [Zen Guard](https://huggingface.co/zenlm/zen-guard)
- [Zen Guard Gen 8B](https://huggingface.co/zenlm/zen-guard-gen-8b)
- [Zen Guard Stream](https://huggingface.co/zenlm/zen-guard-stream)
- [Coleccion Zen Guard Classifier](https://huggingface.co/collections/zenlm/zen-3-guard-safety-classification)
- [Coleccion Zen Guard](https://huggingface.co/collections/zenlm/zen-guard-content-moderation)
- [Zen LM](https://zenlm.io)
- [Documentacion de Zen LM](https://docs.zenlm.io)
- [Blog de Zen LM](https://blog.zenlm.io)
- [Publicaciones de Zen LM](https://papers.zenlm.io)
- [Hanzo AI](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
- [Perfil profesional de Antje Worring (CEO)](https://www.linkedin.com/in/antje-worring/)
- [Perfil profesional de Zach Kelling (Founding CTO)](https://www.linkedin.com/in/zeekay/)
