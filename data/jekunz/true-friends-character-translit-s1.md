# jekunz/true-friends-character-translit-s1

## Resumen

True Friends character model (translit, seed 1) es un encoder basado en ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del proyecto de investigacion "True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models". El modelo forma parte de un conjunto de encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion cross-lingual de palabras similares entre idiomas.

Se trata de un encoder de 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, con 87,9 millones de parametros, preentrenado sobre FineWeb-2 (y FineWeb para ingles) en 21 idiomas eslavos y germanicos. A diferencia de la variante estandar, esta version se entreno con un 10% de los documentos en cirilico acompanados de su transliteracion, lo que anade robustez ante texto transliterado.

Su relevancia radica en que permite obtener representaciones a nivel de caracter alineadas cross-lingualmente, algo util para tareas de recuperacion, similitud lexica y analisis de palabras cognadas entre lenguas con alfabetos distintos (latino y cirilico). El modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, 12 capas, 768 hidden, 12 heads, RoPE) |
| Parametros totales | 87.878.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 segun repo) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 12 capas, 768 unidades ocultas, 12 cabezas de atencion y RoPE (rotary position embeddings). Se preentreno con un 25% de masking durante 100.000 pasos, con 256 chunks por paso, sobre datos de FineWeb-2 (y FineWeb para el ingles) en 21 idiomas eslavos y germanicos.

La innovacion principal de esta variante ("translit") es que el conjunto de entrenamiento incluye un 10% de documentos en cirilico como pasajes seguidos de su transliteracion, lo que ensena al modelo a alinear representaciones entre texto cirilico y su transliteracion latina. El modelo utiliza un tokenizador a nivel de caracter (codepoint tokenizer) con tokens especiales [CLS], [UNK] y [SEP], segun se muestra en el ejemplo de uso de la model card. Forma parte de un estudio comparativo junto con encoders PIXEL y subword para analizar la alineacion cross-lingual de palabras similares.

## Capacidades

- Generacion de embeddings a nivel de caracter para texto en 21 idiomas eslavos y germanicos.
- Alineacion cross-lingual de palabras similares (cognados y "true friends") entre idiomas con alfabetos latino y cirilico.
- Manejo de texto transliterado gracias al entrenamiento con pasajes cirilicos acompanados de su transliteracion.
- Extraccion de representaciones contextuales por caracter (encoder, no generativo).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un encoder puro para representaciones.
- Capacidad multilingue limitada a los 21 idiomas listados.

## Casos de uso

- Recuperacion de palabras cognadas cross-lingual: usar los embeddings por caracter para identificar palabras etimologicamente relacionadas entre, por ejemplo, polaco y ruso, o entre aleman y neerlandes, facilitando la construccion de diccionarios bilingues automaticos.
- Deteccion de "true friends" en traduccion automatica: alinear terminos con el mismo significado y forma similar entre idiomas para mejorar la consistencia terminologica en memorias de traduccion.
- Normalizacion de texto transliterado: dado que el modelo se entreno con transliteraciones cirilicas, puede usarse para tareas de matching entre texto en cirilico y su version latinizada en pipelines de busqueda.
- Similitud lexica para estudios linguisticos: calcular similitudes a nivel de caracter entre palabras de lenguas eslavas para analisis de familias etimologicas y variacion dialectal.
- Preprocesamiento para sistemas de IR multilingue: generar representaciones de subpalabra/caracter que alimenten indices de recuperacion en corpus con mezcla de alfabetos.
- Clasificacion o etiquetado de secuencias: al ser un encoder ModernBERT, puede afinarse para tareas de clasificacion token-level o sequence-level en los 21 idiomas soportados.
- Base para experimentos de alineacion: comparar sus representaciones con las de los modelos PIXEL y subword del mismo proyecto para evaluar el efecto del tokenizador en la alineacion cross-lingual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (87,9 M de parametros) y alrededor de 0,18 GB en fp16/bf16; el repo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (AutoModel), con posibilidad de exportar a ONNX o usar en pipelines de sentence-transformers; no se mencionan integraciones con vLLM, llama.cpp u Ollama (no aplica a un encoder de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| True Friends character (translit, s1) | 87,9 M | no disponible | apache-2.0 | Encoder a nivel de caracter, 21 idiomas, entrenado con transliteraciones |
| True Friends subword (mismo proyecto) | no disponible | no disponible | no disponible | Variante con tokenizador subword del mismo estudio |
| True Friends PIXEL (mismo proyecto) | no disponible | no disponible | no disponible | Variante PIXEL del mismo estudio |
| ModernBERT-base | ~149 M | 8192 | apache-2.0 | Encoder subword generalista en ingles, no especifico para alineacion cross-lingual |

La comparativa con alternativas externas no esta disponible en la informacion proporcionada; las variantes del mismo proyecto (subword y PIXEL) son los comparadores naturales segun la model card.

## Limitaciones y advertencias

- Es un encoder de representaciones, no un modelo generativo: no produce texto ni responde instrucciones.
- Cobertura linguistica limitada a 21 idiomas eslavos y germanicos; no se garantiza buen rendimiento fuera de ese conjunto.
- El entrenamiento con transliteraciones cubre solo un 10% de los documentos en cirilico, por lo que la robustez ante transliteracion puede ser parcial.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real en tareas downstream no esta cuantificado.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb (sesgos de dominio web, desequilibrio entre idiomas).
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigacion con solo 14 descargas y 0 likes, sin validacion comunitaria.
- La longitud de contexto no esta especificada; no asumir ventanas largas sin verificar en el codigo del proyecto.
- El uso requiere construir manualmente el tokenizador a nivel de caracter segun el ejemplo de la model card (codepoint_tokenizer.json), lo que anade complejidad de integracion.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-translit-s1
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
- Tokenizador: https://huggingface.co/jekunz/true-friends-character-translit-s1/blob/main/tokenizer/codepoint_tokenizer.json
