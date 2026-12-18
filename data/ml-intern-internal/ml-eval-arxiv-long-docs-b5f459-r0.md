# ml-intern-internal/ml-eval-arxiv-long-docs-b5f459-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-b5f459-r0` es un modelo de clasificación de texto derivado de `answerdotai/ModernBERT-base`, afinado para predecir la categoría temática de arXiv (11 clases posibles) a partir del texto completo de un artículo científico. Lo desarrolla la cuenta interna `ml-intern-internal` como parte de una evaluación de flujo de trabajo automatizado (etiqueta `ml-intern`), no como un modelo de propósito general.

El modelo aprovecha la ventana nativa de 8192 tokens de ModernBERT para procesar documentos completos: según la model card, todos los documentos del conjunto superan los 4000 tokens y la media ronda los 7500, por lo que la clasificación se hace sobre el texto íntegro y no sobre resúmenes o fragmentos. Se entrenó sobre un subconjunto estratificado de 10 000 documentos del split `train` de `ccdv/arxiv-classification` y se evaluó sobre las 2500 muestras completas de `validation`.

Su relevancia es acotada: sirve como referencia reproducible de clasificación de documentos largos con un encoder moderno y como ejemplo de pipeline de entrenamiento automatizado. No es un modelo conversacional ni generativo, y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), atención con SDPA, sin build de flash-attn |
| Parametros totales | no disponible (heredados de ModernBERT-base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens nativos; secuencia de entrenamiento 8192 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el dataset de arXiv es principalmente inglés) |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos de Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `answerdotai/ModernBERT-base`, un encoder transformer con contexto nativo de 8192 tokens y atención implementada con SDPA (no se compiló con flash-attn). La cabeza de clasificación predice 11 etiquetas: `math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE` y `math.ST`.

El entrenamiento usó un subconjunto estratificado de 10 000 documentos del split `train` (28 388 documentos totales) con semilla 42, y evaluación sobre el split `validation` completo (2500 documentos). Hiperparámetros: 2 épocas, batch efectivo 16 (4 × acumulación de gradiente 4), learning rate 2e-5 con schedule coseno, warmup del 5 %, precisión bf16, gradient checkpointing y batching agrupado por longitud. La métrica declarada es accuracy sobre validación. No se menciona RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Clasificación de documentos largos en 11 categorías temáticas de arXiv a partir del texto completo.
- Procesamiento de entradas de hasta 8192 tokens en una sola pasada, sin truncado agresivo.
- Clasificación multietiqueta única (una clase por documento).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe no declarada; el corpus de entrenamiento es de arXiv, predominantemente en inglés.

## Casos de uso

- Triaje de preprints: clasificar automáticamente artículos enviados a un repositorio interno en una de las 11 categorías para enrutarlos a revisores o editores adecuados, aprovechando la ventana de 8192 tokens para leer el documento completo.
- Indexación y búsqueda facetada: asignar etiquetas temáticas a una base documental de papers para construir filtros de búsqueda y navegación por categoría.
- Curación de datasets: etiquetar grandes volúmenes de PDFs convertidos a texto para construir corpus temáticos balanceados antes de entrenar otros modelos.
- Monitorización de tendencias: procesar lotes diarios de nuevos preprints y agregar la distribución de categorías para detectar cambios en la producción científica de un área.
- Validación de metadatos: comprobar si la categoría declarada por el autor coincide con la predicha por el modelo, marcando discrepancias para revisión humana.
- Filtrado previo en pipelines de recuperación: descartar o priorizar documentos por área antes de aplicar modelos más costosos (embeddings, rerankers o LLM), reduciendo el coste computacional.
- Evaluación comparativa de encoders: usar el modelo como baseline reproducible en experimentos de clasificación de documentos largos, dado que la model card documenta el split y los hiperparámetros exactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la métrica es accuracy sobre el split de validación, pero no reporta el valor numérico obtenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de ModernBERT-base y procesar secuencias de 8192 tokens, el coste de atención crece de forma cuadrática con la longitud, por lo que el pico de memoria es sensiblemente mayor que con entradas cortas.
- GPU recomendadas: no disponibles; por tamaño de modelo, cabría esperar ejecución en GPUs consumer de gama media-alta y en aceleradores de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: previsiblemente sí con batch pequeño y secuencias de 8192 tokens, aunque no se aportan cifras medidas.
- Opciones de despliegue: Hugging Face Transformers (la model card usa `torch`, `transformers`, `datasets`, `scikit-learn`, `accelerate` y `trackio`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona un modo `SMOKE=1` que mide memoria y pasos por segundo, pero no publica los resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-arxiv-long-docs-b5f459-r0` | no disponible (base ModernBERT-base) | 8192 tokens | Clasificación temática arXiv (11 clases) | no disponible | Hugging Face, 0 descargas |
| `answerdotai/ModernBERT-base` | no disponible en la información | 8192 tokens | Encoder general, sin cabeza de clasificación | no disponible en la información | Hugging Face |
| Clasificadores arXiv basados en BERT clásico (p. ej. variantes de `ccdv/arxiv-classification`) | no disponible | típicamente 512 tokens | Clasificación temática arXiv | no disponible | no disponible en la información |

La diferencia principal frente a encoders con contexto de 512 tokens es que este modelo procesa el documento completo sin truncado, lo que según la model card es relevante porque la media de longitud ronda los 7500 tokens.

## Limitaciones y advertencias

- Caveat documentado por el autor: la configuración `default` del dataset conserva el sello de arXiv dentro del texto (por ejemplo, `arXiv:1611.03253 [cs.DS]`), que nombra la etiqueta. El modelo puede aprovechar ese atajo, por lo que las accuracy no son estrictamente comparables con las obtenidas sobre la configuración `no_ref`, que elimina esas pistas.
- Riesgo de sobreajuste a artefactos del corpus: al depender potencialmente del sello y de convenciones de formato de arXiv, el modelo puede degradarse en documentos con otro formato o sin metadatos.
- Cobertura limitada a 11 clases concretas; cualquier documento fuera de esas categorías se forzará a una de ellas.
- El conjunto de entrenamiento es un subconjunto de 10 000 documentos (frente a 28 388 disponibles), lo que puede limitar la generalización en clases minoritarias.
- Licencia no declarada: no hay autorización explícita para uso comercial; conviene verificar los términos de la licencia de ModernBERT-base y del dataset antes de desplegarlo.
- No se reportan métricas de rendimiento ni evaluación por clase, por lo que no es posible estimar el comportamiento en clases desbalanceadas.
- El modelo no genera texto ni justifica sus predicciones; en producción conviene acompañarlo de umbrales de confianza y revisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-b5f459-r0
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Paper del dataset (He et al., IEEE Access 2019): https://arxiv.org/abs/1909.03068
- Referencia adicional citada en los tags: https://arxiv.org/abs/1611.03253
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/GuillaumeSalouHF/modernbert-arxiv-classification-trackio
