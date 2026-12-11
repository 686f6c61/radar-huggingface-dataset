# jekunz/true-friends-pixel-original-s3

## Resumen

True Friends pixel (original, seed 3) es un codificador tipo PIXEL desarrollado por jekunz en el marco del trabajo *True Friends: Cross-Lingual Alignment for Similar Words in Subword, Character-Based and PIXEL Models*. Forma parte de un conjunto de tres encoders emparejados (PIXEL, subword y character) diseñados para estudiar la alineación cross-lingual de palabras similares entre lenguas eslavas y germánicas. El modelo convierte texto renderizado en imagen en representaciones vectoriales, siguiendo el paradigma de los modelos PIXEL que procesan la entrada como parches de píxeles en lugar de tokens.

La arquitectura es un transformer de 12 capas, 768 unidades ocultas y 12 cabezas de atención con RoPE, con un total de 111.655.680 parámetros. Se preentrenó con enmascaramiento al 25% durante 100.000 pasos sobre 256 fragmentos por paso, usando FineWeb-2 (y FineWeb para inglés) en 21 lenguas eslavas y germánicas. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors.

Su relevancia es acotada y experimental: no es un modelo generativo ni un asistente, sino un encoder de representaciones para investigación en tipología y alineación léxica cross-lingual. La licencia Apache 2.0 facilita su reutilización, pero su ecosistema de inferencia depende de la librería mpixel y de un renderizado de texto muy concreto (parches de 16 px, fuente Noto Sans, tamaño 12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer PIXEL (12 capas, 768 unidades ocultas, 12 cabezas, RoPE) |
| Parametros totales | 111.655.680 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, equipado con embeddings rotatorios (RoPE). Sigue el paradigma PIXEL: el texto no se tokeniza en subpalabras, sino que se renderiza como imagen y se divide en parches de píxeles de 16 px que el modelo procesa como secuencia visual. El renderizado debe replicar el del entrenamiento mediante el renderer adaptativo de mpixel, con tamaño de fuente 12 y la fuente fijada a Noto Sans (el repositorio de código incluye `pretraining/font_alias.py` para gestionar este alias de fuente).

El preentrenamiento usó enmascaramiento al 25% durante 100.000 pasos, con 256 fragmentos por paso, sobre FineWeb-2 para las lenguas eslavas y germánicas y FineWeb para inglés, cubriendo 21 idiomas. El modelo es una de las tres variantes emparejadas del estudio True Friends (PIXEL, subword y character), lo que permite comparar cómo cada representación alinea palabras similares entre lenguas. No se documentan fases de RLHF, DPO ni ajuste supervisado; se trata de un encoder preentrenado con objetivo de modelado enmascarado, no de un modelo instruido.

## Capacidades

- Generación de representaciones de texto renderizado como imagen (encoder, no generativo).
- Alineación cross-lingual de palabras similares entre 21 lenguas eslavas y germánicas.
- Extracción de embeddings a nivel de palabra o fragmento para análisis léxico y tipológico.
- Procesamiento de texto sin tokenizador subword: la entrada es visual (parches de 16 px).
- Soporte multilingüe para pl, cs, sk, hr, sl, bs, ru, uk, be, bg, mk, sr, en, de, nl, af, lb, sv, da, nb, is.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en alineación léxica cross-lingual: usar los embeddings del encoder para medir la similitud entre palabras cognadas o préstamos en lenguas eslavas y germánicas, comparando con las variantes subword y character del mismo estudio.
- Estudios de tipología lingüística: analizar cómo un modelo sin tokenizador subword representa palabras morfológicamente complejas en lenguas con flexión rica como el polaco, el checo o el ruso.
- Evaluación de representaciones visuales del texto: comparar el rendimiento de PIXEL frente a subword y character en tareas de recuperación léxica, aprovechando que los tres encoders están emparejados.
- Construcción de diccionarios y recursos bilingües: generar candidatos de pares de palabras similares entre idiomas para revisión humana en proyectos de lexicografía.
- Reproducción de experimentos académicos: replicar los resultados del paper True Friends usando el código del repositorio y este checkpoint concreto (seed 3).
- Análisis de sesgos de representación multilingüe: estudiar qué lenguas quedan peor representadas en el espacio latente, dado el desequilibrio de datos de FineWeb-2 entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, unos 0,45 GB (111,6 M de parámetros); en fp16/bf16, unos 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o T4 son más que suficientes. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la vía documentada es `transformers` con `AutoModel.from_pretrained` y la librería mpixel (`pip install` desde el repositorio de ilkerkesen/mpixel). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder no generativo estas herramientas no son aplicables directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| True Friends pixel (este modelo) | 111,6 M | no disponible | Encoder PIXEL | Apache 2.0 | Hugging Face |
| True Friends subword (mismo estudio) | no disponible | no disponible | Encoder subword | Apache 2.0 (según estudio) | Hugging Face (jekunz) |
| True Friends character (mismo estudio) | no disponible | no disponible | Encoder character | Apache 2.0 (según estudio) | Hugging Face (jekunz) |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con estos u otros encoders. Las variantes subword y character del mismo estudio son las alternativas más directamente comparables por estar emparejadas en el diseño experimental.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo representaciones vectoriales.
- El renderizado de entrada es crítico: desviarse de los parches de 16 px, la fuente Noto Sans y el tamaño 12 puede degradar gravemente las representaciones.
- Dependencia de la librería mpixel, mantenida externamente; su disponibilidad y compatibilidad futura no están garantizadas.
- Cobertura idiomática limitada a 21 lenguas eslavas y germánicas; no hay soporte para español ni otras familias lingüísticas.
- Sesgos potenciales derivados de FineWeb-2: desequilibrio de volumen y calidad de datos entre lenguas, con posible infrarrepresentación de las lenguas con menos recursos (p. ej., lb, is, mk).
- Sin datos publicados de benchmarks, por lo que no se puede verificar su calidad frente a alternativas.
- Sin ajuste instruccional ni de alineación: no debe usarse como asistente conversacional.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de uso de los datos de FineWeb-2 y de la fuente Noto Sans en despliegues comerciales.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema y soporte comunitario prácticamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/true-friends-pixel-original-s3
- Repositorio de código del estudio: https://github.com/jekunz/true-friends
- Librería mpixel: https://github.com/ilkerkesen/mpixel
