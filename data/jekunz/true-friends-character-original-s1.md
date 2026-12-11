# jekunz/true-friends-character-original-s1

## Resumen

True Friends character (original, seed 1) es un codificador tipo ModernBERT desarrollado por jekunz como parte del proyecto de investigación *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto emparejado de tres encoders (PIXEL, subword y character) entrenados con el mismo corpus y la misma configuración para estudiar la alineación cross-lingual de palabras similares entre lenguas eslavas y germánicas.

Se trata de un encoder de 87,9 millones de parámetros con 12 capas, 768 unidades ocultas, 12 cabezas de atención y embeddings posicionales rotatorios (RoPE). Fue preentrenado con enmascaramiento al 25 % durante 100 000 pasos, procesando 256 fragmentos por paso extraídos de FineWeb-2 (y FineWeb para el inglés) en 21 idiomas.

El modelo no es un generador de texto: es un codificador de representaciones pensado para tareas de similitud léxica, alineación cross-lingual y análisis lingüístico comparado. Su relevancia radica en su naturaleza controlada y reproducible (semilla 1, corpus original), que lo convierte en una pieza de referencia para experimentos de investigación más que en una herramienta de producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, RoPE, tokenización por carácter) |
| Parámetros totales | 87 869 135 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos safetensors en fp32/fp16 según repo) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: un encoder transformer de 12 capas con 768 unidades ocultas y 12 cabezas de atención, empleando embeddings posicionales rotatorios (RoPE) en lugar de posiciones absolutas aprendidas. La innovación principal respecto a BERT clásico es el uso de tokenización a nivel de carácter mediante un tokenizador de puntos de código (codepoint tokenizer), con tokens especiales [CLS]=2, [UNK]=1 y [SEP]=3, lo que permite representar cualquier cadena sin vocabulario subword fijo.

El preentrenamiento se realizó con objetivo de modelado de lenguaje enmascarado (MLM) al 25 %, durante 100 000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 en 21 lenguas eslavas y germánicas (FineWeb para el inglés). El modelo es la variante "original" (corpus original) con semilla 1 de un conjunto emparejado que incluye también variantes PIXEL y subword, diseñadas para comparar el efecto del tipo de tokenización en la alineación cross-lingual.

## Capacidades

- Codificación de texto a representaciones vectoriales (no genera texto).
- Similitud léxica y alineación cross-lingual entre palabras de lenguas eslavas y germánicas.
- Procesamiento a nivel de carácter, sin dependencia de un vocabulario subword.
- Soporte de 21 idiomas: eslavos (pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr) y germánicos (en, de, nl, af, lb, sv, da, nb, is).
- Extracción de embeddings contextuales para tareas downstream (clasificación, similitud, retrieval léxico).
- No soporta tool calling, agentes, visión, audio ni generación autoregresiva.

## Casos de uso

- Investigación en alineación cross-lingual: comparar representaciones de palabras similares entre pares de lenguas eslavas y germánicas para estudiar cómo la tokenización por carácter afecta a la similitud semántica.
- Construcción de diccionarios de cognados y falsos amigos: usar los embeddings para identificar pares de palabras con forma similar pero significado distinto entre lenguas del mismo grupo.
- Evaluación de tokenizadores: servir como referencia controlada frente a las variantes PIXEL y subword del mismo proyecto para medir el impacto del esquema de tokenización.
- Clasificación de texto multilingüe: fine-tuning del encoder para tareas de clasificación en las 21 lenguas cubiertas, aprovechando su entrenamiento conjunto.
- Búsqueda léxica y deduplicación: generar embeddings de términos para agrupar variantes ortográficas o morfológicas en corpus multilingües.
- Análisis lingüístico comparado: estudiar la estructura interna del modelo (atención, capas) en relación con fenómenos de similitud léxica entre lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (87,9 M de parámetros) y unos 0,18 GB en fp16; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; cabe en tarjetas consumer como GTX 1650, RTX 3060, RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (AutoModel), con posibilidad de exportar a ONNX; no se documenta soporte específico para vLLM, llama.cpp u Ollama (son orientados a generación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tokenización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends character (este) | 87,9 M | No disponible | Carácter (codepoint) | Apache 2.0 | Hugging Face |
| True Friends subword (mismo proyecto) | No disponible | No disponible | Subword | Apache 2.0 (presumible) | Hugging Face |
| True Friends PIXEL (mismo proyecto) | No disponible | No disponible | PIXEL | Apache 2.0 (presumible) | Hugging Face |
| ModernBERT-base | ~149 M | 8192 | Subword | Apache 2.0 | Hugging Face |

La comparación más directa es con las otras dos variantes del mismo proyecto (subword y PIXEL), que comparten corpus y configuración de entrenamiento. Frente a ModernBERT-base, este modelo es más pequeño (87,9 M frente a ~149 M) y usa tokenización por carácter, lo que cambia su comportamiento en tareas léxicas.

## Limitaciones y advertencias

- No es un modelo generativo: no puede producir texto, responder preguntas ni mantener conversaciones.
- No se documenta la longitud máxima de contexto; el tokenizador por carácter implica secuencias más largas que un tokenizador subword para el mismo texto.
- El entrenamiento se limita a 21 lenguas eslavas y germánicas; no cubre otras familias lingüísticas.
- Al ser un modelo de investigación con 0 descargas y 0 likes, carece de validación comunitaria y de benchmarks publicados.
- Riesgo de sesgos derivado del corpus FineWeb-2, que refleja la distribución de la web y puede infrarrepresentar variedades dialectales o registros formales.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluaciones publicadas desaconseja su uso en producción sin una validación propia.
- El uso requiere construir manualmente los IDs de entrada con el tokenizador de puntos de código, lo que añade complejidad de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-character-original-s1
- Repositorio de código: https://github.com/jekunz/true-friends
- Paper (referenciado en la model card): *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (enlace no disponible)
