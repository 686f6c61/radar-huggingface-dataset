# jekunz/true-friends-subword-translit-s3

## Resumen

True Friends es una familia de encoders de investigación desarrollada por jekunz (Jan Kunz) para estudiar la alineación cross-lingual de palabras similares (cognados y falsos amigos) entre lenguas eslavas y germánicas. Esta variante concreta, `true-friends-subword-translit-s3`, es el encoder de subpalabras entrenado con la semilla 3, e incorpora una innovación concreta: el 10 % de los documentos en cirílico se presentan como pasajes seguidos de su transliteración latina, lo que fuerza al modelo a alinear representaciones entre escrituras.

Arquitectónicamente es un transformer encoder tipo BERT de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención y RoPE, con 134.760.448 parámetros totales (unos 135 M). Se preentrenó con enmascaramiento al 25 % durante 100 000 pasos sobre 256 fragmentos por paso extraídos de FineWeb-2 (y FineWeb para inglés) en 21 idiomas. El modelo está pensado como pieza de investigación, no como modelo de propósito general: no genera texto, sino que produce embeddings contextuales de tokens.

Su relevancia es metodológica: forma parte de un conjunto emparejado de encoders (subword, carácter y PIXEL) que permite aislar el efecto de la tokenización en la alineación cross-lingual. La inclusión del translit lo convierte en un banco de pruebas útil para tareas de transliteración, normalización de escrituras y búsqueda léxica multilingüe en el espacio eslavo-germánico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (ModernBERT en los tags), 12 capas, 768 ocultas, 12 cabezas, RoPE |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con fragmentos de 256 por paso; longitud máxima no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización no documentada) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de 12 capas con 768 unidades ocultas, 12 cabezas de atención y codificación posicional rotatoria (RoPE), en la línea de ModernBERT según los tags del repositorio. La entrada se construye explícitamente como `[CLS]=2` + tokens del texto sin tokens especiales adicionales + `[SEP]=3`, lo que implica que el tokenizador debe invocarse con `add_special_tokens=False`.

El preentrenamiento usa enmascaramiento al 25 % (más agresivo que el 15 % habitual en BERT) durante 100 000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 en 21 lenguas eslavas y germánicas (FineWeb para el inglés). La variante `translit` añade un 10 % de documentos cirílicos presentados como pasaje seguido de su transliteración, de modo que el modelo aprende correspondencias entre grafías cirílicas y latinas dentro de la misma secuencia. No se documenta uso de RLHF, DPO ni ajuste fino supervisado posterior.

## Capacidades

- Generación de embeddings contextuales de token y de secuencia (representación `[CLS]`), no generación de texto.
- Alineación cross-lingual de palabras similares entre lenguas eslavas y germánicas.
- Manejo de correspondencias cirílico-latino gracias al entrenamiento con transliteraciones.
- Cobertura multilingüe en 21 idiomas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, búlgaro, macedonio, serbio, inglés, alemán, neerlandés, afrikáans, luxemburgués, sueco, danés, noruego bokmål e islandés.
- Extracción de características para clasificación de tokens (NER, etiquetado) y similitud semántica.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Detección de falsos amigos eslavo-germánicos: comparar embeddings de pares de palabras entre, por ejemplo, polaco y alemán para identificar cognados engañosos en sistemas de traducción o enseñanza de idiomas.
- Normalización de escrituras en pipelines de datos: usar las representaciones del modelo para mapear texto cirílico a su transliteración latina y unificar índices de búsqueda en corpus multilingües.
- Búsqueda léxica cross-lingual: indexar documentos en 21 idiomas con embeddings de `[CLS]` o de token y recuperar equivalentes entre lenguas sin traducción previa.
- Etiquetado de secuencias multilingüe: ajustar una cabeza de clasificación sobre las representaciones de token para NER o POS en lenguas eslavas de bajos recursos.
- Investigación en tokenización: servir como referencia emparejada frente a los encoders de carácter y PIXEL del mismo proyecto para medir el impacto de la granularidad de tokenización en la alineación.
- Filtrado de calidad de corpus: puntuar similitud entre pasajes paralelos o cuasi-paralelos en distintos alfabetos para construir datasets de traducción.
- Análisis de similitud morfológica: agrupar raíces y variantes flexivas entre lenguas eslavas usando la similitud coseno de embeddings de subpalabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de alineación léxica; solo referencia el artículo asociado.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp16/fp32 para los 135 M de parámetros; el repo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoTokenizer` (subcarpeta `tokenizer`), exportación a ONNX y, con conversión previa, llama.cpp u Ollama para CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera inferencia en milisegundos por lote en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| true-friends-subword-translit-s3 | 134,8 M | no disponible | 21 | Apache 2.0 | Encoder de investigación con translit; sin benchmarks publicados |
| true-friends-subword (sin translit) | ~134,8 M | no disponible | 21 | Apache 2.0 | Variante del mismo proyecto sin datos de transliteración |
| true-friends-character / PIXEL | no disponible | no disponible | 21 | Apache 2.0 | Encoders emparejados del mismo estudio, distinta tokenización |
| mBERT (bert-base-multilingual-cased) | 178 M | 512 | 104 | Apache 2.0 | Referencia multilingüe generalista, sin entrenamiento específico en translit |

La comparación con mBERT es orientativa por tamaño y función (encoder multilingüe); no hay datos de rendimiento comparables publicados para este modelo.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.
- No es un modelo generativo: no puede usarse para chat, resumen, código ni razonamiento; solo produce representaciones.
- La longitud máxima de contexto no está documentada; el entrenamiento usó fragmentos de 256, por lo que secuencias mucho más largas pueden degradar la calidad.
- El sesgo de los datos subyace en FineWeb-2 y FineWeb, con la distribución y los sesgos propios de corpus web; no se documenta ninguna mitigación.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de representaciones poco fiables en dominios alejados del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación conviene validar su comportamiento en el dominio concreto antes de producción.
- El tokenizador debe cargarse desde la subcarpeta `tokenizer` y con `add_special_tokens=False`; un uso incorrecto de los tokens especiales (`[CLS]=2`, `[SEP]=3`) invalida las representaciones.
- Cobertura limitada a 21 lenguas eslavas y germánicas; no se ha evaluado en otras familias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-subword-translit-s3
- Código del proyecto: https://github.com/jekunz/true-friends
- Artículo asociado: *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (referenciado en la model card; enlace directo no disponible)
