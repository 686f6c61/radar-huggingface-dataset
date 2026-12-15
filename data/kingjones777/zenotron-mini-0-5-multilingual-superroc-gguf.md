# kingjones777/Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF

## Resumen

Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF es una cuantización GGUF en formato ROCm-FP4 del modelo multimodal open-zzrl/Zenotron-Mini-0.5-Multilingual, publicada por el usuario kingjones777 y orientada específicamente a la inferencia local sobre hardware Strix Halo (AMD Ryzen AI Max+ 395, arquitectura gfx1151). El paquete incluye dos ficheros: un peso principal de aproximadamente 19,7 GB con cuantización Q4_0 combinada con ROCm-FP4 e imatrix, y un proyector multimodal (mmproj) en BF16 de unos 903 MB, lo que confirma que el modelo original es de tipo image-text-to-text.

La relevancia de esta publicación radica en que demuestra un pipeline completo de cuantización agresiva para GPUs integradas de AMD con memoria unificada de 128 GB, con métricas medidas en el propio hardware: 1760,7 tok/s de prompt processing y 158,13 tok/s de generación en contexto de 1K, y 1862,6 / 188,72 tok/s en 8K. El motor de inferencia utilizado es Super Roc 0.20.2, un fork de llama.cpp/ggml optimizado para gfx1151, con soporte de decodificación especulativa MTP y carga de contexto de hasta 131072 tokens.

Se trata, por tanto, de un artefacto de despliegue más que de un modelo nuevo: no modifica los pesos del modelo base, sino que los reempaqueta para un objetivo de hardware concreto (Strix Halo) y un runtime concreto (Super Roc). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; pesos en formato GGUF/ggml) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (cargado y verificado en el ejemplo de ejecución) |
| Tipos de cuantizacion | Q4_0 combinada con ROCm-FP4 (peso principal, imatrix); BF16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible (el nombre del modelo indica "Multilingual", pero no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: pesos principales + mmproj) |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Tamano total del repo | 20,6 GB |
| Fichero principal | Zenotron-Mini-0.5-Multilingual-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf (19.696.603.296 bytes) |
| Fichero mmproj | mmproj-Zenotron-Mini-0.5-Multilingual-BF16.gguf (902.821.920 bytes) |
| Modelo base | open-zzrl/Zenotron-Mini-0.5-Multilingual |
| Relacion con el base | quantized |
| Descargas | 1342 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensiones, mecanismo de atención) ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). La model card de esta cuantización no documenta nada al respecto y se limita a describir el proceso de empaquetado y las métricas de ejecución.

Lo que sí se documenta es la técnica de cuantización aplicada: se parte del modelo base y se genera un GGUF con cuantización Q4_0 enriquecida con el formato ROCm-FP4 (desarrollado por el equipo ROCmFPX) y calibración mediante imatrix, con el sufijo "FAST" indicando una variante optimizada para velocidad. El proyector multimodal se mantiene en BF16 para preservar la calidad de la codificación visual. El fichero principal incorpora soporte de decodificación especulativa mediante MTP (Multi-Token Prediction), que el motor Super Roc explota con `--speculative mtp -d 2 --min-draft-tokens 1`.

La model card reporta una perplejidad de 7,32 sobre un documento técnico en inglés de 11K tokens con contexto de 4096, frente a 7,39 de un control "STRIX_LEAN" sin protección del mismo modelo, lo que sugiere que la cuantización ROCm-FP4 introduce una degradación mínima en esa métrica concreta.

## Capacidades

- Generación de texto y razonamiento conversacional en modo chat, con soporte de modo "thinking" activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Comprensión de imágenes: el pipeline declarado es image-text-to-text y el paquete incluye un proyector multimodal BF16; la model card reporta "Vision: pass" en las pruebas realizadas.
- Tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en llamadas automáticas.
- Decodificación especulativa con MTP, que acelera la generación en el motor Super Roc.
- Caché de prompt: en la segunda vuelta de una conversación se reutilizaron 6961 de 6985 tokens de prompt, lo que reduce la latencia en diálogos multi-turno.
- Capacidades multilingües según el nombre del modelo base, aunque la lista concreta de idiomas no está disponible.
- Ventana de contexto larga de hasta 131072 tokens, verificada en la ejecución de ejemplo.

## Casos de uso

- Asistente local multimodal en un equipo Strix Halo: el modelo puede procesar capturas de pantalla, diagramas o documentos escaneados junto con texto en una única conversación, aprovechando los 128 GB de memoria unificada del Ryzen AI Max+ 395 y el proyector BF16 para mantener calidad visual.
- Atención al cliente automatizada multi-turno: con 131072 tokens de contexto y caché de prompt efectiva (6961/6985 tokens reutilizados en el segundo turno), es adecuado para sesiones largas con historial extenso sin recalcular el prefijo.
- Generación de código en local: la model card reporta 128,8 tok/s en generación de código y tool calling funcional (7/8), lo que permite integrarlo en flujos de autocompletado o agentes de edición de código sobre el propio equipo del desarrollador.
- Agentes con uso de herramientas: la tasa de acierto en tool calling (7/8 en modo requerido y automático) lo hace viable para agentes que consultan APIs, ejecutan búsquedas o encadenan pasos con function calling.
- Procesamiento de documentos técnicos largos: la perplejidad de 7,32 sobre un documento técnico en inglés de 11K tokens y la ventana de 131K lo sitúan como opción para resumen, extracción y preguntas sobre documentación extensa.
- Despliegue de servidor local con API compatible: el comando de ejemplo levanta un servidor en `127.0.0.1:8080` con nombre de modelo servido, por lo que puede exponerse a aplicaciones cliente mediante una API estilo OpenAI.
- Evaluación de cuantizaciones en hardware AMD: el paquete sirve como referencia reproducible para comparar ROCm-FP4 frente a otras cuantizaciones en gfx1151, con métricas de prompt processing, generación y perplejidad ya publicadas.

## Benchmarks y rendimiento

Métricas medidas por el autor en Ryzen AI Max+ 395 con 128 GB de memoria, Super Roc 0.20.2, una petición a la vez, el 24 de noviembre de 2026:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2 s |
| Prompt tok/s (p1k) | 1760,7 |
| Prompt tok/s (p8k) | 1862,6 |
| Generacion tok/s (p1k) | 158,13 |
| Generacion tok/s (p8k) | 188,72 |
| Generacion de codigo tok/s | 128,8 (media de 1 prompt de codigo) |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / total) | 6961 / 6985 |
| Contexto cargado | 131072 tokens |
| Vision | pass |
| Drafter | mtp |
| Perplejidad (documento tecnico ingles 11K, contexto 4096) | 7,32 (control STRIX_LEAN sin proteccion: 7,39) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el peso principal ocupa 19,7 GB y el mmproj 903 MB, por lo que se necesita aproximadamente 20,6 GB solo para los ficheros; con contexto de 131072 tokens y caché KV el consumo real será mayor, aunque no se publica una cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, que es el hardware sobre el que se han medido todas las métricas.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es un SoC con GPU integrada de consumo profesional/entusiasta; no hay datos de ejecución en GPUs NVIDIA de consumo (RTX 4090, etc.) porque el formato ROCm-FP4 está orientado a AMD.
- Opciones de despliegue: Super Roc 0.20.2 (motor principal documentado, fork de llama.cpp/ggml), Lemonade (integrado mediante `lemonade pull` y `lemonade chat`), y en principio cualquier runtime GGUF compatible con el formato ROCm-FP4; no se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 1760,7 tok/s de prompt processing en p1k y 1862,6 tok/s en p8k; 158,13 tok/s de generación en p1k y 188,72 tok/s en p8k; 128,8 tok/s en generación de código; carga del modelo en 2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF | no disponible | 131072 | 158,13 tok/s gen p1k, 188,72 tok/s gen p8k (Strix Halo) | Apache 2.0 | GGUF, repo de 20,6 GB |
| open-zzrl/Zenotron-Mini-0.5-Multilingual (base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | No identificadas en la informacion |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoría (multimodales ligeros con soporte de tool calling y contexto largo), ya que no se documentan parámetros, benchmarks ni alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluación de sesgos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasa de alucinación; la única métrica de calidad es la perplejidad (7,32) sobre un documento técnico concreto.
- Limitaciones de contexto o idioma: el contexto máximo verificado es de 131072 tokens, pero no se documenta cómo degrada la calidad en ventanas muy largas; el soporte multilingüe se infiere del nombre del modelo, sin lista de idiomas ni evaluación por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base open-zzrl/Zenotron-Mini-0.5-Multilingual y de los componentes ROCmFPX/llama.cpp utilizados en el empaquetado.
- Dependencia de hardware y runtime: el formato ROCm-FP4 y las métricas están atados a Strix Halo (gfx1151) y al motor Super Roc; en otras GPUs o runtimes el soporte puede ser inexistente o requerir recompilación.
- Métricas con muestra pequeña: la generación de código se midió con un único prompt (128,8 tok/s es la media de 1 prompt), y el tool calling con 8 casos; son cifras indicativas, no estadísticamente robustas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir del tamaño de los pesos.
- Repositorio con 0 likes y creado en noviembre de 2026: es un artefacto reciente y de un único autor, sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Zenotron-Mini-0.5-Multilingual-SuperRoc-GGUF
- Modelo base: https://huggingface.co/open-zzrl/Zenotron-Mini-0.5-Multilingual
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de integración con Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
