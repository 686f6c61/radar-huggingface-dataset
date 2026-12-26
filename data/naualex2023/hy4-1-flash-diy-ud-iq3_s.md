# naualex2023/Hy4.1-Flash-DIY-UD-IQ3_S

## Resumen

Hy4.1-Flash-DIY-UD-IQ3_S es una cuantizacion GGUF en formato IQ3_S con mezcla UD (importance-ranked) del modelo base tencent/Hy4.1-flash, publicada por el usuario naualex2023 en Hugging Face. Se trata de una conversion comunitaria de los pesos oficiales BF16 de Tencent, verificados por SHA256 en 132 de 132 shards, orientada a despliegue local en un unico equipo con AMD Strix Halo (Ryzen AI Max+ 395, iGPU Radeon 8060S, 128 GB de memoria unificada), aunque funciona en cualquier x86 con RAM suficiente.

El archivo principal ocupa 96,2 GiB (103.304.971.104 bytes) con una tasa de aproximadamente 3,75 bits por peso (BPW), lo que permite ejecutar un modelo MoE de gran tamano en memoria unificada sin GPU dedicada de alta capacidad. La model card describe tambien un fichero de vision (`mmproj-Hy4.1-Flash-F16.gguf`, 927 MiB) que anade entrada de imagen mediante una torre ViT y un proyector de dos convoluciones, con soporte en llama.cpp master sin parches.

La relevancia de esta publicacion es practica: demuestra que el modelo base puede servirse en hardware de consumo con memoria unificada usando llama.cpp con Vulkan, delegando los expertos a CPU (`-ncmoe`) y manteniendo en GPU atencion y capas densas. El pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformadora con tabla PLE/engram `per_layer_token_embd`; torre ViT para vision en mmproj |
| Parametros totales | no disponible (la tabla PLE contiene 660.006.416 x 96 entradas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `-c 16384` |
| Tipos de cuantizacion | IQ3_S con mezcla UD (escala mixta por importancia): expertos en ladder top/mid/early, atencion q5_k, densas y shexp q4_k, router/hc/indexer q6_k, tabla PLE en IQ4_NL |
| Idiomas soportados | no disponible (el imatrix incluye un 10% de ruso; la model card menciona reasoning y respuesta en ruso) |
| Licencia | no disponible |
| Formato de pesos | GGUF (texto) + GGUF `mmproj` F16 para vision |

## Arquitectura y entrenamiento

El modelo subyacente es tencent/Hy4.1-flash, de arquitectura MoE segun se desprende de la referencia a expertos (`hy_v4_flash`, `-ncmoe`, ladder de expertos). Esta publicacion no es un entrenamiento nuevo sino una cuantizacion: los pesos provienen de la release oficial BF16, verificados por SHA256 por shard (132/132), y se convierten a GGUF con una matriz de importancia propia (`naualex2023/hy4-imatrix-calibration-mix`) calculada sobre 2.000 chunks de 512 tokens con una mezcla de dominios: 30% wiki, 25% codigo, 25% chat, 10% razonamiento y 10% ruso. La imatrix se computo sobre un proxy Q2_K del mismo origen BF16.

La mezcla UD se define por ranking de importancia y produce 814 entradas de tipo, frente a las 123 entradas y 73 chunks de cuantizaciones de referencia de estilo AngelSlim. La tabla PLE/engram (660.006.416 x 96) se conserva en IQ4_NL dentro del mismo fichero. Para vision, el `mmproj` incluye una torre ViT de 441 tensores y un proyector de dos convoluciones, con tipo de proyector `hy_v4_flash` (nombre nativo de llama.cpp) y tabla de posiciones sin la fila CLS (16.384 filas); el GGUF de texto incorpora `rope.dimension_sections`. La model card reporta KLD frente a un proxy Q8_0 de 0,602 ± 0,018 (top-1 77,2%) en cabezas wiki y 0,882 ± 0,025 (top-1 76,4%) en cabezas de dominio, y 8 de 9 sondas de finalizacion cruda correctas (la fallida es un artefacto de modo en ruso; en modo chat con plantilla nativa el reasoning y la respuesta en ruso son correctos).

## Capacidades

- Generacion de texto en formato conversacional mediante plantilla nativa (`--jinja`).
- Razonamiento multi-paso (la model card menciona "reasoning" en el contexto del modo chat).
- Entrada de imagen y texto (pipeline image-text-to-text) si se carga el `mmproj` F16 junto al GGUF de texto.
- Ejecucion de expertos en CPU con capas de atencion y densas en GPU (`-ncmoe`, `-ngl`).
- Compresion de clave y valor a q8_0 via `-ctk q8_0 -ctv q8_0`.
- Capacidad multilingue parcialmente documentada (ruso verificado en modo chat); ingles presumible por la mezcla de datos, no confirmado en la model card.
- No se documentan tool calling, function calling ni capacidades de audio en la informacion disponible.

## Casos de uso

- Despliegue local en un equipo Strix Halo con 128 GB de memoria unificada: usar `llama-server` con Vulkan, `-ngl 20 -ncmoe 42 -fit off -lm mmap -ctk q8_0 -ctv q8_0` para servir un MoE grande sin GPU dedicada.
- Asistente conversacional con imagenes: cargar el `mmproj-Hy4.1-Flash-F16.gguf` (927 MiB) junto al GGUF de texto para tareas de descripcion de imagenes, preguntas sobre capturas o extraccion de informacion visual en local.
- Prototipado de razonamiento asistido por chat: usar la plantilla nativa con `--jinja` y contexto de 16.384 tokens para tareas de analisis y sintesis en escritorio.
- Evaluacion de cuantizaciones: servir la misma infraestructura con proxies Q8_0 y comparar KLD (0,602 wiki / 0,882 dominio) y top-1 para decidir la cuantizacion en produccion.
- Generacion de codigo y documentacion tecnica offline: la imatrix incluye un 25% de codigo, y el modelo puede servirse sin conectividad en estaciones de trabajo con RAM abundante.
- Investigacion sobre cuantizacion por importancia: reproducir la ladder UD (814 entradas, 2.000 chunks de 512 tokens) para estudiar el efecto del BW en MoE sobre calidad medida por KLD.
- Aplicaciones multilingues en ruso: la model card confirma respuesta y razonamiento correctos en ruso en modo chat, util para asistencia tecnica en ese idioma.

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos son la KLD frente a un proxy Q8_0 y las sondas de finalizacion de la propia model card:

| Metrica | Valor |
|---|---|
| KLD vs Q8_0 (wiki) | 0,602 ± 0,018, top-1 77,2% |
| KLD vs Q8_0 (dominio) | 0,882 ± 0,025, top-1 76,4% |
| Sondas de finalizacion cruda | 8/9 (la fallida es artefacto de modo en ruso) |
| BPW | ~3,75 |
| Tamano del archivo | 96,2 GiB (103.304.971.104 B) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- RAM/VRAM estimada para inferencia: el GGUF de texto ocupa 96,2 GiB y el `mmproj` 927 MiB; con memoria unificada se recomienda un equipo con al menos 128 GB (Strix Halo con Ryzen AI Max+ 395) y margen para el contexto.
- GPU recomendadas segun la model card: Radeon 8060S iGPU en Strix Halo (Ryzen AI Max+ 395); no se documentan GPU dedicadas con 96 GiB de VRAM.
- Cabio en GPU consumer: no cabe en tarjetas de 24 GB (RTX 4090); solo es viable con memoria unificada o descarga a disco con expertos en CPU via `-ncmoe <n_layer>`.
- Opciones de despliegue: llama.cpp master (texto e imagen, sin parches) y `llama-server` con Vulkan; `-c`, `-ngl`, `-ncmoe`, `-fit off` obligatorio en Strix Halo por el limite de 1 GiB de carve-out de VRAM, `-lm mmap`, `-ctk q8_0`, `-ctv q8_0`, `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay alternativas comparables documentadas en la informacion disponible. La model card cita cuantizaciones de referencia de estilo AngelSlim (123 entradas, 73 chunks), pero sin datos de tamano, KLD ni licencia para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-DIY-UD-IQ3_S | no disponible (MoE) | no disponible | KLD 0,602 wiki / 0,882 dominio | no disponible | GGUF en Hugging Face |
| tencent/Hy4.1-flash (BF16 base) | no disponible | no disponible | referencia de la KLD (proxy Q8_0) | no disponible | Hugging Face |
| Cuantizaciones de referencia AngelSlim | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no documentada: falta licencia explicita en la model card, por lo que no se puede confirmar el uso comercial de esta cuantizacion ni del modelo base.
- Tamano elevado: 96,2 GiB de pesos; sin 128 GB de memoria unificada la ejecucion seria inviable.
- Requisito de `-fit off` en Strix Halo: el auto-fitter de buffers empaqueta composites de mas de 1 GiB en el carve-out de 1 GiB de VRAM y falla.
- Los expertos se ejecutan en CPU por diseno (`-ncmoe`), lo que limita throughput frente a una GPU dedicada.
- Idioma: solo se confirma comportamiento correcto en ruso en modo chat; el ingles y otros idiomas no estan verificados en la model card.
- Riesgo de alucinacion: no evaluado con benchmarks estandar; la unica medida de calidad es la KLD frente a un proxy Q8_0.
- Sonda fallida en ruso en modo de finalizacion cruda (artefacto de modo, no de calidad del modelo, segun el autor).
- Publicacion comunitaria con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa conocida.
- Imagen: la vision requiere cargar el `mmproj` F16 (927 MiB) y depende de llama.cpp master.

## Enlaces

- Hugging Face: https://huggingface.co/naualex2023/Hy4.1-Flash-DIY-UD-IQ3_S
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Dataset de calibracion imatrix: https://huggingface.co/datasets/naualex2023/hy4-imatrix-calibration-mix
- Documentacion citada en la model card: `PLAN.md` (dentro del repositorio del autor)
- Otros enlaces relevantes: no disponibles
