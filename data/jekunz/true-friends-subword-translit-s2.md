# jekunz/true-friends-subword-translit-s2

## Resumen

True Friends (subword, translit, seed 2) es un encoder basado en ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo aborda un problema concreto de la investigacion multilingue: alinear representaciones de palabras similares entre lenguas emparentadas (por ejemplo, eslavas y germanicas), un fenomeno conocido como "true friends" o cognados, que resulta clave para transferencia entre lenguas de bajos recursos.

El modelo tiene 12 capas, 768 unidades ocultas, 12 cabezas de atencion y usa RoPE (rotary position embeddings). Se preentreno con enmascaramiento al 25% durante 100.000 pasos sobre 256 fragmentos por paso, a partir de FineWeb-2 (FineWeb para ingles) en 21 lenguas eslavas y germanicas, incorporando un 10% de documentos en cirilico acompanados de su transliteracion. Con 134,76 millones de parametros y licencia Apache 2.0, es relevante para experimentos de alineacion cross-lingual, recuperacion de cognados y analisis linguistico comparado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE) |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 12 |
| Dimension oculta | 768 |
| Cabezas de atencion | 12 |
| Pipeline | no disponible (encoder de representaciones, sin cabeza de tarea) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 12 capas con 768 unidades ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). Se preentreno con objetivo de modelado de lenguaje enmascarado al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre datos de FineWeb-2 (y FineWeb para el ingles) en 21 lenguas eslavas y germanicas. La innovacion destacable es la inclusion de un 10% de documentos en cirilico como pasajes seguidos de su transliteracion, lo que ensena al encoder a alinear representaciones entre escrituras y entre lenguas emparentadas.

El modelo forma parte de un conjunto de encoders emparejados (PIXEL, subword y basado en caracteres) disenados para comparar estrategias de alineacion cross-lingual de palabras similares. Esta variante concreta es la de subword con transliteracion y semilla 2. No se reportan en la informacion disponible datos sobre RLHF, DPO ni ajuste fino supervisado.

## Capacidades

- Generacion de representaciones contextuales de tokens para texto multilingue (encoder, sin cabeza generativa).
- Alineacion cross-lingual de palabras similares y cognados entre lenguas eslavas y germanicas.
- Manejo de texto en cirilico y de su transliteracion gracias al entrenamiento con pares documento-transliteracion.
- Soporte de 21 lenguas: eslavas (pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr), germanicas (en, de, nl, af, lb, sv, da, nb, is).
- Extraccion de embeddings para similitud, recuperacion y clasificacion (requiere anadir cabeza o usar representaciones directamente).
- No dispone de soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Recuperacion de cognados y palabras similares entre lenguas eslavas: usar los embeddings de tokens del encoder para calcular similitud entre palabras de, por ejemplo, polaco y checo, aprovechando el entrenamiento especifico en alineacion cross-lingual.
- Analisis linguistico comparado: extraer representaciones de palabras en 21 lenguas para estudiar relaciones genealogicas y prestamos lexicos en corpus paralelos o comparables.
- Normalizacion de texto cirilico y transliterado: emplear el modelo para obtener representaciones consistentes entre un documento en cirilico y su transliteracion, util en pipelines de busqueda o deduplicacion.
- Clasificacion de texto multilingue de bajo recursos: congelar el encoder y anadir una cabeza ligera para tareas de clasificacion en lenguas como bosnio, macedonio o luxemburgues.
- Base para experimentos de investigacion en alineacion: reproducir o extender los resultados del paper comparando variantes subword, character y PIXEL.
- Filtrado y deduplicacion de corpus: usar similitud de representaciones para detectar documentos duplicados o casi duplicados entre lenguas emparentadas en conjuntos de datos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo de pesos (134,76 M de parametros), mas activaciones; en fp16/bf16 alrededor de 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas para entrenamiento o ajuste fino: A100, H100 o RTX 4090; para inferencia basta una GPU de gama media.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), con exportacion a ONNX o cuantizacion estandar; no se mencionan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jekunz/true-friends-subword-translit-s2 | 134,76 M | no disponible | Apache 2.0 | Encoder ModernBERT subword con transliteracion, 21 lenguas |
| Variantes True Friends (character, PIXEL) | no disponible | no disponible | Apache 2.0 (segun repo) | Mismo proyecto, distintas tokenizaciones/arquitecturas |
| ModernBERT-base | ~149 M | 8192 tokens (segun documentacion publica de ModernBERT) | Apache 2.0 | Encoder generalista, sin entrenamiento especifico de alineacion cross-lingual |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder sin cabeza de tarea: no genera texto ni responde instrucciones; requiere adaptacion para tareas concretas.
- El entrenamiento se limita a 21 lenguas eslavas y germanicas; el rendimiento fuera de ese conjunto no esta garantizado.
- No se reportan benchmarks ni evaluaciones cuantitativas en la informacion disponible, por lo que el rendimiento real es incierto.
- El modelo se entreno con 100.000 pasos y 256 fragmentos por paso; puede estar infraentrenado frente a encoders generalistas de mayor escala.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, no evaluado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es de investigacion y no se ha validado en produccion.
- La longitud de contexto no esta documentada; no asumir ventanas largas sin verificar la configuracion del tokenizer y del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-translit-s2
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
