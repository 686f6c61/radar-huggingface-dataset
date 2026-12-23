# algerian-nlp/BENKHLOUF

## Resumen

BENKHLOUF (بن خلوف) es un modelo de embeddings de frases basado en un bi-encoder XLM-RoBERTa de 12 capas y 768 dimensiones, desarrollado por el colectivo Algerian NLP (autor principal: Abderahmane Ainouche). Su propósito es representar texto en dariya argelina (código de idioma `arq`) de forma robusta independientemente de la escritura empleada: árabe, arabizi latino o mezclas con francés e inglés.

El modelo resuelve un problema concreto: la dariya argelina rara vez aparece en corpus de entrenamiento de modelos multilingües, y además se escribe de forma heterogénea (alfabeto árabe, transliteración latina tipo SMS o code-switching con francés). BENKHLOUF se entrena con Matryoshka Representation Learning (MRL) y Multiple Negatives Ranking Loss sobre 123.602 pares de frases descontaminados, lo que permite truncar los vectores de 768 a 64 dimensiones con una pérdida mínima de calidad (reducción de 12× en almacenamiento de índice).

Con 278.075.904 parámetros (209,6 M de backbone más 68,4 M de embeddings expandidos) y una longitud máxima de entrada de 128 tokens, es relevante ahora porque habilita búsqueda semántica y recuperación cross-script en un idioma de bajos recursos donde los modelos multilingües genéricos suelen fallar al alinear arabizi con árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder transformer (XLM-RoBERTa, 12 capas × 768) con mean pooling y slices Matryoshka (768 → 64d) |
| Parametros totales | 278.075.904 (209,6 M backbone + 68,4 M embeddings expandidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | `arq` (dariya argelina), con code-switching FR/EN y dos sistemas de escritura: árabe (`arq-Arab`) y arabizi latino (`arq-Latn`) |
| Licencia | `algerian-nlp-community-model-1.0` (licencia "other"; se aplican términos upstream) |
| Formato de pesos | safetensors (librería `sentence-transformers`; tamaño del repo 1,1 GB) |

## Arquitectura y entrenamiento

BENKHLOUF es un bi-encoder de 12 capas con dimensión oculta de 768 y mean pooling sobre la secuencia, construido sobre un backbone XLM-RoBERTa con embeddings expandidos (68,4 M parámetros adicionales sobre los 209,6 M del backbone). La salida es un vector normalizado de 768 dimensiones, con slices Matryoshka entrenados de forma anidada hasta 64 dimensiones, de modo que truncar el vector y renormalizarlo mantiene la utilidad semántica.

El entrenamiento emplea Matryoshka Representation Learning combinado con Multiple Negatives Ranking Loss sobre 123.602 pares de frases descontaminados. La evaluación declarada se realizó tras 3 épocas (2.898 pasos globales, batch size 64, pasada determinista única, semilla 42) sobre 1.000 pares de validación en dariya argelina (2.000 frases en clústeres semánticos distintos). No se documentan en la información disponible detalles sobre RLHF, DPO ni composición exacta del dataset de entrenamiento.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación (pipeline `sentence-similarity` y `feature-extraction`).
- Alineación cross-script: empareja texto en árabe con su equivalente en arabizi latino (transferencia Arabizi ↔ árabe medida en 0,708 de similitud coseno).
- Manejo de code-switching con francés e inglés dentro de frases en dariya.
- Compresión Matryoshka: vectores truncables a 64 dimensiones (12× menos almacenamiento) con renormalización L2.
- Compatible con `sentence-transformers`, `transformers` (mean pooling manual) y con Text Embeddings Inference (tag `text-embeddings-inference` y `endpoints_compatible`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidad multimodal (visión, audio): no disponible.

## Casos de uso

- Búsqueda semántica en árabe argelino y arabizi: indexar un corpus de publicaciones o comentarios en dariya (en cualquiera de las dos escrituras) y recuperar por similitud coseno; el modelo alinea consultas en arabizi con documentos en árabe, algo que los modelos multilingües genéricos no resuelven bien.
- Deduplicación y agrupación de contenido en redes sociales: agrupar publicaciones escritas con ortografías distintas (árabe, arabizi, mezcla con francés) mediante clustering sobre los embeddings de 768d o de 64d para ahorrar memoria.
- Sistemas de preguntas frecuentes y atención al cliente en dariya: emparejar la consulta del usuario con la respuesta canónica más cercana en un índice vectorial, tolerando que el usuario escriba en árabe o en transliteración latina.
- Moderación y clasificación de contenido: usar los embeddings como características de entrada para clasificadores posteriores (spam, toxicidad, temática) entrenados con pocos ejemplos etiquetados en dariya.
- Recuperación aumentada (RAG) para corpus norteafricanos: como retriever en un pipeline RAG cuando los documentos y las consultas están en dariya o mezclan francés; el truncado a 64d reduce el coste del índice en 12×.
- Análisis de similitud entre variantes dialectales y normalización de escritura: medir la cercanía entre una frase en arabizi y su transliteración en árabe para tareas de normalización o evaluación de sistemas de transliteración.
- Detección de parafraseo y duplicados en datasets de entrenamiento: filtrar pares casi idénticos en corpus de dariya antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), evaluados sobre 1.000 pares de validación de dariya argelina (2.000 frases, 3 épocas):

| Dimension de evaluacion | Dim | Valor medido | Objetivo | Propiedad |
|---|---:|---:|---:|---|
| Similitud coseno de pares positivos | 768 | 0,853 | > 0,800 | Alineación de paráfrasis y pares paralelos |
| Slice Matryoshka comprimido | 64 | 0,897 | > 0,800 | Búsqueda vectorial comprimida 12× |
| Transferencia cross-script (Arabizi ↔ árabe) | 768 | 0,708 | > 0,650 | Alineación entre escrituras |
| Similitud coseno de pares negativos | 768 | 0,001 | < 0,050 | Ortogonalidad de pares no relacionados |
| Margen contrastivo | 768 | +0,852 | > +0,750 | Separación positivo–negativo |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB de pesos (278 M parámetros × 4 bytes); en fp16/bf16 aproximadamente 0,56 GB. El tamaño del repo en el Hub es de 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para fp16; cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo y también en CPU para volúmenes moderados de codificación.
- Opciones de despliegue: `sentence-transformers`, `transformers` con mean pooling manual, Text Embeddings Inference (TEI, compatible según los tags del Hub) y endpoints de inferencia compatibles.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas publicadas con otros modelos de embeddings para dariya argelina. Como referencia de categoría (bi-encoders multilingües de tamaño similar), las alternativas habituales serían modelos XLM-RoBERTa de ~278 M parámetros como `paraphrase-multilingual-MiniLM`/`paraphrase-multilingual-mpnet-base-v2` o `multilingual-e5-base`, pero no hay datos de rendimiento de BENKHLOUF frente a ellos en la información disponible.

| Modelo | Parametros | Contexto | Enfoque idiomatico | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| BENKHLOUF | 278,1 M | 128 tokens | Dariya argelina (árabe + arabizi + code-switching) | algerian-nlp-community-model-1.0 | 0,853 coseno positivo (768d) en validación propia |
| Bi-encoders multilingües genéricos (p. ej. familia XLM-R base) | ~278 M | 512 tokens habitual | Multilingüe general, sin especialización en dariya | variable según modelo | no disponible |
| Modelos de embeddings específicos de árabe estándar | no disponible | no disponible | Árabe MSA | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpus de dariya argelina, puede reflejar sesgos de las fuentes utilizadas.
- Riesgo de alucinación: no aplica en el sentido generativo (es un modelo de embeddings), pero las similitudes coseno pueden ser engañosas fuera de dominio; los umbrales deben calibrarse por caso de uso.
- Limitación de contexto: máximo 128 tokens por entrada; frases o párrafos más largos se truncan, lo que degrada la representación de documentos extensos.
- Cobertura lingüística restringida a dariya argelina (`arq`) con code-switching FR/EN; no está pensado para árabe estándar moderno ni para otros dialectos del norte de África.
- Restricciones de licencia: `algerian-nlp-community-model-1.0` (categoría "other"), con términos upstream aplicables; es necesario revisar `LICENSE-MODEL` antes de uso comercial.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden de una validación propia de 1.000 pares; no hay evaluación independiente en MTEB ni en tareas downstream.
- El autor no documenta cuantizaciones oficiales ni métricas de latencia/throughput para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/BENKHLOUF
- Licencia del modelo: https://huggingface.co/algerian-nlp/BENKHLOUF/resolve/main/LICENSE-MODEL
- Licencia en el repositorio: https://huggingface.co/algerian-nlp/BENKHLOUF/blob/main/LICENSE-MODEL
