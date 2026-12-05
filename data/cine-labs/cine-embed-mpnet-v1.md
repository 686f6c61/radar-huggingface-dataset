# cine-labs/cine-embed-mpnet-v1

## Resumen

cine-embed-mpnet-v1 es un modelo de embeddings de frases (sentence-transformers) desarrollado por cine-labs, un fine-tune de sentence-transformers/paraphrase-multilingual-mpnet-base-v2. Está especializado en similitud de catálogos de películas y series de televisión y forma parte de la familia cine-rec-engine, un motor de recomendación compuesto por cinco espacios de embeddings intercambiables entre sí. Su función concreta dentro de esa familia es la de especialista en consultas de texto libre en hebreo sobre catálogos bilingües hebreo-inglés.

El modelo resuelve el problema de recuperar títulos correctos a partir de descripciones libres en hebreo, una tarea en la que los codificadores entrenados solo en inglés fallan por completo. Con 278 millones de parámetros y una dimensión de salida de 768, se apoya en la arquitectura XLM-RoBERTa del modelo base y se distribuye bajo licencia MIT, lo que lo hace apto para uso comercial.

Es relevante ahora porque demuestra un ajuste fino ligero (unos 166.000 pares sintéticos consulta-título derivados de un catálogo de TMDB) que mejora la recuperación en hebreo sin degradar la similitud de contenido respecto a su base. No obstante, sus márgenes son modestos y el propio autor advierte que para catálogos mixtos o en inglés conviene elegir otros espacios de la misma familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de paraphrase-multilingual-mpnet-base-v2) |
| Parámetros totales | 278.043.648 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base admite 512 tokens; no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (he) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |
| Dimensión de embedding | 768 |
| Tamaño del repositorio | 0,6 GB |
| Pipeline | feature-extraction / sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo XLM-RoBERTa heredado de paraphrase-multilingual-mpnet-base-v2, con 278 millones de parámetros y una proyección de salida de 768 dimensiones. No emplea atención lineal ni decodificación especulativa: es un codificador bidireccional estándar de sentence-transformers que produce un vector denso por entrada. No requiere prefijos de consulta ni de pasaje, a diferencia de otros modelos de la familia E5.

El ajuste fino se realizó sobre aproximadamente 166.000 pares sintéticos consulta-título construidos a partir de un catálogo derivado de TMDB. El formato de entrada del lado del catálogo combina título, año, etiquetas cinemáticas opcionales (arco emocional, ritmo, narrativa, subgéneros, experiencia) y sinopsis. La evaluación se llevó a cabo sobre 80 títulos de TMDB nunca vistos durante el entrenamiento, con una prueba adicional de 12 consultas en hebreo escritas a mano y clasificadas contra un catálogo de demostración de 828 títulos. No se documenta en la información disponible el uso de RLHF ni DPO.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información (pipeline feature-extraction).
- Recuperación de texto libre en hebreo: 8 de 12 consultas de prueba aciertan en el top-10, con rango mediano 6.
- Similitud de catálogo bilingüe hebreo-inglés sobre títulos de películas y series.
- Codificación de metadatos estructurados de catálogo (título, año, etiquetas cinemáticas, sinopsis).
- Integración directa con sentence-transformers y con text-embeddings-inference.
- Compatible con endpoints (tag endpoints_compatible).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica de catálogo en hebreo: el modelo convierte descripciones libres en hebreo en vectores y los compara con los embeddings de los títulos del catálogo, recuperando la película o serie correcta aunque la consulta no comparta palabras con la sinopsis.
- Motor de recomendación por similitud de contenido: dentro de cine-rec-engine, este espacio actúa como columna intercambiable para generar vecinos temáticamente próximos a un título dado, útil en sistemas de "títulos similares".
- Deduplicación y agrupación de fichas de catálogo: al codificar títulos y sinopsis se pueden detectar entradas duplicadas o casi duplicadas mediante similitud coseno.
- Enriquecimiento de pipelines de metadatos: el formato de entrada admite etiquetas cinemáticas, lo que permite indexar catálogos con atributos narrativos y recuperarlos por esas dimensiones.
- Búsqueda multilingüe en plataformas de streaming con audiencia hebreo-parlante: el modelo permite consultas en hebreo contra catálogos descritos en inglés, algo que los codificadores monolingües ingleses no logran.
- Clasificación y etiquetado automático de contenido: los embeddings sirven como características de entrada para clasificadores posteriores de género o temática.
- Despliegue en CPU o entornos con presupuesto ajustado: con 278 millones de parámetros y 0,6 GB de pesos, es viable en infraestructura modesta mediante text-embeddings-inference o sentence-transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor (métrica genre-Jaccard@5 sobre 80 títulos held-out de TMDB; el valor de cine-embed-mpnet-v1 no está verificado de forma independiente).

| Codificador | Dim | Held-out genre-Jaccard@5 | Δ frente a su base (IC 95 %) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [−0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [−0,009, +0,040] |
| BAAI/bge-m3 | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large | 1024 | 0,272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0,271 | — |
| paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | −0,008 [−0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0,232 | — |

Prueba de consultas libres en hebreo (12 consultas held-out, catálogo de 828 títulos):

| Codificador | Aciertos en top-10 | Rango mediano |
|---|---|---|
| cine-embed-mpnet-v1 | 8/12 | 6 |
| cine-embed-mpnet-enrich-v1 | 7/12 | 8 |
| cine-embed-e5-enrich-v1 | 6/12 | 8 |
| paraphrase-multilingual-mpnet-base-v2 (stock) | 7/12 | 6 |
| intfloat/multilingual-e5-base (stock) | 7/12 | 7 |
| BAAI/bge-m3 | 9/12 | 1 |
| intfloat/multilingual-e5-large | 7/12 | 2 |
| beeformer/Llama-movielens-mpnet | 0/12 | 468 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB para los pesos (278 M de parámetros); en FP16 alrededor de 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 son más que suficientes y el modelo no las aprovecha por completo salvo en procesamiento por lotes grande.
- Cabe holgadamente en GPU de consumo e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag endpoints_compatible), y el script de descarga propio del motor cine-rec-engine con verificación sha256.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Dim | Contexto | Held-out Jaccard@5 | Hebreo top-10 | Licencia |
|---|---|---|---|---|---|---|
| cine-embed-mpnet-v1 | 278 M | 768 | no disponible | 0,281 | 8/12 | MIT |
| paraphrase-multilingual-mpnet-base-v2 | 278 M | 768 | 512 (base) | 0,264 | 7/12 | Apache-2.0 |
| BAAI/bge-m3 | ~568 M | 1024 | hasta 8192 (según modelo) | 0,274 | 9/12 | MIT |
| intfloat/multilingual-e5-large | ~560 M | 1024 | 512 | 0,272 | 7/12 | MIT |

La ventaja de cine-embed-mpnet-v1 frente a su base es pequeña y su intervalo de confianza cruza cero; frente a bge-m3 y multilingual-e5-large, que son aproximadamente cuatro veces más grandes y ofrecen mejor recuperación en hebreo, la elección depende del presupuesto de cómputo y del tamaño del catálogo.

## Limitaciones y advertencias

- No hay mejora demostrada en similitud de contenido frente a su modelo base: +0,016 con intervalo de confianza que cruza cero.
- La recuperación de texto libre en hebreo de BAAI/bge-m3, cuatro veces mayor, es superior (9/12 con rango mediano 1 frente a 8/12 con rango mediano 6).
- Las métricas se midieron sobre un único catálogo de demostración de 828 títulos de TMDB con una partición held-out de 80 títulos; márgenes inferiores a ±0,03 deben tratarse como paridad.
- El resultado de genre-Jaccard@5 declarado no está verificado de forma independiente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperación errónea: el modelo puede devolver vecinos semánticamente próximos que no coinciden con el género o la intención de la consulta.
- Cobertura lingüística limitada a hebreo e inglés; no se documentan otros idiomas.
- La longitud de contexto no está confirmada en la información disponible; se hereda del modelo base.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (Apache-2.0) y de los datos de TMDB empleados en el entrenamiento.
- Para catálogos mixtos o predominantemente en inglés, el propio autor recomienda otros espacios de la familia (e5_enrich o bge).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cine-labs/cine-embed-mpnet-v1
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Repositorio cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
