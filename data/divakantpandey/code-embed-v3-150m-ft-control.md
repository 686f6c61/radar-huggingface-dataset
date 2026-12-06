# divakantpandey/code-embed-v3-150m-ft-control

## Resumen

code-embed-v3-150m-ft-control es un modelo de embeddings de código publicado por Divakant Pandey como artefacto de investigación asociado al preprint *Does Execution-Verified Near-Miss Training Teach Code Embeddings to Prefer Working Code? A Negative Result*. Se trata de un fine-tuning de Alibaba-NLP/gte-modernbert-base sobre las filas de replay del experimento piloto, sin los datos de near-miss, y funciona como control de comparación frente al modelo piloto code-embed-v3-150m-ft-behaviour.

El modelo resuelve una pregunta metodológica concreta: aislar el efecto del entrenamiento con datos de near-miss verificados por ejecución frente al efecto del propio proceso de fine-tuning sobre el mix de replay. El autor advierte explícitamente de que no es un mejor embedder de código que su modelo base y que, para búsqueda de código en producción, debe usarse gte-modernbert-base.

Arquitectura ModernBERT con 149.014.272 parámetros, pooling CLS, embeddings normalizados de 768 dimensiones con truncamiento Matryoshka a 512, 256, 128 y 64, y ventana de entrenamiento de 512 tokens (evaluación a 8.192 tokens). Su relevancia es fundamentalmente científica: documenta un resultado negativo y sirve para reproducir la comparación del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), pooling CLS, normalizado |
| Parametros totales | 149.014.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en evaluacion; 512 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors, evaluacion en float32 y float16) |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimensiones de embedding | 768 (Matryoshka: 512, 256, 128, 64) |
| Modelo base | Alibaba-NLP/gte-modernbert-base |
| Tamano del repo | 2.4 GB |
| Descargas / likes | 81 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de gte-modernbert-base, un encoder ModernBERT adaptado a embeddings de texto y código. La salida se obtiene con pooling CLS y normalización, con dimensiones de 768 que pueden truncarse mediante Matryoshka a 512, 256, 128 y 64 sin reentrenar. Las consultas reciben un prompt de tarea (nl2code, code2code, code2nl, text2sql, entre otros, definidos en config_sentence_transformers.json), mientras que los documentos no llevan prompt.

El entrenamiento usó 213.648 filas (solo replay), 13.346 pasos, batch de 16, una época y una única fuente por batch. La función de pérdida es cached multiple-negatives ranking con temperatura 0.015 y Matryoshka, learning rate 2e-5 y 512 tokens de entrenamiento, con pesos maestros en float32 y una sola semilla. Los datos se decontaminaron contra MTEB(Code, v1), CoIR, CoREB(v1), ExecRetrieval y CoQuIR. El conjunto de datos está publicado en los datasets code-embed-v3-data (filas de replay) y code-embed-v3-synth (filas de near-miss, no usadas en este control).

## Capacidades

- Generación de embeddings de código y de lenguaje natural para búsqueda y similitud semántica.
- Recuperación cross-modal: nl2code, code2code, code2nl y text2sql mediante prompts de tarea específicos.
- Embeddings de 768 dimensiones con truncamiento Matryoshka a 512, 256, 128 y 64 para reducir coste de almacenamiento e índice.
- Soporte de contexto largo en inferencia (hasta 8.192 tokens), aunque el entrenamiento se hizo a 512 tokens.
- Compatible con sentence-transformers y con text-embeddings-inference (endpoints_compatible).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un encoder de embeddings, no un modelo generativo.
- Capacidad multilingüe limitada: solo inglés y código.

## Casos de uso

- Reproducción de experimentos: sirve como control exacto del paper para comparar el efecto del entrenamiento con near-miss frente al fine-tuning sobre replay, usando los mismos datos y receta publicados.
- Auditoría metodológica de resultados negativos: permite verificar que la caída de MTEB(Code) de aproximadamente 2 puntos se debe al fine-tuning sobre replay y no a los datos de near-miss.
- Evaluación de pipelines de recuperación de código: útil para medir cómo afecta el fine-tuning a métricas como exec@1, beats_paired, CoQuIR pairwise y AppsRetrieval antes de adoptar un embedder en producción.
- Investigación sobre Matryoshka en código: permite estudiar la degradación de calidad al truncar de 768 a 512, 256, 128 y 64 dimensiones en tareas de recuperación.
- Estudio de contaminación de datos: al estar decontaminado contra MTEB(Code), CoIR, CoREB, ExecRetrieval y CoQuIR, sirve como referencia limpia en experimentos de evaluación.
- Docencia y formación: ejemplo reproducible de fine-tuning de un encoder ModernBERT con pérdida de ranking multi-negativo cacheada y prompts de tarea.
- No recomendado para búsqueda de código en producción: el propio autor indica que debe usarse el modelo base para ese fin.

## Benchmarks y rendimiento

Resultados publicados en la model card (misma máquina, float32, 8.192 tokens; MTEB(Code) puntuado en float16 para los fine-tunes):

| Modelo | exec@1 | beats_paired | CoQuIR pairwise | MTEB(Code, v1) | AppsRetrieval |
|---|---|---|---|---|---|
| gte-modernbert-base (base) | 0.0927 | 0.0990 | 0.5528 | 71.78 | 57.67 |
| replay-only control (este modelo) | 0.0852 | 0.0905 | 0.5588 | 69.75 | 53.89 |
| near-miss pilot (code-embed-v3-150m-ft-behaviour) | 0.0990 | 0.1054 | 0.5527 | 66.02 | 18.87 |

Comparación piloto frente a control, emparejada por consultas: exec@1 +0.014 (McNemar p = 0.21), beats_paired +0.015 (p = 0.18), CoQuIR pairwise -0.006 (bootstrap p = 0.043). El autor concluye que los datos de near-miss aportan una ganancia pequeña y no significativa en ExecRetrieval y causan por sí solos el colapso de AppsRetrieval, mientras que el fine-tuning sobre replay cuesta unos 2 puntos de MTEB(Code).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float32 (149 M de parámetros) y alrededor de 0,3 GB en float16; el repo ocupa 2,4 GB por incluir pesos y artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4, T4 o RTX 4090 son suficientes y sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier RTX (3060 o superior) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (endpoints_compatible), y exportación a ONNX u otros formatos compatibles con la librería.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 149 M de parámetros, el throughput es alto en GPU moderna, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(Code, v1) | AppsRetrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gte-modernbert-base | 149 M | 8.192 | 71.78 | 57.67 | apache-2.0 | Hugging Face |
| code-embed-v3-150m-ft-control | 149 M | 8.192 (entreno 512) | 69.75 | 53.89 | apache-2.0 | Hugging Face |
| code-embed-v3-150m-ft-behaviour | 149 M | 8.192 (entreno 512) | 66.02 | 18.87 | apache-2.0 | Hugging Face |

Los tres modelos comparten base, tamaño y licencia; la diferencia está en el fine-tuning. El control queda por debajo del base en exec@1, beats_paired, MTEB(Code) y AppsRetrieval, y solo mejora ligeramente en CoQuIR pairwise (0.5588 frente a 0.5528). No se dispone de comparación con otros embedders de código de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un mejor embedder de código que su base; el autor recomienda usar gte-modernbert-base para búsqueda de código.
- Entrenado con una sola semilla por modelo, lo que limita la robustez estadística de las conclusiones.
- Las 939 consultas de ExecRetrieval no permiten resolver diferencias de un punto; los intervalos de confianza son amplios.
- Solo se estudió un modelo base, por lo que los resultados no son necesariamente generalizables a otros encoders.
- El entrenamiento se hizo a 512 tokens aunque la evaluación usa 8.192; el rendimiento en contextos muy largos puede degradarse.
- Idiomas limitados a inglés y código; no cubre consultas en castellano ni otros idiomas naturales.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir similitudes engañosas en dominios fuera de distribución.
- Licencia apache-2.0 permite uso comercial, pero el modelo se publica como artefacto de investigación sin garantías de calidad para producción.
- La evaluación de MTEB(Code) se hizo en float16 para los fine-tunes, lo que introduce una diferencia de precisión frente a la comparación en float32 del resto de métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divakantpandey/code-embed-v3-150m-ft-control
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Modelo piloto near-miss: https://huggingface.co/divakantpandey/code-embed-v3-150m-ft-behaviour
- Paper (DOI): https://doi.org/10.5281/zenodo.24402953
- Repositorio de receta y logs: https://github.com/divakantpandey/code-embed-v3
- Dataset de replay: https://huggingface.co/datasets/divakantpandey/code-embed-v3-data
- Dataset de near-miss: https://huggingface.co/datasets/divakantpandey/code-embed-v3-synth
- Salidas de evaluación y tests emparejados: https://huggingface.co/divakantpandey/code-embed-v3-src
