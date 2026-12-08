# BobClawblaw/Ergo-EXL3-2.5bpw-dense5bpw-mul1

## Resumen

Ergo-EXL3-2.5bpw-dense5bpw-mul1 es una cuantizacion EXL3 calibrada con Hessiano del modelo Amazon-FMR/Ergo-bf16, un transformer MoE de aproximadamente 1,1 billones de parametros totales con 55.000 millones activos por token, 64 capas y 256 expertos enrutados mas un experto compartido. La publica BobClawblaw con licencia Apache 2.0 y esta disenada especificamente para ejecutarse en un unico Mac Studio con Apple M5 Ultra de 512 GB de memoria unificada.

El objetivo de la cuantizacion es reducir los 1,1T de parametros a un peso manejable en memoria unificada de Apple Silicon: los expertos enrutados se cuantizan a 2,5 bits por peso con codebook EXL3 mul1, las proyecciones densas a 5,0 bpw y el lm_head y los embeddings se mantienen en BF16. El resultado son 340 GiB repartidos en 65 shards, con swap cero declarado a contexto de 2x512K, cache de prompt de 16 GiB y decodificacion especulativa mediante Ergo-dspark.

Es relevante para quienes quieren probar modelos de escala frontier en hardware de consumo profesional (Mac Studio) sin infraestructura de GPU de centro de datos, a costa de una perdida de calidad medida y documentada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se dispone de informacion sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (64 capas, 256 expertos enrutados + 1 experto compartido) |
| Parametros totales | 179.908.067.072 (segun safetensors); la model card declara 1,1T totales |
| Parametros activos | 55B (declarado en la model card) |
| Longitud de contexto | 2x512K declarado en el harness de referencia (no confirmado como limite oficial del modelo base) |
| Tipos de cuantizacion | EXL3 mul1: 2,5 bpw en expertos enrutados, 5,0 bpw en proyecciones densas, BF16 en lm_head y embeddings (con opcion Q8/64 o Q4/64 en lm_head al cargar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (65 shards, 364,4 GB de repo) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados por capa y un experto compartido, con 1,1 billones de parametros totales y 55.000 millones activos por token. Esta ficha describe la version cuantizada, no el modelo original; no se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion: EXL3 con calibracion por Hessiano y codebook mul1, aplicado de forma diferenciada segun el componente (2,5 bpw para los expertos enrutados, 5,0 bpw para las proyecciones densas y BF16 para embeddings y lm_head). El autor documenta una puerta de calidad sobre 65.472 tokens disjuntos con calculo exacto en FP64 sobre un vocabulario de 262.144 entradas, y menciona el uso de decodificacion especulativa con Amazon-FMR/Ergo-dspark a traves del motor TensorFold (rama ergo-metal-showcase) para Apple Silicon.

## Capacidades

- Generacion de texto y razonamiento: la model card reporta 10/10 en una puerta de logica de 10 preguntas con modo thinking activado.
- Modo thinking: el modelo usa etiquetas think; el autor declara 0 fugas de dichas etiquetas en la prueba de logica.
- Soporte de herramientas y function calling: se reporta paridad 5/5 en pruebas de tools frente al BF16 de referencia.
- Salidas estructuradas: paridad 18/18 en pruebas de formato estructurado.
- Decodificacion especulativa: paridad 4/4 exacta con Ergo-dspark.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local de gran escala en Apple Silicon: el modelo esta dimensionado para caber en un Mac Studio con M5 Ultra de 512 GB (340 GiB en 65 shards), lo que permite ejecutar un MoE de 1,1T en un equipo de sobremesa sin GPU de centro de datos.
- Procesamiento de documentos largos: con el contexto declarado de 2x512K y cache de prompt de 16 GiB, es adecuado para analisis de repositorios completos, expedientes o libros tecnicos en una sola sesion.
- Agentes con tool calling: la paridad 5/5 en pruebas de herramientas permite integrarlo en flujos de agente que consultan APIs o ejecutan funciones, siempre validando el comportamiento en el caso concreto.
- Generacion de salidas estructuradas: la paridad 18/18 en formato estructurado lo hace util para extraccion de datos a JSON o esquemas fijos en pipelines de ingestion.
- Razonamiento multi-paso con modo thinking: la puerta de logica 10/10 sugiere uso en tareas de analisis y resolucion de problemas donde se requiere cadena de razonamiento explicita.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia practica para investigadores que comparan EXL3 mul1 a 2,5 bpw frente a BF16, con metricas de divergencia KL y perplejidad publicadas.
- Prototipado de asistentes de codigo y analisis tecnico en local: util para equipos que quieren experimentar con un modelo de escala frontier sin depender de la nube, aceptando la perdida de calidad documentada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (puerta de calidad sobre 65.472 tokens disjuntos, calculo exacto en FP64 con vocabulario de 262.144 entradas):

| Metrica | Valor |
|---|---|
| Divergencia KL frente a BF16 de referencia | 0,03019 |
| Acuerdo top-1 | 93,25% |
| Acuerdo top-5 | 99,80% |
| Perplejidad (BF16 de referencia: 5,5435) | 5,6338 (+1,63%) |
| Puerta de logica de 10 preguntas (thinking activado) | 10/10 (100%), 0 truncados, 0 fugas de etiquetas think |
| Paridad estructurado / herramientas / especulativa | 18/18 / 5/5 / 4/4 exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor declara 340 GiB en 65 shards para ejecucion en un unico Mac Studio con Apple M5 Ultra de 512 GB de memoria unificada, con 0,00M de swap a contexto 2x512K, cache de prompt de 16 GiB y decodificacion especulativa Ergo-dspark.
- GPU recomendadas: el unico hardware documentado es Apple Silicon (M5 Ultra, 512 GB). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs consumer convencionales por el tamano del repositorio (364,4 GB) y los 340 GiB en memoria; requiere memoria unificada de gran capacidad.
- Despliegue: motor TensorFold (rama ergo-metal-showcase) con el CLI del repositorio ergo-exl3-2p5bpw-m5-ultra. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ergo-EXL3-2.5bpw-dense5bpw-mul1 (esta ficha) | 1,1T totales / 55B activos (declarado) | 2x512K declarado en harness | EXL3 2,5 bpw expertos / 5,0 bpw densas | Apache 2.0 | Mac Studio M5 Ultra 512 GB |
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos (declarado) | no disponible | BF16 | no disponible | no disponible |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | no disponible | no disponible | decodificacion especulativa |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: perplejidad +1,63% y acuerdo top-1 del 93,25% frente al BF16 de referencia; tareas sensibles a pequenas divergencias pueden degradarse.
- El dato de parametros de safetensors (179.908.067.072) no coincide con el "1,1T" declarado en la model card; conviene verificar el conteo real antes de planificar el despliegue.
- Dependencia de un ecosistema propietario: el motor TensorFold y el CLI son repositorios del mismo autor, sin soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Requiere hardware muy especifico (Mac Studio M5 Ultra de 512 GB); no es desplegable en GPUs convencionales.
- El contexto de 2x512K aparece en el harness de referencia, no como especificacion oficial del modelo base; no debe asumirse como limite garantizado.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni comportamiento multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias habituales de los modelos generativos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus componentes deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes: sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Ergo-EXL3-2.5bpw-dense5bpw-mul1
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo de decodificacion especulativa: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Repositorio de receta y CLI: https://github.com/BobClawblaw/ergo-exl3-2p5bpw-m5-ultra
- Motor TensorFold: https://github.com/BobClawblaw/TensorFold
- Dossier Logic Run: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2p5bpw-m5-ultra/20261208-130554-logic/
- Dossier Speed Run: https://bobclawblaw.github.io/recipe-harness/target/ergo-exl3-2p5bpw-m5-ultra/20261208-131437-speed/
- Puerta de logica de 10 preguntas: https://bobclawblaw.github.io/recipe-harness/logic/ergo-exl3-2p5bpw-m5-ultra/
