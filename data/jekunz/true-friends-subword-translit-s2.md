# jekunz/true-friends-subword-translit-s2

## Resumen

True Friends subword (translit, seed 2) es un encoder basado en ModernBERT desarrollado por jekunz en el marco del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y character) disenados para estudiar la alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas. Resuelve el problema de representar de forma consistente palabras cognadas y prestamos entre 21 idiomas, un reto relevante para traduccion, normalizacion y recuperacion multilingue.

Arquitectura transformer de 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, con 134.760.448 parametros totales. Se preentreno con enmascaramiento al 25% durante 100.000 pasos sobre 256 fragmentos por paso procedentes de FineWeb-2 (y FineWeb para ingles), incorporando transliteracion en el 10% de los documentos cirilicos. Es relevante ahora porque ofrece un checkpoint ligero (0,5 GB) y de licencia Apache 2.0 para experimentacion en NLP multilingue de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), 12 capas, 768 ocultas, 12 cabezas, RoPE |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo ModernBERT con 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). Se preentreno con objetivo de modelado de lenguaje enmascarado al 25% durante 100.000 pasos, con lotes de 256 fragmentos por paso. Los datos provienen de FineWeb-2 (y FineWeb para el ingles) en 21 lenguas eslavas y germanicas.

La innovacion principal es la inclusion de transliteracion en el corpus: el 10% de los documentos en cirilico se presentan como pasajes seguidos de su transliteracion, lo que fuerza al modelo a alinear representaciones entre alfabetos. Forma parte de un diseno experimental con semillas emparejadas (seed 2) junto a las variantes PIXEL y character, lo que permite comparaciones controladas. No se documenta uso de RLHF ni DPO, propio de un encoder preentrenado.

## Capacidades

- Generacion de representaciones contextuales (embeddings) para texto en 21 idiomas, no generacion de texto libre.
- Alineacion cross-lingual de palabras similares (cognados, prestamos) entre lenguas eslavas y germanicas.
- Manejo de texto en alfabeto latino y cirilico, con entrenamiento explicito en transliteracion.
- Codificacion de entradas con formato [CLS]=2 + tokens + [SEP]=3.
- Uso como backbone para tareas downstream: clasificacion, NER, similitud semantica.
- No se documenta soporte de tool calling, agentes ni vision.
- Capacidades multilingues limitadas a las 21 lenguas listadas.

## Casos de uso

- Similitud lexica multilingue: calcular embeddings de pares de palabras en distintas lenguas eslavas para detectar cognados; el entrenamiento con transliteracion mejora la alineacion entre alfabetos.
- Recuperacion de informacion cross-lingual: indexar documentos en russo, polaco o checo y consultar en otra lengua usando las representaciones del encoder.
- Normalizacion y transliteracion: usar las representaciones para emparejar terminos cirilicos con sus transliteraciones latinas en pipelines de datos.
- Clasificacion de textos multilingues: fine-tuning sobre el encoder para tareas de moderacion o etiquetado en las 21 lenguas soportadas.
- Investigacion en linguistica computacional: servir como checkpoint de referencia en estudios comparativos de alineacion subword, character y PIXEL.
- Extraccion de entidades nombradas: fine-tuning para NER en corpus eslavos y germanicos con un modelo ligero de 134M de parametros.
- Deteccion de prestamos y falsos amigos: analisis de similitud entre lenguas para traduccion asistida o lexicografia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB (134,7M parametros x 4 bytes); en fp16 unos 0,27 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequenos.
- GPU recomendadas para fine-tuning: RTX 3090/4090, A100 o H100 para lotes grandes; una GPU consumer basta para fine-tuning con batch moderado.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), ONNX Runtime, y exportacion a otros runtimes de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| true-friends-subword-translit-s2 | 134,7M | no disponible | apache-2.0 | Encoder subword con transliteracion, 21 idiomas |
| true-friends-character-translit (variante del mismo proyecto) | no disponible | no disponible | apache-2.0 | Encoder a nivel de caracter, mismo diseno experimental |
| true-friends-PIXEL-translit (variante del mismo proyecto) | no disponible | no disponible | apache-2.0 | Encoder PIXEL, mismo diseno experimental |
| mBERT (referencia generica) | 178M | 512 | apache-2.0 | Multilingue generalista, sin enfoque en alineacion eslava |

## Limitaciones y advertencias

- Es un encoder de representaciones, no un modelo generativo: no produce texto.
- Cobertura linguistica restringida a 21 lenguas eslavas y germanicas; otras lenguas no estan soportadas.
- El preentrenamiento con enmascaramiento al 25% puede dejar representaciones menos robustas que modelos entrenados con objetivos mas modernos.
- Riesgo de sesgos heredados de FineWeb-2 y FineWeb, incluidos sesgos de dominio y de representacion por lengua.
- No se documenta la longitud maxima de contexto soportada; conviene verificar el limite real antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigacion sin garantias de rendimiento en tareas concretas.
- Descargas y likes nulos en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-translit-s2
- Codigo del proyecto: https://github.com/jekunz/true-friends
