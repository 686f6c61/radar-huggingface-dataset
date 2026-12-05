# beileng/rewrite3-27b-bf16

## Resumen

rewrite3-27B es un modelo de lenguaje especializado en la reescritura de novelas web chinas. Lo desarrolla el usuario independiente beileng (publicado también bajo la cuenta aikexue170) y parte del modelo base Qwen/Qwen3.8-27B, sobre el que se ha realizado un ajuste fino supervisado orientado a una tarea muy concreta: transformar borradores degradados por generación automática (texto con "sabor AIGC", relleno y clichés) en prosa fluida, con estilo de autor y sin copiar literalmente el original.

El modelo resuelve un problema específico del sector editorial de web novel en chino: los textos producidos por LLM genéricos resultan reconocibles por su estilo formulaico. rewrite3 incorpora una cadena de pensamiento especializada en la reescritura y un discriminador externo (jevnovel3 0.8B) que puntúa la probabilidad de que una frase sea "mala" o artificial, lo que guía tanto la construcción del dataset como la evaluación del resultado.

Con 27.320.697.856 parámetros (unos 27,3 mil millones), pesos en BF16 y una licencia Apache 2.0, se distribuye en múltiples formatos (BF16, FP8, NVFP4 y cuatro cuantizaciones GGUF) e incluye decodificación especulativa MTP (multi-token prediction) para aumentar el throughput. Es relevante ahora porque demuestra un patrón de ajuste fino muy verticalizado, con datos sintéticos generados por varios modelos de frontera y evaluados por un clasificador propio, aplicado a un dominio de nicho con requisitos estilísticos estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (~27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | BF16 (base), FP8 W8A8, NVFP4 W4A4, GGUF IQ4_XS, Q4_K_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, FP8, NVFP4); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.8-27B, con una cabeza de predicción multi-token (MTP) afinada para acelerar la inferencia mediante decodificación especulativa. El repositorio se publica con `compressed-tensors`, lo que permite servir las variantes FP8 y NVFP4 con vLLM. La arquitectura concreta (número de capas, dimensión oculta, atención) no se detalla en la model card; solo se identifica la familia `qwen3_5_text`.

El entrenamiento se basa en un dataset construido en varias fases. La generación anterior (rewrite2) usaba 20.000 pares de entrada degradada por AIGC y salida humana, y presentaba tres problemas: el modelo tendía a acortar el texto, carecía de cadena de pensamiento y no distinguía con precisión el estilo formulaico. La nueva versión introduce el discriminador jevnovel3 0.8B, que asigna a cada frase una probabilidad de ser "mala", y construye el corpus con un pipeline de varios modelos: Claude Opus 5.5 para una primera expansión de detalles, puntuación con jevnovel3, revisión puntual con Spark X 2.6, nueva puntuación y una última ronda con Kimi K3. Finalmente, Gemini 4 Argon genera las cadenas de pensamiento a partir de la biblioteca de clichés, el texto degradado, sus puntuaciones y el texto enriquecido. No se especifica el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reescritura de prosa en chino: convierte borradores con estilo AIGC en texto con voz de autor, evitando la copia literal (restricción de no superar 15 caracteres consecutivos idénticos al original).
- Cadena de pensamiento especializada en reescritura: razona sobre el tipo de cliché detectado, la puntuación JEV y la estrategia de modificación antes de generar el texto final.
- Control de la relación con el original: mantiene una métrica de "desvío" (proporción de ventanas de 5 caracteres que no aparecen en el original) y limita la copia literal.
- Ajuste de longitud: puede expandir el texto ("añadir material") o respetar una longitud fijada en el prompt.
- Decodificación especulativa MTP integrada, con soporte en vLLM (`qwen3_5_mtp`) y en llama.cpp (`--spec-type draft-mtp`).
- Generación de texto conversacional (pipeline `text-generation`).
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al chino según la model card.

## Casos de uso

- Reescritura editorial de web novel: el modelo recibe un capítulo generado por un LLM genérico y devuelve una versión con estilo humano, pensada para publicación en plataformas de novela web china; su cadena de pensamiento identifica los clichés antes de reescribir.
- Limpieza de corpus para publicación: editoriales o plataformas que reciben manuscritos asistidos por IA pueden pasar los textos por rewrite3 para reducir la detección de "sabor AIGC" antes de la revisión humana.
- Control de calidad estilístico en pipelines de contenido: integrado con el discriminador jevnovel3, permite puntuar automáticamente la calidad de un texto y decidir si requiere reescritura, con umbrales documentados (por debajo de 0,08 se considera limpio; por encima de 0,2, estilo AIGC marcado).
- Expansión controlada de escenas: la fase de entrenamiento incluyó expansión de detalles; el modelo puede enriquecer descripciones sin introducir información no inferible del texto original, útil para autores que quieren "engordar" escenas sin romper la coherencia.
- Despliegue local en estaciones de trabajo: la variante IQ4_XS (15,5 GB) permite ejecutar el modelo en una GPU de consumo de 16 GB con llama.cpp, con un tiempo medio de 41 s por muestra en la batería de seis prompts del autor.
- Servicio de inferencia a escala con vLLM: la variante FP8 (35,9 GB) con MTP y KV cache en FP8 está pensada como peso principal de producción en GPUs de 48 GB, con `--max-num-seqs 32` y `--gpu-memory-utilization 0.9`.
- Investigación sobre estilos de escritura: el pipeline de datos (discriminador de clichés más cadenas de pensamiento generadas por un modelo de frontera) sirve como referencia metodológica para ajustar modelos a dominios estilísticos estrechos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una evaluación propia con seis prompts y métricas de estilo, comparando formatos de cuantización del mismo modelo (no modelos distintos):

| Formato | JEV medio (menor mejor) | Desvio (mayor mejor) | Copia maxima (caracteres) | Copia total | Longitud media | Muestras demasiado largas | Tiempo medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP8 (W8A8) | 0,0966 | 0,844 | 31,2 | 54,2 | 1036 | 3/6 | 71 s |
| IQ4_XS (GGUF) | 0,0982 | 0,767 | 25,2 | 86,0 | 1007 | 0/6 | 41 s |
| NVFP4 (W4A4) | 0,1016 | 0,804 | 25,5 | 70,2 | 944 | 0/6 | 43 s |

El BF16 no se evaluó con esta batería; el autor lo describe como referencia de calidad. Las variantes Q3_K_M, Q4_K_M e IQ3_XS no se han probado. La puntuación JEV la asigna el discriminador jevnovel3 0.8B, entrenado para distinguir texto artificial de escritura humana.

## Requisitos de hardware

- BF16: 54,7 GB de pesos; requiere al menos una GPU de 80 GB (A100, H100) para inferencia con margen para KV cache, o varias GPUs.
- FP8: 35,9 GB de pesos; encaja en GPUs de 48 GB (A6000, L40S, A100 80 GB con holgura) y es el formato recomendado para producción.
- NVFP4: 19,7 GB de pesos; pensado para GPUs Blackwell con soporte de FP4. El autor advierte que esta cuantización "falla" en calidad y recomienda IQ4_XS en su lugar.
- IQ4_XS (GGUF): 15,5 GB, apto para GPUs de consumo de 16 GB (RTX 4060 Ti, 4070 Ti Super, 4080, 4090) mediante llama.cpp.
- Q4_K_M (17,0 GB): el autor indica que no cabe en 16 GB y recomienda IQ4_XS.
- Q3_K_M (13,7 GB) e IQ3_XS (12,3 GB): para GPUs de 12-16 GB con poco margen.
- Despliegue: vLLM ≥ 0,28 con método `qwen3_5_mtp` y `num_speculative_tokens: 3`; llama.cpp con `--spec-type draft-mtp` para las variantes GGUF. No se mencionan Ollama ni TGI.
- Rendimiento: en la batería del autor, IQ4_XS tarda 41 s de media por muestra frente a 71 s de FP8, con KV cache en BF16 en ambos casos y contando cadena de pensamiento y texto final. No se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación objetiva con alternativas. La model card solo compara variantes de cuantización del propio modelo. Como referencia estructural, el modelo base Qwen3.8-27B comparte arquitectura y licencia, pero no está especializado en reescritura de novelas web; los modelos citados en el pipeline de datos (Claude Opus 5.5, Spark X 2.6, Kimi K3, Gemini 4 Argon) son modelos propietarios usados para generar y revisar datos, no alternativas desplegables comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rewrite3-27B | ~27,3 mil millones | no disponible | Apache 2.0 | Hugging Face y ModelScope, 7 formatos |
| Qwen3.8-27B (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas especializadas en reescritura | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo está entrenado exclusivamente para chino; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Dominio estrecho: está especializado en reescritura de novela web; su uso como modelo generalista de razonamiento, código o matemáticas no está validado.
- Alucinación: la fase de entrenamiento incluye expansión de detalles por parte de modelos de frontera; el autor advierte que el modelo puede "añadir material para cambiar la longitud", por lo que conviene fijar la longitud en el prompt si no se desea expansión.
- Sesgos: no se documentan sesgos específicos; al entrenarse sobre novelas web chinas, puede reproducir tópicos y convenciones de género de ese corpus.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, cuyos términos no se detallan en la información disponible.
- Dependencia de herramientas: el MTP requiere vLLM ≥ 0,28 o llama.cpp con soporte de `draft-mtp`; versiones anteriores no aprovecharán la decodificación especulativa.
- Evaluación limitada: las métricas publicadas se basan en seis prompts y en un discriminador propio (jevnovel3), no en benchmarks estándar ni en evaluación humana independiente.
- Cuantización NVFP4: el propio autor la desaconseja por pérdida de calidad.
- Fecha de creación del repositorio (2026-11-14) y nombres de modelos citados (Claude Opus 5.5, Gemini 4 Argon, Kimi K3, DeepSeek V4.1) figuran tal cual en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite3-27b-bf16
- Repositorio BF16 (cuenta alternativa): https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Repositorio FP8: https://huggingface.co/aikexue170/rewrite3-27b-fp8
- Repositorio NVFP4: https://huggingface.co/aikexue170/rewrite3-27b-nvfp4
- Repositorio IQ4_XS (GGUF): https://huggingface.co/aikexue170/rewrite3-27b-iq4xs
- Repositorio Q4_K_M (GGUF): https://huggingface.co/aikexue170/rewrite3-27b-q4km
- Repositorio Q3_K_M (GGUF): https://huggingface.co/aikexue170/rewrite3-27b-q3km
- Repositorio IQ3_XS (GGUF): https://huggingface.co/aikexue170/rewrite3-27b-iq3xs
- ModelScope BF16: https://modelscope.cn/models/alkaid55555/rewrite3-27b-bf16
- ModelScope FP8: https://modelscope.cn/models/alkaid55555/rewrite3-27b-fp8
- ModelScope NVFP4: https://modelscope.cn/models/alkaid55555/rewrite3-27b-nvfp4
- ModelScope IQ4_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq4xs
- ModelScope Q4_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q4km
- ModelScope Q3_K_M: https://modelscope.cn/models/alkaid55555/rewrite3-27b-q3km
- ModelScope IQ3_XS: https://modelscope.cn/models/alkaid55555/rewrite3-27b-iq3xs
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
