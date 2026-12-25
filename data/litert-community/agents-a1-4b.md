# litert-community/Agents-A1-4B

## Resumen

Agents-A1-4B es un modelo de lenguaje orientado a agentes desarrollado por InternScience y redistribuido por litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo (on-device). Se trata de una cuantización de `InternScience/Agents-A1-4B`, un modelo de 4B parametros construido sobre la arquitectura hibrida Qwen3.5-4B, con 24 capas GatedDeltaNet (atencion lineal con regla delta con compuerta) intercaladas con 8 capas de atencion completa con compuerta. Esta arquitectura mantiene el consumo de memoria casi constante respecto a la longitud de contexto, ya que solo las 8 capas de atencion mantienen KV cache.

La propuesta del modelo es ejecutar cargas agenticas (tool calling nativo en XML, razonamiento multi-paso y modo thinking) en hardware de borde: GPUs de Mac, Snapdragon Galaxy S26 o CPUs de ordenador y telefonos Android con 12 GB de memoria. La relevancia actual radica en que ofrece capacidades de agente con un coste de memoria bajo (2,75 GB en int4 mixto y 4,42 GB en int8) frente a alternativas de 7B o superiores que no caben en dispositivos de consumo.

Los ficheros publicados incluyen unicamente el decodificador de texto: la torre de vision del modelo base ha sido eliminada en esta conversion. El repositorio ocupa 33,1 GB e incluye pesos, tokenizer y metadatos de ejecucion, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer: 24 capas GatedDeltaNet (atencion lineal con regla delta con compuerta) + 8 capas de atencion completa con compuerta, sobre la arquitectura Qwen3.5-4B |
| Parametros totales | 4B (segun nomenclatura del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de KV cache de 4096 tokens en las 8 capas de atencion completa; el resto de capas mantiene estado de memoria casi constante |
| Tipos de cuantizacion | int8 dinamico (lineares y embedding; convoluciones, regla delta y 48 proyecciones de compuerta/decaimiento `in_proj_a`/`in_proj_b` en float) y int4 mixto (blockwise-32 min-max en lineares; int8 channelwise en embedding y lm_head; convoluciones y regla delta en float) |
| Idiomas soportados | No disponible de forma explicita; la model card menciona pruebas de tokenizacion en ingles, hindi, tailandes, tamil, arabe, chino, japones, coreano y emoji |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), requiere litert-lm >= 0.15 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura hibrida de Qwen3.5-4B: 24 capas GatedDeltaNet con regla delta con compuerta intercaladas con 8 capas de atencion completa con compuerta. Las capas de atencion lineal mantienen el estado de memoria casi plano con la longitud de contexto, mientras que solo las 8 capas de atencion completa conservan KV cache, con un presupuesto de 4096 tokens en esta conversion. El modelo base declara capacidades de agente y tool calling nativo en formato XML, ademas de modo thinking con etiquetas think.

No hay informacion en los datos proporcionados sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Esta conversion a LiteRT-LM incluye unicamente el decodificador de texto: la torre de vision del modelo base ha sido eliminada. Las dos variantes publicadas (int8 dinamico e int4 mixto) parten del mismo export en float y declaran activaciones en fp32. La version int8 fue recuantizada el 2026-10-13 para mantener en float las 48 proyecciones de decaimiento/compuerta de las capas GatedDeltaNet (`in_proj_a`/`in_proj_b`), corrigiendo un defecto que provocaba respuestas que se prolongaban hasta el limite de tokens en el backend CPU bajo decodificacion greedy. El 2026-10-16 se sustituyo la seccion del tokenizer en ambos ficheros por el `tokenizer.json` propio del repositorio base, con lo que se corrige la tokenizacion de idiomas con marcas combinantes (hindi, tailandes, tamil, arabe con harakat).

## Capacidades

- Generacion de texto con modo thinking (etiquetas think) activable o desactivable.
- Razonamiento multi-paso y cadenas de pensamiento con cierre controlado del bloque de pensamiento.
- Tool calling nativo en formato XML, orientado a flujos de agente.
- Ejecucion de tareas agenticas en dispositivo (edge) compatible con el runtime LiteRT-LM.
- Aritmetica basica y calculos sencillos (la model card reporta aciertos en multiplicaciones de dos cifras bajo decodificacion greedy en la variante int8 recuantizada).
- Tokenizacion multilingue: las pruebas de la model card cubren hindi, tailandes, tamil, arabe, chino, japones, coreano, emoji e ingles con resultados de segmentacion corregidos tras la actualizacion del tokenizer.
- Inferencia en CPU y GPU de dispositivo (Mac, Snapdragon Galaxy S26, Android con 12 GB de RAM).
- Sin capacidades de vision en esta conversion (torre de vision eliminada).

## Casos de uso

- Asistentes agenticos en movil: el modelo cabe en 2,75 GB (int4 mixto) o 4,42 GB (int8), lo que permite ejecutar un agente con tool calling en un Snapdragon Galaxy S26 o en un Android de 12 GB de RAM sin depender de la nube.
- Automatizacion de tareas en escritorio con GPU de Mac: la variante int4 mixto usa la GPU de un Mac para agentes locales que invocan herramientas (calendario, ficheros, APIs internas) con latencia aceptable y sin envio de datos a servidores externos.
- Razonamiento con modo thinking en entornos aislados: activando el bloque think, el modelo puede resolver problemas de varios pasos antes de responder, util en asistentes tecnicos offline.
- Chat multi-turno con presupuesto de contexto acotado: las 8 capas de atencion completa con 4096 tokens de KV cache y el estado casi constante de las capas GatedDeltaNet permiten conversaciones de varios turnos con consumo de memoria estable.
- Prototipado de agentes en CI o pipelines de pruebas: el modelo puede integrarse via LiteRT-LM para validar plantillas de tool calling en XML antes de desplegar en produccion.
- Traduccion y procesamiento de texto multilingue en dispositivo: la tokenizacion corregida para hindi, tailandes, tamil y arabe con harakat permite tareas basicas de procesamiento de texto en esos idiomas, aunque el idioma de entrenamiento no esta documentado.
- Educacion y tutoria offline: calculos aritmeticos y explicaciones paso a paso en un dispositivo sin conexion, con el modo thinking como apoyo pedagogico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta comprobaciones de calidad internas: 18 de 18 ejecuciones con respuesta correcta y cierre autonomo en seis preguntas de multiplicacion bajo decodificacion greedy en CPU de Mac M4 Max con la variante int8 recuantizada, frente a 4 de 18 cierres en la version anterior; y 3 de 3 cierres en el prompt aritmetico (17 x 23) con thinking desactivado. No hay cifras de MMLU, HumanEval, GSM8K ni comparativas estandar.

## Requisitos de hardware

- VRAM/RAM estimada: 2,75 GB para `Agents-A1-4B_mixed_int4.litertlm` (int4 mixto) y 4,42 GB para `Agents-A1-4B_int8.litertlm` (int8 dinamico), expresados en GB decimales.
- GPU recomendadas: GPU de Mac (probada en Mac M4 Max) y GPU de Snapdragon Galaxy S26 para la variante int4 mixto.
- Cabe en GPU de consumo: no hay datos de GPU de sobremesa (RTX 4090, etc.); si cabe en Android con 12 GB de RAM y en CPU de ordenador para la variante int8.
- Opciones de despliegue: runtime LiteRT-LM (`litert-lm` >= 0.15; comprobado en 0.15.0, 0.17.1, 0.18.0 y nightly 0.18.0.dev20260919).
- Latencia y throughput: no disponibles de forma cuantitativa. La model card menciona que las respuestas de ejemplo en GPU de Mac ocuparon 18-19 caracteres y que las ejecuciones se limitaron con un tope de 400 tokens; no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato on-device | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agents-A1-4B (LiteRT-LM, int4 mixto) | 4B | 4096 tokens de KV cache en 8 capas de atencion | `.litertlm` (2,75 GB) | Apache 2.0 | Hugging Face, litert-community |
| Agents-A1-4B (LiteRT-LM, int8) | 4B | 4096 tokens de KV cache en 8 capas de atencion | `.litertlm` (4,42 GB) | Apache 2.0 | Hugging Face, litert-community |
| InternScience/Agents-A1-4B (modelo base) | 4B | No disponible | pesos originales (no especificado) | Apache 2.0 | Hugging Face, InternScience |

No se dispone de datos de rendimiento de modelos comparables de terceros en la informacion proporcionada, por lo que no es posible establecer una comparativa de benchmarks.

## Limitaciones y advertencias

- La torre de vision ha sido eliminada: esta conversion no procesa imagenes; solo texto.
- La longitud de contexto efectiva depende de un presupuesto de 4096 tokens de KV cache en las 8 capas de atencion completa; no se documenta si el modelo base soporta contextos mayores.
- Riesgo de alucinacion no cuantificado; la model card no reporta datos de evaluacion en este aspecto.
- Sesgos conocidos no documentados.
- Idiomas soportados no declarados oficialmente; las pruebas de tokenizacion no equivalen a capacidad de comprension o generacion en esos idiomas.
- Defecto historico en la variante int8: entre el 2026-09-21 y el 2026-10-13, en backend CPU bajo decodificacion greedy, las respuestas podian prolongarse hasta el limite de tokens o el bloque think no cerrarse; corregido en la recuantizacion del 2026-10-13. Se recomienda usar la version con sha256 `53fb9740…` o posterior.
- Requiere `litert-lm` >= 0.15 por el enlace de buffers de estado de la arquitectura hibrida; versiones anteriores no son compatibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base InternScience/Agents-A1-4B.
- La variante int8 antigua presento un fallo de tokenizacion en idiomas con marcas combinantes, corregido con el tokenizer del repositorio base el 2026-10-16; versiones previas segmentan peor hindi, tailandes, tamil y arabe con harakat.
- El rendimiento en CPU de Mac puede degradarse con thinking activado y sin presupuesto de tokens, con cadenas de razonamiento que agotan el limite.

## Enlaces

- Hugging Face (litert-community): https://huggingface.co/litert-community/Agents-A1-4B
- Modelo base: https://huggingface.co/InternScience/Agents-A1-4B
- Fichero int4 mixto: https://huggingface.co/litert-community/Agents-A1-4B/blob/main/Agents-A1-4B_mixed_int4.litertlm
- Fichero int8: https://huggingface.co/litert-community/Agents-A1-4B/blob/main/Agents-A1-4B_int8.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
