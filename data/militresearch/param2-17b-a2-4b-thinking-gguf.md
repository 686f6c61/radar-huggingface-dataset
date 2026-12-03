# militresearch/Param2-17B-A2.4B-Thinking-GGUF

## Resumen

Param2-17B-A2.4B-Thinking es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por la BharatGen Technology Foundation, una iniciativa respaldada por el Department of Science and Technology y la IndiaAI Mission del Gobierno de India. El modelo resuelve el problema de la cobertura limitada de las lenguas indias en los LLM de gran escala, ofreciendo generacion de texto y razonamiento en ingles, hindi y otras 20 lenguas indias, con un enfasis especial en el modo de razonamiento explicito mediante etiquetas think.

La version aqui documentada es una cuantizacion GGUF Q4_K_M en un unico fichero, publicada por militresearch a partir del modelo original en safetensors. El modelo tiene 17.413.269.376 parametros totales con aproximadamente 2.4B parametros activos por token, lo que lo situa en la categoria de MoE eficiente en inferencia. La ventana de contexto alcanza los 32.768 tokens y el vocabulario es de 128.000 tokens.

Esta release resulta relevante porque comprime el modelo original de 34,30 GB a 10,54 GB (una reduccion del 69,26%), permitiendo su ejecucion local en GPUs de consumo y portatiles de 16 GB mediante llama.cpp, Ollama o LM Studio, sin necesidad de fusionar multiples ficheros. La licencia Apache 2.0 facilita su uso comercial y su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Param2MoEForCausalLM, mapeada a bailingmoe2 en llama.cpp) |
| Parametros totales | 17.413.269.376 (17B) |
| Parametros activos | ~2.4B por token (6 expertos enrutados + 2 compartidos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (4-bit medium K-quant); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | Ingles, hindi y 20 lenguas indias adicionales (assames, bengali, bodo, dogri, gujarati, kannada, cachemir, maithili, malayalam, manipuri, marathi, nepali, odia, punjabi, sanscrito, santali, sindhi, tamil, telugu, urdu) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF de fichero unico (9,82 GiB / 10,54 GB); el modelo base en safetensors BF16 (34,30 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer MoE hibrida con 21 capas decodificadoras: una capa densa inicial seguida de 20 capas MoE. Cada capa MoE contiene 64 expertos enrutados, de los cuales se activan 6 por token mediante gating sigmoide con sesgo de experto y escala 2.5, mas 2 expertos compartidos con una intermedia combinada de 4.096. La atencion usa Grouped-Query Attention con 32 cabezas de consulta y 8 cabezas KV, dimension de cabeza de 64 y RMSNorm en Q/K. El tamano oculto es de 2.048, con FFN densa de 9.216 y FFN de experto enrutado de 2.048.

El vocabulario es de 128.000 tokens con BPE byte-level de tipo gpt2 y pre-tokenizador qwen35. La model card del repositorio cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la informacion proporcionada. La innovacion tecnica destacable es el modo de razonamiento explicito mediante etiquetas think, que el autor de la cuantizacion indica que se preserva tras el proceso Q4_K_M.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y 20 lenguas indias.
- Razonamiento explicito en modo thinking mediante etiquetas think, orientado a tareas de razonamiento multi-paso.
- Razonamiento matematico y logico (el nombre del modelo incluye Thinking, aunque no se detallan benchmarks especificos).
- Capacidades multilingues nativas en el subcontinente indio, incluyendo lenguas de bajos recursos como bodo, dogri, maithili, manipuri, santali y cachemir.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: el modo thinking lo habilita parcialmente, pero no se documenta integracion con frameworks de agentes.
- Capacidades de vision o audio: no disponibles.
- Capacidad de ejecucion local eficiente gracias a sus 2.4B parametros activos por token.

## Casos de uso

- Atencion al cliente multilingue en India: el modelo puede gestionar conversaciones multi-turno en hindi, tamil, telugu, bengali y otras lenguas indias con una ventana de 32.768 tokens, adecuada para historiales largos de soporte tecnico o comercial.
- Procesamiento de documentacion administrativa y legal en lenguas indias: traduccion, resumen y extraccion de informacion de contratos, formularios y textos oficiales en lenguas como marathi, gujarati o punjabi, aprovechando la cobertura linguistica del vocabulario de 128.000 tokens.
- Asistentes educativos locales: generacion de explicaciones y ejercicios en la lengua materna del estudiante (por ejemplo, malayalam, kannada u odia) con razonamiento paso a paso mediante el modo thinking, desplegable en portatiles de 16 GB.
- Investigacion en linguistica computacional: evaluacion de modelos MoE eficientes en lenguas de bajos recursos, con la ventaja de que el fichero GGUF unico de 10,54 GB se ejecuta en llama.cpp sin infraestructura de servidor.
- Generacion de contenido editorial regional: redaccion de articulos, resumenes y publicaciones en lenguas indias para medios locales, con la posibilidad de alternar entre razonamiento explicito y generacion directa.
- Prototipado rapido en entornos con recursos limitados: uso en Ollama o LM Studio sobre una RTX 4090 o un portatil con 16 GB de VRAM/RAM para experimentar con un MoE de 17B sin necesidad de GPUs de datacenter.
- Traduccion asistida entre ingles y lenguas indias: el modelo cubre 21 idiomas, lo que permite construir pipelines de traduccion bidireccional con contexto largo para documentos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,54 GB para el fichero Q4_K_M completo; en la practica se recomiendan 12-16 GB de VRAM/RAM para margen de contexto y cache KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 (40/80 GB) o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 12-16 GB o mas; tambien en portatiles de 16 GB segun el autor de la cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soporte nativo del fichero GGUF unico); vLLM y TGI no estan confirmados para esta arquitectura MoE en la informacion proporcionada.
- Latencia y throughput: no disponibles; los 2.4B parametros activos por token sugieren una inferencia mas rapida que un modelo denso de 17B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Param2-17B-A2.4B-Thinking (este) | 17B | ~2.4B | 32.768 | Apache 2.0 | GGUF, safetensors |
| Modelos MoE de tamano similar (p. ej. Qwen MoE, Mixtral) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no documenta sesgos conocidos; al estar entrenado principalmente con datos de lenguas indias e ingles, puede presentar sesgos culturales y linguisticos propios de ese corpus.
- Riesgo de alucinacion inherente a los modelos generativos; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en tareas matematicas o factuales.
- La cuantizacion Q4_K_M no es matematicamente identica a los pesos BF16 originales; el autor advierte de que se preserva la coherencia multilingue y el razonamiento, pero puede haber degradacion en tareas de alta precision.
- Cobertura linguistica limitada a ingles y 20 lenguas indias; no se garantiza un rendimiento adecuado en castellano, frances, aleman u otras lenguas no listadas.
- Aunque la licencia es Apache 2.0, el autor de la cuantizacion remite a las condiciones de BharatGen y a sus directrices de nombres (https://bharatgen.com/licence/#names) para el uso y redistribucion.
- El repositorio se declara destinado principalmente a investigacion y experimentacion; no se aportan garantias de produccion ni SLA.
- No se confirma soporte de tool calling ni integracion con frameworks de agentes, lo que limita su uso en pipelines agenticos sin validacion previa.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/militresearch/Param2-17B-A2.4B-Thinking-GGUF
- Modelo base original: https://huggingface.co/bharatgenai/Param2-17B-A2.4B-Thinking
- Directrices de licencia y nombres de BharatGen: https://bharatgen.com/licence/#names
- Commit del modelo base referenciado: a49618234cc317129db8c77778973d3b2bb0d6d1
