# jekunz/true-friends-subword-translit-s3

## Resumen

True Friends (subword, translit, seed 3) es un codificador basado en ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). El modelo se ha entrenado para alinear representaciones de palabras similares entre lenguas, con especial enfasis en lenguas eslavas y germanicas, y forma parte de una terna de encoders emparejados (PIXEL, subword y character) que permiten comparar como distintos tipos de tokenizacion afectan a la alineacion cross-lingual.

La variante aqui descrita usa tokenizacion subword y se ha preentrenado con un 25% de enmascaramiento durante 100.000 pasos sobre fragmentos de FineWeb-2 (FineWeb para ingles) en 21 lenguas, incorporando un 10% de documentos en cirilico acompanados de su transliteracion. Con 12 capas, 768 unidades ocultas, 12 cabezas de atencion y RoPE, el modelo tiene 134,76 millones de parametros y un tamano de repositorio de 0,5 GB.

Su relevancia radica en que proporciona un encoder ligero y de licencia Apache 2.0 para tareas de similitud lexica, recuperacion cross-lingual y analisis de alineacion entre lenguas, con un diseno experimental controlado que facilita la reproducibilidad cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE) |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT: 12 capas de transformer encoder con 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). Se entrena como encoder enmascarado (masked language modeling) con una tasa de enmascaramiento del 25% durante 100.000 pasos, procesando 256 fragmentos por paso. Los datos proceden de FineWeb-2 (y FineWeb para el ingles) en 21 lenguas eslavas y germanicas.

La innovacion principal del proyecto es la inclusion de datos de transliteracion: un 10% de los documentos en cirilico se presentan como pasajes seguidos de su transliteracion, lo que refuerza la alineacion entre grafias cirilicas y latinas. El modelo forma parte de un conjunto emparejado de encoders (PIXEL, subword y character) disenado para comparar el efecto del tipo de tokenizacion en la alineacion cross-lingual de palabras similares. El formato de entrada esperado es `[CLS]=2 + tokenizer(text, add_special_tokens=False) + [SEP]=3`.

## Capacidades

- Generacion de representaciones contextuales de texto (encoder, no generativo).
- Alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas.
- Manejo de texto en alfabeto cirilico y latino, con datos de transliteracion incorporados.
- Soporte para 21 lenguas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio, ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal e islandes.
- Extraccion de embeddings para tareas de similitud, recuperacion y clasificacion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Similitud lexica cross-lingual: el modelo genera embeddings que permiten medir la similitud entre palabras de distintas lenguas eslavas y germanicas, util para construir diccionarios o recursos bilingues automaticos.
- Recuperacion de informacion multilingue: al producir representaciones alineadas entre lenguas, puede usarse como encoder en sistemas de busqueda que recuperan documentos en un idioma a partir de consultas en otro.
- Analisis de transliteracion: gracias al entrenamiento con pares cirilico-transliteracion, es adecuado para tareas de normalizacion y comparacion de nombres propios o entidades entre alfabetos.
- Investigacion en tokenizacion: al formar parte de una terna emparejada con modelos PIXEL y character, permite estudiar experimentalmente como la tokenizacion subword afecta a la alineacion cross-lingual.
- Clasificacion de texto multilingue: puede servir como backbone para clasificadores de texto en las 21 lenguas soportadas, aprovechando su licencia Apache 2.0 para uso comercial.
- Agrupamiento de palabras relacionadas: util para construir clusters de cognados o palabras similares entre lenguas eslavas, con aplicaciones en linguistica comparada y ensenanza de idiomas.
- Filtrado de datos de entrenamiento: puede emplearse para detectar pares de documentos o frases alineadas entre lenguas en corpus multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los 134,76 millones de parametros, y menos de 0,5 GB en fp16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe en GPU consumer como RTX 3060, RTX 4060 o superiores, e incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna.
- Opciones de despliegue: transformers (AutoModel y AutoTokenizer), con posibilidad de exportar a ONNX o usar en pipelines de sentence-transformers; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| True Friends subword (este) | 134,76 M | no disponible | Apache 2.0 | Alineacion cross-lingual eslavo/germanico |
| True Friends character | no disponible | no disponible | Apache 2.0 | Variante con tokenizacion por caracteres del mismo proyecto |
| True Friends PIXEL | no disponible | no disponible | Apache 2.0 | Variante PIXEL del mismo proyecto |
| ModernBERT-base | ~149 M | 8192 tokens | Apache 2.0 | Encoder general multilingue/ingles |

La comparativa se limita a las variantes del mismo proyecto y a ModernBERT-base, del que deriva la arquitectura; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros encoders multilingues.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto ni responde instrucciones.
- La cobertura linguistica se limita a 21 lenguas eslavas y germanicas; no hay soporte documentado para espanol, frances, italiano ni otras lenguas romanicas.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar su uso en documentos largos.
- El modelo se ha entrenado con FineWeb-2 y FineWeb, por lo que puede heredar sesgos presentes en datos web.
- Al ser un modelo de investigacion con solo 14 descargas y 0 likes, carece de validacion comunitaria y de benchmarks publicados; su uso en produccion debe hacerse con cautela y validacion propia.
- No se documentan cuantizaciones oficiales ni formatos GGUF; la conversion a otros formatos correria a cargo del usuario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni soporte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-translit-s3
- Paper: https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
