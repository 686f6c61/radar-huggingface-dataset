# ajensenwaud/inkspark-mini-2dgx

## Resumen

InkSpark-Mini-2DGX es una cuantizacion EXL3 del modelo Thinking Machines Inkling-2-Mini, un transformer de mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos, al que se anade un bloque intermedio con estructura de bucle (looped middle). El autor de la cuantizacion es ajensenwaud, que la ha publicado bajo licencia Apache-2.0 y la ha empaquetado especificamente para ejecutarse sobre dos estaciones NVIDIA DGX Spark (GB10) con paralelismo tensorial, manteniendo la ventana de contexto completa de 1 millon de tokens, la torre de vision y el drafter DSpark originales.

El pack resuelve un problema muy concreto: el modelo original se distribuye en NVFP4/MXFP8 y no cabe en una sola maquina de gama prosumer. Esta version reduce los pesos a unos 15,6 GB (3 shards de 14,3 GB, mas 0,64 GB de drafter y 0,64 GB de torre de vision), lo que deja unos 11,6 GiB por Spark a TP=2. La cuantizacion es selectiva: expertos a 4 bits por peso (gate, up, down), atencion a 6 bpw, cabeza de salida a 8 bpw, con una media de 4,05 bpw sobre las capas; router, normas, convoluciones, puertas del bucle, mensajes y embeddings se conservan en bf16 tal como se publicaron.

La relevancia actual del modelo esta en que demuestra que un MoE de 26B con vision, contexto de 1M y decodificacion especulativa puede servirse en hardware de escritorio de gama alta (dos GB10) con una degradacion medible muy baja: la perplexity en wikitext-2 pasa de 6,4448 a 6,4536 (+0,14 %) y la de codigo de 2,0634 a 2,0649 (+0,07 %) respecto al release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque intermedio en bucle (looped middle), torre de vision y drafter DSpark integrados |
| Parametros totales | 7.123.103.872 (segun safetensors del repo); el modelo base declara 26,4B totales y 3,4B activos |
| Parametros activos | 3,4B (modelo base) |
| Longitud de contexto | 1.000.000 tokens (contexto completo del modelo base) |
| Tipos de cuantizacion | EXL3 a ~4 bpw: expertos 4 bpw, atencion 6 bpw, cabeza 8 bpw, media 4,05 bpw sobre las capas; router, normas, convoluciones, puertas del bucle, mensajes y embeddings en bf16 |
| Idiomas soportados | no disponible (la model card no los enumera; los benchmarks cubren 23 idiomas via Global-MMLU-Lite) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), 3 shards; drafter en `mtp.safetensors` (bf16); vision en `vision.safetensors` (bf16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,4B parametros totales y 3,4B activos, que incorpora un bloque intermedio con estructura de bucle (looped middle): las capas de ese tramo se ejecutan en varias pasadas, y la cuantizacion ha tenido en cuenta las tres pasadas del bucle en la calibracion de cada matriz. El pack anade ademas una torre de vision en bf16 y un drafter DSpark (`mtp.safetensors`, tambien bf16) para decodificacion especulativa; opcionalmente puede usarse el drafter DFlash2 de Inco AI, que se descarga por separado y es el que se emplea por defecto en las mediciones de velocidad.

La conversion se realizo con exllamav3 1.6.6 y un overlay de arquitectura especifico para Inkling 2 Mini, con calibracion de 250 filas de 2048 tokens y codebook `mul1`, sobre el commit `ed40e7da` del modelo fuente. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO; la model card del pack solo documenta el proceso de cuantizacion y evaluacion, no el preentrenamiento.

## Capacidades

- Generacion de texto y razonamiento: el modelo razona antes de responder incluso con el esfuerzo minimo, por lo que necesita presupuestos de respuesta de miles de tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): incorpora torre de vision en bf16, lo que permite entrada multimodal.
- Codigo: evaluado en tareas de codigo con perplexity de 2,06 en el release original y con una tasa de coincidencia de token top-1 del 98,1 % tras la cuantizacion.
- Matematicas: 97,0 % en GSM8K (500 items) segun la evaluacion del pack.
- Multilingue: 82,2 % en Global-MMLU-Lite sobre 23 idiomas, aunque la lista concreta de idiomas soportados no esta publicada.
- Contexto largo: ventana de 1M tokens con cache KV en fp8, con decodificacion a 59,2 tok/s a 128K y 49,9 tok/s a 512K.
- Decodificacion especulativa: soporta el drafter DSpark incluido y el DFlash2 de Inco AI como opcion por defecto.
- Modo de razonamiento configurable por esfuerzo (reasoning effort), con esfuerzo alto en las evaluaciones publicadas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible como capacidad declarada, aunque la model card incluye mediciones etiquetadas como "agent" en velocidad.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto y lectura de prompt frio a 2.397 tok/s (130K tokens en 54 s) y 1.763 tok/s (522K tokens en 4,9 min), puede ingerir un arbol de codigo entero y responder preguntas cruzadas entre ficheros sin trocear.
- Asistencia sobre documentacion multimodal: la torre de vision permite procesar capturas de pantalla, diagramas o PDFs escaneados junto con texto, util para soporte tecnico sobre manuales.
- Razonamiento matematico y verificacion: con 97,0 % en GSM8K, es adecuado para pipelines de resolucion de problemas paso a paso donde se necesita traza de razonamiento auditable.
- Evaluacion multilingue de contenido: los 82,2 % en Global-MMLU-Lite sobre 23 idiomas lo hacen util para clasificacion y respuesta en entornos con usuarios de varios idiomas, siempre que se valide el idioma concreto.
- Servicio de chat con cache de prompt: los turnos de seguimiento reanudan desde la cache en segundos, lo que abarata conversaciones multi-turno largas en atencion al cliente tecnico.
- Despliegue en laboratorio con hardware de escritorio: dos DGX Spark (GB10) sostienen 95 tok/s en chat, 128 tok/s en codigo y 106 tok/s en flujos de agente en un solo stream, y 262 tok/s agregados con ocho streams de 128K, suficiente para un equipo pequeno.
- Generacion de codigo en produccion: 128 tok/s en modo codigo con el drafter DFlash2 permite integrarlo en bucles de edicion y test dentro de CI, aunque requiere validar la salida antes de aplicarla.
- Prototipado de agentes con contexto largo: ventanas de 128K por stream y ocho streams concurrentes permiten ejecutar varios agentes en paralelo sobre el mismo servidor.

## Benchmarks y rendimiento

Calidad medida por el autor del pack sobre dos DGX Spark, cache KV en fp8, temperatura 1,0, esfuerzo de razonamiento alto y 64K tokens por respuesta:

| Tarea | Este pack | Model card de Thinking Machines |
|---|---|---|
| GSM8K (500) | 97,0 % | no reportado |
| Global-MMLU-Lite (500 items, 23 idiomas) | 82,2 % | no reportado |
| MMLU-Pro (500) | 81,4 % | no reportado |

Fidelidad respecto al release original (NVFP4/MXFP8), en las mismas filas y con exllamav3:

| Texto (filas de 2.048 tokens) | KL media | Mismo token top | Perplexity release / este pack |
|---|---|---|---|
| wikitext-2 (64) | 0,0069 | 96,5 % | 6,4448 / 6,4536 (+0,14 %) |
| codigo (16) | 0,0058 | 98,1 % | 2,0634 / 2,0649 (+0,07 %) |

Velocidad en dos DGX Spark:

| Escenario | Rendimiento |
|---|---|
| Un stream, prompt corto, greedy (chat / codigo / agente) | 95 / 128 / 106 tok/s con drafter DFlash2 |
| Un stream a temperatura 1,0 (chat / codigo / agente) | 82 / 120 / 101 tok/s |
| Dos streams simultaneos, greedy | 152 tok/s en total con drafter |
| Ocho streams simultaneos (8 x 128K), greedy | 262 tok/s en total |
| Decodificacion a 128K / 512K de contexto | 59,2 / 49,9 tok/s |
| Lectura de prompt frio, 130K / 522K tokens | 2.397 tok/s (54 s) / 1.763 tok/s (4,9 min) |

## Requisitos de hardware

- VRAM estimada: unos 11,6 GiB por Spark a TP=2, con un total de 15,6 GB de pesos (14,3 GB en tres shards, 0,64 GB de drafter y 0,64 GB de torre de vision). La cache KV en fp8 anade consumo adicional proporcional al contexto; no se publica la cifra exacta.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) con paralelismo tensorial, que es la configuracion validada por el autor.
- Cabe en GPU consumer: el pack esta pensado para GB10, no para RTX 4090 ni similares; no hay datos de ejecucion en GPUs consumer convencionales.
- Opciones de despliegue: exllamav3 1.6.6 o superior con el overlay de arquitectura Inkling 2 Mini, y el motor InkSpark-Mini con los parches TensorFold de la familia `inkling2` (incluido el bucle de Mini). El TensorFold upstream y el exllamav3 sin parches no pueden cargar este pack.
- Puesta en marcha: `scripts/prepare.sh`, `scripts/fetch_pack.sh` y `./start.sh` desde el repositorio del proyecto.
- Latencia y throughput: ver tabla de velocidad; los turnos de seguimiento reanudan desde cache de prompt en segundos, mientras que los prompts largos en frio pueden tardar minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| InkSpark-Mini-2DGX (este pack) | 26,4B totales / 3,4B activos (7,12B en safetensors del repo) | 1M | Apache-2.0 | EXL3 safetensors, ~4 bpw | Optimizado para 2x DGX Spark, con vision y drafter |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | 1M | Apache-2.0 | NVFP4/MXFP8 | Modelo base sin cuantizar a EXL3; requiere mas memoria |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | no disponible | no disponible | Drafter de decodificacion especulativa para el mismo modelo base, no un modelo completo |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El pack solo es cargable con los parches TensorFold de InkSpark-Mini y el overlay de arquitectura; el exllamav3 y el TensorFold upstream no lo soportan, lo que ata el despliegue a un fork concreto.
- La evaluacion de calidad (GSM8K, Global-MMLU-Lite, MMLU-Pro) la ha realizado el autor del pack, no Thinking Machines, y no hay cifras equivalentes del modelo original para comparar; la unica medida de fidelidad es la tabla de KL y perplexity.
- El modelo razona antes de responder incluso con esfuerzo minimo, de modo que respuestas cortas no son fiables y hay que reservar miles de tokens por turno, con el coste de latencia asociado.
- Los prompts largos en frio son lentos: 4,9 minutos para 522K tokens; el rendimiento depende de la cache de prompt y decae con la longitud (49,9 tok/s a 512K frente a 59,2 tok/s a 128K).
- No se publica la lista de idiomas soportados; el resultado multilingue agregado del 82,2 % no garantiza calidad uniforme en todos los idiomas.
- No hay informacion sobre sesgos, tasa de alucinacion ni datos de entrenamiento del modelo base en la documentacion disponible.
- El uso comercial esta permitido por la licencia Apache-2.0, pero el rendimiento medido corresponde a una configuracion de hardware muy concreta (2x DGX Spark, TP=2, fp8 KV); extrapolar a otros entornos no esta respaldado por datos.
- El modelo tiene solo 81 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ajensenwaud/inkspark-mini-2dgx
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2 de Inco AI: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio del proyecto de servicio: https://github.com/ajensenwaud/inkspark-mini-2dgx
