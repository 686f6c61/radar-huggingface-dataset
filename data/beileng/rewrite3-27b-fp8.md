# beileng/rewrite3-27b-fp8

## Resumen

rewrite3-27b-fp8 es un modelo de lenguaje especializado en la reescritura de novelas web en chino (网文), desarrollado por el usuario beileng (publicado también bajo la cuenta aikexue170). Se trata de un fine-tuning del modelo base Qwen/Qwen3.8-27B, con 27.320.697.856 parámetros totales, distribuido en formato FP8 (W8A8) mediante compressed-tensors y empaquetado para transformers y vLLM. Su propósito concreto es tomar textos degradados por generación automática (lo que el autor denomina "AIGC劣化稿", borradores con estilo artificial) y reescribirlos en prosa fluida, con estilo de autor y sin copiar literalmente el original.

La innovación central del proyecto es un pipeline de reescritura guiado por un discriminador externo llamado JEV: un modelo auxiliar (jevnovel3, 0.8B) que asigna a cada frase una probabilidad de ser "mala" o de sonar a plantilla generada por IA. El modelo aprende a reducir esa puntuación JEV mediante cadenas de pensamiento (etiquetas think) construidas específicamente para el dominio literario chino. El repositorio incluye además un módulo MTP (multi-token prediction) afinado para decodificación especulativa, lo que incrementa el throughput en producción.

Es relevante ahora porque aborda un problema muy específico del ecosistema editorial chino: la limpieza de manuscritos contaminados por salidas de LLM, un flujo de trabajo cada vez más común en plataformas de novela web. La licencia es Apache 2.0 y el modelo solo declara soporte para chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con módulo MTP para decodificación especulativa; tipo declarado qwen3_5_text |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa max-model-len 16384 |
| Tipos de cuantizacion | FP8 W8A8 (este repo); también publicados BF16, NVFP4 W4A4, GGUF IQ4_XS, Q4_K_M, Q3_K_M e IQ3_XS |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) en este repo; GGUF en las variantes llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27,3 mil millones de parámetros, y se especializa mediante fine-tuning supervisado sobre un dataset propio de pares degradado→reescrito. El autor describe la evolución desde rewrite2 (20.000 pares AIGC→original humano) y los tres problemas detectados: tendencia a acortar el texto, ausencia de cadena de pensamiento que degradaba la generalización, y una identificación imprecisa de las fórmulas de estilo IA. La nueva generación de datos corrige esto con un pipeline de varias etapas: se introduce jevnovel3 0.8B como clasificador de frases "malas" (probabilidad p_bad al final de cada oración), se amplía el texto humano con Claude Opus 5.5, se corrigen pasajes con Spark X 2.6 y Kimi K3 guiados por las puntuaciones JEV, y finalmente Gemini 4 Argon construye las cadenas de pensamiento a partir de una biblioteca de patrones de estilo IA y de las puntuaciones JEV, explicando el razonamiento de cada reescritura.

La innovación técnica más destacable es el uso de un discriminador externo como señal de recompensa durante la construcción de datos, junto con el módulo MTP afinado para decodificación especulativa (método `qwen3_5_mtp` en vLLM, con 3 tokens especulativos). El autor reporta que el FP8 (W8A8) es la variante de referencia en calidad, con un JEV medio de 0,0966, una tasa de "desvinculación" del original del 0,844 y una longitud media de 1.036 caracteres en su conjunto de seis prompts.

## Capacidades

- Reescritura de prosa en chino: transforma borradores con estilo de IA en texto fluido con voz de autor, reduciendo la puntuación JEV (probabilidad de sonar a plantilla).
- Razonamiento guiado por cadena de pensamiento específica del dominio literario (etiquetas think) para justificar las decisiones de reescritura.
- Control de similitud con el original: el proyecto impone como restricción no copiar más de 15 caracteres consecutivos.
- Decodificación especulativa integrada mediante MTP, que acelera la generación en vLLM y llama.cpp.
- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Capacidades multilingües: limitadas al chino según la model card.
- No se declaran capacidades de visión, audio, tool calling ni uso como agente autónomo.

## Casos de uso

- Limpieza editorial de manuscritos de novela web: el modelo recibe capítulos generados o asistidos por IA y devuelve prosa reescrita con menor puntuación JEV, integrándose en el flujo de revisión previo a publicación en plataformas como起点 o similares.
- Detección y corrección de "八股" (fórmulas de estilo IA): gracias a la cadena de pensamiento entrenada sobre una biblioteca de patrones, el modelo identifica muletillas y estructuras repetitivas y las sustituye por variaciones naturales.
- Reescritura con control de longitud: el autor indica que se puede fijar la longitud en el prompt para evitar el efecto de "alargar para compensar"; útil para ajustar capítulos a un número de caracteres objetivo.
- Producción de contenido con estilo de autor: al reducir la copia literal (máximo 31,2 caracteres de copia continua en la evaluación FP8), sirve para reescribir material de referencia sin incurrir en plagio textual.
- Despliegue en servidores con GPU de 48 GB: la variante FP8 (35,9 GB de pesos) encaja en una A100 40 GB con cuantización de KV cache en fp8, o en una L40S/A6000 de 48 GB, para servir la API de reescritura a un equipo editorial.
- Despliegue local en GPU de consumo: las variantes GGUF IQ4_XS (15,5 GB) y Q3_K_M (13,7 GB) permiten ejecutar el modelo en tarjetas de 16 GB con llama.cpp, útil para escritores que quieran reescribir sin enviar textos a la nube.
- Evaluación automatizada de calidad literaria: combinado con el discriminador jevnovel3, permite puntuar borradores y priorizar qué capítulos requieren reescritura manual.

## Benchmarks y rendimiento

El autor publica una comparativa de las variantes de cuantización sobre el mismo conjunto de seis prompts, con KV cache en bf16 y midiendo tiempo total (incluye razonamiento y texto final):

| Formato | JEV medio (menor mejor) | Desvinculación del original (mayor mejor) | Copia continua máxima (caracteres) | Copia total | Longitud media | Muestras demasiado largas | Tiempo medio |
|---|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

El autor concluye que FP8 es la mejor opción en calidad, IQ4_XS la más rápida (casi la mitad de tiempo) con una penalización mínima de JEV, y NVFP4 la de menor huella en Blackwell pero con peor puntuación. BF16 se usa como referencia de calidad pero no se evaluó en este conjunto. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- FP8 (este repo): 35,9 GB de pesos; requiere al menos 48 GB de VRAM para contexto moderado con KV cache fp8, o 80 GB para contextos largos y mayor número de secuencias.
- BF16: 54,7 GB de pesos; necesita A100/H100 de 80 GB o dos GPU de 40 GB.
- NVFP4: 19,7 GB; pensado para GPU Blackwell.
- GGUF IQ4_XS: 15,5 GB, apto para RTX 4090 (24 GB) y RTX 4080 (16 GB) con contexto reducido; Q3_K_M (13,7 GB) e IQ3_XS (12,3 GB) para tarjetas de 16 GB o menos.
- GPU recomendadas: H100 80 GB o A100 80 GB para FP8 en producción; L40S/A6000 48 GB como alternativa; RTX 4090 para GGUF.
- Despliegue: vLLM ≥ 0.28 con `--speculative-config '{"method":"qwen3_5_mtp","num_speculative_tokens":3}'` y `--kv-cache-dtype fp8`; llama.cpp con `--spec-type draft-mtp` para las variantes GGUF; también compatible con transformers.
- Rendimiento observado: 71 s de media por prompt en FP8 frente a 41 s en IQ4_XS (conjunto de seis prompts, sin especificar hardware); el MTP está afinado precisamente para elevar los tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-fp8 | 27,3 B | no disponible (ejemplo con 16k) | Reescritura de novela web en chino con JEV y MTP | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3.8-27B (base) | 27,3 B | no disponible | Modelo generalista | según el modelo base | Hugging Face |
| rewrite2 (generación anterior del autor) | no disponible | no disponible | Reescritura AIGC→original | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría (por ejemplo, modelos de reescritura en chino de otros autores), por lo que la comparación cuantitativa con terceros no está disponible.

## Limitaciones y advertencias

- Solo soporta chino; no se declaran capacidades multilingües ni de otros idiomas.
- Es un modelo especializado en reescritura literaria; su uso como asistente general, para código o matemáticas no está validado.
- Riesgo de alucinación y de introducir detalles no presentes en el original: el pipeline de datos intentó evitarlo, pero el autor reconoce que el modelo "加料" (añade contenido) y que en 3 de 6 muestras FP8 el resultado superó la longitud del original.
- Puede acortar o alargar el texto de forma no deseada; se recomienda fijar la longitud en el prompt.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que conviene revisar.
- El repositorio tiene muy poca tracción (216 descargas, 1 like) y fue creado en noviembre de 2026; no hay validación independiente de los resultados.
- Las variantes de 3 y 4 bits (Q3_K_M, Q4_K_M, IQ3_XS) no han sido evaluadas por el autor.
- El modelo depende de un discriminador externo (jevnovel3) para la métrica de calidad; sin él, la evaluación del resultado no es trivial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-27b-fp8
- Variante BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Variante FP8 (cuenta alternativa): https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Variante NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Variante GGUF IQ4_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Variante GGUF Q4_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Variante GGUF IQ3_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- ModelScope BF16: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope FP8: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- ModelScope NVFP4: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- ModelScope IQ4_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- ModelScope Q4_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- ModelScope Q3_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- ModelScope IQ3_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq3xs
