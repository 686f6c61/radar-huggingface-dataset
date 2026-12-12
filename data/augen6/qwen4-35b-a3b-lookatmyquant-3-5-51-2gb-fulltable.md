# augen6/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable es una cuantizacion extrema del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. El autor de esta variante, augen6, aplica la tecnica LookAtMyQuant para comprimir el modelo base en un checkpoint de streaming desde disco que ocupa 51,2 GB en almacenamiento pero requiere solo 3,5 GB de RAM en pico durante la inferencia, manteniendo las tablas dispersas (embedding de tokens y tabla n-gram compartida) intactas en BF16 de 16 bits sobre disco.

El modelo resuelve el problema de ejecutar un MoE de 35 mil millones de parametros totales en hardware con memoria muy limitada, incluyendo Apple Silicon y GPUs de consumo, mediante un esquema de pesos calientes residentes (2,79 GB) mas una cache LRU de expertos frios de 256 MB y una ventana de contexto KV de aproximadamente 0,45 GB. La relevancia actual radica en que demuestra que es posible conservar buena parte de la calidad del modelo original (84,41% en la suite xhigh de 1.419 completaciones) con una huella de memoria de un orden de magnitud inferior.

La ficha describe las especificaciones tecnicas, la arquitectura MoE con enrutadores conmutables, los modos de router stock, balanced y fast, y las capacidades de decodificacion especulativa nativa (MTP) y vision multimodal opcionales. Se trata de un artefacto de investigacion con muy baja adopcion (0 descargas, 0 likes en el momento de la consulta) y licencia no declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con enrutadores conmutables; checkpoint de streaming desde disco LookAtMyQuant |
| Parametros totales | 35B (modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LookAtMyQuant en modos stock, balanced y fast; tablas dispersas en BF16 16 bits; vision en tiers 2.5bpw, 4.0bpw, 5.5bpw y bf16; MTP companion en 3 bits |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | Checkpoint propietario LookAtMyQuant (libreria trellis); tablas n-gram BF16 en repositorio separado |
| Tamano del repo | 13,0 GB |
| Huella en disco | 51,2 GB (split); tabla n-gram compartida 40,96 GB adicionales |
| RAM en pico | 3,50 GB (2,79 GB pesos calientes + 256 MB cache LRU + ~0,45 GB KV y runtime) |
| VRAM en pico (H100) | 3,28 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos por token. Esta variante no reentrena el modelo: parte de los pesos verificados de LookAtMyQuant v3 (11,8 GB FullTable) y los reorganiza en un checkpoint dividido que separa pesos calientes residentes en memoria (capas densas, cabeza de salida, enrutadores conmutables y los 644 expertos enrutados mas calientes) de los pesos frios, que se leen bajo demanda desde flash mediante una cache LRU de 256 MB.

La innovacion tecnica principal es el streaming de tablas dispersas: el embedding de tokens de entrada (1,02 GB) se transmite con 0 MB de RAM adicional y la tabla n-gram compartida de capa 1 (40,96 GB en BF16) reside en un repositorio separado y se descarga y cachea una sola vez sin coste de memoria. El autor reporta que en modo stock todos los pesos de expertos, enrutadores y tablas dispersas coinciden con la version FullTable de 11,8 GB. El checkpoint incluye soporte opcional de decodificacion especulativa nativa (Multi-Token Prediction, MTP) mediante un companion de 373,6 MB en 3 bits con 3,054 tokens por paso de verificacion, y vision multimodal a traves de un repositorio separado. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento matematico: el autor reporta 96,33% en AIME 2025 en la suite xhigh.
- Razonamiento cientifico de nivel avanzado: 86,03% en GPQA Diamond.
- Generacion de codigo: 70,86% en LiveCodeBench v6.
- Modo de razonamiento con etiquetas think (mencionado en la model card como held-out thinking KL).
- Decodificacion especulativa nativa opcional mediante MTP (lossless greedy y muestreo por temperatura), activable con `--mtp`.
- Vision multimodal opcional mediante `--image <path-or-url>`, con tiers de precision 2.5bpw, 4.0bpw, 5.5bpw y bf16, y modos de memoria auto, offload, stream, resident y cpu.
- Enrutamiento conmutable en tres modos (stock, balanced, fast) que intercambian tasa de acierto de cache por velocidad de decodificacion.
- Soporte de ejecucion en Apple Silicon (MLX) y NVIDIA CUDA.
- Capacidades multilingues limitadas: solo se declara ingles (en).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de 35B en portatiles con Apple Silicon: el checkpoint permite cargar el modelo con 3,5 GB de RAM en pico usando MLX, de modo que un MacBook con 16 GB puede ejecutar un modelo que de otro modo requeriria decenas de gigabytes de memoria unificada.
- Despliegue en GPUs de consumo con VRAM limitada: con 3,28 GB de VRAM en pico en H100, el modelo es viable en tarjetas de 8 GB o menos mediante el modo de streaming desde disco, aunque con throughput bajo (2,0 a 2,5 tokens/s en H100 CLI).
- Razonamiento matematico asistido en entornos con restricciones de memoria: el 96,33% en AIME 2025 lo hace adecuado para resolver problemas paso a paso en cuadernos o herramientas locales sin depender de la nube.
- Analisis de graficos e imagenes con vision opcional: el flag `--image` con modo `offload` o `stream` permite procesar charts o capturas sin mantener el codificador visual residente durante la decodificacion de texto.
- Investigacion sobre cuantizacion y streaming de pesos: el checkpoint sirve como banco de pruebas para estudiar el compromiso entre tasa de acierto de cache LRU, lecturas de flash por token y calidad (KL retenido), con modos de router medibles.
- Generacion de codigo en entornos aislados o air-gapped: el modelo puede ejecutarse localmente desde disco sin conexion una vez cacheada la tabla n-gram, util para pipelines que no pueden enviar datos a APIs externas.
- Prototipado de decodificacion especulativa: el companion MTP de 373,6 MB permite experimentar con verificacion multi-token en hardware modesto y comparar latencias frente a decodificacion autoregresiva estandar.

## Benchmarks y rendimiento

Resultados reportados por el autor para el modo stock sobre la suite xhigh de 1.419 completaciones:

| Benchmark | Resultado (modo stock) |
|---|---|
| Suite xhigh (agregado) | 84,41% |
| AIME 2025 | 96,33% |
| GPQA Diamond | 86,03% |
| LiveCodeBench v6 | 70,86% |
| PopQA (entidades raras) | 25,56% |
| KL factual long-tail (held-out) | 0,7426 |

Rendimiento por modo de router, verificado en NVIDIA H100 CUDA con lookatmyquant v0.6.2:

| Modo de router | Acierto RAM+LRU (%) | Lectura de flash por token (MB) | KL thinking held-out (nats/tok) | VRAM pico H100 (GB) | Decodificacion H100 CLI (tokens/s) |
|---|---:|---:|---:|---:|---:|
| stock (por defecto) | 38,9 | 195,4 | 0,0176 | 3,28 | 2,0 |
| balanced | 60,5 | 128,0 | 0,0400 | 3,28 | 2,4 |
| fast | 76,4 | 78,1 | 0,0470 | 3,28 | 2,5 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de la misma categoria.

## Requisitos de hardware

- RAM en pico: 3,50 GB (2,79 GB pesos calientes + 256 MB cache LRU de expertos frios + ~0,45 GB de KV y runtime).
- Almacenamiento: 51,2 GB para el checkpoint split mas 40,96 GB de la tabla n-gram compartida (54,01 GB total en disco segun el autor), con descarga opcional de la variante compacta de 19,93 GB.
- VRAM en pico en NVIDIA H100: 3,28 GB asignados, con 0 MB extra para la tabla n-gram BF16 de 40,96 GB.
- GPUs recomendadas: NVIDIA H100 para el rendimiento medido; cualquier GPU CUDA con al menos 4 GB de VRAM libre en teoria podria ejecutarlo, aunque el throughput no esta medido en esas configuraciones.
- Apple Silicon: soportado via MLX con `lookatmyquant >= 0.6.2`.
- Cabe en GPU de consumo: si, por huella de VRAM, aunque el cuello de botella sera el ancho de banda de disco (195,4 MB de lectura de flash por token en modo stock).
- Opciones de despliegue: libreria propietaria lookatmyquant (CLI `lamq generate`) con backends MLX y CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,0 tokens/s en modo stock, 2,4 en balanced y 2,5 en fast sobre H100 CLI; con MTP opcional se reportan 3,054 tokens por paso de verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, 0 descargas | Cuantizacion extrema con streaming desde disco, 3,5 GB RAM pico |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar; requiere mucha mas memoria |
| Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Version de referencia del mismo autor; pesos identicos en modo stock |
| Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Variante compacta de descarga de 19,93 GB |

No se dispone de datos de benchmarks de modelos alternativos de otros desarrolladores en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican terminos de uso comercial, por lo que no debe asumirse permiso para produccion sin consultar al autor y al modelo base.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.
- Throughput muy bajo: 2,0 a 2,5 tokens/s en H100, lo que limita su uso a escenarios interactivos ligeros o por lotes, no a servicios de alta concurrencia.
- Dependencia de disco: el modo stock lee 195,4 MB de flash por token; en almacenamiento lento (HDD, red) la latencia se degradara de forma severa.
- Dependencia de una libreria propietaria: requiere lookatmyquant >= 0.6.2 (y >= 0.7.0 para MTP), sin soporte documentado en ecosistemas estandar como vLLM, llama.cpp u Ollama.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea inferior.
- Riesgo de alucinacion: el 25,56% en PopQA y el KL factual long-tail de 0,7426 indican perdida de fidelidad en conocimiento de entidades raras respecto al modelo completo.
- Compromiso calidad-velocidad: los modos balanced y fast reducen la tasa de acierto de cache pero aumentan el KL de 0,0176 a 0,0400 y 0,0470 nats/token, es decir, degradan la fidelidad del razonamiento.
- Vision y MTP son opcionales y descargan repositorios adicionales; su calidad no esta cuantificada en la model card.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Artefacto de investigacion: el nombre y la estructura del repositorio sugieren un experimento de cuantizacion, no un modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LookAtMyQuant v3 11.8 GB FullTable: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Variante compacta 17.1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Companion MTP: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Repositorio de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la libreria lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
