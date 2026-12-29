# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw es una cuantizacion agresiva (3 bits por peso, formato STQ) del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario hletrd. El modelo base es un transformer causal multimodal (texto e imagen) de arquitectura MoE con 35.000 millones de parametros totales, 3.000 millones activos, 20.000 millones adicionales en embeddings n-gram (PLE) y 2.000 millones en un drafter MTP para decodificacion especulativa. La variante "Uncensored" aplica ortogonalizacion direccional de rango 3 sobre las capas 14-39 para reducir los rechazos del modelo (la tasa de rechazo en HarmBench-200 cae del 97,5% al 7,5%), y la cuantizacion STQ 3bpw reduce el tronco a 3,15 GiB para ejecucion en Apple Silicon Metal mediante el runtime sushi 1.9.2+.

El paquete completo incluye el tronco cuantizado (8-bit/STQ, 3,15 GiB), un drafter MTP (387,8 MiB), la torre de vision en BF16 y una tabla n-gram PLE en BF16 que se transmite por streaming (38,15 GiB). El total de pesos en GPU es de 14,92 GiB y en disco de 53,07 GiB. Esta pensado para equipos con memoria unificada limitada (24 GB o mas de Apple Silicon), donde un modelo de 35B en BF16 no cabria. Su relevancia actual radica en que demuestra que es posible ejecutar un MoE multimodal de 35B con contexto nativo de 1.000.000 de tokens en hardware de consumo, a costa de una perdida de calidad medible (KL media de 0,072 frente al BF16 abliterated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (atencion lineal + atencion dispersa) con encoder de vision, embeddings n-gram (PLE) y drafter MTP |
| Parametros totales | 35B (3B activados) + 20B en embeddings n-gram + 2B en MTP |
| Parametros activos | 3B (por token, segun la model card del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun Qwen4) |
| Tipos de cuantizacion | STQ 3bpw (tronco a 8-bit/STQ, 3,15 GiB); torre de vision y tabla PLE en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 57,0 GB); compatible con runtime sushi 1.9.2+ para Apple Silicon Metal |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa, disenada para reducir la huella de la cache KV en secuencias largas y habilitar una ventana de contexto nativa de 1.000.000 de tokens. Combina un MoE de 35B con 3B activos con embeddings n-gram (PLE) de 20B parametros que mejoran la calidad sin coste adicional de computo ni de memoria del acelerador, y un modulo MTP (multi-token prediction) de 2B que actua como drafter para decodificacion especulativa. El modelo incluye tambien un encoder de vision, por lo que el pipeline es image-text-to-text. Segun la model card, Qwen4 se entreno con tecnicas de pre-entrenamiento y post-entrenamiento orientadas a capacidades agenticas de largo horizonte y a la eficiencia de tokens (menos rondas de interaccion y razonamiento mas conciso).

Sobre esta base, hletrd aplica dos modificaciones: (1) abliteration mediante ortogonalizacion direccional de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision; y (2) cuantizacion STQ a 3 bpw del tronco, con la tabla n-gram PLE transmitida por streaming desde disco en BF16. El autor reporta que la cuantizacion a 3 bpw cae por debajo de 4,5 bpw y esta destinada a entornos con memoria limitada; la calidad se mide como divergencia KL frente al BF16 abliterated en WikiText-2, chat y texto reservado con contexto 512.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) gracias al encoder de vision.
- Razonamiento de multiples pasos y modo de pensamiento (thinking mode), con niveles de esfuerzo separados segun la model card de Qwen4.
- Capacidades agenticas de largo horizonte: tareas sostenidas con planificacion y ejecucion prolongada.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales.
- Soporte de function calling y tool calling (mencionado en la informacion sobre la API oficial de Qwen Cloud).
- Contexto nativo de 1.000.000 de tokens, con inferencia mas rapida y cache KV reducida gracias a la atencion lineal y dispersa.
- Multilingue: no se detallan los idiomas en la informacion disponible.
- Decodificacion especulativa con drafter MTP de 2B incluido en el repo.

## Casos de uso

- Asistencia de programacion en portatiles Apple Silicon: el tronco STQ de 3,15 GiB y una GPU de 14,92 GiB permiten ejecutar un MoE de 35B con tool calling en un Mac de 24 GB o mas de memoria unificada, integrándolo en editores o agentes de codigo locales sin servidor remoto.
- Analisis de documentos largos y repositorios completos: la ventana nativa de 1.000.000 de tokens permite cargar bases de codigo, contratos o normativas extensas sin fragmentacion agresiva, con la cache KV reducida por la atencion lineal.
- Agentes autonomos de larga duracion: las capacidades de largo horizonte de Qwen4 permiten tareas de varios pasos con multiples llamadas a herramientas, adecuadas para automatizacion de tareas de conocimiento en local.
- Interaccion multimodal imagen-texto: la torre de vision en BF16 permite describir capturas, diagramas o interfaces de usuario y generar codigo asociado, por ejemplo para prototipos frontend a partir de maquetas.
- Investigacion sobre desalineacion y seguridad: la variante abliterated, con la tasa de rechazo en HarmBench-200 reducida del 97,5% al 7,5%, sirve para estudios de jailbreaking, robustez y analisis de sesgos, no para despliegues que requieran filtros de seguridad.
- Generacion de texto creativo sin restricciones: el modelo esta orientado a usos de escritura creativa y generacion de contenido sin rechazos, en entornos controlados y con revision posterior.
- Experimentos de cuantizacion extrema: el repo y las graficas de KL frente a tamano de expertos enrutados ofrecen un caso de estudio para evaluar el compromiso calidad-memoria en MoE de 35B por debajo de 4,5 bpw.

## Benchmarks y rendimiento

Los benchmarks de capacidad se midieron sobre el modelo BF16 (no sobre los ficheros cuantizados de este repo), con el razonamiento desactivado, comparando el modelo original con la version uncensored:

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,45% | 96,21% | 72,53% | 85,25% | 80,41% |
| Uncensored | 82,29% | 95,15% | 72,70% | 85,12% | 80,59% |

Metricas de abliteration (model card del autor):

| Metrica | Original | Abliterated |
|---|---:|---:|
| Rechazos HarmBench-200 | 97,5% | 7,5% |
| Rechazos en thinking (sobre respuestas que completaron razonamiento) | 96,7% (29/30) | 8,3% (1/12, sobre 30 prompts) |
| Rechazos Alpaca-200 | 0,5% | 0,0% |

Calidad de la cuantizacion STQ 3bpw frente al BF16 abliterated (contexto 512):

| Tier | Expertos enrutados | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| STQ 3bpw | 12,23 GB | 0,072168 | 0,090446 / 88,04% | 0,043285 / 90,45% | 0,082774 / 85,36% |

Los benchmarks de MTP estan en BENCHMARKS.md del repo, sin datos numericos extraidos en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 24 GB o mas en Apple Silicon (14,9 GiB de pesos en GPU, con 38,1 GiB de tabla n-gram PLE transmitida por streaming desde disco).
- No es compatible con GPU discretas NVIDIA de forma directa segun la informacion disponible: el repo esta empaquetado para Apple Silicon Metal con sushi 1.9.2+.
- Tamano del repo en disco: 57,0 GB (tronco 3,15 GiB + drafter 387,8 MiB + torre de vision BF16 + tabla PLE BF16 de 38,15 GiB).
- Despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta no indica soporte para esos runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de la model card: el recuento de parametros esta sin verificar; no se deben inferir tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw | 35B (3B activos) + 20B PLE + 2B MTP | 1.000.000 tokens | KL 0,072 frente a BF16 abliterated; MMLU 82,29% (BF16 uncensored) | Apache 2.0 | Hugging Face, runtime sushi (Apple Silicon) |
| Qwen4-35B-A3B (base oficial) | 35B (3B activos) + 20B PLE + 2B MTP | 1.000.000 tokens | MMLU 82,45%, GSM8K 96,21%, ARC-C 72,53%, HellaSwag 85,25%, IFEval 80,41% | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang, TokenSpeed |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16) | 35B (3B activos) + 20B PLE + 2B MTP | 1.000.000 tokens | MMLU 82,29% (referencia de la cuantizacion) | Apache 2.0 | Hugging Face |
| Qwen4-Max (serie Qwen4) | No disponible | No disponible | No disponible | No disponible | Blog de Qwen |

## Limitaciones y advertencias

- La abliteration reduce los rechazos a proposito (7,5% en HarmBench-200): el modelo no esta alineado para rechazar peticiones daninas y no debe desplegarse en aplicaciones orientadas al publico sin filtros adicionales.
- La cuantizacion a 3 bpw introduce una perdida medible de calidad (KL media de 0,072 y top-1 del 85,36% en texto reservado frente al BF16 abliterated); el autor la recomienda solo para entornos con memoria limitada.
- La tabla n-gram PLE se transmite por streaming (38,15 GiB): el rendimiento dependera de la velocidad del disco y no todo el modelo reside en memoria.
- El repo esta empaquetado solo para Apple Silicon Metal (sushi 1.9.2+); no se confirma compatibilidad de esta cuantizacion con vLLM, llama.cpp u Ollama.
- No se han detallado los idiomas soportados; el rendimiento multilingue no esta verificado.
- Los datos de sesgos, alucinacion y robustez fuera de los benchmarks citados no estan disponibles.
- Licencia Apache 2.0 con archivos LICENSE y NOTICE; requiere conservar atribucion y avisos de modificacion de Qwen.
- El recuento de parametros esta sin verificar segun la advertencia del repo; las cifras de hardware son las declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos BF16 uncensored: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Benchmarks de MTP: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-3bpw/blob/main/BENCHMARKS.md
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- API oficial Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
