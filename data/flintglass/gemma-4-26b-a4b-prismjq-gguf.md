# flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF

## Resumen

Gemma-4-26B-A4B-PrismJQ-GGUF es la distribucion en formato GGUF del modelo ajustado flintglass/Gemma-4-26B-A4B-PrismJQ, desarrollado por Flintglass Labs. Se trata de una especializacion del modelo base google/gemma-4-26b-a4b-it orientada a la generacion de transformaciones JSON mediante jq, pensada para su uso en llama.cpp, Ollama y agentes de codigo en terminal. El modelo parte de una arquitectura Gemma 4 con 25.233.142.046 parametros totales y un esquema de mezcla de expertos que activa aproximadamente 4B parametros por token (designacion A4B).

El proposito del modelo es resolver un problema concreto: convertir instrucciones en lenguaje natural en filtros jq correctos y ejecutables, una tarea propensa a errores sintacticos y semanticos en modelos generalistas. Segun la model card, el ajuste mejora la tasa de ejecuciones validas y reduce la longitud de las salidas frente al modelo base sin ajustar.

Esta publicacion concreta contiene unicamente dos cuantizaciones GGUF (Q4_K_M y Q5_K_M), lo que la hace relevante para desarrolladores que quieren desplegar el modelo en local sin depender de infraestructura GPU de datacenter. El repositorio ocupa 35,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (Gemma 4, designacion A4B); detalles internos no disponibles |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4B por token (segun designacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (LoRA, segun la nota de evaluacion de la model card) sobre google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos de 25.233 millones de parametros totales y unos 4B activos por token. El ajuste se realizo sobre el dataset flintglass/PrismJQ-Hard-Corpus, un corpus orientado a tareas dificiles de transformacion JSON con jq. La model card indica que las metricas se midieron sobre el modelo fusionado en BF16 y que las cuantizaciones GGUF solo se probaron con pruebas de humo mediante llama-cli.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectonicas propias mas alla de la especializacion por ajuste fino.

## Capacidades

- Generacion de filtros jq a partir de instrucciones en lenguaje natural, con enfasis en transformaciones JSON complejas.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Integracion con llama.cpp y Ollama para ejecucion local.
- Uso en agentes de codigo de terminal y flujos de DevOps y CLI, segun los tags del repositorio.
- Salidas mas concisas que el modelo base: 83,1 tokens de media frente a 135,0, una reduccion del 38,4 %.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o modo thinking: no disponibles en la informacion proporcionada.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Transformacion de JSON en pipelines de datos: el modelo traduce una descripcion en lenguaje natural a un filtro jq ejecutable, lo que permite automatizar reestructuraciones de payloads sin escribir el filtro a mano.
- Procesamiento de logs y respuestas de API en terminal: integrado en llama.cpp u Ollama, el modelo puede generar comandos jq para extraer campos concretos de salidas JSON directamente desde la linea de comandos.
- Agentes de codigo en CLI: los tags devops y cli sugieren su uso como componente de generacion de comandos dentro de asistentes de terminal que manipulan archivos de configuracion JSON o YAML.
- Validacion y reparacion de filtros jq: con una tasa de jq valido del 92 % en el benchmark del autor, es adecuado como primer generador en un flujo con validacion posterior y reintento.
- Automatizacion de tareas de integracion continua: generacion de expresiones jq para verificar o transformar artefactos JSON en scripts de CI/CD.
- Despliegue local con privacidad de datos: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo sin enviar los JSON a servicios externos, algo relevante cuando los payloads contienen datos sensibles.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre PrismJQ-Hard (n = 500 tareas, 1.500 ejecuciones JSON, evaluacion en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de jq valido | Tokens medios |
|---|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismJQ (BF16) | 63,00 % (+11,80 pts) | 70,20 % | 92,00 % | 83,1 (-38,4 %) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 51,20 % | 57,80 % | 73,80 % | 135,0 |

Las cifras corresponden al modelo fusionado en BF16; las cuantizaciones GGUF solo se sometieron a pruebas de humo con llama-cli, por lo que no hay datos de rendimiento especificos para Q4_K_M ni Q5_K_M. No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para Q4_K_M y 18 GB para Q5_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: A100, H100 o L40S para despliegue con contexto amplio; RTX 4090 (24 GB) para Q5_K_M con margen ajustado.
- GPU de consumo: Q4_K_M cabe en RTX 4090, RTX 3090 y, con cuantizaciones mas agresivas no publicadas en este repo, en GPUs de 12-16 GB; Q5_K_M requiere al menos 20 GB para operar con comodidad.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles; al ser un MoE con unos 4B parametros activos, la velocidad de decodificacion deberia ser notablemente superior a la de un modelo denso de 26B, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismJQ-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismJQ-GGUF | 25,2B totales / ~4B activos | no disponible | 63,00 % Pass@1 (BF16) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it | 25,2B totales / ~4B activos | no disponible | 51,20 % Pass@1 | licencia Gemma (no verificada en esta ficha) | pesos originales en Hugging Face |
| Alternativas especializadas en generacion de jq | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La evaluacion se limita a un unico benchmark propietario del autor (PrismJQ-Hard) y al modelo base como referencia; no hay comparacion con modelos de terceros.
- Las metricas se midieron en BF16; el rendimiento real de las cuantizaciones GGUF puede degradarse y no se ha medido formalmente.
- Tasa de jq valido del 92 % implica que aproximadamente 1 de cada 12 salidas puede ser sintacticamente invalida; en produccion conviene validar y reintentar.
- Riesgo de alucinacion en instrucciones ambiguas o esquemas JSON poco comunes; no hay documentacion sobre sesgos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma puede estar sujeto a terminos adicionales de Google que conviene revisar antes de desplegar.
- Repositorio sin descargas ni validacion de la comunidad en el momento de la consulta; tratar como publicacion reciente y poco contrastada.
- No hay informacion sobre longitud de contexto, lo que dificulta planificar cargas con documentos JSON grandes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJQ
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo original de Google: https://huggingface.co/google/gemma-4-26b-a4b-it
