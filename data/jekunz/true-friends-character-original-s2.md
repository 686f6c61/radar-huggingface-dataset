# jekunz/true-friends-character-original-s2

## Resumen

True Friends (character, original, seed 2) es un encoder basado en ModernBERT desarrollado por Jenny Kunz (jekunz) como parte del estudio *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres encoders emparejados del trabajo (PIXEL, subword y character) y su objetivo es servir como modelo de referencia para analizar la alineacion cross-lingual de palabras similares en lenguas eslavas y germanicas.

El modelo tiene 87,87 millones de parametros, 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, y se entrena con enmascaramiento al 25 % durante 100.000 pasos sobre FineWeb-2 (FineWeb en ingles) en 21 idiomas. Es relevante para investigadores que necesitan representaciones a nivel de caracter comparables entre lenguas cercanas, y su licencia Apache 2.0 facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, 12 capas, 768 ocultas, 12 cabezas, RoPE) |
| Parametros totales | 87.869.135 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo ModernBERT con 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y codificacion posicional rotatoria (RoPE). Se preentrena con un objetivo de modelado de lenguaje enmascarado con una tasa de enmascaramiento del 25 %, durante 100.000 pasos, procesando 256 fragmentos (chunks) por paso. El corpus de entrenamiento es el original de FineWeb-2 (FineWeb para el ingles) en 21 idiomas eslavos y germanicos.

La innovacion principal del trabajo es el emparejamiento controlado de tres variantes (PIXEL, subword y character) para estudiar la alineacion cross-lingual de palabras similares. Esta variante concreta tokeniza a nivel de caracter mediante un tokenizador de puntos de codigo (`codepoint_tokenizer.json`) con tokens especiales `[CLS]` (id 2), `[UNK]` (id 1) y `[SEP]` (id 3), lo que permite representar cualquier caracter fuera del vocabulario con un unico token desconocido.

## Capacidades

- Generacion de representaciones contextuales a nivel de caracter para texto en 21 idiomas.
- Analisis de similitud y alineacion cross-lingual entre palabras de lenguas eslavas y germanicas.
- Extraccion de embeddings de secuencia y de token mediante `AutoModel`.
- Soporte de tokenizacion por puntos de codigo con manejo explicito de caracteres desconocidos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en alineacion cross-lingual: el modelo permite extraer embeddings de palabras en 21 idiomas y medir su similitud coseno para estudiar si palabras cognadas o traducidas ocupan regiones cercanas del espacio de representaciones.
- Analisis de transferencia entre tokenizaciones: al ser la variante character de un conjunto emparejado con subword y PIXEL, se usa para comparar como afecta la granularidad de tokenizacion a la calidad de las representaciones.
- Clasificacion de texto multilingue: con 12 capas y 768 dimensiones, puede ajustarse con fine-tuning para tareas de clasificacion en lenguas eslavas y germanicas de bajos recursos.
- Deteccion de palabras relacionadas en corpus paralelos: los embeddings a nivel de caracter facilitan alinear terminos entre pares de lenguas como polaco-ruso o checo-eslovaco.
- Extraccion de caracteristicas para sistemas de recuperacion de informacion multilingue: las representaciones de secuencia pueden indexarse para busqueda semantica en 21 idiomas.
- Estudio de sesgos y cobertura de vocabulario: al tokenizar por puntos de codigo, permite analizar el impacto de caracteres raros o fuera de alfabeto latino en las representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,35 GB para los pesos (87,87 M de parametros); en FP16/BF16 unos 0,18 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe en RTX 3060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (AutoModel) es la via documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| True Friends character (este modelo) | 87,87 M | no disponible | Apache 2.0 | Hugging Face (jekunz) |
| True Friends subword | no disponible | no disponible | Apache 2.0 | Hugging Face (mismo autor) |
| True Friends PIXEL | no disponible | no disponible | Apache 2.0 | Hugging Face (mismo autor) |

Las dos variantes hermanas (subword y PIXEL) forman el conjunto emparejado del mismo trabajo, pero no se dispone de sus parametros ni de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder de representaciones, no un modelo generativo: no puede usarse para generacion de texto ni para tareas de chat.
- No se especifica la longitud maxima de contexto; debe asumirse la del tokenizador de puntos de codigo, que puede ser menor que la de modelos subword equivalentes.
- El tokenizador por caracter asigna `[UNK]` a cualquier caracter fuera del conjunto definido, lo que puede degradar el rendimiento en textos con simbolos, emojis o alfabetos no cubiertos.
- El entrenamiento se limita a 21 idiomas eslavos y germanicos; el rendimiento fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los embeddings pueden reflejar sesgos del corpus FineWeb-2.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica como artefacto de investigacion con solo 12 descargas y sin validacion externa.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-original-s2
- Paper (arXiv): https://arxiv.org/abs/2612.19027
- Codigo: https://github.com/jekunz/true-friends
