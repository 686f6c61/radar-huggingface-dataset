# kingjones777/Qwen3.5-4B-ROCmFP4-GGUF

## Resumen

Qwen3.5-4B-ROCmFP4-GGUF es una cuantización comunitaria del modelo multimodal Qwen3.5-4B de Alibaba Qwen, publicada por el usuario kingjones777. Se trata de la primera cuantización en formatos ROCmFP4 y ROCmFPX del modelo base, empaquetada como GGUF y orientada específicamente a hardware AMD Strix Halo (arquitectura gfx1151, en concreto el Ryzen AI MAX+ 395 con 128 GB de memoria unificada). El modelo base resuelve tareas de imagen-a-texto y conversación multimodal, y esta versión reduce su huella de 16 GB de repositorio a ficheros de entre 2,37 y 4,12 GiB.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible ejecutar un modelo multimodal de 4.200 millones de parámetros en un APU de consumo con memoria unificada, alcanzando 55,57 tokens por segundo en decodificación con el cuantizado de 4 bits. Por otro, ilustra una limitación práctica importante: los ficheros emplean formatos propietarios de un fork de llama.cpp (ROCmFPX) y no cargan en llama.cpp estándar, Ollama ni LM Studio, lo que restringe su portabilidad.

El repositorio incluye cuatro variantes cuantizadas más un proyector multimodal `mmproj-BF16.gguf`, y el autor documenta mediciones reales de rendimiento y verificaciones de correctitud sobre hardware físico, algo poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (4,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (cargado y medido por el autor con Super Roc) |
| Tipos de cuantizacion | Q4_0 con formato ROCmFP4 (ftype 102), Q6_0 con ROCmFPX (ftype 114), Q8_0 con ROCmFPX (ftype 111 y 115) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas `mmproj-BF16.gguf` para entrada de imagen) |
| Tamano de los ficheros | 2,37 GiB (Q4_0 ROCmFP4), 3,67 GiB (Q6_0 AGENT), 4,07 GiB (Q8_0), 4,12 GiB (Q8_0 AGENT) |
| Tipo de embeddings | atados (tied embeddings, sin tensor `output.weight`) |
| Hardware objetivo | AMD Strix Halo, gfx1151, Ryzen AI MAX+ 395, 128 GB unificados |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3.5-4B en la documentacion proporcionada. La model card de esta cuantizacion se centra exclusivamente en el proceso de conversion y en las mediciones de inferencia, sin detallar numero de tokens de entrenamiento, composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo que si se documenta con precision es el proceso de cuantizacion. Los cuatro artefactos se generaron a partir del GGUF BF16 publicado en el Hub, sin reconversion del modelo original, y cada uno fue verificado individualmente sobre hardware real. El modelo base emplea embeddings atados, lo que implica que no existe tensor `output.weight`; por ello el flag `--output-tensor-type` resulta un no-op silencioso y solo `--token-embedding-type` protege la cabeza de salida. El autor indica que audito cada artefacto por nombre exacto de tensor. Las variantes Q4_0 y Q6_0 usan cabezas de embedding en Q6_K y Q8_0 respectivamente, mientras que las dos Q8_0 usan Q8_0. El modelo no incluye drafter especulativo (ni MTP ni EAGLE), de modo que la receta AGENT de la variante 114 no aporta beneficio alguno y el autor la desaconseja explicitamente.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat compatible con el ecosistema Qwen.
- Entrada de imagen a texto (pipeline `image-text-to-text`), aunque el build medido por el autor con Super Roc 0.20.0 no soporta vision; para imagen se requiere el `mmproj-BF16.gguf` y desactivar flash attention (`-fa off`).
- Modo de razonamiento (thinking) activable por peticion mediante `chat_template_kwargs.enable_thinking`; en el comando de ejemplo se desactiva con `--think off`.
- Tool calling y function calling: el autor reporta 7 de 8 aciertos en llamadas requeridas y 7 de 8 en modo automatico.
- Capacidad de agente y razonamiento multi-paso, aunque sin drafter especulativo el beneficio de las recetas AGENT es nulo.
- Cache de prompt eficiente: en el segundo turno se reutilizaron 6.962 de 6.986 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU AMD Strix Halo: el modelo cabe holgadamente en los 128 GB de memoria unificada y sostiene 131.072 tokens de contexto, lo que permite conversaciones largas con historial extenso sin fragmentar la memoria entre CPU y GPU.
- Automatizacion de soporte tecnico con contexto documental: la ventana de 131k tokens y la cache de prompt (reutilizacion de casi el 100% del prefijo en el segundo turno) permiten inyectar manuales o bases de conocimiento una vez y mantener conversaciones derivadas con coste de preprocesado minimo.
- Agente con herramientas en pipelines internos: los 7/8 aciertos en tool calling requerido y automatico lo hacen viable para orquestar APIs, consultas a bases de datos o ejecucion de comandos en entornos controlados, siempre con validacion posterior.
- Generacion de codigo asistida en el IDE: el autor mide 64,5 tokens por segundo en prompts de codigo, suficiente para autocompletado interactivo y generacion de funciones en un entorno de desarrollo local sin dependencia de la nube.
- Procesamiento por lotes de documentos con imagen: con el proyector `mmproj-BF16.gguf` y `-fa off` puede extraer texto de capturas, formularios o diagramas en flujos de digitalizacion, aunque conviene validar el soporte de vision en el build concreto que se despliegue.
- Prototipado e investigacion en hardware AMD: sirve como banco de pruebas para evaluar los formatos ROCmFP4 y ROCmFPX frente a cuantizaciones GGUF convencionales, con cifras de referencia publicadas y reproducibles.
- Despliegue en entornos con requisitos de soberania del dato: al ejecutarse integramente en local con licencia Apache 2.0, encaja en escenarios donde no se permite enviar informacion a servicios externos.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y correctitud, no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

Rendimiento medido en Ryzen AI MAX+ 395 (gfx1151), 128 GB unificados, con `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, calentamiento descartado y mediana de 3 ejecuciones:

| ftype | Variante | Decodificacion (t/s) | Dispersion | Correctitud |
|---|---|---|---|---|
| 102 | Q4_0 ROCmFP4 | 55,57 | 1,0 | 3/3 |
| 114 | Q6_0 ROCmFPX AGENT | 37,13 | 1,001 | 3/3 |
| 111 | Q8_0 ROCmFPX | 37,25 | 1,006 | 3/3 |
| 115 | Q8_0 ROCmFPX AGENT | 36,92 | 1,003 | 3/3 |

Mediciones adicionales con Super Roc 0.20.0 sobre la variante Q4_0 ROCmFP4:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 2.077,3 |
| Prompt tok/s (p8k) | 2.086,9 |
| Generacion tok/s (p1k) | 63,7 |
| Generacion tok/s (p8k) | 57,03 |
| Generacion de codigo tok/s | 64,5 (media de 2 prompts) |
| Tool calls (requerido / automatico) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.962 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | no soportada por este build |
| Drafter | desactivado |

## Requisitos de hardware

- VRAM o memoria unificada: entre 2,37 GiB (Q4_0 ROCmFP4) y 4,12 GiB (Q8_0 AGENT) para los pesos, mas el proyector multimodal `mmproj-BF16.gguf` si se usa entrada de imagen. Con contexto de 131.072 tokens la cache KV incrementa el consumo de forma apreciable, aunque no se publica la cifra exacta.
- Hardware de referencia: Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. Es el unico hardware sobre el que el autor publica mediciones.
- GPU dedicadas: no se han publicado mediciones en A100, H100 ni RTX 4090. Dado que los formatos ROCmFP4 y ROCmFPX estan orientados a ROCm y a gfx1151, su uso en GPUs NVIDIA no esta documentado.
- GPU de consumo: el modelo cabe en cualquier GPU con 6 GB o mas de VRAM en la variante de 4 bits, pero la limitacion real es el soporte del formato, no el tamano.
- Opciones de despliegue: exclusivamente builds de llama.cpp con soporte ROCmFPX, o el motor Super Roc del mismo autor (`superroc serve ... --context 131072`). Tambien se puede consumir desde Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`. No carga en llama.cpp estandar, Ollama ni LM Studio.
- Latencia y throughput: 55,57 t/s de decodificacion con el cuantizado de 4 bits y unos 2.080 t/s de preprocesado de prompt, con una sola peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-ROCmFP4 (esta ficha) | 4,21 mil millones | 131.072 tokens | GGUF ROCmFP4/ROCmFPX, solo gfx1151 y fork ROCmFPX | Apache 2.0 | Hugging Face, 732 descargas |
| Qwen/Qwen3.5-4B (base) | 4,21 mil millones | no disponible en la informacion | Safetensors BF16, GPU genericas | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF convencionales del mismo base | 4,21 mil millones | depende del build | GGUF estandar, llama.cpp, Ollama, LM Studio | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a cuantizaciones estandar porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La ventaja de esta version es el rendimiento en Strix Halo (55,57 t/s frente a 37,25 t/s del Q8_0) y su menor tamano; la desventaja es la dependencia de un fork y de un formato no estandar.

## Limitaciones y advertencias

- Portabilidad muy restringida: los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio. Requieren un build de llama.cpp con soporte ROCmFPX o el motor Super Roc.
- Orientado a un unico target de hardware: las mediciones y optimizaciones corresponden a gfx1151 (Strix Halo). No hay datos de funcionamiento en otras GPU AMD ni en NVIDIA.
- Vision no verificada en el build medido: el autor indica explicitamente "vision unsupported by this build" en las pruebas con Super Roc 0.20.0, pese a que el pipeline declarado es `image-text-to-text` y se incluye el proyector. Conviene validar esta capacidad antes de disenar un flujo que dependa de ella.
- Sin drafter especulativo: no se incluye MTP ni EAGLE, por lo que las recetas AGENT no aportan mejora. La variante Q6_0 AGENT es, segun el propio autor, la peor opcion: mas grande que la de 4 bits y mas lenta que la Q8_0 simple.
- Un solo usuario concurrente: las cifras se midieron con una peticion a la vez; no hay datos de throughput agregado ni de comportamiento bajo carga.
- Idiomas no declarados: la model card no especifica cobertura linguistica, por lo que no se puede garantizar calidad en castellano sin evaluacion propia.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad factual ni de tasas de alucinacion para el modelo base ni para esta cuantizacion.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el comportamiento del cuantizado ni sobre la idoneidad para produccion.
- Repositorio de 16 GB con cuatro variantes: conviene descargar solo el fichero necesario para evitar transferencias innecesarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion de integracion con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
