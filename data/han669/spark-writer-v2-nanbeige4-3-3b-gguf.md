# han669/Spark-Writer-v2-Nanbeige4.3-3B-GGUF

## Resumen

Spark Writer v2 · Nanbeige es un ajuste fino (LoRA) del modelo base Nanbeige/Nanbeige4.3-3B, desarrollado por el usuario han669, especializado en la redacción de borradores de publicaciones para X (Twitter) a partir de notas breves en inglés. El modelo recibe los hechos, la reacción del autor y las salvedades que desee conservar, y produce un único borrador que se ejecuta localmente sobre llama.cpp.

Se distribuye en formato GGUF (cuantización Q4_K_M de 2,57 GB) con licencia Apache 2.0 y soporte de plantilla de chat embebida. Está orientado a un caso de uso muy concreto —escritura de posts para X— y su autor publica un estudio comparativo ciego con intervalos de confianza bootstrap frente a Qwen, Spark Writer v1 e Inkling, lo que lo hace relevante para evaluar modelos pequeños especializados en escritura frente a asistentes generalistas.

El modelo base Nanbeige4.3-3B aporta el conocimiento lingüístico general; el ajuste LoRA, entrenado sobre el dataset poseljacob/tweet-human-vs-ai-v5, especializa la salida en el formato y el tono de un post para X. El repositorio incluye un script auxiliar en Python (`post.py`) y un system prompt que fijan los parámetros de muestreo recomendados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Nanbeige4.3-3B; detalles no disponibles) |
| Parametros totales | 3B (según el nombre del modelo y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (configuración recomendada por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,57 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repo del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Nanbeige/Nanbeige4.3-3B, un transformer de aproximadamente 3.000 millones de parámetros. No se dispone de información detallada sobre la arquitectura interna del modelo base ni sobre el número de tokens de entrenamiento del ajuste. El dataset de entrenamiento declarado es `poseljacob/tweet-human-vs-ai-v5`, orientado a distinguir y generar publicaciones humanas frente a generadas por IA.

El autor no documenta si hubo RLHF, DPO u otras etapas de alineación. La innovación destacable no está en la arquitectura sino en el flujo de uso: el modelo se acompaña de un system prompt, un script `post.py` y unos parámetros de muestreo fijados (temperatura 0,28, top-p 0,9, top-k 25, min-p 0, repeat penalty 1,04, 256 tokens de salida) para producir un único borrador reproducible y verificable.

## Capacidades

- Generación de texto en inglés orientada a la escritura de posts para X.
- Soporte de dos modalidades de entrada: notas sueltas (`Spark: tus notas`) y reacciones a citas (`Quote-tweeting:` con el texto citado y la reacción).
- Aplicación de comprobaciones de longitud y detección de salidas vacías o incompletas mediante el script auxiliar.
- Ejecución local en CPU mediante llama.cpp, sin dependencias de servicios en la nube.
- Plantilla de chat embebida en el GGUF, con instrucción de desactivar el modo de razonamiento (etiquetas think).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Redacción de posts técnicos para X: a partir de notas sobre un cambio de rendimiento o una decisión de ingeniería, el modelo produce un borrador de una sola publicación con el tono del autor. Es adecuado porque el ajuste se entrenó específicamente sobre publicaciones humanas frente a generadas por IA.
- Reacciones a citas (quote posts): el flujo `--quote` permite introducir el texto de otra persona y la reacción propia, y el modelo redacta el post combinando ambos. El autor advierte que conviene revisar el resultado porque el modelo a veces repite las palabras del autor citado como propias.
- Publicación de observaciones personales: la categoría "Personal" obtuvo la puntuación más alta frente a Qwen (78,1% de puntos en el test nuevo), lo que lo hace adecuado para posts de experiencia personal.
- Actualizaciones técnicas breves: la categoría "Technical" alcanzó 67,5% frente a Qwen, con solo 2 marcas de error factual o de intención en 40 prompts.
- Redacción local sin conexión: el modelo corre en CPU con llama.cpp, por lo que sirve para entornos con requisitos de privacidad en los que no se quiere enviar notas a un servicio externo.
- Generación reproducible con semilla fija: el script `post.py` acepta `--seed 42` para volver a muestrear, útil para comparar variantes de un mismo borrador.
- Alternativa ligera a Spark Writer v1: el autor indica que v1 es más rápido, consume menos memoria y comete menos errores en citas, por lo que v2 se reserva para casos en los que se prioriza la calidad del borrador sobre el coste.

## Benchmarks y rendimiento

El autor publica un estudio comparativo ciego con jueces de IA. Cada puntuación es la cuota de puntos de preferencia de v2 frente al oponente; los intervalos son intervalos bootstrap del 95% sobre los prompts. Las cifras de marcas muestran v2 / oponente.

| Test | Prompts | Puntos v2 | Intervalo 95% | Marcas factual/intención | Inválidos |
|---|---:|---:|---:|---:|---:|
| Nuevo vs Qwen | 160 | 67,0% | 62,3%–71,6% | 22 / 40 | 0 / 0 |
| Nuevo vs Spark Writer v1 | 160 | 61,1% | 56,9%–65,3% | 22 / 27 | 0 / 1 |
| Público v5 vs Qwen | 71 | 54,6% | 47,5%–61,6% | 12 / 18 | 5 / 9 |
| Público v5 vs Spark Writer v1 | 71 | 67,3% | 60,9%–73,2% | 12 / 32 | 5 / 7 |
| Público v5 vs Inkling | 71 | 53,9% | 46,8%–60,9% | 12 / 20 | 5 / 8 |
| Primer estudio vs Qwen | 200 | 69,6% | 65,8%–73,5% | 23 / 57 | 1 / 9 |
| Primer estudio vs Spark Writer v1 | 200 | 56,9% | 53,1%–60,6% | 23 / 20 | 1 / 1 |

Desglose del test nuevo (160 prompts) frente a Qwen por temática:

| Temática | Prompts | Puntos v2 | Intervalo 95% | Marcas factual/intención | Inválidos |
|---|---:|---:|---:|---:|---:|
| Técnico | 40 | 67,5% | 59,4%–75,0% | 2 / 11 | 0 / 0 |
| Noticias | 40 | 63,8% | 53,8%–73,1% | 3 / 9 | 0 / 0 |
| Personal | 40 | 78,1% | 70,0%–85,6% | 1 / 11 | 0 / 0 |
| Citas | 40 | 58,8% | 48,8%–68,8% | 16 / 9 | 0 / 0 |

En el test principal (160 prompts) hubo 102 victorias, 26 empates y 32 derrotas frente a Qwen. En el test público de 71 prompts, los intervalos frente a Qwen e Inkling incluyen el 50%, por lo que el autor califica esos resultados de no concluyentes. El modelo copió literalmente una nota y mantuvo las mismas palabras en 42 de 160 prompts (ignorando puntuación, espaciado y mayúsculas), frente a 1 en Qwen. Cuando ambos modelos cambiaron las palabras, v2 obtuvo el 63,9% en 117 prompts.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 2,57 GB en disco; la inferencia en CPU está soportada y documentada por el autor.
- GPU recomendadas: no disponibles; el autor documenta ejecución en CPU mediante llama.cpp.
- Compatibilidad con GPU de consumo: no disponible de forma explícita, pero el tamaño del GGUF (2,57 GB) es compatible con tarjetas de consumo de gama media en cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (build reciente con soporte para Nanbeige), `llama-server`, el script `post.py` incluido en el repo, y aplicaciones de chat GGUF que carguen la plantilla embebida.
- Latencia y throughput: no disponibles. El autor menciona que Spark Writer v1 es "más rápido y usa menos memoria" que v2, sin cifras concretas.
- Configuración recomendada: 256 tokens de salida, contexto de 1.024 tokens, temperatura 0,28, top-p 0,9, top-k 25, min-p 0, repeat penalty 1,04.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark Writer v2 (Nanbeige) | ~3B | 1.024 tokens (recomendado) | Apache 2.0 | GGUF en HF | 67,0% de puntos frente a Qwen en el test nuevo |
| Spark Writer v1 (LFM3-1.7B) | ~1,7B | No disponible | Apache 2.0 (según repo) | GGUF en HF | Más rápido, menos memoria, menos errores en citas; v2 le gana 61,1% en el test nuevo |
| Qwen (versión no especificada) | No disponible | No disponible | No disponible | No disponible | Oponente de referencia en el estudio; v2 le gana 67,0% en el test nuevo |
| Inkling | No disponible | No disponible | No disponible | No disponible | Oponente en el test público; resultado no concluyente (53,9%, intervalo incluye el 50%) |

## Limitaciones y advertencias

- El modelo repite a veces las palabras del autor citado como si fueran propias. En el test nuevo, 16 de las 22 marcas factuales o de intención provinieron de las 40 reacciones a citas.
- En el test público de 71 prompts, los resultados frente a Qwen e Inkling no son concluyentes: los intervalos de confianza incluyen el 50%.
- El modelo copió literalmente una nota y mantuvo las mismas palabras en 42 de 160 prompts, lo que puede producir borradores poco elaborados.
- En el estudio anterior de 200 prompts, v2 cometió tres errores factuales o de intención más que v1 pese a liderar en preferencia.
- Solo soporta inglés; no se documentan capacidades multilingües.
- La ventana de contexto recomendada es de 1.024 tokens, insuficiente para entradas largas.
- El recuento de parámetros no está verificado; el tamaño de 3B procede del nombre del modelo y del modelo base.
- El autor recomienda revisar siempre el borrador antes de publicar y eliminar frases que atribuyan al autor acciones o hechos no introducidos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B tiene su propia licencia que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente.
- El script auxiliar cuenta enlaces y emojis de forma literal, por lo que el recuento del editor de X puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/han669/Spark-Writer-v2-Nanbeige4.3-3B-GGUF
- Descarga directa del GGUF Q4_K_M: https://huggingface.co/han669/Spark-Writer-v2-Nanbeige4.3-3B-GGUF/resolve/main/Spark-Writer-v2-Nanbeige4.3-3B.Q4_K_M.gguf?download=true
- Estudio comparativo (carpeta study): https://huggingface.co/han669/Spark-Writer-v2-Nanbeige4.3-3B-GGUF/tree/main/study
- Spark Writer v1: https://huggingface.co/han669/Spark-Writer-LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Dataset: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
