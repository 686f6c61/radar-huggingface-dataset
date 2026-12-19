# mondk/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edicion cuantizada en formato GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario mondk y generada por el equipo de AtomicChat. Se trata de una build experimental en la que se ha eliminado la direccion de rechazo (refusal direction) mediante una edicion de tipo abliteration, de modo que el modelo responde sin las negativas tipicas del modelo base. El pipeline declarado es image-text-to-text, por lo que conserva capacidad de vision al emparejarse con el proyector multimodal incluido.

El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y se distribuye en un repositorio de 195,8 GB con 14 cuantizaciones GGUF distintas, desde Q8_0 (29,61 GB) hasta IQ2_XXS (7,96 GB), mas un adaptador LoRA de rango 1 y dos variantes de proyector de vision (BF16 y F16, 3,85 GB). La licencia declarada es Apache-2.0.

La relevancia de esta ficha es practica: permite ejecutar localmente un modelo de casi 28B con vision en GPUs de consumo mediante llama.cpp, con datos de fidelidad frente al BF16 original (top-1 agreement y divergencia KL) y de throughput por cuantizacion. No se han publicado datos sobre arquitectura interna, contexto, idiomas ni benchmarks de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles internos no publicados) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS; LoRA rango 1; proyector de vision BF16 y F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp); LoRA en GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. El pipeline declarado (image-text-to-text) y la existencia de un proyector multimodal (mmproj) confirman que el modelo acepta imagenes ademas de texto, pero no se detalla el codificador visual ni el esquema de fusion.

Respecto al proceso de cuantizacion, la model card indica que las cuantizaciones de baja precision (archivos IQ y Q2_K) emplean la misma importance matrix (imatrix) que la release estandar de AtomicChat. La edicion de abliteration se aplica como un ajuste de rango 1 sobre la direccion de rechazo, integrado en cada archivo cuantizado, y se ofrece ademas un adaptador LoRA de rango 1 para aplicar el mismo efecto sobre los GGUF estandar. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat (tag conversational).
- Procesamiento de imagenes junto con texto (image-text-to-text) mediante el proyector multimodal BF16 o F16.
- Respuestas sin rechazo por contenido, al haberse eliminado la direccion de rechazo del modelo base.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Ejecucion local en llama.cpp y en la aplicacion Atomic Chat.
- No hay informacion disponible sobre tool calling, function calling, uso de agentes, modo de razonamiento (thinking), capacidades de audio, soporte multilingue ni rendimiento en codigo o matematicas.

## Casos de uso

- Asistentes conversacionales locales sin filtros de negativa: el modelo permite gestionar dialogos multi-turno en los que el modelo base rechazaria peticiones por politicas de seguridad, util en entornos de investigacion sobre seguridad y alineacion.
- Analisis de imagenes en local: combinando un archivo GGUF con el proyector mmproj BF16 (3,85 GB) se pueden describir imagenes, extraer texto o responder preguntas visuales sin enviar datos a la nube.
- Prototipado de aplicaciones de vision por computador asistida por lenguaje: el pipeline image-text-to-text permite construir demos de captioning o VQA sobre GPU de consumo usando Q4_K_M (16,94 GB) o IQ4_XS (15,22 GB).
- Evaluacion de abliteration en investigacion: el adaptador LoRA de rango 1 y las metricas de fidelidad (top-1 agreement, KL) permiten comparar el comportamiento del modelo con y sin la edicion de rechazo sobre el mismo checkpoint base.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: con IQ4_XS (15,22 GB) o Q3_K_M (13,68 GB) mas el proyector de vision cabe en una RTX 4090, con throughput medido de 110,1 y 98,9 tok/s de generacion respectivamente.
- Generacion de texto offline en entornos aislados: al ser GGUF y compatible con llama.cpp, el modelo funciona sin conexion en maquinas sin acceso a APIs externas, usando Q2_K (10,69 GB) o IQ2_M (9,85 GB) para equipos con menos VRAM.
- Comparacion de calidad por cuantizacion en pipelines de CI: las tablas de top-1 agreement y KL divergence permiten elegir el nivel de cuantizacion segun el presupuesto de memoria y la tolerancia a perdida de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente al BF16 original y de throughput en llama.cpp:

| GGUF | GB en disco | Top-1 agreement | KL divergence media | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 95,729% | 0,01688 | 3462,9 | 73,6 |
| Q6_K | 22,87 | 95,723% | 0,01803 | 2624,4 | 78,2 |
| Q5_K_M | 19,81 | 95,235% | 0,02120 | 2837,7 | 80,6 |
| Q4_K_M | 16,94 | 94,007% | 0,03309 | 2972,4 | 91,9 |
| IQ4_XS | 15,22 | 93,854% | 0,03200 | 3680,7 | 110,1 |
| Q3_K_M | 13,68 | 90,347% | 0,07693 | 2814,6 | 98,9 |
| IQ3_S | 12,52 | 91,624% | 0,06348 | 3145,2 | 80,1 |
| IQ3_XXS | 11,14 | 89,125% | 0,10139 | 3142,6 | 88,8 |
| Q2_K | 10,69 | 85,979% | 0,17437 | 2253,9 | 119,8 |
| IQ2_M | 9,85 | 85,630% | 0,18678 | 2594,7 | 89,6 |
| IQ2_S | 9,13 | 82,557% | 0,27486 | 2587,6 | 91,3 |
| IQ2_XS | 8,71 | 80,645% | 0,32867 | 2486,0 | 94,4 |
| IQ2_XXS | 7,96 | 75,574% | 0,50875 | 3281,9 | 102,4 |

Las metricas de fidelidad se calcularon frente al modelo BF16 original sobre un conjunto de evaluacion neutro de 16 fragmentos de 2.048 tokens. Los tamanos estan en GB decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8 y 10 GB con IQ2_XXS o IQ2_XS, 10-12 GB con Q2_K o IQ2_M, 13-16 GB con Q3_K_M o IQ4_XS, 17-20 GB con Q4_K_M o Q5_K_M, y 23-30 GB con Q6_K o Q8_0. El proyector de vision BF16 o F16 anade 3,85 GB si se procesan imagenes.
- GPU recomendadas: A100, H100 o cualquier GPU profesional con 40-80 GB para Q6_K, Q8_0 o contextos largos; RTX 4090 (24 GB) para Q4_K_M, IQ4_XS o Q3_K_M; GPUs de 12-16 GB para IQ3 o Q2.
- Cabe en consumer GPU: si, en RTX 4090, RTX 4080, RTX 3090 y, con cuantizaciones IQ2, en GPUs de 8-10 GB.
- Opciones de despliegue: llama.cpp (libreria declarada), aplicacion Atomic Chat, y cualquier runtime compatible con GGUF y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: segun la tabla anterior, la generacion va de 73,6 tok/s (Q8_0) a 119,8 tok/s (Q2_K) y el prompt de 2253,9 a 3680,7 tok/s. No se especifica la GPU usada para medir.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base mas alla de los parametros, por lo que la comparativa se limita a los metadatos disponibles. No hay informacion sobre modelos comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (este) | ~27,85B | no disponible | Apache-2.0 | GGUF | Cuantizaciones Q8_0 a IQ2_XXS, abliteration, vision |
| muse-glimmer-1.5-30b (base) | ~27,85B | no disponible | Apache-2.0 | no disponible | Modelo original sin edicion de rechazo |
| Muse-Glimmer-1.5-30B-GGUF (AtomicChat estandar) | ~27,85B | no disponible | Apache-2.0 | GGUF | Misma familia de cuantizaciones sin abliteration |

## Limitaciones y advertencias

- La edicion de abliteration elimina la direccion de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado; no es apta para despliegues de cara al publico sin moderacion adicional.
- Es una build experimental: la model card la etiqueta como "first experimental build" y no hay evaluaciones de seguridad ni de calidad publicadas.
- Riesgo de alucinacion: no se han publicado benchmarks de exactitud, por lo que no se puede cuantificar la fiabilidad de las respuestas.
- La cuantizacion degrada la fidelidad: por debajo de Q4_K_M el top-1 agreement cae por debajo del 94% y en IQ2_XXS baja al 75,574% con KL de 0,50875, lo que puede afectar tareas sensibles a precision.
- No hay informacion sobre idiomas soportados ni longitud de contexto; no se puede asumir cobertura multilingue ni ventanas largas.
- El modelo requiere el proyector mmproj (3,85 GB) para procesar imagenes; sin el, solo funciona como modelo de texto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base proviene de meta-models y no se detallan restricciones adicionales del autor original.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad ni soporte documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mondk/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release estandar de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X: https://x.com/atomic_chat_hq
- API de AIML: https://aimlapi.com/
