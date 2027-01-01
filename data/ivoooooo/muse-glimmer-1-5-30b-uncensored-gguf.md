# ivoooooo/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edición cuantizada en formato GGUF del modelo multimodal image-text-to-text Muse-Glimmer-1.5-30B, publicado por el usuario ivoooooo y cuantizado por AtomicChat. Partiendo del checkpoint base de meta-models, aplica una edición de "abliteración" (eliminación de la dirección de rechazo) mediante un LoRA de rango 1 fijado en fuerza 1.1, de modo que el modelo responde sin las restricciones de rechazo del modelo original. Los pesos completos declarados en los metadatos del Hub son 27.854.794.240 parámetros (unos 27,85 mil millones), lo que corresponde a la designación comercial "30B".

La relevancia de esta ficha es práctica: ofrece versiones cuantizadas de baja precisión (desde 7,21 GB en 2 bits) con técnicas propietarias de cuantización de AtomicChat (GSQ, RCO y cuantización de precisión mixta con matrices de importancia imatrix), orientadas a ejecutar un modelo de casi 28 mil millones de parámetros en GPUs de consumo. El repositorio ocupa 259,4 GB e incluye múltiples variantes de cuantización, además de un proyector visual BF16 de 3,85 GB para el procesamiento de imágenes en CUDA.

Advertencia de fiabilidad de esta ficha: la información disponible procede únicamente de los metadatos del Hub y de la model card, y contiene discrepancias relevantes (el autor declarado en el Hub es ivoooooo, mientras que la model card atribuye la cuantización a AtomicChat y enlaza a páginas de otro repositorio). Los datos ausentes se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base image-text-to-text con proyector visual; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 27.854.794.240 (27,85 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (variantes RXS, S, RM, RL), IQ3_S_RCO, Q4_K_M (mencionada como recomendada), Q6_K, Q8_0; tecnicas GSQ, RCO, imatrix y precision mixta |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual BF16 de 3,85 GB para CUDA |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 259,4 GB |
| Descargas / likes | 0 / 0 en el momento de la consulta |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: la model card no describe si se trata de un transformer denso, un modelo híbrido ni el tipo de atención empleado. Lo que sí se deduce de los metadatos es que es un modelo multimodal de entrada imagen-texto y salida texto, con un proyector visual separado que se distribuye aparte (3,85 GB en BF16) para el procesamiento de imágenes en CUDA. El pipeline declarado es image-text-to-text y la librería es gguf.

Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO). La intervención propia de esta edición sí está descrita: se aplica una edición de rango 1 en fuerza 1.1 que actúa sobre la dirección de rechazo (abliteration), integrada en todos los archivos principales de esta página; adicionalmente se ofrece un adaptador LoRA independiente para usar con los GGUF estándar. Las técnicas de cuantización empleadas son GSQ, RCO, imatrix y precisión mixta, y la model card menciona soporte de decodificación especulativa y "dflash2" en las etiquetas, sin detallar su funcionamiento.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational") en formato chat.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con proyector visual BF16 para CUDA.
- Razonamiento y generación de código: la model card evalúa la predicción de siguiente token tanto sobre texto general como sobre código fuente, aunque no mide programas generados.
- Multilingüismo: no disponible; no se declaran idiomas soportados.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Respuestas sin rechazo por edición de abliteración (propósito declarado de esta edición); no se publican tasas de rechazo medidas.
- Decodificación especulativa y "dflash2" figuran como etiquetas; el detalle de compatibilidad no está documentado.

## Casos de uso

- Despliegue local en GPU de consumo: las variantes IQ2_XXS de 7,21 a 10,65 GB permiten cargar un modelo de 27,85 mil millones de parámetros en equipos con 8-12 GB de VRAM, manteniendo entre un 76,9 % y un 90,0 % de acuerdo de siguiente token con el BF16 original según la model card. Es el caso de uso principal declarado.
- Asistentes conversacionales sin filtros de rechazo: para investigación en seguridad, análisis de sesgos o evaluación de comportamientos de rechazo, la edición con abliteración permite estudiar respuestas que el modelo base evitaría.
- Aplicaciones de atención al cliente: el formato conversacional y el pipeline multimodal permiten gestionar diálogos de varios turnos y adjuntar imágenes; la longitud de contexto no está documentada, por lo que la viabilidad con conversaciones largas debe validarse.
- Procesamiento de documentos con imagen: el proyector visual BF16 (3,85 GB) permite extraer información de capturas, formularios o figuras en flujos de extracción de datos; requiere GPU CUDA según la model card.
- Asistencia de programación en local: los archivos cuantizados mantienen entre un 79,4 % y un 90,0 % de acuerdo de siguiente token sobre código fuente respecto al BF16, lo que los hace aptos para autocompletado o revisión de código en entornos sin conexión, con la cautela de que no se han evaluado programas generados.
- Pipelines de CI/CD o entornos sin GPU dedicada: al ser GGUF y compatible con llama.cpp, puede ejecutarse parcialmente en CPU y encajar en entornos de pruebas automatizadas, aunque el rendimiento en CPU no está documentado.
- Evaluación comparativa de métodos de cuantización: las métricas publicadas de top-1 y divergencia KL por archivo permiten reproducir y comparar técnicas de cuantización (GSQ-RCO frente a RCO estándar) en un modelo de tamaño medio-grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que no probó tasas de rechazo, MMLU, velocidad, visión ni contextos largos en los cinco archivos de 2-3 bits. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización y velocidad en el fragmento disponible:

| Archivo | GB en disco | Top-1 texto | KL texto | Top-1 codigo | KL codigo | Prompt tok/s | Generacion tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_XXS_RXS | 7,46 | 76,882 % | 0,463859 | 79,399 % | 0,433517 | no disponible | no disponible |
| GSQ-RCO IQ2_XXS_S | 7,95 | 80,663 % | 0,330077 | 81,953 % | 0,326984 | no disponible | no disponible |
| IQ2_XXS_RM | 8,70 | 84,806 % | 0,197388 | 85,264 % | 0,220786 | no disponible | no disponible |
| IQ2_XXS_RL | 9,80 | 88,526 % | 0,122957 | 88,404 % | 0,142820 | no disponible | no disponible |
| IQ3_S_RCO | 10,65 | 89,950 % | 0,090141 | 89,974 % | 0,103758 | no disponible | no disponible |
| Q8_0 | 29,61 | 96,896 % | 0,00821 | no disponible | no disponible | 2648,7 | 53,1 |

Top-1 mide la coincidencia del siguiente token respecto al modelo BF16 original; KL mide la divergencia de las probabilidades predichas. Las pruebas se realizaron en una A100 según la model card. El fragmento disponible se corta en la fila Q6_K, por lo que los datos de Q4_K_M y Q6_K no están disponibles.

## Requisitos de hardware

- VRAM estimada: entre 7,21 GB (variante compacta de 2 bits) y 29,61 GB (Q8_0) solo para pesos; hay que añadir memoria para contexto, buffers del runtime y sistema operativo. Con contexto largo y el proyector visual de 3,85 GB, las necesidades aumentan.
- GPU recomendadas: los datos de velocidad publicados (2648,7 tok/s de prompt y 53,1 tok/s de generación con Q8_0) se obtuvieron en una A100. No se publican cifras para H100, RTX 4090 u otras GPU.
- GPU de consumo: los archivos de 7,46 a 10,65 GB podrían caber en GPUs de 8-12 GB, pero la model card advierte explícitamente de que no ha verificado que funcionen en un dispositivo de 8 GB. Q4_K_M (tamaño no disponible) se recomienda como equilibrio entre tamaño y precisión.
- Opciones de despliegue: llama.cpp (declarado en las etiquetas), Atomic Chat (recomendado por el autor de la cuantización), endpoints compatibles según metadatos; no se documenta vLLM, Ollama, TGI ni otros runners.
- Visión: requiere el proyector visual BF16 adicional de 3,85 GB y CUDA.
- Latencia y throughput: solo disponibles para Q8_0 en A100 (53,1 tok/s de generación); para el resto, no disponible.

## Comparativa con modelos similares

La información disponible no permite una comparativa fiable: no se han proporcionado especificaciones de modelos alternativos de tamaño o tarea equivalentes (contexto, licencia, benchmarks). Como referencia interna de la propia familia, se comparan dos variantes del mismo modelo:

| Variante | GB en disco | Top-1 texto | KL texto | Licencia |
|---|---:|---:|---:|---|
| IQ2_XXS_S (GSQ-RCO) | 7,95 | 80,663 % | 0,330077 | apache-2.0 |
| IQ2_XXS_S estandar (sin edicion) | similar (tamano exacto no disponible) | 75,65 % | no disponible | apache-2.0 |

Respecto a otros modelos comparables, no disponible.

## Limitaciones y advertencias

- Procedencia y confianza de los datos: el autor del Hub es ivoooooo, pero la model card atribuye la cuantización a AtomicChat y enlaza botones e instrucciones de ese proyecto (incluido un repositorio de otro modelo, Qwen3.8-27B); verificar la autoresía y la integridad de los pesos antes de usarlos en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- La edición "uncensored" elimina la dirección de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o peligroso y exige controles externos de moderación en productos expuestos a usuarios.
- No se han medido tasas de rechazo, MMLU, velocidad, visión ni contextos largos en las variantes de 2-3 bits, según reconoce la model card.
- Riesgo de alucinación: no documentado; es endémico en modelos de este tamaño y mayor con cuantizaciones de 2 bits (KL de hasta 0,463859 sobre texto).
- Idiomas soportados y contexto máximo: no disponibles, por lo que no se puede garantizar calidad en castellano ni en conversaciones largas.
- Requisitos de memoria: la model card advierte de que los tamaños son GB decimales solo de pesos y que no se ha verificado la ejecución en dispositivos de 8 GB.
- Licencia: apache-2.0 en el Hub y la model card; el uso comercial está permitido por la licencia declarada, pero no se documentan las condiciones de uso del modelo base meta-models/Muse-Glimmer-1.5-30B, que conviene revisar.
- Las métricas top-1 y KL comparan la variante cuantizada respecto al BF16 del propio modelo base, no miden calidad absoluta de tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivoooooo/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- GGUF estándar de AtomicChat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Atomic Chat (aplicación): https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa; no se proporcionó URL directa)
