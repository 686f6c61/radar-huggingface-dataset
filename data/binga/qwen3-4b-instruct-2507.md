# binga/Qwen3-4B-Instruct-2507

## Resumen

Qwen3-4B-Instruct-2507 es la version actualizada en modo no-thinking del modelo Qwen3-4B, desarrollada por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) con una longitud de contexto nativa de 262.144 tokens, lo que lo situa entre los modelos pequenos con mayor ventana de contexto disponible.

La version 2507 introduce mejoras sustanciales respecto al Qwen3-4B original en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, programacion y uso de herramientas, ademas de una mayor cobertura de conocimiento en idiomas de baja frecuencia. El modelo no genera bloques de razonamiento (etiquetas think), por lo que no es necesario desactivar el modo thinking de forma explicita.

Este repositorio concreto (`binga/Qwen3-4B-Instruct-2507`) es una copia sin modificaciones del modelo original de Qwen, mantenida por el equipo MenInBlack para garantizar la reproducibilidad de sus experimentos de competicion. La model card incluye ademas resultados propios de ajuste fino (SFT y RL) sobre tareas de autorizacion y de agentes, que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 cabezas KV), 36 capas |
| Parametros totales | 4.022.468.096 (4,0B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible (la model card menciona mejoras multilingues sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Modelo de lenguaje causal basado en transformer decoder-only con 36 capas y atencion con Grouped Query Attention (32 cabezas para queries y 8 para keys/values), lo que reduce el coste de memoria en inferencia con contextos largos. El modelo tiene 4,0B de parametros totales, de los cuales 3,6B son no-embedding. El entrenamiento paso por dos fases: preentrenamiento y post-entrenamiento.

Esta version 2507 corresponde al modo no-thinking de Qwen3-4B. Frente a la version original, la model card reporta mejoras marcadas en alineacion con preferencias del usuario en tareas subjetivas y abiertas, mayor cobertura de conocimiento en idiomas de cola larga y mejor comprension de contexto largo de hasta 256K tokens. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

El repositorio de `binga` es una copia exacta del modelo oficial en la revision `cdbee75f17c01a7cc42f958dc650907174af0554`, sin cambios en los pesos.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo no-thinking (no emite bloques de razonamiento).
- Razonamiento logico y matematicas, con mejoras destacadas en benchmarks como AIME25 y HMMT25 respecto a la version anterior.
- Generacion de codigo y tareas de programacion en varios lenguajes (MultiPL-E).
- Comprension de contexto largo: ventana nativa de 262.144 tokens.
- Soporte de tool calling y function calling (evaluado en BFCL-v3).
- Capacidades de agente en entornos simulados (benchmarks TAU1 y TAU2 en dominios de retail, aerolinea y telecomunicaciones).
- Capacidades multilingues mejoradas, aunque la lista concreta de idiomas no esta disponible.
- Escritura creativa y generacion de texto abierto con mejor alineacion (Creative Writing v3, WritingBench).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens de ventana, lo que permite incluir historiales extensos o documentacion de producto sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo o generacion de tests, con un tamano de 4B que permite desplegarlo en GPUs de gama media.
- Agentes autonomos en entornos de negocio: los resultados en TAU1-Retail (48,7) y TAU1-Airline (32,0) lo hacen adecuado para prototipos de agentes que ejecutan tareas multi-paso con herramientas.
- Analisis de documentos extensos: con 256K de contexto nativo puede resumir o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Asistentes de razonamiento matematico y cientifico: las mejoras en AIME25 (47,4) y GPQA (62,0) lo hacen util para tutoria o resolucion de problemas tecnicos en entornos educativos.
- Generacion de contenido editorial y creativo: los resultados en Creative Writing v3 (83,5) y WritingBench (83,4) lo posicionan para tareas de redaccion asistida con buena alineacion a preferencias.
- Traduccion y procesamiento multilingue: con mejoras en MultiIF y MMLU-ProX puede emplearse en tareas de comprension y generacion en varios idiomas, aunque la lista exacta no esta publicada.
- Fine-tuning sobre tareas especificas: la model card del repositorio muestra que el ajuste con RL en tareas de agente (UltraTerminal) multiplica por 6 la tasa de exito (de 0,75% a 4,75%) y reduce el coste por tarea resuelta de 0,226 a 0,035 dolares.

## Benchmarks y rendimiento

Resultados publicados en la model card (Qwen3-4B-Instruct-2507 frente a GPT-4.1-nano, Qwen3-30B-A3B no-thinking y Qwen3-4B no-thinking):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B | Qwen3-4B | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

Resultados adicionales del repositorio `binga` (un H200 a 5,00 $/h):

| Modelo | Auth test acc (%) | Auth latencia/tarea (s) | Auth coste/1k tareas ($) | Agent pass rate (%) | Agent latencia/intento (s) | Agent coste/tarea resuelta ($) |
|---|---|---|---|---|---|---|
| Qwen3-4B base (este repo) | 78,0 | 5,73 | 0,268 | 0,75 | 46,8 | 0,226 |
| + SFT, auth | 78,6 | 8,15 | 0,324 | - | - | - |
| + RL, auth | 78,8 | 9,01 | 0,348 | - | - | - |
| + RL, agent | - | - | - | 4,75 | 98,1 | 0,035 |

Auth = AuthorizationPairs (1.375 items); Agent = 50 tareas UltraTerminal retenidas x 8 intentos.

## Requisitos de hardware

- VRAM estimada: no se proporcionan cifras oficiales en la informacion disponible. Como referencia orientativa basada en el tamano (4,0B parametros), en precision bf16 se situaria en torno a 8-9 GB de pesos mas overhead de contexto KV; en cuantizacion de 4 bits, aproximadamente 2,5-3 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. El repositorio menciona ejecuciones en una H200 para los experimentos de la model card.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano, es plausible en GPUs de 8-12 GB o superiores segun cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: transformers (requiere version >= 4.51.0, segun la model card), text-generation-inference (tag presente en el Hub) y endpoints compatibles. No se mencionan llama.cpp, Ollama, vLLM ni TGI de forma explicita.
- Latencia y throughput: no disponibles. La model card del repositorio reporta latencias medias de 5,73 s/tarea en AuthorizationPairs y 46,8 s/intento en tareas de agente sobre una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | Apache-2.0 | Hugging Face | MMLU-Pro 69,6; AIME25 47,4; BFCL-v3 61,9 |
| Qwen3-4B (no-thinking) | 4,0B | No disponible | Apache-2.0 | Hugging Face | MMLU-Pro 58,0; AIME25 19,1; BFCL-v3 57,6 |
| Qwen3-30B-A3B (no-thinking) | 30B totales (MoE) | No disponible | Apache-2.0 | Hugging Face | MMLU-Pro 69,1; AIME25 21,6; BFCL-v3 58,6 |
| GPT-4.1-nano | No disponible | No disponible | Propietaria | API | MMLU-Pro 62,8; AIME25 22,7; BFCL-v3 53,0 |

Frente al Qwen3-4B original, la version 2507 mejora de forma consistente en casi todos los benchmarks, con saltos destacados en razonamiento (AIME25 de 19,1 a 47,4) y alineacion (Arena-Hard v2 de 9,5 a 43,4). Frente al Qwen3-30B-A3B, el 4B-Instruct-2507 supera al modelo MoE en varios benchmarks de conocimiento, razonamiento y agente, aunque queda por debajo en multilingue (MultiIF, MMLU-ProX, INCLUDE) y en Aider-Polyglot.

## Limitaciones y advertencias

- El modelo solo soporta modo no-thinking: no genera bloques de razonamiento (etiquetas think) y no debe esperarse ese comportamiento.
- Riesgo de alucinacion inherente a modelos de 4B parametros; no se han publicado tasas especificas en la informacion disponible.
- La lista concreta de idiomas soportados no esta disponible; las mejoras multilingues se describen de forma generica.
- En tareas de edicion de codigo multi-lenguaje (Aider-Polyglot) el rendimiento (12,9) es inferior al del Qwen3-30B-A3B (24,4), por lo que puede no ser la mejor opcion para ese tipo de flujos.
- En TAU2-Telecom el modelo obtiene 13,2, por debajo del Qwen3-30B-A3B (18,4) y del Qwen3-4B original (17,5).
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar el enlace de licencia incluido en la model card.
- El repositorio `binga` es una copia de terceros del modelo oficial; para produccion se recomienda referenciar el repositorio original de Qwen o fijar la revision exacta para garantizar reproducibilidad.
- Requiere transformers >= 4.51.0; versiones anteriores producen el error `KeyError: 'qwen3'`.
- No se proporcionan datos oficiales de requisitos de VRAM, throughput ni compatibilidad con motores de inferencia alternativos.

## Enlaces

- Repositorio Hugging Face (copia): https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Adaptador SFT (auth): https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Adaptador RL (auth): https://huggingface.co/binga/qwen3-4b-cyber-auth-rl
- Adaptador RL (agente): https://huggingface.co/binga/qwen3-4b-ultraterminal-rl
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
