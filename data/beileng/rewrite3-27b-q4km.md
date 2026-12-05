# beileng/rewrite3-27b-q4km

## Resumen

rewrite3-27b-q4km es una cuantización GGUF Q4_K_M del modelo rewrite3-27B, un ajuste fino especializado en la reescritura de novelas web chinas. Lo desarrolla el usuario beileng (también publicado bajo la cuenta aikexue170) partiendo del modelo base Qwen/Qwen3.8-27B, un transformer denso de aproximadamente 27.320 millones de parámetros. El modelo resuelve un problema muy concreto: tomar textos degradados por generación automática (lo que el autor denomina "八股" o prosa estereotipada de IA) y reescribirlos en un estilo más natural, con voz de autor y sin copiar literalmente el original.

La propuesta técnica se apoya en tres pilares: una cadena de pensamiento especializada en reescritura para mejorar la generalización, un discriminador externo (jevnovel3 0.8B) que puntúa la probabilidad de que una frase sea "mala" o artificial, y un ajuste del cabezal MTP (multi-token prediction) para acelerar la decodificación especulativa. El resultado es un modelo de nicho, orientado exclusivamente al chino, con licencia Apache 2.0 y un peso de 17,0 GB en esta cuantización.

Es relevante ahora porque demuestra un patrón de trabajo reproducible: usar un modelo juez pequeño como señal de recompensa durante la construcción del dataset, combinar varios modelos generativos para la ampliación y corrección del texto, y destilar después una cadena de pensamiento con un modelo de razonamiento potente. Esta ficha documenta la versión Q4_K_M, que el propio autor desaconseja para GPU de 16 GB en favor de IQ4_XS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) con cabezal MTP embebido |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (este repo); la familia incluye BF16, Q8_0, FP8 W8A8, NVFP4 W4A4, IQ4_XS, Q3_K_M e IQ3_XS |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con cabezal MTP embebido en `blk.32.nextn.*`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de unos 27.300 millones de parámetros. Sobre esa base se aplica un ajuste fino orientado a la reescritura de novela web china. La innovación principal no está en la arquitectura sino en el pipeline de datos y en el ajuste del cabezal MTP, que permite decodificación especulativa con llama.cpp mediante `--spec-type draft-mtp --spec-draft-n-max 3`.

El dataset se construyó en varias fases. Primero se recopilaron 20.000 pares del proyecto anterior (rewrite2) con entrada degradada por IA y salida humana. Para corregir los sesgos detectados (tendencia a acortar, falta de cadena de pensamiento y mala identificación de prosa artificial) se introdujo jevnovel3 0.8B como clasificador de frases "malas", anotando cada oración con una probabilidad al final. Después se amplió el texto humano con Claude Opus 5.5, se puntuó con jevnovel3, se corrigió con Spark X 2.6 y se hizo una última pasada con Kimi K3. Finalmente, Gemini 4 Argon generó las cadenas de pensamiento a partir del texto humano, la versión degradada, las puntuaciones y una taxonomía de tipos de prosa artificial. El resultado es un corpus con trazas de razonamiento que explican por qué una frase es artificial y cómo reescribirla.

## Capacidades

- Generación de texto en chino orientada a la reescritura literaria y a la novela web.
- Cadena de pensamiento especializada en detectar y corregir prosa estereotipada de IA.
- Reescritura con control de similitud: el autor impone una restricción de no copiar más de 15 caracteres consecutivos del original.
- Decodificación especulativa mediante cabezal MTP integrado, compatible con llama.cpp reciente.
- Capacidad de seguir instrucciones sobre longitud del texto resultante (el autor recomienda fijar la longitud en el prompt para evitar "inflado").
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo más allá del chino.

## Casos de uso

- Reescritura de manuscritos generados por IA: el modelo recibe un capítulo con prosa artificial y devuelve una versión más natural, manteniendo la trama y evitando copiar literalmente el original, gracias a la restricción de 15 caracteres y a la cadena de pensamiento entrenada para ese fin.
- Edición literaria asistida para autores de novela web: se puede usar como primera pasada sobre borradores propios para eliminar muletillas y frases hechas antes de la revisión humana, con la ventaja de que el modelo explica en su cadena de pensamiento qué frases considera artificiales.
- Limpieza de corpus para entrenamiento: utilizable como filtro generativo en pipelines que necesitan convertir texto sintético en texto con estilo humano antes de alimentar otros modelos.
- Localización de estilo dentro de una misma obra: al estar entrenado sobre pares degradado/humano, permite armonizar capítulos escritos por distintas fuentes o modelos generativos hacia una voz consistente.
- Despliegue local en estaciones de trabajo con GPU de 24 GB o más: la cuantización Q4_K_M (17,0 GB) permite ejecución con llama.cpp u Ollama en hardware de consumo alto, sin depender de API externa, lo que resulta útil para editoriales con requisitos de confidencialidad sobre manuscritos inéditos.
- Evaluación comparativa de calidad de prosa: combinado con jevnovel3 0.8B como juez, sirve para medir de forma objetiva la "cantidad de IA" de un texto antes y después de la reescritura, un flujo útil en equipos de control de calidad editorial.

## Benchmarks y rendimiento

El autor publica una comparativa interna sobre seis prompts, con KV cache en bf16 y midiendo tiempo total incluyendo cadena de pensamiento y texto final. La métrica JEV es la probabilidad media de que una frase sea artificial (menor es mejor); la "tasa de despegue" mide la proporción de ventanas de 5 caracteres que no aparecen en el original (mayor es mejor); la copia mide caracteres idénticos al original.

| Formato | JEV medio | Despegue | Copia maxima (caracteres) | Copia total | Longitud media | Tiempo medio |
|---|---|---|---|---|---|---|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 43 s |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El propio autor indica que Q3_K_M, Q4_K_M e IQ3_XS aún no se han evaluado con este protocolo.

## Requisitos de hardware

- VRAM estimada: 17,0 GB de pesos en Q4_K_M; con contexto de 16k y KV cache en bf16 hay que sumar varios GB adicionales. El autor señala que esta cuantización no cabe en una GPU de 16 GB y recomienda IQ4_XS (14,4 GB) para ese caso.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para Q4_K_M con contexto moderado; A100 40/80 GB o H100 para FP8/BF16 con contextos largos.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más con Q4_K_M; en 16 GB conviene bajar a IQ4_XS o Q3_K_M.
- Opciones de despliegue: llama.cpp (nightly b12374 o superior, con `--spec-type draft-mtp --spec-draft-n-max 3`), llama-server, Ollama; para BF16/FP8/NVFP4 el autor remite a vLLM (NVFP4 requiere arquitectura Blackwell).
- Latencia y throughput: en la comparativa del autor, IQ4_XS tarda unos 41 s por muestra de seis prompts frente a 71 s de FP8; no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-27b-q4km | 27,3 B | no disponible | Reescritura de novela web china, MTP | Apache 2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3.8-27B (base) | 27,3 B | no disponible | Modelo generalista multilingüe | según modelo base | Hugging Face |
| rewrite2 (generación anterior) | no disponible | no disponible | Reescritura sin cadena de pensamiento | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de propósito general en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma: solo chino; no se ha validado su comportamiento en castellano ni en otras lenguas.
- Nicho muy estrecho: está entrenado para reescritura de novela web; su rendimiento en otras tareas de generación no está documentado.
- Riesgo de alucinación y de "inflado": el propio autor advierte que el modelo puede alargar el texto respecto al original ("加料换长度"); conviene fijar la longitud en el prompt.
- Dependencia de un juez externo: las métricas JEV provienen de jevnovel3 0.8B, un modelo del mismo autor, por lo que la evaluación no es independiente.
- Restricción de copia: el autor impone no copiar más de 15 caracteres consecutivos, pero en la comparativa FP8 registra una copia máxima de 31,2 caracteres, lo que indica que la restricción no siempre se cumple.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener condiciones adicionales que conviene revisar antes de explotarlo en producción.
- Esta cuantización concreta (Q4_K_M) no ha sido evaluada con el protocolo JEV del autor; las cifras publicadas corresponden a FP8, IQ4_XS y NVFP4.
- Requiere versiones recientes de llama.cpp para aprovechar el cabezal MTP; en versiones antiguas se pierde la aceleración especulativa.
- El repositorio tiene muy poca tracción (386 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-27b-q4km
- Repositorio del autor para Q4_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q4km
- ModelScope Q4_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- BF16: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Q8_0: https://huggingface.co/aikexue170/rewrite3-27b-q8_0
- FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- IQ4_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Q3_K_M: https://huggingface.co/aikexue170/rewrite3-27b-q3km
- IQ3_XS: https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
