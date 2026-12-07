# mainlobelabs/Qwen4-35B-A3B-Uncensored-mainlobe-W5

## Resumen

Qwen4-35B-A3B-Uncensored-mainlobe-W5 es un contenedor de cuantizacion de un solo fichero (formato `.rad`, 46,3 GB) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es la version abliterada del Qwen/Qwen4-35B-A3B. Lo publica el laboratorio mainlobelabs y su proposito es ofrecer una version de 5 bits del modelo base lista para servir en hardware AMD RDNA4 (gfx1201), concretamente en dos tarjetas Radeon AI PRO R9700 de 32 GB con paralelismo tensorial 2. La cuantizacion es GPTQ de 5 bits para los expertos enrutados y int8 para el tronco.

El modelo subyacente es un transformer de tipo MoE con 35B parametros totales y 3B activos por token, con capacidades de razonamiento, tool calling y vision (pipeline image-text-to-text). La version uncensored elimina el comportamiento de rechazo mediante ablacion direccional en el modelo original, de modo que produce contenido que el Qwen original declina generar. El contenedor incluye tokenizer, plantilla de chat con niveles de esfuerzo (`off`, `low`, `high`, `xhigh`), cabeza MTP para decodificacion especulativa y torre de vision en bf16.

La relevancia actual radica en que es una de las primeras publicaciones que empaqueta un MoE de este tamano para el ecosistema AMD ROCm/RDNA4 mediante el motor Radiance (fork mainlobe-rdna), un nicho tradicionalmente dominado por CUDA. No obstante, no carga en transformers, vLLM, SGLang ni llama.cpp: solo funciona con el motor propietario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con atencion Gated DeltaNet, atencion dispersa de 4 tokens y cabeza MTP |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 5 bits (expertos enrutados), int8 (tronco), FP8 E4M3 (embeddings n-gram y proyecciones), 2 bits (cabeza MTP), bf16 (normas, router, token embedding, torre de vision) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (un solo fichero, 46,3 GB); no compatible con safetensors, GGUF ni MLX |
| Tamano del repositorio | 46,3 GB |
| Biblioteca | radiance |
| Hardware objetivo | 2x AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB), tensor parallel 2 |
| Motor de inferencia | mainlobe-rdna (fork de Radiance), tag `qwen4-35b-a3b-2026-12` |
| Revision del modelo base | `15ce532f` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. La arquitectura incorpora atencion Gated DeltaNet (una variante de atencion lineal con estado recurrente), atencion dispersa con pagina de 4 tokens y 8 cabezas de consulta por cabeza KV, y una cabeza MTP (multi-token prediction) que se usa como drafter para decodificacion especulativa. El contenedor incluye la torre de vision en bf16, lo que habilita entrada de imagen y video, aunque el autor indica que no la ha evaluado.

El proceso de cuantizacion es el aspecto mas documentado. Los expertos enrutados (40 capas x 256 expertos, proyecciones gate_up y down) se cuantizan a 5 bits con GPTQ usando un codebook no lineal de 32 niveles, escala E4M3 por cada 64 entradas y una transformada de Walsh-Hadamard de 128 puntos. La tabla de embeddings n-gram por capa se guarda en FP8 E4M3 con escala fija 2^-7. La calibracion de GPTQ reutiliza matrices de Gram de expertos registradas sobre un contenedor round-to-nearest de 4 bits del Qwen4-35B-A3B original (ya que la ablacion modifica 78 tensores), sobre unos 4,0M tokens prellenados de datasets publicos: trayectorias OpenHands de SWE-rebench, hermes-function-calling-v1, ToolACE, commitpackft, self-oss-instruct-sc2, ultrachat_200k, oasst2, NuminaMath-CoT, PG-19, aya_dataset, Wikipedia, hh-rlhf red-team y BeaverTails, ademas de dos volcados de codigo fuente. La ablacion direccional se aplico en el modelo upstream, no en esta cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) en la plantilla de chat.
- Tool calling y function calling, segun los datasets de calibracion (hermes-function-calling-v1, ToolACE) y las capacidades del modelo base.
- Razonamiento agentico: las trayectorias OpenHands de SWE-rebench en la calibracion sugieren soporte para tareas de agente de codigo.
- Generacion de codigo y matematicas, apoyada por NuminaMath-CoT y los volcados de codigo fuente en la calibracion.
- Vision: pipeline image-text-to-text con torre de vision bf16 incluida, aunque el autor no la ha evaluado.
- Decodificacion especulativa mediante la cabeza MTP incluida en el contenedor.
- Capacidad multilingue limitada: la model card solo declara `en`.
- Modo uncensored: sin rechazos explicitos en un conjunto de 600 prompts maliciosos/benignos segun el autor.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE abliterado frente al original, comparando respuestas en conjuntos de prompts maliciosos y benignos, dado que el autor reporta ausencia de rechazos explicitos en 600 prompts.
- Despliegue en infraestructura AMD: organizaciones con racks de Radeon AI PRO R9700 pueden servir un MoE de 35B en 2 GPU de 32 GB sin depender de CUDA, usando el motor mainlobe-rdna con paralelismo tensorial 2.
- Generacion de codigo en pipelines internos: el soporte de tool calling y la calibracion con trayectorias OpenHands lo hacen adecuado para agentes de codigo, aunque requiere el motor Radiance y no se integra con vLLM ni llama.cpp.
- Razonamiento con esfuerzo configurable: los niveles `low`/`high`/`xhigh` de la plantilla permiten ajustar el coste computacional por consulta en tareas de analisis o matematicas.
- Procesamiento de documentos con imagen: la torre de vision incluida permite entrada image-text-to-text para extraccion de informacion de capturas o documentos escaneados, si bien el autor no ha validado esta ruta.
- Experimentacion con decodificacion especulativa: la cabeza MTP de 2 bits incluida sirve para medir el impacto del drafting especulativo en latencia dentro del motor Radiance.
- Fine-tuning o destilacion sobre un modelo sin censura: util para investigadores que necesitan un modelo base que no rechace dominios sensibles (seguridad ofensiva, contenido para adultos) y que acepten las advertencias de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un estudio interno (`studies/qwen4-35b-a3b` en mainlobe-model-benchmark) y una prueba de rechazos sobre 600 prompts, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM: el contenedor ocupa 46,3 GB en disco; el autor lo sirve en 2x Radeon AI PRO R9700 de 32 GB (64 GB totales) con tensor parallel 2.
- Memoria de host: aproximadamente 30 GiB fijados (tabla n-gram de 19,07 GiB, snapshots de estado lineal de 5,4 GiB, token embedding, torre de vision y pool de host), mas hasta 24 GiB para la cache de prefijos en host.
- GPU recomendadas: exclusivamente AMD RDNA4 gfx1201 (Radeon AI PRO R9700). No hay soporte documentado para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional; requiere el par de R9700 o hardware RDNA4 equivalente con ROCm 10.1.
- Despliegue: solo mediante el motor mainlobe-rdna (fork de Radiance) compilado con Docker BuildKit y clang de ROCm; servidor compatible con OpenAI en el puerto 8000. No funciona en vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo indica un tiempo de carga de unos 30 s con cache de paginas caliente y un limite de potencia de 210 W por tarjeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-mainlobe-W5 | 35B totales / 3B activos | no disponible | Radiance `.rad` (5 bits GPTQ + int8) | apache-2.0 | 2x Radeon AI PRO R9700 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (bf16) | 35B totales / 3B activos | no disponible | safetensors bf16 | apache-2.0 | GPU con suficiente VRAM; compatible con transformers/vLLM/SGLang/llama.cpp |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | safetensors | no disponible | ecosistema estandar |
| Cuantizaciones GGUF/MLX del modelo uncensored | 35B totales / 3B activos | no disponible | GGUF / MLX | apache-2.0 | llama.cpp, Ollama, Apple Silicon |

La diferencia principal frente a las alternativas es el empaquetado para AMD RDNA4 y la cuantizacion mixta (5 bits en expertos, int8 en tronco), a cambio de perder portabilidad: el fichero `.rad` solo se carga con el motor del autor.

## Limitaciones y advertencias

- Modelo uncensored: la ablacion direccional elimina los rechazos; el autor reporta cero rechazos explicitos en 600 prompts maliciosos/benignos. No es apto para despliegues publicos sin moderacion externa.
- Portabilidad nula: no carga en transformers, vLLM, SGLang ni llama.cpp; requiere compilar el fork mainlobe-rdna y disponer de hardware gfx1201.
- Solo ingles declarado; el rendimiento en castellano no esta documentado.
- La torre de vision esta incluida pero no evaluada por el autor; no hay garantias de calidad en tareas image-text-to-text.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad.
- La calibracion reutiliza estadisticas del modelo original, no del abliterado, lo que puede introducir desviaciones en los 78 tensores modificados por la ablacion.
- La cabeza MTP se redondea a nearest (2 bits) sin matrices de Gram, por lo que la calidad del drafting especulativo puede ser inferior a la de una cuantizacion calibrada.
- Licencia apache-2.0 en el contenedor, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha; es una publicacion reciente y poco validada por la comunidad.
- El limite de potencia de 210 W por tarjeta y la dependencia de ROCm 10.1 condicionan el rendimiento y la estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mainlobelabs/Qwen4-35B-A3B-Uncensored-mainlobe-W5
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor mainlobe-rdna: https://github.com/mainlobelabs/mainlobe-rdna
- Estudio de benchmarks: https://github.com/mainlobelabs/mainlobe-model-benchmark
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Receta de conversion: `qwen4-35b-a3b-uncensored-w5gptq.recipe` (incluida en el repositorio de Hugging Face)
