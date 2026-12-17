# jekunz/true-friends-character-translit-s2

## Resumen

True Friends character model (translit, seed 2) es un encoder basado en ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). Forma parte de una terna de encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas.

El modelo emplea una tokenizacion a nivel de caracter (codepoints) en lugar de subwords, lo que permite representar de forma consistente palabras cognadas y transliteraciones entre alfabetos latino y cirilico. Se entreno con enmascaramiento al 25% durante 100.000 pasos sobre FineWeb-2 (FineWeb para ingles) en 21 idiomas, incluyendo un 10% de documentos cirilicos acompanados de su transliteracion.

Con 87,9 millones de parametros, 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, es un modelo ligero orientado a investigacion en linguistica computacional y procesamiento cross-lingual, no a generacion de texto. Su licencia Apache 2.0 facilita su reutilizacion en entornos academicos e industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, 12 capas, 768 hidden, 12 heads, RoPE) |
| Parametros totales | 87.878.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo ModernBERT con 12 capas, 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). A diferencia de los modelos basados en subwords, utiliza un tokenizador a nivel de caracter (codepoint tokenizer), con tokens especiales [CLS], [UNK] y [SEP] y un vocabulario construido a partir de caracteres Unicode. Esta decision permite que palabras cognadas y transliteraciones entre alfabetos latino y cirilico compartan representaciones mas directas.

El preentrenamiento se realizo con enmascaramiento al 25% durante 100.000 pasos, con 256 chunks por paso, sobre FineWeb-2 (y FineWeb para ingles) en 21 idiomas eslavos y germanicos. La variante "translit" incorpora un 10% de documentos en cirilico como pasajes seguidos de su transliteracion, lo que expone al modelo a pares alineados entre escrituras. Esta semilla (seed 2) forma parte de una terna emparejada junto con los modelos PIXEL y subword del mismo trabajo, pensada para comparar estrategias de tokenizacion en alineacion cross-lingual.

## Capacidades

- Representaciones contextuales a nivel de caracter para 21 idiomas eslavos y germanicos.
- Alineacion cross-lingual de palabras similares y cognados entre alfabetos latino y cirilico.
- Manejo de transliteraciones gracias al entrenamiento con pasajes cirilicos y su transliteracion.
- Extraccion de embeddings de frase o token mediante la salida del encoder.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo de pensamiento.
- Uso previsto como encoder base para tareas de similitud lexica, recuperacion y analisis cross-lingual.

## Casos de uso

- Alineacion de cognados cross-lingual: usar los embeddings por caracter para medir similitud entre palabras de lenguas eslavas y germanicas, aprovechando que la tokenizacion por codepoint evita fragmentaciones inconsistentes entre alfabetos.
- Deteccion de transliteraciones: comparar pasajes en cirilico con su transliteracion latina para tareas de normalizacion o busqueda, gracias al 10% de datos de entrenamiento con pares transliterados.
- Recuperacion de informacion multilingue: indexar documentos en 21 idiomas y recuperar por similitud semantica usando el encoder como modelo de embeddings, util en corpus con mezcla de escrituras.
- Analisis linguistico comparado: estudiar la calidad de la alineacion de palabras similares entre modelos PIXEL, subword y character dentro del marco del paper, usando esta semilla como punto de comparacion.
- Filtrado de datos de entrenamiento: identificar pares de documentos o frases casi duplicados entre lenguas eslavas para deduplicacion de corpus multilingues.
- Investigacion en tokenizacion: servir como baseline character-level para experimentos sobre el efecto de la tokenizacion en transferencia cross-lingual, con un modelo de 87,9 M de parametros facil de entrenar y evaluar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (87,9 M de parametros, repo de 0,4 GB); en fp16 aproximadamente 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (AutoModel.from_pretrained), con tokenizador personalizado cargado desde `tokenizer/codepoint_tokenizer.json`; despliegue via vLLM, llama.cpp u Ollama no aplica al ser un encoder no generativo y no estar en formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends character (translit, s2) | 87,9 M | no disponible | Encoder character-level, 21 idiomas | Apache 2.0 | Hugging Face |
| True Friends subword (mismo paper) | no disponible | no disponible | Encoder subword, misma terna | no disponible | Hugging Face (repo del autor) |
| True Friends PIXEL (mismo paper) | no disponible | no disponible | Encoder PIXEL, misma terna | no disponible | Hugging Face (repo del autor) |
| ModernBERT-base | ~149 M | 8192 | Encoder subword, principalmente ingles | Apache 2.0 | Hugging Face |

La comparativa directa mas relevante es con los otros dos encoders de la misma terna (PIXEL y subword), disenados para aislar el efecto de la tokenizacion. Frente a ModernBERT-base, este modelo es mas pequeno y esta especializado en cobertura multilingue eslava y germanica con tokenizacion por caracter.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, chat, codigo ni tareas de instruccion.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que su rendimiento frente a alternativas no esta cuantificado aqui.
- La longitud de contexto no esta documentada; el uso con secuencias largas requiere validacion empirica.
- El tokenizador requiere cargar manualmente el fichero `codepoint_tokenizer.json` y construir los IDs con [CLS]=2, [UNK]=1 y [SEP]=3; un uso incorrecto degrada las representaciones.
- El entrenamiento se limita a 21 idiomas eslavos y germanicos; el rendimiento fuera de ese conjunto no esta garantizado.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, no evaluado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta orientado a investigacion y no se documentan garantias de produccion.
- El modelo tiene 12 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-translit-s2
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
