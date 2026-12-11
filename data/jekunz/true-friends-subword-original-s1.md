# jekunz/true-friends-subword-original-s1

## Resumen

True Friends (subword, original, seed 1) es un encoder basado en la arquitectura ModernBERT desarrollado por jekunz en el marco del proyecto de investigacion *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. El modelo forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y caracter) disenados para estudiar la alineacion cross-lingual de palabras similares entre lenguas eslavas y germanicas. Con 134,7 millones de parametros, 12 capas, 768 unidades ocultas y 12 cabezas de atencion con RoPE, se trata de un encoder compacto pensado para investigacion linguistica comparada mas que para despliegue en produccion.

El modelo fue preentrenado con un objetivo de masked language modeling al 25% durante 100.000 pasos, procesando 256 chunks por paso extraidos de FineWeb-2 (y FineWeb para el ingles) en 21 lenguas eslavas y germanicas, incluyendo polaco, checo, eslovaco, croata, esloveno, bosnio, ruso, ucraniano, bielorruso, bulgaro, macedonio, serbio, ingles, aleman, neerlandes, afrikaans, luxemburgues, sueco, danes, noruego bokmal e islandes. Su relevancia actual reside en que proporciona un punto de comparacion controlado (mismo corpus original, misma semilla) para analizar como distintos paradigmas de tokenizacion afectan a la representacion de cognados y falsos amigos entre lenguas proximas.

La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion en experimentos academicos. No obstante, al no haberse publicado resultados de benchmarks, pipeline declarado ni descargas, debe considerarse una publicacion de investigacion temprana orientada a la reproducibilidad del estudio, no un modelo listo para tareas de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE) |
| Parametros totales | 134.760.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con chunks; el numero de tokens por chunk no se especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 12 capas, 768 unidades ocultas y 12 cabezas de atencion, empleando embeddings posicionales rotatorios (RoPE) en lugar de posiciones absolutas aprendidas. La entrada se construye de forma explicita: token [CLS] con id 2, seguido de los tokens del texto sin tokens especiales adicionales (`add_special_tokens=False`) y cerrando con [SEP] con id 3. Esta convencion es relevante porque el tokenizador se distribuye en un subdirectorio separado (`tokenizer/`) y su uso correcto condiciona la calidad de las representaciones.

El preentrenamiento consistio en masked language modeling con una tasa de enmascaramiento del 25%, durante 100.000 pasos, con 256 chunks por paso, sobre el corpus original de FineWeb-2 (FineWeb para el ingles) en las 21 lenguas listadas. El modelo es uno de los tres encoders emparejados del estudio, lo que permite comparar el efecto de la tokenizacion subword frente a la tokenizacion por caracteres y frente al enfoque PIXEL sobre el mismo corpus y la misma semilla. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un encoder de este tipo.

## Capacidades

- Generacion de representaciones contextuales de texto (encoder puro, sin cabeza de generacion).
- Masked language modeling: predice tokens enmascarados, util para ajuste fino en tareas de clasificacion y etiquetado.
- Similitud semantica y cross-lingual: disenado para estudiar la alineacion de palabras similares (cognados y falsos amigos) entre lenguas eslavas y germanicas.
- Capacidades multilingues en 21 idiomas, con especial cobertura del grupo eslavo (pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr) y del grupo germanico (en, de, nl, af, lb, sv, da, nb, is).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta una cabeza de clasificacion especifica; el uso previsto es como backbone para ajuste fino.

## Casos de uso

- Investigacion en linguistica computacional comparada: usar el modelo como encoder de referencia para medir la similitud de representaciones entre cognados eslavos y germanicos, comparando los resultados con los otros dos encoders del estudio (caracter y PIXEL) sobre el mismo corpus.
- Deteccion de falsos amigos en traduccion automatica: extraer embeddings de palabras en polaco y checo, por ejemplo, para identificar pares con forma similar pero significado distinto antes de integrarlos en un sistema de traduccion.
- Clasificacion de texto multilingue: ajustar una cabeza de clasificacion sobre las representaciones del encoder para tareas como deteccion de idioma, analisis de sentimiento o filtrado de contenido en las 21 lenguas cubiertas.
- Etiquetado de secuencias (NER, POS): el modelo puede servir de backbone para tareas token-level en lenguas eslavas de bajos recursos como bielorruso, macedonio o bosnio, donde escasean encoders especificos.
- Recuperacion de informacion cross-lingual: generar embeddings de documentos y consultas en distintas lenguas para construir indices de busqueda que funcionen entre, por ejemplo, ruso y sueco.
- Reproducibilidad de experimentos academicos: al estar publicado con semilla fija (seed 1) y corpus original, permite replicar los resultados del paper y auditar el efecto de la tokenizacion subword.
- Analisis de transferencia linguistica: estudiar como el preentrenamiento conjunto en lenguas eslavas y germanicas afecta a la representacion de palabras morfologicamente ricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (134,7 M de parametros), mas activaciones y overhead del runtime; en la practica, entre 1 y 2 GB con batch pequeno.
- En fp16/bf16: alrededor de 0,27 GB de pesos, con un consumo total tipico inferior a 1 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060 o incluso T4 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), ONNX Runtime y TGI o vLLM con soporte de encoders; llama.cpp y Ollama no aplican al no haber pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en GPU para clasificacion por lotes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends subword original s1 | 134,7 M | no disponible | 21 (eslavas y germanicas) | Apache 2.0 | Hugging Face, 0 descargas |
| True Friends character (mismo estudio) | no disponible | no disponible | 21 (eslavas y germanicas) | Apache 2.0 | Hugging Face (variante del mismo autor) |
| True Friends PIXEL (mismo estudio) | no disponible | no disponible | 21 (eslavas y germanicas) | Apache 2.0 | Hugging Face (variante del mismo autor) |
| ModernBERT-base | 149 M | 8.192 tokens | principalmente ingles | Apache 2.0 | Hugging Face, ampliamente usado |

Las variantes character y PIXEL del mismo estudio no tienen parametros ni contexto documentados en la informacion disponible; se incluyen como referencia por ser los comparadores naturales del modelo dentro del paper. ModernBERT-base se incluye por compartir arquitectura y orden de magnitud de parametros, aunque su cobertura linguistica es mucho mas reducida.

## Limitaciones y advertencias

- Modelo de investigacion: no se han publicado benchmarks, por lo que su calidad real en tareas downstream es desconocida.
- Sin pipeline declarado ni descargas: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Encoder puro: no genera texto ni soporta razonamiento, tool calling ni agentes; usarlo para esas tareas requeriria anadir cabezas o combinar con otro modelo.
- Longitud de contexto no documentada: se desconoce el maximo de tokens por secuencia; conviene inferirlo o limitarse a secuencias cortas en los experimentos.
- Cobertura linguistica desequilibrada: el corpus FineWeb-2 puede sobrerrepresentar lenguas con mas volumen web (polaco, checo, ruso) frente a otras como luxemburgues, bosnio o macedonio.
- Riesgo de sesgos del corpus web: FineWeb-2 hereda sesgos de genero, nacionalidad y dominio de las fuentes originales.
- Alucinacion: al ser un encoder no genera texto, pero en tareas de similitud puede producir asociaciones espurias entre palabras de forma similar.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion hace recomendable una evaluacion propia antes de integrarlo en productos.
- La tokenizacion requiere seguir la convencion documentada ([CLS]=2, tokens sin especiales, [SEP]=3) y cargar el tokenizador desde el subdirectorio `tokenizer/`; un uso incorrecto degrada las representaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-subword-original-s1
- Repositorio de codigo del proyecto: https://github.com/jekunz/true-friends
- Paper de referencia (citado en la model card): *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models* (sin URL directa en la informacion disponible)
- FineWeb-2 (corpus de entrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb (corpus en ingles): https://huggingface.co/datasets/HuggingFaceFW/fineweb
