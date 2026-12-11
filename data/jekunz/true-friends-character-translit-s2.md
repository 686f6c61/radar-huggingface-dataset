# jekunz/true-friends-character-translit-s2

## Resumen

True Friends character model (translit, seed 2) es un encoder tipo ModernBERT desarrollado por jekunz como parte del proyecto *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres encoders emparejados del estudio (PIXEL, subword y character) y su propósito es generar representaciones a nivel de carácter para palabras y pasajes en 21 lenguas eslavas y germánicas, con el objetivo de alinear palabras similares entre lenguas emparentadas.

El modelo resuelve un problema concreto de multilingüismo: la alineación cross-lingual de palabras similares (cognados y falsos amigos) cuando se trabaja a nivel de carácter en lugar de subword. Para ello se preentrenó con enmascaramiento al 25 % sobre FineWeb-2 en 21 idiomas, incorporando además un 10 % de documentos cirílicos acompañados de su transliteración, lo que le permite manejar variantes transliteradas de manera explícita.

Con 87,9 millones de parámetros, 12 capas, 768 unidades ocultas, 12 cabezas de atención y RoPE, es un modelo compacto y ligero (repo de 0,4 GB) publicado bajo licencia Apache 2.0. Su interés actual reside en que ofrece una alternativa de código abierto y de bajo coste para tareas de similitud léxica y recuperación cross-lingual en el espacio eslavo-germánico, un ámbito tradicionalmente dominado por modelos multilingües mucho más grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (12 capas, 768 unidades ocultas, 12 cabezas, RoPE) |
| Parametros totales | 87.878.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 unidades ocultas, 12 cabezas de atención y codificación posicional rotatoria (RoPE), etiquetado como ModernBERT en los tags del repositorio. Opera a nivel de carácter mediante un tokenizador de puntos de código (codepoint tokenizer) incluido en el repo, con tokens especiales `[CLS]`, `[UNK]` y `[SEP]`. El preentrenamiento se realizó con enmascaramiento al 25 % durante 100 000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas.

La innovación principal es el componente de transliteración: el 10 % de los documentos en cirílico se presentaron como pasajes seguidos de su transliteración, de modo que el encoder aprende a alinear representaciones entre escritura nativa y transliterada. Este diseño forma parte del estudio True Friends, que compara tres paradigmas de representación (PIXEL, subword y carácter) para la alineación cross-lingual de palabras similares. No se documentan en la información disponible fases de RLHF, DPO ni ajuste supervisado posteriores al preentrenamiento.

## Capacidades

- Generación de embeddings a nivel de carácter para palabras, frases y pasajes en 21 lenguas eslavas y germánicas.
- Alineación cross-lingual de palabras similares (cognados, préstamos y falsos amigos) entre lenguas emparentadas.
- Manejo explícito de texto cirílico y de su transliteración, gracias al entrenamiento con pasajes transliterados.
- Representaciones robustas ante variaciones ortográficas y morfológicas al operar sobre puntos de código.
- Codificación de pasajes completos para tareas de recuperación y similitud semántica.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de cognados y falsos amigos: el encoder permite calcular similitud entre palabras de lenguas eslavas emparentadas (por ejemplo, polaco y checo) a nivel de carácter, lo que resulta útil en lexicografía computacional y en la construcción de diccionarios bilingües automáticos.
- Recuperación de información cross-lingual: se pueden indexar pasajes en distintas lenguas y recuperar documentos relevantes entre idiomas mediante embeddings de pasaje, aprovechando que el modelo fue preentrenado sobre FineWeb-2 en los 21 idiomas.
- Normalización de texto transliterado: gracias al 10 % de documentos cirílicos con transliteración, el modelo puede alinear texto en escritura nativa con su forma transliterada, útil en pipelines de limpieza y unificación de corpus.
- Agrupación y deduplicación de corpus multilingües: los embeddings de carácter permiten agrupar documentos o cadenas casi idénticas entre lenguas eslavas y germánicas, reduciendo duplicados en datasets de entrenamiento.
- Búsqueda de similitud léxica en aplicaciones de traducción asistida: integrado como componente de similitud, ayuda a sugerir equivalencias y a señalar falsos amigos en herramientas de TAO.
- Análisis de variación dialectal y ortográfica: al operar sobre puntos de código, captura diferencias de escritura entre variantes (por ejemplo, serbio en cirílico y latino) sin necesidad de tokenizadores específicos.
- Investigación en representaciones cross-linguales: sirve como línea base reproducible del estudio True Friends para comparar paradigmas PIXEL, subword y carácter con el código publicado en el repositorio del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,35 GB de pesos (87,9 M de parámetros); en fp16/bf16, aproximadamente 0,18 GB. Con overhead de activaciones, cabe holgadamente en menos de 2 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); para lotes grandes o throughput alto, A100 o H100.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModel` (según el ejemplo de la model card); el formato safetensors es compatible con vLLM y TGI para tareas de embedding, y con llama.cpp/Ollama solo si se convierte a GGUF (no se documenta conversión oficial).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends character (translit, seed 2) | 87,9 M | no disponible | Encoder de carácter, 21 lenguas eslavo-germánicas | Apache 2.0 | Hugging Face |
| True Friends PIXEL (mismo estudio) | no disponible | no disponible | Encoder PIXEL del estudio True Friends | no disponible | no disponible |
| True Friends subword (mismo estudio) | no disponible | no disponible | Encoder subword del estudio True Friends | no disponible | no disponible |
| XLM-RoBERTa base | 278 M | 512 tokens | Encoder subword multilingüe (100 lenguas) | MIT | Hugging Face |

La comparación con XLM-RoBERTa base es la referencia más cercana en tamaño y función, aunque este último cubre 100 idiomas y opera a nivel de subword, mientras que el modelo de jekunz se especializa en 21 lenguas y en representación por carácter con transliteración. Los otros dos encoders del estudio True Friends son las alternativas naturales para comparar paradigmas, pero no se dispone de sus especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto, no soporta instrucciones ni diálogo.
- Cobertura lingüística limitada a 21 lenguas eslavas y germánicas; el rendimiento fuera de ese conjunto no está documentado.
- El tokenizador de carácter usa `[UNK]` (id 1) para puntos de código no vistos, lo que puede degradar representaciones con emojis, símbolos raros o escrituras no cubiertas.
- La longitud máxima de contexto no se especifica en la model card; conviene validarla empíricamente antes de usarlo con pasajes largos.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de similitudes espurias entre palabras de lenguas distintas (falsos positivos en alineación léxica).
- Sesgos de dominio: el preentrenamiento sobre FineWeb-2 puede infrarrepresentar registros técnicos, jurídicos o conversacionales.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluación en producción; el modelo tiene 0 descargas y 0 likes, por lo que carece de validación comunitaria.
- No se documentan cuantizaciones oficiales ni conversiones a GGUF; el despliegue en llama.cpp/Ollama requeriría conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-character-translit-s2
- Código del proyecto True Friends: https://github.com/jekunz/true-friends
- Paper del estudio (referenciado en la model card, sin URL directa): *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*
