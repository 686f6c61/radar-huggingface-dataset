# mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF

## Resumen

`mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF` es un repositorio de cuantizaciones GGUF publicado por el usuario mahdisml el 18 de diciembre de 2026, con un tamano total de 16,9 GB. Por el identificador se deduce que empaqueta una variante cuantizada del modelo Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la convencion de nomenclatura "A3B" habitual en la familia Qwen.

El sufijo "UD-PLUS" sugiere una cuantizacion de tipo Unsloth Dynamic (UD) en variante PLUS, un esquema de cuantizacion mixta que asigna mayor precision a determinadas capas consideradas criticas y reduce el numero de bits en las demas para minimizar la perdida de calidad. El repositorio no incluye model card, licencia, idiomas ni resultados de evaluacion, por lo que todos los datos tecnicos que no se derivan del nombre o del tamano del repo deben considerarse no disponibles.

La relevancia de este repositorio es practica: ofrece pesos en formato GGUF listos para su uso con llama.cpp, Ollama o LM Studio en hardware de consumo, algo especialmente interesante en un modelo MoE de 35B con solo 3B activos, que en inferencia se comporta en coste computacional como un modelo mucho mas pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivada del nombre Qwen4-35B-A3B; no confirmada en la model card) |
| Parametros totales | 35.000 millones (derivado del nombre) |
| Parametros activos | 3.000 millones (derivado del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; variante UD-PLUS (Unsloth Dynamic, segun el nombre) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repositorio | 16,9 GB |
| Fecha de creacion | 2026-12-18 |
| Fecha de ultima actualizacion | 2026-12-18 |
| Descargas | 0 |
| Likes | 1 |

## Arquitectura y entrenamiento

La informacion disponible no incluye model card ni detalles del proceso de entrenamiento. Por la nomenclatura del repositorio, se trata de una cuantizacion GGUF de un modelo Qwen4 de 35B con arquitectura Mixture of Experts y 3B de parametros activos, presumiblemente basada en transformers con enrutamiento de expertos por capa.

El esquema UD-PLUS corresponde a la metodologia de cuantizacion dinamica de Unsloth, que combina distintos niveles de bits por tensor (por ejemplo, Q4_K_M, Q5_K_M o Q6_K en capas sensibles como las de atencion y los embeddings) para conservar calidad con un tamano de archivo reducido. El repositorio ocupa 16,9 GB, lo que es coherente con cuantizaciones de 4 a 5 bits para un modelo de 35B. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto en un modelo MoE de 35B con 3B activos; las capacidades concretas (razonamiento, codigo, matematicas) no estan documentadas en el repositorio.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre capacidades de agente o razonamiento multi-paso.
- No hay informacion sobre idiomas soportados.
- No hay informacion sobre modo thinking, vision, audio u otras capacidades especiales.
- Al estar en formato GGUF, es compatible con los motores de inferencia que soportan este formato (llama.cpp, Ollama, LM Studio, entre otros).

## Casos de uso

- Inferencia local en GPU de consumo: al ser una cuantizacion GGUF de un MoE con 3B activos, permite ejecutar el modelo en tarjetas como RTX 4090 o incluso en configuraciones con menos VRAM usando offload parcial a CPU en llama.cpp.
- Prototipado rapido con Ollama: el archivo GGUF se puede importar directamente en Ollama para crear un Modelfile y lanzar un servidor local compatible con la API de OpenAI, util para pruebas de concepto sin infraestructura en la nube.
- Evaluacion comparativa de cuantizaciones: el sufijo UD-PLUS permite comparar la calidad de esta cuantizacion frente a otras variantes (Q4_K_M, Q5_K_M, Q8_0) del mismo modelo base, midiendo perplejidad y tareas de generacion.
- Despliegue en estaciones de trabajo sin GPU dedicada: con 3B activos y cuantizacion de 4-5 bits, el modelo puede ejecutarse en CPU con llama.cpp a velocidades utilizables para tareas de generacion de texto no interactivas.
- Generacion de texto offline y privacidad: al ejecutarse en local, es adecuado para escenarios donde no se pueden enviar datos a APIs externas, como procesamiento de documentos internos o analisis de texto confidencial.
- Integracion en pipelines de desarrollo con LM Studio o llama.cpp server: se puede exponer un endpoint HTTP local para tareas de resumen, extraccion de informacion o generacion de borradores en herramientas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,9 GB, por lo que la cuantizacion UD-PLUS requiere aproximadamente 17 GB de memoria para los pesos; con la cache KV y overhead de contexto, se recomienda un minimo de 20-24 GB de VRAM para ejecucion completa en GPU.
- GPU recomendadas para ejecucion completa en GPU: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) con margen ajustado; en tarjetas de 16 GB seria necesario offload parcial a CPU o usar cuantizaciones mas agresivas (no presentes en este repo).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier motor compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que no son opciones directas para este repositorio.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF | 35B (derivado) | 3B (derivado) | no disponible | no disponible | GGUF | Repo HF, 0 descargas |
| Modelo base Qwen4-35B-A3B | 35B (derivado) | 3B (derivado) | no disponible | no disponible | no disponible | No confirmado en la informacion |
| Otras cuantizaciones GGUF del mismo modelo base | 35B (derivado) | 3B (derivado) | no disponible | no disponible | GGUF | No disponibles en la informacion |

No hay datos suficientes en la informacion proporcionada para comparar con alternativas concretas de otros autores o familias.

## Limitaciones y advertencias

- El repositorio no incluye model card, por lo que se desconocen sesgos, idiomas soportados y comportamiento en dominios especificos.
- La licencia no esta declarada en la informacion disponible; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B y los terminos de la cuantizacion.
- El repositorio tiene 0 descargas y 1 like, lo que indica que no ha sido validado por la comunidad; no hay evidencia de calidad de la cuantizacion UD-PLUS en este caso concreto.
- Al ser una cuantizacion de 4-5 bits (16,9 GB para 35B), es esperable cierta perdida de calidad frente a los pesos originales en precision completa, especialmente en tareas de razonamiento y codigo; no hay mediciones publicadas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- El sufijo "UD-PLUS" no esta documentado en el repositorio; la interpretacion como Unsloth Dynamic es una inferencia basada en la nomenclatura y debe verificarse.
- La fecha de creacion (diciembre de 2026) y la ausencia de metadatos sugieren un repositorio reciente y poco revisado; conviene validar la integridad de los archivos GGUF antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
