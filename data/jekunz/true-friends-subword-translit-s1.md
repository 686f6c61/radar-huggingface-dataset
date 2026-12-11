# jekunz/true-friends-subword-translit-s1

## Resumen

True Friends subword (translit, seed 1) es un codificador tipo transformer de 12 capas y 768 unidades ocultas, desarrollado por jekunz en el marco del proyecto *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y character) diseñados para estudiar la alineación interlingüística de palabras similares entre lenguas eslavas y germánicas. El modelo se distribuye como encoder base, sin cabeza de clasificación, y su propósito es servir de sustrato para tareas de representación y alineación léxica, no para generación de texto.

El modelo cuenta con 134.760.448 parámetros totales en formato safetensors (aproximadamente 0,5 GB de repositorio) y sigue una arquitectura ModernBERT con atención RoPE. Fue preentrenado con objetivos de modelado enmascarado al 25 % durante 100.000 pasos, procesando 256 fragmentos por paso extraídos de FineWeb-2 (y FineWeb para inglés) en 21 lenguas eslavas y germánicas. Una particularidad relevante es la inclusión de datos de transliteración: el 10 % de los documentos en cirílico se presentan como pasajes seguidos de su transliteración, lo que busca acercar las representaciones entre alfabetos.

Su relevancia actual reside en el interés creciente por encoders multilingües ligeros y eficientes para tareas de similitud léxica, recuperación y alineación cross-lingual, especialmente en el ámbito eslavo, donde los recursos de este tipo son escasos. La licencia Apache 2.0 y el tamaño contenido lo hacen apto para experimentación y despliegue en entornos con recursos limitados, aunque su naturaleza de encoder base exige ajuste fino para tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con RoPE, 12 capas, 768 unidades ocultas, 12 cabezas |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con 768 unidades ocultas y 12 cabezas de atención, etiquetado como ModernBERT y con codificación posicional rotatoria (RoPE). No dispone de cabeza de generación ni de clasificación: la salida es la representación contextual de los tokens de entrada. El formato de entrada indicado en la model card es `[CLS]=2` seguido de los tokens del texto sin tokens especiales adicionales y `[SEP]=3`, lo que conviene respetar para reproducir el preentrenamiento.

El preentrenamiento empleó enmascaramiento al 25 % durante 100.000 pasos, con 256 fragmentos por paso, sobre datos de FineWeb-2 (FineWeb para inglés) en 21 lenguas eslavas y germánicas. La innovación destacable es la variante *translit*: el 10 % de los documentos en cirílico se presentan como pasajes seguidos de su transliteración, de modo que el modelo aprende a alinear representaciones entre alfabetos latino y cirílico. No se documentan fases de RLHF, DPO ni ajuste supervisado posteriores; se trata de un checkpoint de preentrenamiento.

## Capacidades

- Codificación contextual de texto multilingüe en 21 lenguas eslavas y germánicas.
- Generación de embeddings de tokens y de secuencia (a través del token `[CLS]`) para tareas descendentes.
- Alineación cross-lingual de palabras y subpalabras, incluyendo pares latino-cirílico gracias al entrenamiento con transliteraciones.
- Base para similitud léxica, recuperación de vecinos y análisis de cognados entre lenguas emparentadas.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas al conjunto de lenguas listado; no se documenta cobertura fuera de él.

## Casos de uso

- Alineación de cognados eslavos: usar los embeddings de subpalabras para emparejar términos similares entre polaco, checo, ruso o búlgaro, aprovechando el entrenamiento específico del proyecto True Friends para estudiar la similitud léxica interlingüística.
- Búsqueda y recuperación cross-lingual: indexar documentos en varias lenguas eslavas y germánicas y recuperar pasajes relevantes mediante similitud coseno sobre los embeddings del encoder, sin necesidad de traducción previa.
- Normalización de transliteraciones: emplear las representaciones alineadas latino-cirílico para detectar equivalencias entre un término en cirílico y su transliteración latina, útil en pipelines de limpieza de datos y deduplicación.
- Clasificación de texto ligera: añadir una cabeza lineal sobre el token `[CLS]` para tareas de clasificación (idioma, dominio, sentimiento) en las 21 lenguas soportadas, con un coste de cómputo bajo gracias a los 134 M de parámetros.
- Extracción de entidades y términos técnicos: generar embeddings de tokens para agrupar variantes ortográficas y flexiones de una misma palabra en corpus multilingües de Europa central y oriental.
- Investigación en lingüística computacional: servir como uno de los tres encoders emparejados (PIXEL, subword, character) para comparar el efecto de la tokenización en la alineación cross-lingual, tal como plantea el paper asociado.
- Filtrado y curación de corpus: detectar pares de documentos casi duplicados entre lenguas mediante similitud de embeddings, aprovechando la cobertura de FineWeb-2 en el preentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,54 GB de pesos (134,76 M de parámetros); en fp16, unos 0,27 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 sobran para este modelo. En CPU también es viable para lotes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con PyTorch (vía `AutoModel`), exportación a ONNX, y servidores de inferencia como TGI o vLLM para codificación por lotes; llama.cpp y Ollama no están orientados a encoders de este tipo y no se documentan como soportados.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| jekunz/true-friends-subword-translit-s1 | 134,76 M | no disponible | Apache 2.0 | Hugging Face | Encoder ModernBERT con RoPE, entrenado con transliteraciones |
| jekunz/true-friends-character-translit-s1 | no disponible | no disponible | Apache 2.0 | Hugging Face (proyecto) | Variante character del mismo proyecto; comparación directa de tokenización |
| jekunz/true-friends-pixel-translit-s1 | no disponible | no disponible | Apache 2.0 | Hugging Face (proyecto) | Variante PIXEL del mismo proyecto |
| Modelos encoder multilingües tipo XLM-R base | ~278 M | 512 | MIT | Hugging Face | Referencia habitual para alineación cross-lingual; no se dispone de comparación de rendimiento en la información aportada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un encoder de preentrenamiento sin cabeza de tarea: no genera texto ni responde instrucciones; requiere ajuste fino o uso como extractor de embeddings.
- No se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb-2, puede heredar sesgos presentes en corpus web, especialmente en lenguas con menos representación.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de representaciones poco fiables en dominios o lenguas alejadas de la distribución de FineWeb-2.
- La longitud máxima de contexto no está documentada; usar secuencias largas sin verificar puede degradar las representaciones.
- Cobertura lingüística limitada a las 21 lenguas listadas; no se garantiza comportamiento fuera de ellas.
- El formato de entrada debe respetar `[CLS]=2` y `[SEP]=3`; un uso distinto puede alterar los embeddings.
- Licencia Apache 2.0 permite uso comercial, pero conviene citar el paper y el repositorio originales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-translit-s1
- Repositorio de código: https://github.com/jekunz/true-friends
