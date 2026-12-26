# mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF es la versión cuantizada en formato GGUF, publicada por el usuario mradermacher, del modelo DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x. Se trata de un finetune de tipo "uncensored" y "abliterated" (sin las capas de rechazo habituales) orientado a usos creativos, reasoning, agentes y generación de código, con una nomenclatura de modos de instrucción y razonamiento (54 modos instruct, 54 low/high/Xhigh reasoning) y constructos temáticos (AI Constructs, AGI Constructs, etc.) según los tags del repositorio.

El modelo base declara 27.854.794.240 parámetros (aproximadamente 27,85 mil millones) y los tags mezclan etiquetas contradictorias: por un lado "dense" y por otro "Mixture of Experts" y "MOE". Esta ficha recoge ambas etiquetas tal cual aparecen, sin resolver la contradicción porque la información disponible no permite determinar la arquitectura real.

La relevancia de esta publicación radica en que ofrece variantes GGUF de 2 a 8 bits (desde Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB), lo que permite ejecutar un modelo de casi 28B en hardware de consumo con llama.cpp u Ollama. El repositorio acumula 4852 descargas y 2 likes en el momento de la consulta, con fecha de creación el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetada como "dense" y también como "Mixture of Experts / MOE" en los tags (contradicción no resuelta) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; también mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en formato Hugging Face/transformers |

Tabla de cuantizaciones disponibles (tamaños en GB):

| Tipo | Tamano (GB) | Notas |
|---|---:|---|
| Q2_K | 10,8 | — |
| Q3_K_S | 12,6 | — |
| Q3_K_M | 13,8 | calidad inferior |
| Q3_K_L | 14,8 | — |
| IQ4_XS | 15,4 | — |
| Q4_K_S | 16,2 | rápido, recomendado |
| Q4_K_M | 17,0 | rápido, recomendado |
| Q5_K_S | 19,4 | — |
| Q5_K_M | 19,9 | — |
| Q6_K | 23,0 | muy buena calidad |
| Q8_0 | 29,7 | rápido, mejor calidad |
| mmproj-Q8_0 | 2,2 | suplemento multimodal |
| mmproj-f16 | 3,9 | suplemento multimodal |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de los tags del repositorio, que lo etiquetan simultáneamente como "dense" (transformers, dense, finetune) y como "Mixture of Experts / MOE". El peso total de 27.854.794.240 parámetros sugiere un transformer de gran tamaño, pero no se dispone de datos sobre número de capas, dimensiones ocultas, número de expertos ni mecanismo de atención. Tampoco se especifica la longitud de contexto.

En cuanto al entrenamiento, los tags indican que se trata de un finetune con técnicas "uncensored" y "abliterated" (habitualmente, ablación de direcciones de rechazo en los pesos), con un sistema de modos de instrucción y razonamiento (54 instruct modes, 54 low reasoning modes, 54 high reasoning modes, 54 Xhigh reasoning modes) y "AI Constructs" temáticos (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder, entre otros). El modelo base está etiquetado como "Turbo-Brilliance V2.0-200x". No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento. Los tags incluyen "thinking, reasoning, instruct, coder, creative, creative writing, all genres, story, writing, fiction, roleplaying, tools, agents, harness", lo que sugiere instrucciones para etiquetas think y formatos de herramienta, aunque no se documenta el formato exacto.

## Capacidades

- Generación de texto en inglés, orientada a instrucciones.
- Razonamiento en varios niveles declarados por el autor: low, high y Xhigh (54 modos cada uno según los tags).
- Modos instruct (54 modos) y constructos temáticos: Brainstorm AI, Brainstorm Business, Universal Teacher, Agent, Coder.
- Generación de código (tag "coder").
- Escritura creativa, narrativa, ficción y roleplaying.
- Soporte de herramientas y agentes (tags "tools", "agents", "harness").
- Etiquetas think para modos de razonamiento explícito (según los tags "thinking" y "reasoning").
- Suplemento multimodal (archivos mmproj) en la publicación GGUF, aunque no se detalla el tipo de entrada multimodal (visión, audio, etc.).
- Modelo "uncensored/abliterated", que no aplica las capas habituales de rechazo.

## Casos de uso

- Escritura creativa y narrativa larga: el modelo está orientado a ficción, relatos y roleplaying, con modos específicos para distintos géneros, lo que permite generar texto creativo sin las restricciones típicas de modelos alineados.
- Asistente de código local: con cuantizaciones Q4_K_M (17,0 GB) puede ejecutarse en una GPU de consumo o incluso en CPU con llama.cpp, útil para autocompletado y generación de código sin conexión.
- Agentes y uso de herramientas: los tags "tools", "agents" y "harness" indican que el finetune está preparado para function calling y flujos multi-paso, adecuado para prototipos de agentes locales.
- Simulación de personajes y tutoring: los constructos "Universal Teacher AI" y "Agent AI" permiten configurar el modelo como tutor o personaje con instrucciones de sistema específicas.
- Brainstorming de negocio y producto: el constructo "Brainstorm Business AI" está pensado para sesiones de ideación y generación de propuestas.
- Investigación sobre seguridad y alineamiento: al ser abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y evaluar riesgos de jailbreak.
- Despliegue en hardware modesto: las cuantizaciones Q2_K (10,8 GB) y Q3_K_S (12,6 GB) permiten ejecutar el modelo en GPUs de 12-16 GB, útil para pruebas y desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de MMLU, HumanEval, GSM8K u otros benchmarks, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (solo pesos, sin contar KV cache ni overhead): Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q4_K_M ~17,0 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. Con contexto largo, el KV cache puede añadir varios GB adicionales.
- GPU recomendadas: el modelo base (~27,85B) en bf16 requiere aproximadamente 56 GB de VRAM, por lo que encaja en A100 (80 GB), H100 (80 GB) o dos RTX 4090 (24 GB cada una) con tensor parallelism. Con Q8_0 (~29,7 GB) es viable en una A100 40 GB o en dos RTX 4090. Con Q4_K_M (~17 GB) cabe en una RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB, justo).
- Caben en GPU de consumo: Q2_K y Q3_K en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 12 GB); Q4_K_S/M, Q5 y Q6 en RTX 3090/4090 (24 GB); Q8_0 no cabe en una sola GPU de 24 GB sin offloading parcial a CPU/VRAM compartida.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio; para el modelo base en formato HF, vLLM y TGI. Los archivos mmproj-Q8_0/mmproj-f16 permiten usar el suplemento multimodal en llama.cpp con soporte visual.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

La información disponible no incluye modelos comparables con datos verificables. Se podría mencionar que comparte escala (~27,85B) con modelos de ~30B del ecosistema abierto, pero sin benchmarks ni especificaciones de los originales no es posible establecer una comparativa rigurosa.

| Aspecto | Este modelo | Alternativas comparables |
|---|---|---|
| Parámetros | 27,85B | No disponible |
| Contexto | No disponible | No disponible |
| Benchmarks | No disponibles | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Formato | GGUF (y base HF) | No disponible |

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": no aplica las capas habituales de rechazo, por lo que puede generar contenido sensible (violencia, contenido sexual, discurso dañino) sin las salvaguardas habituales. No es recomendable su uso en aplicaciones orientadas al público sin filtros externos.
- Solo soporta inglés ("language: en"); no hay evidencia de capacidades multilingües más allá de lo que pueda transferir el modelo base.
- Riesgo de alucinación: al ser un finetune con múltiples modos de razonamiento y sin benchmarks publicados, no hay datos que cuantifiquen su fiabilidad factual. Los modos "Xhigh reasoning" pueden aumentar la longitud de la respuesta sin garantizar exactitud.
- Contradicción en la arquitectura declarada (dense vs. MoE) en los tags, sin documentación que la resuelva; esto puede afectar la elección de tooling de inferencia.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al derivar de un finetune del modelo base "DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x", conviene revisar la licencia y restricciones del modelo base original, no incluidas en esta ficha.
- No se dispone de información sobre longitud de contexto máxima, formatos de prompt exactos ni parámetros de muestreo recomendados; la ausencia de estos datos puede provocar resultados subóptimos si no se consulta el repositorio original.
- El tamaño del repo (197,5 GB) indica que contiene todas las cuantizaciones; descargar solo el archivo necesario para evitar consumos excesivos de disco y ancho de banda.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- Repositorio del modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Deckard-Uncensored-Turbo-Brilliance-V2.0-200x-GGUF
- FAQ del autor sobre peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
