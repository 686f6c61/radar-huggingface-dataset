# jekunz/true-friends-character-translit-s3

## Resumen

True Friends character (translit, seed 3) es un codificador transformer de tipo ModernBERT desarrollado por jekunz en el marco del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Se trata de uno de los tres codificadores emparejados del estudio (PIXEL, subword y character) y su proposito es generar representaciones a nivel de caracter para palabras y pasajes en 21 lenguas eslavas y germanicas, de modo que palabras similares entre lenguas cercanas queden alineadas en el espacio de embeddings.

El modelo tiene 87.878.363 parametros, 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, y se preentreno con enmascaramiento al 25 % durante 100.000 pasos sobre fragmentos de FineWeb-2 (y FineWeb para el ingles). La variante "translit" incorpora un 10 % de documentos en cirilico seguidos de su transliteracion, lo que refuerza la alineacion entre alfabetos latino y cirilico.

Es relevante para tareas de linguistica computacional comparada, recuperacion lexica entre lenguas cercanas y normalizacion de texto multialfabeto, y su licencia Apache 2.0 permite uso comercial. El repositorio es muy reciente (creado en diciembre de 2026) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (12 capas, 768 ocultas, 12 cabezas, RoPE) |
| Parametros totales | 87.878.363 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is (21 lenguas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT en configuracion de codificador: 12 capas transformer con 768 dimensiones ocultas, 12 cabezas de atencion y embeddings posicionales rotatorios (RoPE). La tokenizacion es a nivel de caracter (codepoint tokenizer), con un vocabulario definido en `tokenizer/codepoint_tokenizer.json` y tokens especiales `[CLS]` (id 2), `[UNK]` (id 1) y `[SEP]` (id 3). El uso previsto es como extractor de caracteristicas (`AutoModel`), no como modelo generativo.

El preentrenamiento empleo enmascaramiento al 25 % durante 100.000 pasos, con 256 fragmentos por paso extraidos de FineWeb-2 (FineWeb para el ingles) en las 21 lenguas. La condicion "translit" anade un 10 % de documentos en cirilico acompanados de su transliteracion, una innovacion orientada a alinear representaciones entre alfabetos distintos. Es uno de los tres encoders emparejados del estudio junto con las variantes PIXEL y subword, disenados para comparar estrategias de alineacion cross-lingue de palabras similares. No se documenta en la informacion disponible el uso de RLHF, DPO ni objetivos de entrenamiento adicionales.

## Capacidades

- Generacion de embeddings contextuales a nivel de caracter para palabras, frases y pasajes.
- Alineacion cross-lingue de palabras similares entre lenguas eslavas y germanicas.
- Manejo nativo de texto en alfabeto latino y cirilico, con soporte de transliteracion en el entrenamiento.
- Extraccion de caracteristicas para tareas downstream (clasificacion, similitud, recuperacion lexica) mediante `AutoModel`.
- Cobertura multilingue en 21 lenguas: polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio, ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal e islandes.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un codificador, no un modelo causal.

## Casos de uso

- Recuperacion lexica cross-lingue: dado un termino en polaco, recuperar equivalentes o cognados en checo, eslovaco o ruso comparando embeddings a nivel de caracter, aprovechando la alineacion entrenada entre lenguas cercanas.
- Normalizacion y transliteracion de texto cirilico: el modelo puede emplearse para emparejar pasajes en cirilico con sus transliteraciones latinas en pipelines de limpieza de corpus multialfabeto.
- Deteccion de palabras similares (falsos amigos y cognados): util en herramientas de traduccion asistida o en la ensenanza de lenguas eslavas, comparando similitud coseno entre representaciones.
- Clasificacion de documentos multilingues: fine-tuning sobre las representaciones del encoder para tareas de moderacion, etiquetado tematico o filtrado de corpus en las 21 lenguas cubiertas.
- Construccion de diccionarios y recursos lexicos: generar listas de candidatos a cognados entre pares de lenguas para revision humana en proyectos de linguistica computacional.
- Investigacion comparativa de arquitecturas: al ser uno de los tres encoders emparejados del estudio True Friends, sirve como linea base para reproducir y comparar resultados frente a las variantes PIXEL y subword.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB de pesos (87,9 M de parametros); en fp16 alrededor de 0,18 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesar grandes corpus en paralelo; el modelo no requiere memoria de GPU dedicada en escenarios de baja carga.
- Opciones de despliegue: `transformers` con `AutoModel` (uso documentado por el autor), integracion en pipelines de `sentence-transformers` previo entrenamiento, y exportacion a ONNX o TorchScript para servir en produccion. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, se espera un throughput alto en GPU y viable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| True Friends character (translit, seed 3) | 87,9 M | no disponible | 21 | Apache 2.0 | Codificador a nivel de caracter con transliteracion |
| True Friends subword (mismo proyecto) | no disponible | no disponible | 21 | Apache 2.0 | Variante con tokenizacion subword del mismo estudio |
| True Friends PIXEL (mismo proyecto) | no disponible | no disponible | 21 | Apache 2.0 | Variante PIXEL del mismo estudio |
| XLM-R base | 278 M | 512 | 100 | MIT | Codificador multilingue de referencia, tokenizacion subword |

La comparativa se limita a las variantes del propio proyecto True Friends y a XLM-R como referencia generica; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente codificador: no genera texto ni soporta instrucciones, tool calling o razonamiento multi-paso.
- La tokenizacion a nivel de caracter implica secuencias mas largas que con tokenizadores subword, lo que puede afectar al coste computacional en pasajes extensos.
- La longitud de contexto no esta documentada; no debe asumirse una ventana superior a la de un encoder estandar sin verificacion.
- Sesgos: al entrenarse sobre FineWeb-2, puede heredar sesgos de dominio, registro y representacion de las lenguas con mayor volumen de datos (probablemente ingles, ruso y polaco frente a lenguas con menos presencia).
- Riesgo de alineacion imperfecta entre alfabetos: la transliteracion cubre solo el 10 % de los documentos cirilicos, por lo que la alineacion latino-cirilico puede ser desigual.
- Cobertura limitada a 21 lenguas eslavas y germanicas; el rendimiento fuera de ese conjunto no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de origen (FineWeb-2) para usos sensibles.
- Sin descargas ni validacion externa registrada en Hugging Face en el momento de la consulta; tratar como modelo de investigacion no contrastado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/true-friends-character-translit-s3
- Codigo del proyecto: https://github.com/jekunz/true-friends
