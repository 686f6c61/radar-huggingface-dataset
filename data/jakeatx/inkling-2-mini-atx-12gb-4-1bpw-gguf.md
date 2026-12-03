# jakeatx/Inkling-2-Mini-ATX-12GB-4.1bpw-GGUF

## Resumen

Inkling 2 Mini ATX 12GB 4.1bpw GGUF es una cuantizacion del modelo multimodal Inkling 2 Mini de Thinking Machines, adaptada por el usuario jakeatx para tarjetas graficas de 12 GB de VRAM de la serie RTX 30 (arquitectura Ampere). El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 26.070 millones de parametros totales, disenado para tareas de imagen-texto-a-texto, conversacion y razonamiento. Esta version comprime los pesos a 4.1 bits por peso en un fichero de 13,47 GB, manteniendo los expertos en memoria del sistema y cacheando los mas usados en VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 26B parametros en hardware de consumo (una RTX 3090 con 12 GB), algo inviable con los pesos completos. Para ello requiere un fork especifico de llama.cpp llamado llamAmpere (version 0.8 o superior), que introduce tipos de peso propios (NVFP4, formatos de experto de 4 y 3 bits, salida AI6.5NL y cache KV de 4 bits SJ-KVaRN) no compatibles con llama.cpp estandar.

El modelo conserva la licencia Apache 2.0 del modelo base y ofrece una ventana de contexto de 262.144 tokens segun la configuracion del preset. Esta pensado para desarrolladores que quieran desplegar un modelo multimodal con capacidades agenticas y de codigo en una unica GPU de gama alta de consumo, asumiendo el coste de RAM del sistema y la dependencia de un runtime no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun etiquetas del repo |
| Parametros totales | 26.070.388.352 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (preset `12ink`) |
| Tipos de cuantizacion | 4.1 bpw (expertos en NVFP4 + formatos de 4 y 3 bits de llamAmpere; atencion y embeddings Q8_0; salida AI6.5NL de 6,5 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llamAmpere) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos segun las etiquetas del repositorio, con 26.070 millones de parametros totales. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica el numero de expertos ni cuantos se activan por token.

La innovacion tecnica principal de esta version cuantizada reside en el esquema de compresion: los expertos se codifican con un metodo ponderado por Hessiana calibrado sobre 1 millon de tokens, combinando NVFP4 con formatos propios de 4 y 3 bits de llamAmpere. La atencion y los embeddings se mantienen en Q8_0, y la capa de salida usa el tipo AI6.5NL, exclusivo de la version 0.8 del runtime. El cache KV emplea el formato de 4 bits SJ-KVaRN. Los expertos residen en RAM del sistema y llamAmpere mantiene en VRAM una cache de los mas utilizados, dimensionada a partir del espacio libre de la GPU. El preset `12ink` procesa las peticiones en un unico lote grande (`-b 16384`) para acelerar el prefill.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens.
- Entrada de imagenes: el modelo es de tipo image-text-to-text y requiere el proyector multimodal `mmproj-Inkling-2-Mini-F16.gguf` o `mmproj-Inkling-2-Mini-Q8_0.gguf` para procesar imagenes.
- Razonamiento en tareas de codigo, agenticas y RAG, segun la evaluacion de calidad del autor (chats de coding, agentic y RAG).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el autor lo evalua en escenarios agenticos, pero no se detalla el mecanismo de tool calling.
- Modo thinking: no disponible en la informacion proporcionada.
- Servidor con API compatible con OpenAI a traves de `llama-server` en http://127.0.0.1:8080.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo en una RTX 3090 de 12 GB, aprovechando los 262.144 tokens de contexto para incluir repositorios o ficheros completos en la ventana y mantener conversaciones largas sobre el codigo.
- Analisis de documentos extensos con RAG: con 262.144 tokens de contexto, cabe indexar manuales, contratos o bases de conocimiento y realizar preguntas sobre ellos en una sola pasada, sin fragmentacion agresiva.
- Procesamiento de imagenes y texto combinados: descargando el proyector `mmproj`, se pueden enviar capturas, diagramas o documentos escaneados junto con instrucciones de texto para extraer informacion estructurada.
- Agentes autonomos de varios pasos: el autor evalua el modelo en chats agenticos; combinado con el servidor compatible con OpenAI, puede integrarse en bucles de razonamiento y ejecucion de acciones en un entorno de desarrollo.
- Atencion al cliente automatizada: la ventana de contexto permite mantener historiales de conversacion muy largos y consultar politicas o catalogos completos sin perder el hilo, en un despliegue local sin coste por token.
- Prototipado e investigacion en hardware de consumo: investigadores sin acceso a A100/H100 pueden experimentar con un MoE de 26B en cuantizacion agresiva, midiendo el impacto de la compresion (KLD 0,0063 frente al modelo completo) en sus propias tareas.
- Generacion asistida en pipelines de CI/CD: el servidor local con API compatible con OpenAI permite integrar el modelo en scripts de revision de cambios o generacion de documentacion, siempre que el entorno disponga de una GPU de 12 GB y RAM suficiente.

## Benchmarks y rendimiento

El autor publica metricas de calidad (divergencia KL frente al modelo de precision completa) y de velocidad, no benchmarks estandar como MMLU o HumanEval.

| Metrica | Este fichero (4.1 bpw) | Fichero anterior (4.2 bpw) |
|---|---:|---:|
| Tamano | 13,47 GB | 13,54 GB |
| KLD media | 0,0063 | 0,0058 |
| Coincidencia del token top | 96,9 % | 97,3 % |

Evaluacion sobre chats de coding, agenticos y RAG, 16.200 tokens puntuados, cache KV de 4 bits.

Velocidad en una RTX 3090 limitada a 300 W y 12 GB utiles (11.264 MiB), preset `12ink`, sin drafter, contexto de 262.144 y cache KV de 4 bits:

| Prompt (tokens) | Decodificacion nueva (tok/s) | Decodificacion anterior (tok/s) | Prefill nuevo (tok/s) | Prefill anterior (tok/s) |
|---:|---:|---:|---:|---:|
| 3K | 69,8 | 63,3 | 1.063 | 590 |
| 100K | 67,0 | 60,3 | 2.174 | 998 |

La version nueva fue mas rapida en 6 de 6 semillas en ambas longitudes de prompt.

## Requisitos de hardware

- VRAM: 12 GB utiles (11.264 MiB con escritorio incluido); pico medido de 11.031 MiB a 262.144 tokens con el preset `12ink`.
- RAM del sistema: al menos el tamano del fichero (13,5 GB) libre por encima de lo que use el sistema operativo, ya que los expertos se leen desde RAM. En Linux, llamAmpere 0.8 bloquea los expertos en RAM si hay memoria libre (`LLAMA_PINHOST=0` lo desactiva).
- GPU objetivo: RTX 30-series (Ampere) de 12 GB, como la RTX 3090 limitada a 12 GB en las pruebas del autor. No se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: si, en tarjetas Ampere de 12 GB (por ejemplo RTX 3060 de 12 GB, 3080 Ti, 3090); no se garantiza en otras arquitecturas.
- Despliegue: exclusivamente con llamAmpere 0.8 o superior (Linux y Windows). No carga en llama.cpp estandar (error "invalid ggml type 131" en versiones anteriores a 0.8).
- Presets: `--preset 12ink` para escritorio en la GPU; `--preset 12ink-headless` sin pantalla en la tarjeta.
- Proyector de vision: opcional; en 12 GB se ejecuta en CPU por defecto (`--mmproj-offload` lo mueve a GPU).
- Latencia y throughput: 69,8 tok/s de decodificacion con prompt de 3K y 67,0 tok/s con 100K; prefill de 1.063 y 2.174 tok/s respectivamente. Depende del ancho de banda PCIe y de la velocidad de la RAM del sistema.
- Servidor: `llama-server` con API compatible con OpenAI en el puerto 8080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Inkling 2 Mini ATX 12GB 4.1bpw (esta ficha) | 26,07 B (MoE) | 262.144 | 4.1 bpw GGUF | Apache 2.0 | llamAmpere 0.8+ |
| Inkling 2 Mini ATX 12GB 4.2bpw | 26,07 B (MoE) | 262.144 | 4.2 bpw GGUF | Apache 2.0 | llamAmpere 0.7.x y 0.8 |
| Inkling 2 Mini ATX 24GB 4.4bpw | 26,07 B (MoE) | no disponible | 4.4 bpw GGUF | Apache 2.0 | llamAmpere |
| Inkling 2 Mini ATX SmallCard (8/10 GB) | 26,07 B (MoE) | no disponible | cuantizacion para 8/10 GB | Apache 2.0 | llamAmpere |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un runtime no oficial (llamAmpere), un fork de llama.cpp; no funciona en llama.cpp estandar, vLLM, Ollama ni TGI.
- La version 0.8 del runtime es necesaria para cargar el fichero; versiones anteriores fallan con "invalid ggml type 131".
- El rendimiento depende del ancho de banda PCIe y de la velocidad de la RAM del sistema, porque los expertos que no estan en la cache de VRAM se leen desde RAM.
- Necesita al menos 13,5 GB de RAM libre ademas de la VRAM, lo que limita su uso en equipos con poca memoria.
- La cuantizacion introduce perdida de calidad: KLD media de 0,0063 y 96,9 % de coincidencia del token top frente al modelo completo; el fichero anterior de 4.2 bpw es ligeramente mas fiel (KLD 0,0058).
- Solo se han documentado pruebas en una RTX 3090 limitada a 12 GB; el comportamiento en otras GPU Ampere de 12 GB no esta verificado.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- No se detalla el soporte de tool calling ni de modo thinking en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplican los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a la politica de uso aceptable del modelo base Inkling 2 Mini, que debe consultarse.
- El proyector de vision en 12 GB se ejecuta en CPU por defecto, lo que puede anadir latencia al procesar imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-12GB-4.1bpw-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime llamAmpere: https://github.com/JakeATX/llamAmpere
- Releases de llamAmpere: https://github.com/JakeATX/llamAmpere/releases
- llama.cpp (base del fork): https://github.com/ggml-org/llama.cpp
- Fichero anterior de 12 GB (4.2 bpw): https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-12GB-4.2bpw-GGUF (referenciado en la model card como `Inkling-2-Mini-ATX-12GB-4.2bpw.gguf`)
- Fichero para tarjetas pequenas (8/10 GB): https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-SmallCard-GGUF
- Fichero de 24 GB: https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-GGUF
- Fichero de 24 GB (4.4 bpw): https://huggingface.co/jakeatx/Inkling-2-Mini-ATX-24GB-4.4bpw-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
