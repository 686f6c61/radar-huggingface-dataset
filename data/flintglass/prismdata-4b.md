# flintglass/PrismData-4B

## Resumen

PrismData-4B es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en la generacion y validacion de expresiones en ocho lenguajes de consulta, seleccion y esquema de datos: SQL para DuckDB (OLAP), jq, expresiones regulares de Python, JSON Schema Draft 2020-12, XPath 1.0, JMESPath, selectores CSS3 y GraphQL. El adaptador se ha entrenado sobre 12.000 tareas con verificacion por ejecucion real contra motores deterministas, lo que permite medir la correccion del resultado y no solo su parecido textual.

El modelo resuelve un problema concreto: los LLM generalistas fallan con frecuencia al generar consultas o expresiones sintacticamente validas pero semanticamente incorrectas cuando se enfrentan a esquemas y payloads complejos. PrismData-4B eleva la tasa de exito de ejecucion (pass@1) en esos ocho dominios del 22,44 % al 59,50 % de media, con mejoras de hasta 80 puntos porcentuales en JMESPath, y reduce la longitud media de salida un 31,6 %.

Su relevancia practica radica en que es un adaptador pequeno (repo de 0,3 GB) sobre una base de 4B de parametros, con licencia Apache-2.0, pensado para despliegue local en pipelines de datos, herramientas de validacion y agentes que necesitan generar consultas correctas sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo PEFT; existe version GGUF en flintglass/PrismData-4B-GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repo hermano |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | peft |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4B de parametros. No se introduce una arquitectura nueva: el adaptador modifica los pesos del modelo base para especializarlo en tareas de generacion de consultas y expresiones. El entrenamiento se realizo sobre 12.000 tareas con verificacion por ejecucion, distribuidas en ocho corpus propios de flintglass (PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus).

Los datos se sintetizaron con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y cada ejemplo se valido ejecutandolo contra el motor correspondiente (DuckDB, jq, re de Python, jsonschema Draft 2020-12, lxml, jmespath y graphql-core). La seleccion de checkpoint se hizo sobre un split de validacion separado, dejando el hard_test sin tocar durante el entrenamiento. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion posteriores, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de SQL OLAP para DuckDB, con consultas verificadas por ejecucion contra bases de datos duales.
- Generacion de expresiones jq para transformacion de payloads JSON.
- Generacion de expresiones regulares de Python seguras frente a ReDoS, evaluadas con 12 casos por tarea.
- Generacion y validacion de esquemas JSON Schema Draft 2020-12 sobre 12 payloads por tarea.
- Generacion de expresiones XPath 1.0 sobre arboles DOM evaluados con lxml.
- Generacion de expresiones JMESPath sobre payloads JSON.
- Generacion de selectores CSS3 sobre DOM.
- Generacion de consultas GraphQL evaluadas con graphql-core.
- Salidas mas concisas que el modelo base: reduccion del 31,6 % en longitud media de salida.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Generacion de consultas analiticas en DuckDB: el modelo produce SQL OLAP verificado por ejecucion, adecuado para asistentes que traducen preguntas de negocio a consultas sobre tablas y vistas de un almacen de datos local.
- Transformacion de JSON en pipelines ETL: genera expresiones jq que se ejecutan contra payloads reales, util para normalizar respuestas de APIs o ficheros de configuracion antes de cargarlos en un sistema destino.
- Validacion de datos de entrada con JSON Schema: produce esquemas Draft 2020-12 que se comprueban contra conjuntos de payloads, util en gateways de API y validadores de formularios.
- Extraccion de datos de documentos XML/HTML: genera XPath 1.0 y selectores CSS3 evaluados contra DOM reales, aplicable a scrapers y extractores de contenido estructurado.
- Filtrado y proyeccion de respuestas JSON: genera expresiones JMESPath para consultar respuestas de servicios cloud o ficheros de configuracion, con una mejora de 80 puntos porcentuales frente al modelo base en este dominio.
- Construccion de consultas GraphQL: genera queries y mutations evaluadas contra esquemas graphql-core, util en herramientas de desarrollo y clientes GraphQL que asisten al programador.
- Saneamiento de entradas con expresiones regulares: genera regex de Python seguras frente a ReDoS para validacion de campos en formularios y APIs, con verificacion sobre casos de prueba.
- Asistente local de desarrollo de datos: al ser un adaptador pequeno sobre una base de 4B con licencia Apache-2.0, puede desplegarse en estaciones de trabajo para autocompletar consultas y expresiones sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre hard_test con n=1.600 tareas (200 por dominio), evaluacion 1-shot a temperature=0,0 y verificacion por ejecucion real contra los motores correspondientes.

| Dominio y motor de ejecucion (n=200 cada uno) | Base Qwen/Qwen3.5-4B | PrismData-4B | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP DuckDB) | 15,00 % | 33,00 % | +18,00 pts |
| PrismJQ (ejecucion jq sobre 3 payloads) | 12,50 % | 45,50 % | +33,00 pts |
| PrismRegex (regex Python segura frente a ReDoS, 12 casos) | 34,00 % | 46,00 % | +12,00 pts |
| PrismJSONSchema (Draft 2020-12 sobre 12 payloads) | 23,00 % | 58,50 % | +35,50 pts |
| PrismXPath (XPath 1.0 sobre 3 DOM con lxml) | 15,00 % | 56,50 % | +41,50 pts |
| PrismJMESPath (JMESPath sobre 3 payloads) | 0,00 % | 80,00 % | +80,00 pts |
| PrismCSS (CSS3 Selectors sobre 3 DOM) | 35,00 % | 72,50 % | +37,50 pts |
| PrismGraphQL (graphql-core sobre 3 datasets) | 45,00 % | 84,00 % | +39,00 pts |
| Media macro de los 8 dominios (n=1.600) | 22,44 % | 59,50 % | +37,06 pts |

Longitud media de salida: 180,1 tokens en el modelo base frente a 123,2 tokens en PrismData-4B (-31,6 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre Qwen/Qwen3.5-4B en bfloat16, el modelo completo ocupa aproximadamente 8 GB de VRAM; con cuantizacion de 4 bits en la version GGUF se reduce a unos 2,5-3 GB. No se han publicado cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100, H100). Para la version GGUF cuantizada a 4 bits cabe en GPUs consumer con 4-6 GB.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para bfloat16, y en tarjetas con 4-6 GB usando cuantizacion GGUF.
- Opciones de despliegue: Transformers con PEFT (cargando el adaptador sobre Qwen/Qwen3.5-4B), llama.cpp, Ollama y LM Studio mediante el repo flintglass/PrismData-4B-GGUF. No se documenta soporte explicito de vLLM o TGI para el adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismData-4B | 4B (base) + adaptador LoRA | no disponible | 59,50 % macro pass@1 en 8 dominios | Apache-2.0 | PEFT y GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | 22,44 % macro pass@1 en los mismos 8 dominios | Apache-2.0 | Hugging Face |
| Modelos frontier zero-shot (n=500) | no disponible | no disponible | columnas de referencia no publicadas en la ficha | no disponible | no disponible |

La comparativa directa mas relevante es contra el propio modelo base: el adaptador mejora la tasa de ejecucion correcta en los ocho dominios evaluados, con ganancias que van de +12,00 puntos en regex a +80,00 puntos en JMESPath. No se dispone de comparaciones publicadas con otros modelos especializados en generacion de consultas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: aunque las tareas se verifican por ejecucion, el modelo puede generar consultas sintacticamente validas pero semanticamente incorrectas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto: la longitud de contexto del modelo base no se detalla en la ficha; el adaptador se evalua con prompts 1-shot y max_new_tokens acotado.
- Limitaciones de idioma: el modelo esta etiquetado unicamente para ingles (en); no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y sin garantias; el modelo base Qwen/Qwen3.5-4B tambien es Apache-2.0.
- Caveat de distribucion sintetica: los splits hard_test usan dominios empresariales disjuntos y fixtures ocultos, pero comparten el estilo de prompt de los corpus Flintglass; cargas empresariales fuera de distribucion con dialectos idiosincrasicos deben validarse con conjuntos de prueba propios.
- Dependencia del modelo base: el adaptador PEFT requiere cargar Qwen/Qwen3.5-4B junto con los pesos LoRA; no es un modelo autonomo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y se creo en diciembre de 2026; se trata de un modelo muy reciente sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismData-4B
- Version GGUF: https://huggingface.co/flintglass/PrismData-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Playground interactivo: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
