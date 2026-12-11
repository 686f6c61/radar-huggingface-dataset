# aiguancezhan/Agnes-2.5-Pro-Theta-NVFP4-DQ8-Basalt

## Resumen

Agnes-2.5-Pro-Theta-NVFP4-DQ8-Basalt es un empaquetado cuantizado del modelo Agnes-2.5-Pro-Theta, desarrollado originalmente por Agnes AI, publicado por el usuario aiguancezhan. Se distribuye en el formato Basalt v2, un contenedor de un solo archivo disenado para el motor de inferencia Basalt, e incorpora la torre de vision original dentro del propio archivo aunque el motor todavia no puede utilizarla. La cuantizacion combina NVFP4 para los expertos enrutados y Q8_0 para las proyecciones densas, partiendo de los pesos BF16 oficiales sin edicion de pesos.

El modelo esta pensado para generacion de texto de contexto largo: soporta hasta 1.048.576 tokens mediante YaRN x4 sobre una ventana original de 262.144 tokens. La arquitectura subyacente se corresponde con la familia `qwen4exp` segun las etiquetas del autor, con un disenador MTP (multi-token prediction) empaquetado en el mismo archivo para decodificacion especulativa. El pack ocupa 123,26 GiB e incluye tokenizer, tablas PLE/n-gram en Q8_0 y la mencionada torre de vision.

Su relevancia actual es doble: por un lado demuestra que es posible servir un modelo de gran tamano con contexto de un millon de tokens en hardware de consumo (RTX 5090 + RTX 5060 Ti) con decodificacion por encima de 200 tok/s en prosa; por otro, documenta una peticion abierta al autor del motor Basalt para que anada soporte de lectura de las secciones `vision/agnes.*`, ya presentes en el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `qwen4exp` (segun etiquetas del autor); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se confirma si es MoE; la presencia de "expertos enrutados" sugiere arquitectura MoE, pero el numero no se especifica) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 tokens con YaRN x4 (`yarn-orig-ctx=262144`) |
| Tipos de cuantizacion | Expertos enrutados: NVFP4 (E2M1 + escalas de grupo UE4M3 + escala tensorial FP32); proyecciones densas: Q8_0; tabla PLE/n-gram: Q8_0 |
| Idiomas soportados | Chino (`zh`) e ingles (`en`) |
| Licencia | Apache-2.0 (sujeta tambien a la licencia del modelo original) |
| Formato de pesos | Basalt v2, archivo unico `.basalt` (123,26 GiB) |
| Modelo base | Agnes-AI/Agnes-2.5-Pro-Theta (BF16) |
| Version de motor | Basalt v0.7.1 (`5ec03643`), build con `BASALT_MODELS=qwen4exp` |
| Vision | Torre incluida en el pack (333 tensores BF16, 0,84 GiB) pero no usable aun por el motor |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del autor: familia `qwen4exp`, presencia de expertos enrutados (lo que implica un diseno tipo mixture-of-experts), proyecciones densas y una tabla PLE/n-gram. El pack incluye un disenador MTP (multi-token prediction) con plantilla de arquitectura coincidente, empaquetado en el mismo archivo, que el motor emplea para decodificacion especulativa (`spec 6` y `spec 8`, con hasta 7 borradores MTP). Tambien incorpora la torre de vision original del modelo base, con 333 tensores BF16 bajo los nombres `core.vision_engine.*`, junto con su configuracion de percepcion y lista de preprocesado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantizacion se realizo exclusivamente sobre los pesos BF16 oficiales, sin edicion de pesos, y la tabla PLE/n-gram se tomo directamente del BF16 en lugar de pasar por un ciclo NVFP4, lo que segun el autor produce mejor calidad. El motor Basalt aplica KV cache en int8 en las pruebas reportadas.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento de contexto largo: recuperacion fiable de agujas en prompts de hasta 875K-990K tokens (16/16 sondas recuperadas en dos ejecuciones).
- Decodificacion especulativa mediante disenador MTP integrado en el pack.
- Soporte de `reasoning_effort` configurable (valores observados: `none`, `xhigh`), lo que sugiere modos de razonamiento ajustables.
- Capacidad multimodal de vision potencial: la torre esta presente en el archivo, pero el motor Basalt actual solo lee `vision/mmproj` y no las secciones `vision/agnes.*`, por lo que la entrada de imagenes no esta aceptada todavia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1M de tokens de contexto y una recuperacion de agujas de 16/16 en prompts de casi un millon de tokens, el modelo puede ingerir bases de codigo completas o manuales tecnicos y responder preguntas sobre puntos concretos sin trocear el material.
- Resumen y extraccion sobre corpus legales o normativos: la ventana de 1M tokens permite procesar expedientes completos en una sola pasada, manteniendo coherencia entre secciones distantes del documento.
- Asistentes de investigacion con memoria larga: el modelo puede mantener el hilo de conversaciones multi-turno muy extensas sin perder referencias anteriores, adecuado para revision de literatura o analisis de articulos cientificos.
- Generacion de prosa larga y redaccion tecnica: con 212 tok/s en decodificacion de prosa de 3000 tokens en el hardware de referencia, es viable para generar borradores extensos en tiempos interactivos.
- Despliegue en hardware de consumo: al correr en una RTX 5090 (24 GB) + RTX 5060 Ti (16 GB) con 189 GB de RAM, sirve para prototipado y entornos de desarrollo donde no hay acceso a GPUs de centro de datos.
- Procesamiento por lotes de documentos en chino e ingles: su soporte bilingue y su contexto largo lo hacen util para clasificacion, traduccion asistida o extraccion de datos en pipelines que manejan documentos de gran extension.
- Evaluacion comparativa de motores de inferencia: el pack esta disenado explicitamente como banco de pruebas para medir prefill, decodificacion y recuperacion en contexto largo frente a otros packs del mismo motor.

## Benchmarks y rendimiento

Los datos siguientes provienen del autor y comparan este pack con el pack oficial Basalt DQ8 sobre el mismo motor (v0.7.1), mismo hardware (RTX 5090 D v2 24 GB + RTX 5060 Ti 16 GB, 189 GB RAM, Ryzen 9 9950X), KV int8 y contexto de 1M con YaRN x4. No son resultados de benchmarks academicos (MMLU, HumanEval, GSM8K); no se han publicado resultados de esos benchmarks en la informacion disponible.

| Prueba | Este pack | Pack oficial Basalt DQ8 |
|---|---|---|
| Aguja en 1M, 16 sondas | 16/16, 16/16 (ambas ejecuciones completas) | 15/16, 16/16 |
| Prefill 1M (tok/s) | 5763 (5468 / 5696 / 5763) | 5269,5 / 5698,6 |
| Decodificacion profunda 1M (tok/s) | 116,6 (96,7 / 116,6) | 78,3 / 82,8 |
| Prosa de 3000 tokens (tok/s) | 212,16 (193,76 / 223,37 / 219,36); pico del motor 226,5 | 191,8 (vision off); 187,34 (vision en RAM); 166,36 (vision en GPU) |
| Lectura corta max/min/media (tok/s) | 413,6 / 263,8 / 344,9 | 232,2 / 167,28 / 202,26 |
| Decodificacion continua 32K (tok/s) | 306,0 | 271,0 |
| Swap de pagefile | 0 MB | 0 MB |

Advertencias del propio autor: la fila de 32K es una tarea de conteo y no es comparable con decodificacion de prosa; las filas de lectura corta y 32K provienen de sesiones distintas (2026-12-07 con `spec 6` y `reasoning-effort xhigh` para este pack; 2026-12-08 con `spec 8`, `reasoning-effort none` y `expert-cache 4680` para el oficial), por lo que deben tratarse como referencias de cada pack y no como una comparacion A/B estricta. Las filas de aguja difieren en `expert-cache` y `spec`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desagregada; el pack completo ocupa 123,26 GiB y en las pruebas se sirvio en una configuracion de 24 GB + 16 GB de VRAM mas 189 GB de RAM del sistema, con 0 MB de swap.
- GPUs empleadas en la medicion: RTX 5090 D v2 (24 GB) + RTX 5060 Ti (16 GB).
- Cabe en GPU de consumo: si, en configuracion multi-GPU con apoyo de RAM del sistema; no cabe en una unica GPU de consumo.
- Opciones de despliegue: motor Basalt v0.7.1 o superior, compilado con `BASALT_MODELS=qwen4exp`, mediante `basalt serve --config basalt-config.json --python python.exe`.
- Latencia y throughput estimados: prefill de 1M a 5763 tok/s, decodificacion profunda en 1M a 116,6 tok/s, prosa a 212,16 tok/s, lectura corta con media de 344,9 tok/s y decodificacion continua 32K a 306,0 tok/s (hardware de referencia).
- Configuracion de decodificacion especulativa: `spec 6` y `spec 8` (MTP con hasta 7 borradores); cache de expertos (`expert-cache`) entre 4680 y 4900 segun la prueba.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Vision | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Este pack (Agnes-2.5-Pro-Theta NVFP4-DQ8) | Basalt v2, 123,26 GiB | 1M con YaRN x4 | Incluida pero no usable por el motor | Apache-2.0 | Prosa 212,16 tok/s; prefill 1M 5763 tok/s |
| Pack oficial Basalt DQ8 de Agnes-2.5-Pro-Theta | Basalt DQ8 | 1M con YaRN x4 | Funcional (off / RAM / GPU) | Apache-2.0 | Prosa 191,8 tok/s (vision off); 166,36 tok/s con vision en GPU |
| Qwen3.8-Flash-Next-Basalt (pack oficial `jesdga/Qwen3.8-Flash-Next-Basalt`) | Basalt, NVFP4-DQ8 | no disponible | Funcional en el mismo motor | no disponible | no disponible |

No se dispone de datos de benchmarks academicos ni de comparaciones con modelos de otros formatos (GGUF, safetensors) en la informacion proporcionada.

## Limitaciones y advertencias

- La vision no esta operativa: el motor Basalt solo lee `vision/mmproj` y no las secciones `vision/agnes.*`, por lo que la entrada de imagenes esta deshabilitada y `vision` debe permanecer en `off`.
- Idiomas limitados a chino e ingles; no se declara soporte de castellano ni de otras lenguas.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- El pack depende de un motor concreto (Basalt v0.7.1 con build `qwen4exp`); no es portable a vLLM, llama.cpp, Ollama o TGI sin conversion.
- El rendimiento medido corresponde a un hardware especifico (RTX 5090 + RTX 5060 Ti, 189 GB de RAM); en configuraciones con menos RAM del sistema el rendimiento puede degradarse notablemente.
- Algunas cifras comparativas provienen de sesiones distintas y con configuraciones de `spec` y `reasoning-effort` diferentes, segun advierte el propio autor.
- La licencia Apache-2.0 del pack esta sujeta tambien a la licencia del modelo original y a la legislacion local; conviene revisar la licencia del checkpoint base antes de uso comercial.
- El repositorio tiene muy poca traccion (48 descargas, 1 like) y fue creado en diciembre de 2026; no hay validacion independiente de los resultados reportados.
- El uso de NVFP4 en expertos enrutados y Q8_0 en proyecciones densas puede introducir perdida de calidad frente al BF16 original; no se aportan metricas de degradacion.

## Enlaces

- Hugging Face: https://huggingface.co/aiguancezhan/Agnes-2.5-Pro-Theta-NVFP4-DQ8-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-2.5-Pro-Theta
- Pack oficial de referencia citado por el autor: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Registro completo de benchmarks: archivo `BENCHMARK.md` dentro del repositorio del pack
- Configuracion de despliegue: archivo `basalt-config.json` dentro del repositorio del pack
