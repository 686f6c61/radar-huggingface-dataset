# Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt-pca

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt-pca` es un checkpoint experimental de clasificación de texto derivado de DistilBERT (`distilbert-base-uncased`) al que se ha aplicado una factorización SVD de las proyecciones de atención (Q, K, V y O) junto con una compresión post-entrenamiento mediante PCA. Lo publica el usuario Hooshaai y se distribuye con licencia MIT, con la etiqueta de pipeline `text-classification` y el idioma inglés como único soportado.

El interés de la ficha es metodológico más que de rendimiento: propone una receta de compresión estructurada (SVD + PCA, con asignación simétrica de valores singulares para estabilidad en FP16) sobre un transformer encoder pequeño. Sin embargo, la model card no aporta métricas propias: accuracy y F1 aparecen como "N/A", el ratio de compresión declarado es 1.00x y el tamaño del repositorio es de 0.0 GB, por lo que no hay evidencia publicada de que el checkpoint contenga pesos utilizables ni de que la compresión tenga efecto medible.

A fecha de la consulta el repositorio registra 0 descargas y 0 likes, y la model card incluye una insignia de "Verification: PASS" sin detallar el procedimiento de verificación. Debe tratarse, por tanto, como un artefacto de investigación sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (antes de la factorización); después: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (DistilBERT base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (state dict de PyTorch); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT en su variante `distilbert-base-uncased`: un transformer encoder de 6 capas, 12 cabezas de atención y 768 dimensiones ocultas, con 66.955.779 parámetros en su forma densa. Sobre ese backbone se aplica una etapa de factorización descrita como "Linear Attention Projections (Q, K, V, O) Decomposed via Singular Value Decomposition", con un módulo denominado `pca` y una asignación simétrica de valores singulares (raíz cuadrada de sigma) para mantener estabilidad numérica en FP16 sin perder rango de representación. El rango de descomposición se declara como "adaptive", sin especificar el valor concreto.

No se documenta el proceso de entrenamiento posterior: la model card no indica número de tokens, composición del dataset, ni si hubo ajuste fino, destilación adicional o RLHF/DPO. El campo `datasets` apunta a `glue`, pero el nombre del repositorio menciona `agnews`, lo que introduce una discrepancia entre el conjunto declarado en los metadatos y el sugerido por el identificador. Tampoco se detalla el algoritmo de compresión post-entrenamiento más allá de la mención a PCA y SliceGPT en el nombre del checkpoint.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`), con salida de etiquetas y puntuaciones.
- Codificación de secuencias mediante representaciones contextuales de DistilBERT.
- Extracción de embeddings de frases o documentos a partir del estado oculto del encoder.
- Compatible con la librería `transformers` y con `text-embeddings-inference` según las etiquetas del repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; es un modelo encoder de clasificación, no un modelo generativo.
- Capacidades multilingües: limitadas al inglés.
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponibles.

## Casos de uso

- Clasificación de titulares y noticias por categoría temática: el checkpoint se publica con el identificador `agnews`, por lo que el escenario natural es etiquetar textos cortos de prensa en inglés; la arquitectura encoder de 6 capas ofrece latencia baja en inferencia por lotes.
- Filtrado de contenido en pipelines de ingesta: usar el modelo como clasificador binario o multietiqueta para descartar documentos irrelevantes antes de pasarlos a un modelo generativo de mayor coste.
- Enrutamiento de tickets de soporte: asignar cada consulta en inglés a una cola o departamento con un coste computacional muy inferior al de un LLM decoder.
- Análisis de sentimiento o detección de toxicidad en moderación de foros: DistilBERT es adecuado para volúmenes altos de texto corto y despliegue en CPU.
- Extracción de características para búsqueda semántica: obtener embeddings del encoder y almacenarlos en un índice vectorial para recuperación documental en inglés.
- Evaluación comparativa de técnicas de compresión: el checkpoint sirve como banco de pruebas para medir el efecto de SVD y PCA sobre la precisión de clasificación frente al DistilBERT denso original.
- Clasificación en entornos con recursos limitados: al ser un encoder de ~67 millones de parámetros, cabe en GPU de consumo y en CPU, lo que permite despliegues en el borde.

## Benchmarks y rendimiento

La model card incluye una tabla con valores medidos y una línea base, pero los campos medidos están sin rellenar. Se reproduce tal cual, sin interpretar los "N/A":

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validated (PASS) |
| F1 Score | N/A | ~0,8190 | Preserved Representation |
| Rango SVD / descomposición | adaptive | 768 (Full) | Subspace Truncated |
| Ratio de compresión | 1,00x | 1,00x | Structured Footprint Reduction |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Full Dense Model |
| Parámetros (después) | N/A | 66.955.779 | Factorized Backbone |
| VRAM pico | N/A MB | 420,0 MB | Memory Overhead Minimized |
| Throughput | N/A tok/s | Baseline | Optimized Inference Rate |

No se han publicado resultados de benchmarks verificables en la información disponible: no hay valores de accuracy ni de F1 para el modelo comprimido, y el ratio de compresión de 1,00x indica que, según la propia tabla, no se ha reducido el número de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la tabla de la model card cita 420,0 MB de VRAM pico para el modelo denso de referencia, cifra coherente con un encoder de 67 millones de parámetros en FP32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer actual, y también en CPU.
- Opciones de despliegue: `transformers` (carga mediante `AutoModelForSequenceClassification` y `AutoTokenizer`), y `text-embeddings-inference` según las etiquetas del repositorio. No se declaran pesos GGUF, por lo que llama.cpp y Ollama no son aplicables sin conversión previa.
- Latencia y throughput estimados: no disponibles; la model card marca "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt-pca | 66.955.779 (denso de referencia); factorizado: no disponible | no disponible (hasta 512 en DistilBERT base) | Clasificación de texto (inglés) | MIT | Hugging Face, 0 descargas |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Encoder base, ajustable a clasificación | Apache 2.0 | Hugging Face, ampliamente utilizado |
| bert-base-uncased | 109.000.000 | 512 tokens | Encoder base, ajustable a clasificación | Apache 2.0 | Hugging Face, ampliamente utilizado |
| roberta-base | 124.000.000 | 512 tokens | Encoder base, ajustable a clasificación | MIT | Hugging Face, ampliamente utilizado |

La comparación se limita a arquitecturas encoder de tamaño similar, ya que el checkpoint no es un modelo generativo. Frente a `distilbert-base-uncased`, el checkpoint de Hooshaai no aporta métricas que demuestren una ventaja; su única diferencia declarada es la factorización SVD/PCA.

## Limitaciones y advertencias

- Ausencia de métricas: accuracy y F1 figuran como "N/A", de modo que no hay evidencia publicada de que el modelo funcione correctamente tras la factorización.
- Ratio de compresión de 1,00x: según la propia tabla, el número de parámetros no se ha reducido, lo que cuestiona el beneficio práctico de la compresión anunciada.
- Tamaño del repositorio de 0.0 GB: no está claro que los pesos estén realmente subidos; el script de carga descarga `weights.pt`, pero no se confirma su existencia ni su tamaño.
- Discrepancia de dataset: los metadatos declaran `glue` mientras el identificador del repositorio menciona `agnews`; no se especifica en qué conjunto se evaluó ni se ajustó.
- Sesgos: al derivar de `distilbert-base-uncased`, hereda los sesgos de su corpus de entrenamiento en inglés; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas con confianza alta, sin calibración documentada.
- Limitación de idioma: solo inglés; el tokenizador `uncased` no está pensado para otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `distilbert-base-uncased` se distribuye bajo Apache 2.0, por lo que conviene conservar el aviso de atribución correspondiente.
- Caveat de producción: no se recomienda su uso en producción sin una evaluación propia sobre el conjunto objetivo, dado que no hay resultados reproducibles ni verificación independiente de la insignia "PASS".
- La cita BibTeX hace referencia a un preprint de 2026 sin identificador de arXiv, por lo que no es verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt-pca
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT en transformers: https://huggingface.co/docs/transformers/model_doc/distilbert
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
- Referencia al dataset GLUE: https://huggingface.co/datasets/glue
- No se han encontrado en la información disponible enlaces a paper, blog, repositorio de código ni demo adicionales.
