# jekunz/true-friends-character-original-s2

## Resumen

True Friends character model (original, seed 2) es un codificador de tipo ModernBERT desarrollado por jekunz en el marco del proyecto de investigación *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres encoders emparejados del estudio (PIXEL, subword y character) y su función es generar representaciones a nivel de carácter para palabras y textos en 21 lenguas eslavas y germánicas, de modo que sea posible comparar y alinear términos similares entre idiomas.

El modelo no es un generador de texto ni un asistente conversacional: es un encoder bidireccional de 12 capas, 768 unidades ocultas y 12 cabezas de atención con RoPE, con un total de 87.869.135 parámetros (unos 88 millones). Se preentrenó con enmascaramiento al 25 % durante 100.000 pasos sobre 256 fragmentos por paso extraídos de FineWeb-2 (FineWeb para inglés), lo que lo sitúa en la gama de modelos ligeros aptos para inferencia en CPU y GPU de consumo.

Su relevancia es metodológica: forma parte de un conjunto controlado de encoders con el mismo presupuesto de entrenamiento pero distinta tokenización (carácter, subword, PIXEL), lo que permite aislar el efecto de la granularidad de tokenización en el alineamiento cross-lingual de palabras similares. La licencia Apache 2.0 y el formato safetensors facilitan su reutilización en investigación y en pipelines de similitud léxica multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con RoPE, 12 capas, 768 unidades ocultas, 12 cabezas |
| Parametros totales | 87.869.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8/fp16 posible por herramientas externas) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tokenizacion | a nivel de caracter (codepoint_tokenizer.json) |
| Tamano del repo | 0.4 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT en configuración de encoder: 12 capas de atención multi-cabeza con 768 dimensiones ocultas, 12 cabezas y embeddings rotatorios (RoPE). La particularidad es la tokenización a nivel de punto de código Unicode: cada carácter se mapea a un identificador mediante el fichero `tokenizer/codepoint_tokenizer.json`, con tokens especiales `[CLS]` (id 2), `[UNK]` (id 1) y `[SEP]` (id 3). Esto permite representar cualquier palabra de los 21 idiomas sin vocabulario subword y sin problemas de cobertura.

El preentrenamiento se realizó con objetivo de modelado de lenguaje enmascarado (MLM) al 25 % durante 100.000 pasos, con 256 fragmentos por paso, sobre el corpus original de FineWeb-2 (FineWeb para inglés) en las 21 lenguas indicadas. No se documentan en la información disponible fases de ajuste fino supervisado, RLHF ni DPO; es un encoder base orientado a extracción de representaciones. El estudio del que forma parte compara esta variante character con las variantes subword y PIXEL bajo condiciones de entrenamiento emparejadas.

## Capacidades

- Generación de embeddings contextuales a nivel de carácter para textos en 21 lenguas eslavas y germánicas.
- Representación de palabras fuera de vocabulario sin token `[UNK]` real, gracias a la tokenización por punto de código.
- Codificación bidireccional apta para similitud semántica, recuperación de información y clustering de palabras.
- Alineamiento cross-lingual de palabras similares (objetivo central del proyecto True Friends).
- Soporte multilingüe nativo en 21 idiomas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, búlgaro, macedonio, serbio, inglés, alemán, neerlandés, afrikáans, luxemburgués, sueco, danés, noruego bokmål e islandés.
- No dispone de tool calling, function calling, agentes, modo thinking, visión ni audio: es un encoder, no un modelo generativo.

## Casos de uso

- Alineamiento léxico cross-lingual: extraer embeddings de palabras en dos idiomas y calcular similitud coseno para identificar cognados y falsos amigos entre lenguas eslavas y germánicas, aprovechando la tokenización por carácter que evita divergencias de vocabulario.
- Búsqueda de términos similares en diccionarios multilingües: indexar entradas léxicas como vectores y recuperar las más próximas semánticamente dentro de un mismo idioma o entre idiomas emparejados.
- Normalización y deduplicación de vocabulario: agrupar variantes ortográficas y flexiones de una misma palabra en corpus multilingües mediante clustering de embeddings de caracteres.
- Investigación en tokenización: servir como baseline controlado para medir el efecto de la granularidad (carácter frente a subword frente a PIXEL) en tareas de similitud, tal como propone el paper asociado.
- Clasificación de texto ligera: añadir una cabeza de clasificación sobre el `[CLS]` para tareas de detección de idioma, filtrado o moderación en los 21 idiomas soportados, con un coste de cómputo bajo (88 M de parámetros).
- Extracción de características para sistemas de recuperación (retrieval): generar embeddings de pasajes cortos en lenguas de bajos recursos eslavas donde los modelos multilingües grandes pueden estar sobredimensionados.
- Análisis de préstamos y contacto lingüístico: comparar representaciones de palabras nativas y préstamos entre pares de idiomas para estudiar proximidad fonotáctica y ortográfica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo de pesos (88 M de parámetros); en fp16 alrededor de 0,18 GB, más activaciones y overhead del runtime.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650) e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesar grandes corpus; para uso interactivo basta una GPU consumer o CPU multinúcleo.
- Opciones de despliegue: `transformers` (carga directa con `AutoModel.from_pretrained`), exportación a ONNX y `optimum`, o `sentence-transformers` si se envuelve para similitud; llama.cpp y Ollama no aplican de forma nativa al no ser un modelo generativo GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (88 M de parámetros) se espera inferencia en milisegundos por lote en GPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokenizacion | Idiomas | Licencia |
|---|---|---|---|---|---|
| true-friends-character-original-s2 | 87,9 M | no disponible | carácter | 21 (eslavas y germánicas) | apache-2.0 |
| true-friends-subword-original (variante del mismo estudio) | no disponible | no disponible | subword | 21 (eslavas y germánicas) | apache-2.0 (según proyecto) |
| true-friends-pixel-original (variante del mismo estudio) | no disponible | no disponible | PIXEL | 21 (eslavas y germánicas) | apache-2.0 (según proyecto) |
| ModernBERT-base | 149 M | 8.192 tokens | subword (BPE) | principalmente inglés | apache-2.0 |

Las variantes subword y PIXEL del mismo proyecto son las comparaciones más directas, ya que comparten presupuesto de entrenamiento y datos; los datos concretos de parámetros y contexto de esas variantes no están disponibles en la información proporcionada. ModernBERT-base sirve como referencia arquitectónica, pero no está entrenado específicamente para las 21 lenguas del estudio.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto, no responde preguntas y no soporta instrucciones ni conversación.
- No se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb-2 puede heredar sesgos de ese corpus web.
- Riesgo de alucinación no aplicable en sentido generativo, pero las representaciones pueden ser ruidosas para palabras raras o dominios alejados del corpus de preentrenamiento.
- La tokenización por carácter implica secuencias más largas que con subword, lo que aumenta el coste computacional por texto y limita la longitud efectiva de contexto práctico.
- La longitud máxima de contexto no se especifica en la información disponible; conviene verificar la configuración del modelo antes de usarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigación; no hay garantías de rendimiento en tareas downstream sin ajuste fino.
- No incluye cabeza de clasificación ni pooling entrenado: para similitud hay que definir explícitamente la estrategia de pooling (por ejemplo, media de tokens o `[CLS]`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-character-original-s2
- Repositorio de código del proyecto: https://github.com/jekunz/true-friends
- Paper asociado (referenciado en la model card): *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (enlace directo no disponible en la información proporcionada)
- FineWeb-2 (corpus de entrenamiento): no disponible enlace directo en la información proporcionada
- FineWeb (corpus inglés): no disponible enlace directo en la información proporcionada
