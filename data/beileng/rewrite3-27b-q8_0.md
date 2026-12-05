# beileng/rewrite3-27b-q8_0

## Resumen

rewrite3-27b-q8_0 es una cuantización GGUF Q8_0 de rewrite3-27B, un modelo especializado en la reescritura de texto narrativo chino (web novel) desarrollado por el usuario beileng. El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.320.697.856 parámetros, y se ha afinado para una tarea muy concreta: tomar texto degradado por generación automática (lo que el autor llama "AIGC 劣化稿", borradores con estilo de IA) y reescribirlo en prosa fluida, con voz de autor y sin copiar literalmente el original. El repositorio ocupa 29,0 GB y se distribuye bajo licencia Apache 2.0.

La propuesta técnica es poco habitual: el autor entrena el modelo con una señal de recompensa externa, un clasificador de 0,8B llamado jevnovel3 que asigna a cada frase una probabilidad de ser "mala" (p_bad), y construye cadenas de razonamiento que explican qué tipo de cliché de IA aparece en el texto y cómo corregirlo. El resultado se evalúa con esa misma métrica JEV, junto a métricas de "desvinculación" del original y de copia literal máxima. El modelo incluye además una cabeza MTP (multi-token prediction) para decodificación especulativa, lo que permite acelerar la inferencia en llama.cpp.

Es relevante ahora porque ejemplifica una tendencia de 2026: modelos pequeños o medianos altamente especializados, con pipelines de datos sintéticos curados por varios modelos frontera (Claude Opus, Spark, Kimi, Gemini) y con métricas de evaluación propias del dominio en lugar de benchmarks genéricos. Su alcance es limitado: solo chino, solo reescritura literaria, y sin resultados publicados en MMLU, HumanEval o GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) con cabeza MTP para decodificación especulativa |
| Parámetros totales | 27.320.697.856 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantización | Q8_0 (este repo); también BF16, FP8 W8A8, NVFP4 W4A4, IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors en las variantes BF16/FP8/NVFP4 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,3B parámetros construido sobre Qwen/Qwen3.8-27B, sin mezcla de expertos. La innovación arquitectónica principal es la incorporación de una cabeza MTP embebida en el GGUF (tensores `blk.64.nextn.*`), que permite decodificación especulativa con llama.cpp mediante `--spec-type draft-mtp --spec-draft-n-max 3`. El autor reporta que esta cabeza se ha afinado específicamente para mejorar los tokens por segundo (TPS).

El entrenamiento se apoya en un dataset construido en varias fases. La versión anterior (rewrite2) contenía 20.000 pares de entrada degradada por IA y salida humana, con tres problemas identificados: el modelo tendía a acortar el texto, carecía de cadena de pensamiento y no distinguía con precisión los clichés de IA. La nueva versión introduce jevnovel3 0.8B como detector de clichés que anota cada frase con su probabilidad de ser "mala", seguido de una expansión con Claude Opus 5.5, puntuación con jevnovel3, revisión dirigida con Spark X 2.6 y una última pasada con Kimi K3. Las cadenas de pensamiento se generan con Gemini 4 Argon a partir de un corpus de tipos de cliché, el texto degradado, sus puntuaciones JEV y el texto enriquecido final. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reescritura de prosa narrativa en chino: convierte borradores con estilo de IA en texto con voz de autor, evitando la copia literal (restricción declarada de no superar 15 caracteres consecutivos copiados).
- Detección implícita de clichés de IA: el modelo razona sobre qué tipo de fórmula vacía aparece y cómo sustituirla.
- Cadena de pensamiento especializada en reescritura, orientada a mejorar la generalización y reducir errores lógicos.
- Decodificación especulativa mediante cabeza MTP integrada.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni otras modalidades.
- Capacidad multilingüe: no disponible; el modelo está etiquetado únicamente como chino.

## Casos de uso

- Limpieza de manuscritos de web novel: el modelo recibe un capítulo con prosa artificial y devuelve una versión reescrita con estilo más humano, controlando la longitud mediante instrucciones explícitas en el prompt para evitar el efecto de "alargar para compensar".
- Post-procesado de salidas de otros modelos: en un pipeline donde un LLM genera borradores y se detecta estilo de IA, rewrite3 actúa como segunda pasada de reescritura antes de publicar.
- Edición asistida para autores: el modelo puede reescribir fragmentos manteniendo la trama pero cambiando la formulación, útil como herramienta de revisión estilística en chino.
- Detección y corrección de fórmulas vacías: gracias al entrenamiento con el clasificador jevnovel3, puede señalar y sustituir expresiones típicas de IA en textos largos.
- Generación de variantes de un mismo pasaje: útil para pruebas A/B de estilo en plataformas de ficción serializada.
- Despliegue local en estaciones de trabajo con GPU de consumo: la variante IQ4_XS (15,5 GB) permite ejecución en GPUs de 16-24 GB con llama.cpp, adecuada para escritores que no quieren enviar manuscritos a la nube.
- Aceleración de pipelines de edición: la cabeza MTP reduce latencia en llama.cpp, relevante cuando se procesan muchos capítulos por lotes.

## Benchmarks y rendimiento

El autor publica una evaluación propia con seis prompts, KV cache en bf16 y la misma máquina, midiendo la métrica JEV (probabilidad media de frase "mala", menor es mejor), desvinculación del original (proporción de ventanas de 5 caracteres que no aparecen en el texto fuente, mayor es mejor), copia literal máxima y total (menor es mejor), y tiempo medio.

| Formato | JEV medio ↓ | Desvinculación ↑ | Copia máxima (caracteres) ↓ | Copia total ↓ | Longitud media | Tiempo medio |
|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 43 s |
| Q8_0 (GGUF, este repo) | No evaluado en esta tabla | No evaluado | No evaluado | No evaluado | No evaluado | No evaluado |

El autor indica que BF16 es la referencia de calidad y que Q8_0 es la variante GGUF más cercana a BF16, pero ninguna de las dos se ha evaluado con este conjunto de seis prompts. Tampoco hay resultados para Q3_K_M, Q4_K_M ni IQ3_XS. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para Q8_0: aproximadamente 29 GB de pesos, más KV cache; con contexto de 16.384 tokens y cache en bf16 se recomienda al menos 32-40 GB de VRAM.
- GPUs recomendadas para Q8_0: A100 40/80 GB, H100, L40S, RTX 6000 Ada. No cabe en GPUs de consumo de 24 GB.
- Alternativas para GPU de consumo: IQ4_XS (15,5 GB) cabe en RTX 4090/3090 de 24 GB y, con margen ajustado, en tarjetas de 16 GB; Q3_K_M (13,7 GB) e IQ3_XS (12,3 GB) están pensadas para 16 GB o menos.
- Despliegue: llama.cpp (nightly b12374 o superior) con `llama-server` y decodificación especulativa MTP; vLLM para las variantes BF16, FP8 y NVFP4.
- Latencia: el autor reporta 41 s para IQ4_XS y 71 s para FP8 en la evaluación de seis prompts con KV cache bf16, incluyendo razonamiento y texto final. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27B (este) | 27,3B | No disponible | Reescritura de web novel en chino | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3.8-27B (base) | 27,3B | No disponible | Propósito general | No disponible en la información | Hugging Face |
| Modelos de reescritura alternativos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (reescritura literaria especializada en chino) en la documentación proporcionada. La comparación más directa es con su modelo base Qwen3.8-27B, del que hereda arquitectura y tamaño, pero no se han publicado métricas comparativas entre ambos.

## Limitaciones y advertencias

- Idioma único: solo chino; no se ha validado su comportamiento en castellano ni en otras lenguas.
- Dominio estrecho: entrenado para reescritura de ficción serializada; su uso en otros géneros o en texto técnico no está evaluado.
- Riesgo de alucinación narrativa: el pipeline de datos incluye expansión con modelos externos, por lo que puede introducir detalles no presentes en el original. El autor advierte del efecto "加料换长度" (alargar añadiendo contenido) y recomienda fijar la longitud en el prompt.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus son web novels chinas, con los sesgos propios del género.
- Copia literal: aunque el objetivo es no superar 15 caracteres consecutivos copiados, la métrica de copia máxima en FP8 alcanza 31,2 caracteres, por lo que la restricción no se cumple de forma estricta en todos los casos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones adicionales que no se detallan en la información disponible.
- El repositorio tiene muy poca tracción (89 descargas, 1 like) y fue creado en noviembre de 2026; no hay validación independiente de las métricas del autor.
- La evaluación se basa en solo seis prompts, lo que limita la significación estadística de las comparaciones entre cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/beileng/rewrite3-27b-q8_0
- Variante BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Variante FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Variante NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Variante IQ4_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Variante Q4_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Variante Q3_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Variante IQ3_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- ModelScope BF16: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope Q8_0: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q8_0
- ModelScope FP8: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- ModelScope NVFP4: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- ModelScope IQ4_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- ModelScope Q4_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- ModelScope Q3_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- ModelScope IQ3_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq3xs
