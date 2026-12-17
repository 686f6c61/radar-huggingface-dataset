# jekunz/true-friends-subword-original-s2

## Resumen

`jekunz/true-friends-subword-original-s2` es un encoder basado en ModernBERT desarrollado por Jenny Kunz (LiU) como parte del estudio *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de encoders emparejados (subword, character y PIXEL) entrenados sobre el mismo corpus para comparar cómo distintos tipos de tokenizacion afectan a la alineacion cross-lingual de palabras similares.

Se trata de un transformer de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion con RoPE, con 134,76 millones de parametros. Fue preentrenado con enmascaramiento al 25% durante 100.000 pasos sobre FineWeb-2 (FineWeb para ingles) en 21 idiomas eslavos y germanicos. Su relevancia radica en que permite estudiar y explotar representaciones compartidas entre lenguas cercanas, algo util para transferencia cross-lingual, recuperacion de informacion multilingue y analisis linguistico comparado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, 12 capas, 768 ocultos, 12 cabezas, RoPE) |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y embeddings rotatorios (RoPE). El preentrenamiento se realizo con enmascaramiento al 25% durante 100.000 pasos, procesando 256 chunks por paso extraidos de FineWeb-2 (FineWeb para ingles) en 21 idiomas eslavos y germanicos. La variante "original" corresponde al corpus de entrenamiento original y la semilla 2 indica que es una de las ejecuciones repetidas del estudio para controlar variabilidad.

El modelo pertenece a un diseno experimental controlado: junto con las variantes character-based y PIXEL, comparte arquitectura y datos, variando unicamente la tokenizacion. El objetivo del trabajo es medir la alineacion cross-lingual de palabras similares ("true friends") entre lenguas emparentadas. El formato de entrada esperado es `[CLS]=2` + tokens del texto (sin tokens especiales adicionales) + `[SEP]=3`.

## Capacidades

- Generacion de embeddings contextuales por token y por secuencia (encoder bidireccional).
- Representaciones cross-lingual alineadas para palabras similares entre lenguas eslavas y germanicas.
- Procesamiento de texto en 21 idiomas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio, ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal e islandes.
- Extraccion de caracteristicas para tareas downstream (clasificacion, NER, similitud semantica) mediante fine-tuning.
- No soporta generacion de texto, tool calling, agentes ni vision: es un encoder puro.

## Casos de uso

- Recuperacion de informacion cross-lingual: usar los embeddings para buscar documentos en una lengua eslava (p. ej. polaco) a partir de consultas en otra (p. ej. checo), aprovechando la alineacion de representaciones entre lenguas cercanas.
- Analisis linguistico comparado: extraer representaciones de palabras cognadas o "true friends" entre pares de lenguas para estudiar su solapamiento en el espacio latente.
- Clasificacion de texto multilingue: fine-tuning sobre un corpus etiquetado en una lengua y evaluacion en las otras 20, gracias a la naturaleza multilingue del preentrenamiento.
- NER multilingue: ajuste del encoder para reconocimiento de entidades en lenguas eslavas con recursos escasos, apoyandose en la transferencia desde lenguas con mas datos.
- Deduplicacion y deteccion de parafrasis cross-lingual: comparar embeddings de frases en distintos idiomas para identificar contenido duplicado en corpus multilingues.
- Base para investigacion en tokenizacion: servir como referencia controlada (variante subword, semilla 2) en estudios que comparen subword frente a character y PIXEL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~540 MB de pesos (134,76 M parametros); en fp16/bf16 ~270 MB; en int8 ~135 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe en RTX 3060, RTX 4090, A100, H100, T4, etc.
- Cabe en GPU de consumo y en CPU (inferencia en CPU viable para lotes pequenos).
- Opciones de despliegue: `transformers` (AutoModel/AutoTokenizer), exportacion a ONNX; no se mencionan soportes especificos de vLLM, llama.cpp, Ollama o TGI (son orientados a generacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| jekunz/true-friends-subword-original-s2 | 134,76 M | no disponible | 21 (eslavos + germanicos) | Apache 2.0 | Encoder ModernBERT, variante subword, semilla 2 |
| jekunz/true-friends-character-* | no disponible | no disponible | 21 | Apache 2.0 | Variante character-based del mismo estudio |
| jekunz/true-friends-pixel-* | no disponible | no disponible | 21 | Apache 2.0 | Variante PIXEL del mismo estudio |
| ModernBERT-base | ~149 M | 8192 | principalmente ingles | Apache 2.0 | Modelo base sobre el que se inspira la arquitectura |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con solo 14 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion en produccion.
- Es un encoder: no genera texto ni soporta instrucciones, tool calling o razonamiento multi-paso.
- El preentrenamiento se limita a 21 idiomas eslavos y germanicos; el rendimiento fuera de ese conjunto no esta garantizado.
- La longitud de contexto no esta documentada en la model card; no asumir ventanas largas sin verificar la configuracion.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb (sesgos de dominio y de representacion linguistica).
- La licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido evaluado para tareas sensibles.
- Requiere respetar el formato de entrada documentado (`[CLS]=2` + tokens + `[SEP]=3`) para obtener representaciones correctas.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-original-s2
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
