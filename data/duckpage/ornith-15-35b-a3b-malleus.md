# duckpage/ornith-15-35b-a3b-malleus

## Resumen

Ornith-1.5-35B-A3B — MLS4 for Malleus es una conversion cuantizada del modelo multimodal ornith-ai/Ornith-1.5-35B-A3B (texto e imagen) al formato MLS4 propietario del motor de inferencia Malleus, desarrollado por duckpage para APUs AMD RDNA 3.5 (gfx1150 / gfx1151). El modelo original es un transformer MoE de 35B parametros totales con aproximadamente 3B activos y 256 expertos, con una ventana de contexto nativa de 262 144 tokens. Esta version mantiene una unica copia de pesos en 4 bits (W4A8) que se usa tanto para prefill como para decode, sin duplicar pesos en un formato mas ancho en el dispositivo.

La relevancia de esta ficha es fundamentalmente de despliegue: el motor Malleus esta optimizado para el prefill de prompts largos sobre una unica APU. Segun las mediciones del autor en gfx1150 (Radeon 890M), el prefill alcanza 968,5 tok/s en sesion nueva y 196,1 tok/s a 131 072 tokens de contexto, frente a 467,6 y 69,4 tok/s de llama.cpp con Q4_K_M y flash attention (2,07x al inicio y 2,83x a 128K). El decode se situa en 29,08 tok/s, con un incremento de aproximadamente un 20 % en servicio gracias a la cabeza MTP que propone borradores para decodificacion especulativa.

El checkpoint ocupa 20,3 GB en disco y, en el dispositivo, 18,9 GiB de pesos mas 5,6 GiB de estado de sesion y 5,3 GiB de conjunto de trabajo a 262 144 tokens (28,7 GiB en una GTT de 96 GB). La licencia es MIT, heredada del modelo base, y el motor es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos), multimodal texto-imagen |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 262 144 tokens nativos |
| Tipos de cuantizacion | MLS4: 4 bits, group size 128, rotacion Hadamard aleatorizada y calibracion GPTQ (W4A8) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base); motor Malleus Apache-2.0 |
| Formato de pesos | GGUF v3 en contenedor `.malleus` (unica copia, 20,3 GB en disco) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales, 256 expertos y aproximadamente 3B activos por token, con capacidad multimodal de entrada de texto e imagen y 262 144 tokens de contexto nativo. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo original y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el formato MLS4 y su integracion en el motor Malleus. MLS4 almacena los pesos en 4 bits con group size 128, aplica una rotacion Hadamard aleatorizada y calibracion GPTQ, y se guarda en un contenedor GGUF v3 con extension `.malleus`. Una sola copia de pesos sirve para decode y prefill (W4A8), lo que elimina la necesidad de mantener una segunda copia mas ancha en el dispositivo. El checkpoint incluye una cabeza MTP (una capa `nextn`) que se usa para decodificacion especulativa; el motor verifica la exactitud de la especulacion mediante la comprobacion `malleus spec-exact`. La calidad se evalua contra el checkpoint bf16 con `malleus golden`, usando tensores de referencia publicados en duckpage/malleus-golden para no requerir los 70 GB de pesos bf16.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con ~3B parametros activos.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Contexto nativo de 262 144 tokens, adecuado para prompts y documentos muy largos.
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint.
- Inferencia optimizada para prefill de prompts largos sobre APUs AMD RDNA 3.5.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en local: con 262 144 tokens de contexto y un prefill de 196,1 tok/s a 131 072 tokens en gfx1150, un prompt de 110 000 tokens se procesa en unos 4,5 minutos, lo que permite resumir o consultar contratos, informes o bases de codigo completas en una APU sin GPU dedicada.
- Asistente multimodal sobre imagenes: el pipeline `image-text-to-text` permite describir, extraer informacion o responder preguntas sobre capturas, diagramas y documentos escaneados en el mismo flujo de texto.
- Despliegue en estaciones de trabajo con APU AMD: el motor Malleus esta pensado para gfx1150/gfx1151 (Radeon 890M y similares), de modo que un equipo con 96 GB de GTT puede servir el modelo a contexto completo con 28,7 GiB en uso.
- Procesamiento por lotes de prompts largos: la ventaja de prefill (2,07x al inicio y 2,83x a 128K frente a llama.cpp Q4_K_M) reduce el tiempo de tareas de ingestion masiva de texto, como clasificacion o extraccion sobre corpus grandes.
- Generacion interactiva con baja latencia: el decode de 29,08 tok/s, que sube a unos 35 tok/s en contexto corto con la cabeza MTP, es suficiente para chat y autocompletado en local.
- Evaluacion y validacion de cuantizacion: el gate `malleus golden` con tensores de referencia permite verificar la fidelidad del checkpoint MLS4 frente a bf16 sin descargar los 70 GB del modelo original, util en pipelines de CI de motores de inferencia.
- Servicio de inferencia multimodal en contenedor: el despliegue con Podman (`Containerfile` de Malleus) y `malleus serve --ctx 262144 --prefill-chunk 8192` facilita levantar un endpoint reproducible en infraestructura AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son mediciones de inferencia del motor Malleus en gfx1150 (Radeon 890M):

| Metrica | Malleus MLS4 | llama.cpp Q4_K_M + flash attention | Mejora |
|---|---|---|---|
| Prefill en sesion nueva | 968,5 tok/s | 467,6 tok/s | 2,07x |
| Prefill a 131 072 tokens | 196,1 tok/s | 69,4 tok/s | 2,83x |
| Decode | 29,08 tok/s | 28,30 tok/s | ~1,03x |
| Decode con MTP (contexto corto) | ~35 tok/s | no disponible | ~20 % en servicio |

Tiempo de prefill de un prompt de 110 000 tokens: 4,5 minutos con Malleus frente a 12,7 minutos con llama.cpp. Las mediciones se realizaron con `MALLEUS_PREFILL_CHUNK=8192`; a 2048 el MoE agrupado relee los pesos de cada experto una vez por tile.

## Requisitos de hardware

- VRAM/GTT estimada: 18,9 GiB de pesos en el dispositivo, 5,6 GiB de estado de sesion y 5,3 GiB de conjunto de trabajo a 262 144 tokens; 28,7 GiB en total sobre una GTT de 96 GB.
- GPU/APU objetivo: AMD RDNA 3.5, gfx1150 (Radeon 890M) y gfx1151. Las mediciones publicadas corresponden a gfx1150.
- GPU consumer: el modelo esta pensado para APUs AMD con memoria unificada (GTT); no se proporcionan datos para GPUs NVIDIA o AMD RDNA 3/4 dedicadas.
- Opciones de despliegue: motor Malleus (unico soportado para el formato `.malleus`), con imagen de contenedor via Podman (`deploy/Containerfile`, target `runtime`) y servidor `malleus serve`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: prefill 968,5 tok/s en sesion nueva y 196,1 tok/s a 131 072 tokens; decode 29,08 tok/s (unos 35 tok/s con MTP en contexto corto) en gfx1150.
- Almacenamiento: 20,3 GB para el checkpoint en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duckpage/ornith-15-35b-a3b-malleus | 35B totales, ~3B activos (MoE, 256 expertos) | 262 144 | MLS4 4 bits, motor Malleus (AMD RDNA 3.5) | MIT | Hugging Face, 0 descargas |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales, ~3B activos (MoE) | 262 144 | bf16 (70 GB), motor generico | MIT | Hugging Face |
| llama.cpp Q4_K_M del mismo modelo | 35B totales, ~3B activos | no disponible en la informacion | GGUF Q4_K_M, llama.cpp con flash attention | MIT | Referencia de comparacion en la model card |

La comparativa se limita al modelo base y a la ejecucion de referencia con llama.cpp citada por el autor; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint solo es utilizable con el motor Malleus; no se declara compatibilidad con otros runtimes (llama.cpp, vLLM, TGI, Ollama).
- La cuantizacion a 4 bits con calibracion GPTQ introduce perdida de precision frente al bf16; el autor proporciona el gate `malleus golden` para medirla, pero no publica cifras de degradacion en la informacion disponible.
- El modelo esta orientado a APUs AMD RDNA 3.5 (gfx1150/gfx1151); el rendimiento en otras GPU no esta documentado.
- Los requisitos de memoria a contexto completo (28,7 GiB) exigen una GTT de 96 GB; en equipos con menos memoria habra que reducir el contexto.
- El ajuste `MALLEUS_PREFILL_CHUNK=8192` es critico para el rendimiento: con 2048 el MoE agrupado relee pesos por tile y el throughput cae.
- No se declaran idiomas soportados ni datos de sesgos o alucinacion en la informacion proporcionada.
- La licencia MIT del modelo base se mantiene, pero el uso comercial del motor Malleus se rige por Apache-2.0; conviene revisar ambas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La model card no detalla el dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de riesgos de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/ornith-15-35b-a3b-malleus
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Malleus (repositorio): https://github.com/duckpage/malleus
- Curvas y metodo de medicion: https://github.com/duckpage/malleus/blob/main/MODELS.md
- Tensores de referencia para el gate de calidad: https://huggingface.co/datasets/duckpage/malleus-golden
