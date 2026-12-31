# ExclusiveMoviesOfficial/Yi-34B-Chat

## Resumen

`ExclusiveMoviesOfficial/Yi-34B-Chat` es una republicación de los pesos de `01-ai/Yi-34B-Chat`, el modelo conversacional de 34.388.917.248 parámetros desarrollado por 01.AI. El repositorio está mantenido por Exclusive Movies Ltd. y, según su propia model card, los 23 ficheros compartidos con el repositorio original son idénticos byte a byte (verificado por sha256 y LFS object ids el 9 de diciembre de 2026). No se ha realizado ningún entrenamiento, ajuste fino, evaluación ni modificación por parte de esta organización.

Yi-34B-Chat es un transformer denso de tipo Llama orientado a generación de texto y conversación, entrenado desde cero sobre un corpus multilingüe de 3 billones de tokens con enfoque bilingüe inglés-chino. Su relevancia práctica radica en que es una alternativa abierta de tamaño medio-grande para despliegue conversacional en infraestructura propia, con pesos en `safetensors` y soporte en el ecosistema Llama (llama.cpp, vLLM, Ollama, TGI).

Advertencia importante de licencia: el campo `license` del Hub declara `other` con nombre `proprietary-exclusive-movies-ltd`, mientras que la model card reproduce la declaración del autor original de que la licencia es `apache-2.0`. Esta discrepancia debe resolverse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only, denso) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con el ecosistema llama.cpp) |
| Idiomas soportados | no disponible en el campo de idiomas del Hub; la model card describe el modelo como bilingüe ingles-chino |
| Licencia | `other` / `proprietary-exclusive-movies-ltd` segun el Hub; `apache-2.0` segun la model card del autor original |
| Formato de pesos | safetensors (68,8 GB en el repositorio) |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo. Por los tags del repositorio (`llama`, `safetensors`) y la model card heredada de 01.AI, se trata de un modelo de lenguaje auto-regresivo basado en la arquitectura Llama, con 34.388.917.248 parámetros totales en un único conjunto denso de pesos (no hay mezcla de expertos, por lo que no procede indicar parámetros activos). El pipeline declarado es `text-generation` con tags adicionales `conversational`.

Según la model card del autor original, el modelo fue entrenado desde cero por 01.AI sobre un corpus de 3 billones de tokens con carácter multilingüe y un enfoque bilingüe inglés-chino declarado. No se proporcionan en la información disponible detalles sobre composición del dataset, técnicas de alineación (RLHF, DPO u otras), número exacto de tokens por fase ni innovaciones técnicas específicas. La model card cita tres referencias (arXiv 2403.04652, 2311.16502 y 2401.11944) que, según el texto, corresponden al informe técnico de Yi y a trabajos relacionados. El repositorio de ExclusiveMoviesOfficial no aporta ningún dato de entrenamiento propio: reproduce el card original.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de chat.
- Comprensión lectora, razonamiento de sentido común y tareas de lenguaje general, según las afirmaciones del autor original.
- Uso bilingüe inglés-chino según la model card del autor original.
- Generación de texto libre y continuación creativa (demostrado en los ejemplos del widget del card).
- Soporte de tool calling, function calling y razonamiento agente multi-paso: no disponible en la información proporcionada.
- Capacidades de código, matemáticas o visión: no disponibles en la información proporcionada.
- Modelo solo texto: no se declaran entradas multimodales.

## Casos de uso

- Asistente conversacional autoalojado: el modelo está marcado como `conversational` y expone un formato de chat, por lo que puede ponerse detrás de una API compatible con OpenAI usando vLLM o TGI para dar servicio a un chatbot interno sin depender de un proveedor externo.
- Generación de documentación y textos largos: con 34.388.917.248 parámetros en precisión completa, es adecuado para redacción asistida y resumen de documentos en inglés o chino, siempre que se verifique la longitud de contexto efectiva del modelo base antes de producción.
- Traducción y atención bilingüe inglés-chino: la model card describe un entrenamiento bilingüe, por lo que resulta plausible para equipos con usuarios en ambos idiomas, aunque no hay evaluación publicada de calidad de traducción en la información disponible.
- Prototipado de investigación: los pesos son idénticos a `01-ai/Yi-34B-Chat`, de modo que sirve como punto de partida reproducible para experimentos de evaluación, cuantización o ajuste fino posterior.
- Base para fine-tuning específico de dominio: al ser un modelo denso de 34B con pesos `safetensors` y tag `llama`, se puede adaptar con LoRA o QLoRA usando librerías estándar (PEFT, Axolotl, LLaMA-Factory), aunque requiere hardware de gama alta.
- Evaluación comparativa de modelos abiertos: útil como referencia en pipelines de benchmark internos frente a modelos de tamaño similar, aprovechando que la procedencia de los pesos está documentada por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio. La model card heredada menciona de forma cualitativa que Yi-34B-Chat «se situó en segunda posición tras GPT-4 Turbo», pero el texto extraído está truncado y no incluye las tablas ni las cifras que respalden esa afirmación. El repositorio de ExclusiveMoviesOfficial declara explícitamente que no ha realizado ninguna evaluación propia.

## Requisitos de hardware

- VRAM para inferencia en FP16/BF16: alrededor de 69 GB solo para pesos, más margen para KV cache; requiere múltiples aceleradores.
- VRAM en cuantización de 8 bits: aproximadamente 35-40 GB, viable en una única GPU de 48 GB o en dos GPU de 24 GB (por ejemplo, 2x RTX 4090) con offloading y paralelización por tensor.
- VRAM en cuantización de 4 bits: aproximadamente 18-22 GB, encaja en una RTX 4090 (24 GB) o una A6000, dependiendo de la longitud de contexto.
- GPU recomendadas: H100, A100 80GB o 2x A100 40GB para FP16; A6000 o RTX 4090 para cuantizado en 4 u 8 bits.
- Opciones de despliegue: llama.cpp (el propio card incluye una sección de inicio rápido con llama.cpp), vLLM, TGI, Ollama y despliegue en Docker; el card original documenta también un flujo con pip y un demo web.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ExclusiveMoviesOfficial/Yi-34B-Chat | 34.388.917.248 | no disponible | Hub: `proprietary-exclusive-movies-ltd`; card: `apache-2.0` | Hugging Face, 268 descargas, 1 like | Copia byte-identica de 01-ai/Yi-34B-Chat |
| 01-ai/Yi-34B-Chat | 34.388.917.248 | no disponible | `apache-2.0` | Hugging Face (modelo original) | Fuente de los pesos; incluye model card completa y ecosistema de despliegue |
| Otros modelos de ~34B densos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. La única comparación objetiva posible es con el repositorio original, del que este es una copia exacta: a efectos técnicos de inferencia ambos son equivalentes, pero el original presenta una licencia sin ambigüedad y soporte del autor.

## Limitaciones y advertencias

- Discrepancia de licencia: el Hub declara `proprietary-exclusive-movies-ltd` en el campo `license`, mientras que la model card afirma `apache-2.0`. Debe aclararse antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación: como todo modelo generativo de 34B sin evaluación publicada en este repositorio, no hay evidencia aquí de tasas de error o de fiabilidad factual.
- No hay datos de evaluación propios: el repositorio declara explícitamente que no ha entrenado, ajustado ni evaluado el modelo; las afirmaciones del card son responsabilidad de 01.AI.
- Repositorio no oficial: la cuenta `ExclusiveMoviesOfficial` no está vinculada a 01.AI; la identidad byte a byte de los pesos está verificada por el propio autor del repositorio, no por un tercero independiente en la información disponible.
- Idiomas: el campo de idiomas del Hub está vacío; el soporte multilingüe se limita, según la model card, a inglés y chino.
- Contexto: la longitud máxima de contexto no está confirmada en la información proporcionada; no debe asumirse en producción sin verificarla en el repositorio original.
- Sesgos: no se documentan análisis de sesgo en la información disponible; los sesgos del entrenamiento original se heredan íntegramente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat
- Modelo base / original: https://huggingface.co/01-ai/Yi-34B-Chat
- Organización 01.AI en Hugging Face: https://huggingface.co/01-ai
- Repositorio GitHub de Yi: https://github.com/01-ai/Yi
- Discusiones en GitHub: https://github.com/01-ai/Yi/discussions
- Informe técnico de Yi (arXiv 2403.04652): https://arxiv.org/abs/2403.04652
- arXiv 2311.16502: https://arxiv.org/abs/2311.16502
- arXiv 2401.11944: https://arxiv.org/abs/2401.11944
- Discord de 01.AI: https://discord.gg/hYUwWddeAu
- ModelScope: https://www.modelscope.cn/organization/01ai/
- WiseModel: https://wisemodel.cn/organization/01.AI
- Sitio de 01.AI: https://01.ai/
