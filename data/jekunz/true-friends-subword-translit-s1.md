# jekunz/true-friends-subword-translit-s1

## Resumen

True Friends (subword, translit, seed 1) es un codificador tipo ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (arXiv:2612.19027). El modelo no es un generador de texto: es un encoder de representaciones entrenado para alinear palabras similares entre lenguas emparentadas (cognados y "falsos amigos") en 21 idiomas eslavos y germanicos.

Con 12 capas, 768 unidades ocultas, 12 cabezas de atencion y RoPE, el modelo se preentreno con enmascaramiento al 25 % durante 100 000 pasos sobre 256 fragmentos por paso, usando FineWeb-2 (FineWeb para ingles) en polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio, ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal e islandes. La variante "translit" anade un 10 % de documentos en cirilico seguidos de su transliteracion, lo que la hace adecuada para tareas de recuperacion y alineacion lexica entre alfabetos.

Su relevancia es metodologica: forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y caracter) que permiten comparar de forma controlada como afecta la tokenizacion a la alineacion cross-lingual. La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion en investigacion y en pipelines de procesamiento multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE) |
| Parametros totales | 134 760 448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Encoder transformer de 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, dentro de la familia ModernBERT. Se preentreno con enmascaramiento al 25 % durante 100 000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 (FineWeb para el ingles) en 21 idiomas eslavos y germanicos. La variante "translit" incorpora un 10 % de documentos en cirilico como pasajes seguidos de su transliteracion, de modo que el modelo aprende a representar de forma proxima el texto cirilico original y su version transliterada.

El modelo forma parte de un diseno experimental emparejado: junto a las variantes PIXEL y character-based, permite aislar el efecto del esquema de tokenizacion en la alineacion de palabras similares entre lenguas. El formato de entrada esperado es `[CLS]=2` + tokens del texto (sin tokens especiales del tokenizer) + `[SEP]=3`, y el tokenizer se carga desde el subdirectorio `tokenizer` del repositorio.

## Capacidades

- Generacion de embeddings contextuales por token y por secuencia (modelo encoder, no generativo).
- Alineacion cross-lingual de palabras similares (cognados y falsos amigos) entre lenguas eslavas y germanicas.
- Manejo conjunto de alfabeto latino y cirilico, con soporte explicito de transliteracion gracias al entrenamiento con datos translit.
- Representaciones utiles para recuperacion lexica, similitud semantica y tareas de clasificacion por token.
- Cobertura de 21 idiomas, con enfasis en el grupo eslavo (pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr) y el germanico (en, de, nl, af, lb, sv, da, nb, is).
- No dispone de tool calling, modo thinking, vision ni audio: es un encoder puro.
- Compatible con `AutoModel` y `AutoTokenizer` de Hugging Face Transformers.

## Casos de uso

- Alineacion lexica cross-lingual en investigacion: extraer embeddings por token y calcular similitudes entre palabras de lenguas emparentadas para construir diccionarios de cognados o detectar falsos amigos entre, por ejemplo, polaco y checo.
- Recuperacion de informacion multilingue: usar las representaciones del encoder como base para busqueda semantica entre documentos en cirilico y en latin, aprovechando el entrenamiento con transliteraciones.
- Normalizacion y emparejamiento de entidades: comparar nombres propios o terminos tecnicos escritos en alfabetos distintos (ruso frente a polaco, por ejemplo) en pipelines de deduplicacion de bases de datos.
- Clasificacion de texto por token o por secuencia: ajuste fino (fine-tuning) para etiquetado de secuencias en los 21 idiomas cubiertos, con un modelo de 135 M de parametros que cabe en GPU de consumo.
- Evaluacion de tokenizadores: servir como referencia subword en experimentos comparativos frente a las variantes character-based y PIXEL del mismo proyecto.
- Filtrado de corpus paralelos: puntuar pares de documentos o frases en lenguas eslavas para descartar alineaciones de baja calidad antes de entrenar modelos mayores.
- Analisis de transferencia entre alfabetos: estudiar como cambian las representaciones al transliterar texto cirilico, util para disenar sistemas de transliteracion o para auditar sesgos de tokenizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo de pesos (134,76 M de parametros), mas activaciones; en fp16/bf16 baja a unos 0,27 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en CPU.
- GPU de datacenter (A100, H100) solo necesarias para entrenamiento o para lotes muy grandes; para inferencia son sobredimensionadas.
- Opciones de despliegue: Hugging Face Transformers (`AutoModel`), exportacion a ONNX, y servidores de embeddings compatibles con encoders (por ejemplo, Text Embeddings Inference). No se documenta soporte GGUF ni llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jekunz/true-friends-subword-translit-s1 | 134,76 M | no disponible | Encoder subword, 21 idiomas, con translit | apache-2.0 | Hugging Face |
| Variante character-based de True Friends | no disponible | no disponible | Encoder a nivel de caracter | no disponible | Referenciada en el paper y el repo |
| Variante PIXEL de True Friends | no disponible | no disponible | Encoder PIXEL (pixeles de texto renderizado) | no disponible | Referenciada en el paper y el repo |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 tokens (tipico) | Encoder subword multilingue | apache-2.0 | Hugging Face |

La comparativa directa mas relevante es con las otras dos variantes del mismo proyecto (character y PIXEL), disenadas para aislar el efecto de la tokenizacion. Frente a mBERT, este modelo cubre un conjunto mas reducido de idiomas (21, centrado en eslavo y germanico) pero incorpora entrenamiento explicito con transliteraciones cirilicas, lo que no esta documentado en mBERT.

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto ni responde instrucciones.
- La longitud maxima de contexto no esta documentada en la informacion disponible; conviene verificarla antes de usarlo con secuencias largas.
- El entrenamiento se limita a 21 idiomas eslavos y germanicos; el rendimiento fuera de ese conjunto no esta garantizado.
- Riesgo de alucinacion no aplica en sentido generativo, pero las similitudes entre embeddings pueden producir falsos positivos en tareas de alineacion lexica.
- Sesgos: al entrenarse sobre FineWeb-2, hereda los sesgos y la distribucion de dominio de ese corpus web.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no se ofrece garantia alguna.
- El modelo tiene 13 descargas y 0 likes en el Hub, y fue creado en diciembre de 2026: es un artefacto de investigacion reciente, sin validacion externa documentada.
- La model card no documenta cuantizaciones ni recetas de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-subword-translit-s1
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
