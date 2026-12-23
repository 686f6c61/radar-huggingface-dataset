# GyrusAI/gyrus-tamil-medium

## Resumen

gyrus-tamil-medium es un modelo de reconocimiento automático del habla (ASR) para tamil, desarrollado por GyrusAI como un ajuste fino de openai/whisper-medium. Pertenece a la familia gyrus, que incluye también gyrus-tamil-large y gyrus-tamil-large-turbo, y está pensado para transcripción de audio en tamil con una precisión muy superior a la del Whisper original en ese idioma.

La innovación principal es la ampliación del vocabulario con 10.000 tokens específicos de tamil, lo que reduce el número de tokens necesarios por palabra de aproximadamente 8 a unos 2. Esto acelera la decodificación (unas 4 veces menos pasos) y permite manejar palabras y sufijos tamil completos como unidades. El modelo tiene 0,76 mil millones de parámetros, 24 capas de encoder y 24 de decoder, y un vocabulario de 61.865 tokens.

Es relevante porque el Whisper original obtiene un WER muy alto en tamil (44,27 % en FLEURS con decodificación greedy), mientras que gyrus-tamil-medium lo reduce a 16,36 % con decodificación "best", manteniendo un tamaño manejable para GPUs de consumo. El repositorio incluye los modelos de lenguaje n-gram usados por el modo de decodificación más preciso y un script `infer.py` para ejecutar ambos modos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), 24 capas de encoder y 24 de decoder |
| Parametros totales | 774.097.920 (0,76 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-medium, un transformer encoder-decoder diseñado para ASR. GyrusAI añadió 10.000 tokens tamil al vocabulario original, elevándolo a 61.865 tokens, y realizó un ajuste fino específico para tamil. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si se emplearon técnicas como RLHF o DPO (no disponible).

La innovación técnica destacable es la tokenización: el tokenizador original de Whisper escribe el tamil con aproximadamente un carácter por token (unos 8 tokens por palabra), mientras que con los tokens añadidos necesita unos 2 tokens por palabra, lo que reduce el número de pasos del decoder y permite tratar palabras y sufijos tamil completos como unidades únicas. Además, el repositorio incluye modelos de lenguaje n-gram para el modo de decodificación "best", que combina beam search (8), fusión de LM a nivel de token y rescoring con LM. Los conjuntos de test nunca se usaron para entrenamiento y los ajustes de decodificación se eligieron en conjuntos de desarrollo separados.

## Capacidades

- Reconocimiento automático del habla en tamil (transcripción de audio a texto).
- Dos modos de decodificación: "greedy" (búsqueda voraz) y "best" (beam search 8 + fusión de LM a nivel de token + rescoring con LM).
- Tokenización optimizada para tamil con 10.000 tokens añadidos, que reduce el número de tokens por palabra de ~8 a ~2.
- Manejo de palabras y sufijos tamil como unidades completas.
- No dispone de soporte de tool calling, agentes, visión ni audio más allá de la transcripción ASR (no disponible).
- Capacidad multilingüe limitada al tamil (único idioma declarado).

## Casos de uso

- Transcripción de reuniones y entrevistas en tamil: el modelo convierte grabaciones de audio en texto con un WER del 16,36 % en FLEURS (modo "best"), adecuado para actas y notas internas donde no se requiere transcripción literal perfecta.
- Subtitulado y accesibilidad para contenido audiovisual en tamil: con una velocidad de decodificación de hasta 13,4× tiempo real en greedy (RTX 3090, FP32), permite procesar horas de vídeo en minutos.
- Atención al cliente por voz en tamil: integrado en un pipeline ASR + NLU, el modelo transcribe las consultas de los usuarios con una tasa de error de caracteres del 3,66 % en FLEURS, suficiente para alimentar sistemas de intención y enrutamiento.
- Análisis de llamadas y control de calidad: la transcripción masiva de grabaciones permite aplicar búsqueda de palabras clave y análisis de sentimiento sobre el texto resultante.
- Generación de corpus y datasets en tamil: el modelo puede transcribir audio de dominio público para construir datasets de texto tamil, aprovechando la tokenización optimizada que reduce el coste de decodificación.
- Sistemas de dictado y notas de voz: en aplicaciones móviles o de escritorio, el modelo de 0,76 B puede ejecutarse en GPUs de consumo para transcribir notas de voz en tamil con baja latencia.
- Investigación en ASR de bajos recursos: sirve como referencia de ajuste fino con ampliación de vocabulario para idiomas con escritura no latina, comparando el efecto de los tokens añadidos en WER y velocidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER / CER en %, normalización de texto tamil de Gyrus; menor es mejor). Medidos en FP32 sobre una RTX 3090.

| Modelo | Decodificación | FLEURS (tamil test) | Common Voice (tamil test) |
|---|---|---|---|
| Whisper large-v3 (original, referencia) | greedy | 44,27 / 10,56 | 49,72 / 11,26 |
| gyrus-tamil-large | greedy | 16,07 / 3,34 | 23,50 / 3,95 |
| gyrus-tamil-large | best | 15,32 / 3,17 | 22,89 / 3,79 |
| gyrus-tamil-large-turbo | greedy | 18,37 / 4,27 | 26,52 / 4,69 |
| gyrus-tamil-large-turbo | best | 17,04 / 4,11 | 25,12 / 4,33 |
| **gyrus-tamil-medium** | greedy | 17,83 / 4,33 | 24,34 / 4,00 |
| **gyrus-tamil-medium** | **best** | **16,36 / 3,66** | **24,34 / 4,10** |

Resultados con el normalizador de texto de Whisper (`BasicTextNormalizer`), para comparación con resultados publicados con ese criterio. Este normalizador elimina signos vocálicos tamil y el pulli (்) y divide palabras en ellos, por lo que los valores son mucho más bajos y solo deben compararse con otros resultados con normalizador de Whisper.

| Modelo | Decodificación | FLEURS (tamil test) | Common Voice (tamil test) |
|---|---|---|---|
| Whisper large-v3 (original, referencia) | greedy | 18,31 / 10,47 | 17,93 / 9,59 |
| gyrus-tamil-large | greedy | 7,28 / 5,03 | 6,61 / 3,78 |
| gyrus-tamil-large | best | 7,00 / 4,88 | 6,47 / 3,71 |
| gyrus-tamil-large-turbo | greedy | 8,57 / 6,02 | 7,89 / 4,38 |
| gyrus-tamil-large-turbo | best | 8,18 / 5,88 | 7,33 / 4,19 |
| **gyrus-tamil-medium** | greedy | 8,43 / 6,04 | 7,13 / 3,96 |
| **gyrus-tamil-medium** | **best** | **7,56 / 5,35** | **7,13 / 4,06** |

Velocidad medida en una RTX 3090 en FP32, en múltiplos de tiempo real (FLEURS / Common Voice, clips de ~12 s / ~6 s):

| Modelo | greedy (batch 16) | best (batch 6) |
|---|---|---|
| Whisper large-v3 (original, referencia) | 13,4× / no disponible | no disponible |

Los datos de velocidad de gyrus-tamil-medium no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 0,76 B parámetros en FP32 los pesos ocupan aproximadamente 3,1 GB; en FP16/BF16 unos 1,5 GB, más el overhead de activaciones y del decoder.
- GPU recomendadas: el autor midió en una RTX 3090 en FP32. Por tamaño, cabe holgadamente en GPUs de consumo como RTX 3090, RTX 4090, RTX 3080 o superiores; también en A100/H100 para mayor throughput.
- Cabe en GPU de consumo: sí, con 0,76 B parámetros es viable en GPUs consumer con 8 GB o más de VRAM en FP16.
- Opciones de despliegue: transformers con el script `infer.py` incluido en el repositorio (obligatorio, ya que `pipeline()` y `model.generate()` estándar cortan el texto por la posición de los tokens tamil añadidos respecto a los ids de timestamp de Whisper). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no disponible).
- Latencia y throughput estimados: no disponibles para gyrus-tamil-medium en la información proporcionada; la referencia de Whisper large-v3 es 13,4× tiempo real en greedy (batch 16, RTX 3090, FP32).

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | FLEURS WER (best, norm. Gyrus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gyrus-tamil-medium | whisper-medium | 0,76 B | no disponible | 16,36 | Apache 2.0 | Hugging Face |
| gyrus-tamil-large | whisper-large | no disponible | no disponible | 15,32 | no disponible | Hugging Face |
| gyrus-tamil-large-turbo | whisper-large-turbo | no disponible | no disponible | 17,04 | no disponible | Hugging Face |
| Whisper large-v3 (original) | whisper | no disponible | no disponible | 44,27 (greedy) | no disponible | Hugging Face |

gyrus-tamil-medium es el miembro más pequeño de la familia gyrus y ofrece un equilibrio entre precisión (16,36 % WER en FLEURS, frente al 44,27 % de Whisper large-v3 original) y tamaño (0,76 B parámetros). gyrus-tamil-large es más preciso (15,32 %) y gyrus-tamil-large-turbo es el más rápido según la model card, aunque los datos de tamaño y licencia de esos dos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible; como todo modelo ASR, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitación de idioma: el modelo solo soporta tamil (ta); no está entrenado para otros idiomas.
- Limitación de contexto: no disponible; hereda la ventana de audio de 30 s de Whisper.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución con atribución; el modelo base openai/whisper-medium también es Apache 2.0.
- Caveat importante para producción: no usar `pipeline()` ni `model.generate()` estándar de transformers, porque los ids de los tokens tamil añadidos quedan por encima de los ids de timestamp de Whisper y la decodificación estándar corta el texto. Es obligatorio usar el script `infer.py` del repositorio.
- Los resultados de benchmarks están declarados por el autor y no están verificados (`verified: false` en el model-index).
- El normalizador de texto tamil de Gyrus produce WER/CER mucho más altos que el `BasicTextNormalizer` de Whisper; no comparar cifras entre ambos criterios.
- El repositorio ocupa 6,1 GB, muy por encima del tamaño de los pesos (0,76 B parámetros), debido a los modelos de lenguaje n-gram incluidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GyrusAI/gyrus-tamil-medium
- Modelo base: https://huggingface.co/openai/whisper-medium
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- gyrus-tamil-large: https://huggingface.co/GyrusAI/gyrus-tamil-large
- gyrus-tamil-large-turbo: https://huggingface.co/GyrusAI/gyrus-tamil-large-turbo
- Paper de referencia (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Dataset FLEURS (google/fleurs, config ta_in): https://huggingface.co/datasets/google/fleurs
- Resultados completos (RESULTS.md): referenciado en la model card, no disponible como enlace directo en la información proporcionada.
