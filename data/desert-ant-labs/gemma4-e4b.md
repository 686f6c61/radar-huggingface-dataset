# desert-ant-labs/gemma4-e4b

## Resumen

Gemma 4 E4B es un modelo de lenguaje compacto de Google DeepMind con 4B de parametros efectivos, disenado para chat local en dispositivos. Este repositorio, publicado por desert-ant-labs, no contiene el modelo original sino sus pesos convertidos al formato `.antk` del Desert Ant SDK, una libreria de inferencia multiplataforma que cubre iOS, macOS, tvOS, visionOS, Android, Linux y Windows con backends Metal, CUDA, Vulkan y CPU. El modelo base es `google/gemma-4-E4B-it`, bajo licencia Apache-2.0.

La relevancia de esta publicacion radica en que empaqueta el modelo en dos ediciones cuantizadas de menos de 4 bits (Silver, 5,59 GB, y Standard NL4, 5,75 GB) junto con dos cabezas de decodificacion especulativa (MTP de Google y EAGLE-3), lo que permite ejecutar un modelo de 4B efectivos en equipos con 8 GB o mas de memoria, incluidos telefonos. El SDK reporta 113 tokens/s en un Mac mini M6 y 539 tokens/s en una RTX 5090 con drafting activado.

El estado declarado es Beta, con 143 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 27,5 GB, muy por encima del tamano de los pesos individuales, lo que sugiere que conserva ediciones y versiones historicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 E4B-it; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el nombre indica 4B efectivos; el total no se especifica) |
| Parametros activos | 4B efectivos (segun denominacion E4B; no se confirma si es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Sub-4-bit mixta NL3/NL4 (Silver: capas 0-23 y 41 a 4 bits, FFN interiores 24-40 a 3 bits, atencion a 4 bits); 4-bit no lineal NL4 con embeddings PLE a 8 bits (Standard); cabezas draft MTP y EAGLE-3 a 4 bits |
| Idiomas soportados | Ingles y multilingue (sin listado de idiomas concretos) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` (formato propietario del Desert Ant SDK); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se detalla si emplea atencion estandar o alguna variante, ni el numero de capas, dimensiones o cabezas. Si se deduce de la descripcion de las cuantizaciones que el modelo tiene al menos 42 capas (se mencionan las capas 0-23, 24-40 y 41), con capas que poseen KV cache y capas FFN interiores, y que usa embeddings PLE (per-layer embeddings) a 8 bits en la edicion Standard. El modelo base es instruction-tuned (`-it`), pero no se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de este repositorio es el soporte de decodificacion especulativa mediante dos cabezas draft: el asistente MTP de Google (51,0 MB) y una cabeza EAGLE-3 cuantizada a 4 bits NL4 (90,2 MB). Segun las mediciones del autor, el drafting eleva el rendimiento de 360 a 539 tokens/s en RTX 5090 y de 56,7 a 113 tokens/s en Mac mini M6, es decir, aproximadamente un 50% y un 100% de mejora respectivamente. Tambien se menciona un modo de razonamiento ("thinking mode") accesible desde la guia del SDK, aunque no se detallan sus caracteristicas.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue, orientada a chat diario, redaccion y resumen.
- Modo de razonamiento ("thinking mode") documentado en la guia del SDK; no se especifica si usa etiquetas think.
- Decodificacion especulativa con cabezas draft MTP y EAGLE-3 para acelerar la generacion.
- Streaming de tokens mediante API Swift (`LLM.stream`) y Kotlin (`llm.stream`).
- Sesiones multi-turno con gestion de contexto por parte del SDK.
- Ejecucion en iOS, macOS, tvOS, visionOS, Android, Linux y Windows con backends Metal, CUDA, Vulkan y CPU.
- Entrada exclusivamente de texto: no se mencionan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Chat local en portatiles y sobremesas: con 5,59 GB de pesos en la edicion Silver, el modelo cabe en equipos con 8 GB o mas de memoria y permite conversaciones privadas sin conexion, lo que lo hace adecuado para asistencia personal y redaccion.
- Asistentes integrados en aplicaciones iOS y Android: el SDK expone APIs nativas Swift y Kotlin, de modo que una app movil puede cargar el modelo y ofrecer resumenes o chat sin depender de la nube.
- Resumen de documentos en el dispositivo: la model card lo recomienda explicitamente para summarization en telefonos y ordenadores, evitando enviar contenido sensible a servidores externos.
- Redaccion asistida sin conexion: para entornos con conectividad limitada o requisitos de privacidad (aulas, sanidad, administracion), el modelo genera y reescribe texto localmente.
- Aceleracion de inferencia en servidores de borde: con la cabeza EAGLE-3 y drafting activado se alcanzan 539 tokens/s en una RTX 5090, lo que permite servir a varios usuarios concurrentes en hardware de gama alta de consumo.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye cifras de Desert Ant, llama.cpp y MLX sobre el mismo modelo, util para decidir el runtime en funcion del dispositivo (por ejemplo, llama.cpp es mas rapido en RTX 5090 con 626 frente a 539 tokens/s, mientras Desert Ant lidera en Mac mini M6 con 113 frente a 108 y 50,0).
- Integracion en pipelines de CI para benchmarking: el comando `da bench gemma-4-e4b --share` permite medir el rendimiento del modelo en cada dispositivo de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo proporciona mediciones de velocidad de decodificacion:

| Dispositivo | Desert Ant (tokens/s) | llama.cpp (tokens/s) | MLX (tokens/s) |
|---|---:|---:|---:|
| NVIDIA RTX 5090 (32 GB, CUDA) | 539 | 626 | no disponible |
| Mac Studio M3 Ultra (96 GB) | 221 | no disponible | no disponible |
| Mac mini M5 Pro (24 GB) | 154 | no disponible | no disponible |
| MacBook Pro M4 Max (36 GB) | 138 | no disponible | no disponible |
| Mac mini M6 (32 GB) | 113 | 108 | 50,0 |
| AMD Radeon 780M (30 GB, Vulkan) | 63,7 | 61,7 | no disponible |
| Mac mini M1 (16 GB) | 40,9 | no disponible | no disponible |

Metodologia declarada: 256 tokens generados tras cuatro prompts (codigo, matematicas, JSON y prosa, de 50-61 tokens cada uno), decodificacion greedy sin token de parada; cada cifra es la media de las medianas de los cuatro prompts sobre 5 ejecuciones alternas (3 en Vulkan y para MLX en Mac mini M6; 9 para llama.cpp en RTX 5090). Sin drafting, Desert Ant obtiene 360 tokens/s en RTX 5090 (frente a 271 de llama.cpp Q4_K_M y 282 de UD-Q3_K_XL), 56,7 en Mac mini M6 (frente a 48,3 de llama.cpp y 50,0 de MLX) y 27,7 en Radeon 780M (frente a 24,7 de llama.cpp).

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 5,59 GB (Silver) o 5,75 GB (Standard); con overhead de KV cache y runtime, se recomienda un minimo de 8 GB de memoria unificada o VRAM.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) para maximo rendimiento (539 tokens/s con drafting); AMD Radeon 780M via Vulkan (63,7 tokens/s).
- Apple Silicon: Mac Studio M3 Ultra (221 tokens/s), Mac mini M5 Pro (154), MacBook Pro M4 Max (138), Mac mini M6 (113) y Mac mini M1 (40,9). Cabe en cualquier Mac con 8 GB o mas.
- Moviles: soporte declarado para iOS, iPadOS, tvOS, visionOS y Android, aunque no se publican cifras de rendimiento en estos dispositivos.
- Despliegue: SDK Desert Ant (CLI, Swift, Kotlin) con backends Metal, CUDA, Vulkan y CPU. El modelo tambien esta disponible en llama.cpp (cuantizaciones Q4_K_M y UD-Q3_K_XL) y MLX, segun las comparativas del autor.
- Latencia y throughput: ver tabla de benchmarks; el drafting aporta entre un 50% y un 100% de mejora segun dispositivo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. La unica comparacion disponible es entre motores de inferencia sobre el mismo modelo (Desert Ant frente a llama.cpp y MLX), recogida en la seccion de benchmarks. Como referencia de categoria, el modelo base es Gemma 4 E4B-it de Google DeepMind, pero no se aportan especificaciones de alternativas como Llama, Qwen o Phi de tamano equivalente.

## Limitaciones y advertencias

- Estado Beta: el autor lo declara explicitamente; no se recomienda para produccion sin validacion previa.
- Formato propietario: los pesos `.antk` solo funcionan con el Desert Ant SDK, lo que introduce dependencia de un runtime concreto; para otros motores hay que usar el modelo base o conversiones de terceros.
- Sin datos de calidad: no hay benchmarks de precision (MMLU, HumanEval, GSM8K) que permitan evaluar la degradacion introducida por la cuantizacion sub-4-bit.
- Cuantizacion agresiva: la edicion Silver usa 3 bits en las capas FFN interiores (24-40), lo que puede afectar a la calidad en tareas sensibles; la edicion Standard NL4 es una alternativa mas conservadora.
- Idiomas: la model card lista "en" y "multilingual" sin detallar que idiomas; no hay garantia de buen rendimiento en castellano.
- Contexto desconocido: no se especifica la longitud de contexto, dato critico para planificar conversaciones largas o resumenes de documentos extensos.
- Sin tool calling documentado: no se menciona soporte de function calling ni de agentes, por lo que no es adecuado para flujos que requieran invocacion de herramientas.
- Sesgos y alucinaciones: no se documenta informacion sobre sesgos ni tasas de alucinacion; al ser un modelo de 4B efectivos, cabe esperar mayor propension a errores facticos que en modelos mayores.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google DeepMind y del SDK Desert Ant.
- Repositorio de 27,5 GB: incluye versiones historicas y ediciones; hay que seleccionar explicitamente los ficheros necesarios (Silver o Standard mas las cabezas draft).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/desert-ant-labs/gemma4-e4b
- Pesos version v0.2.2: https://huggingface.co/desert-ant-labs/gemma4-e4b/tree/v0.2.2
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio desert-ant-core: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del modelo en el repo: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/gemma4-e4b.md
- Guia del SDK LLM: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/llm.md
- CLI de Desert Ant: https://github.com/Desert-Ant-Labs/desert-ant-cli
- Instalador (macOS/Linux): https://desertant.com/install.sh
- Instalador (Windows): https://desertant.com/install.ps1
- Grafica de velocidad: https://raw.githubusercontent.com/Desert-Ant-Labs/desert-ant-core/main/docs/models/assets/gemma4-e4b/speed-sdk-7.0.3.png
