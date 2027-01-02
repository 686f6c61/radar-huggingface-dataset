# ml-intern-internal/ml-eval-arxiv-long-docs-92a0da-r0

## Resumen

`ml-intern-internal/ml-eval-arxiv-long-docs-92a0da-r0` es un repositorio de evaluación interno de Hugging Face que define el setup de ajuste fino (fine-tuning) de un clasificador de documentos largos sobre arXiv. El modelo base previsto es `answerdotai/ModernBERT-base` (150M de parámetros, contexto nativo de 8.192 tokens), adaptado con `AutoModelForSequenceClassification` para predecir la categoría temática de un artículo de arXiv entre 11 clases posibles (`math.AC`, `cs.CV`, `cs.AI`, `cs.SY`, `math.GR`, `cs.CE`, `cs.PL`, `cs.IT`, `cs.DS`, `cs.NE`, `math.ST`).

El repositorio se publica en estado de "script listo, ejecución pendiente": la model card declara explícitamente que no hay pesos ni métricas publicadas todavía. Su interés técnico está en la metodología: usa la configuración `no_ref` del dataset `ccdv/arxiv-classification` para eliminar la etiqueta del sello de arXiv (`arXiv:1611.03253v1 [cs.DS]`), evitando el atajo trivial que produce una precisión casi perfecta pero carente de significado.

La fecha de creación del repositorio es el 2 de enero de 2027, con cero descargas y cero likes, lo que confirma su naturaleza de artefacto interno de evaluación y no de modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer); el repositorio no publica pesos, solo el script de entrenamiento |
| Parametros totales | 150M (del modelo base `answerdotai/ModernBERT-base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; los documentos más largos se truncan |
| Tipos de cuantizacion | No disponible (no hay pesos publicados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio solo contiene `train.py` |

## Arquitectura y entrenamiento

El modelo objetivo es un ajuste fino completo (full fine-tune) de `ModernBERT-base`, un encoder transformer de 150M de parámetros con contexto nativo de 8.192 tokens. La clasificación se realiza con una cabeza de secuencia (`AutoModelForSequenceClassification`) sobre 11 clases temáticas de arXiv. El entrenamiento previsto usa atención sdpa, precisión bf16, activation checkpointing, learning rate 2e-5, una sola época y batch efectivo de 16 (4 × acumulación de gradiente 4), con evaluación de accuracy de validación cada 200 pasos y restauración del mejor checkpoint.

El dataset es `ccdv/arxiv-classification` en su configuración `no_ref`, con 28.388 documentos de entrenamiento, 2.500 de validación y 2.500 de test. La decisión clave de diseño es el uso de `no_ref`, que borra el sello de arXiv del encabezado del PDF (`arXiv:1611.03253v1 []` en lugar de `[cs.DS]`): sin esta sustitución, el modelo aprendería a leer la etiqueta directamente del texto y obtendría una accuracy alta sin generalizar. La métrica prevista es accuracy sobre el split de test al final del entrenamiento. El hardware objetivo es una única GPU de clase A10G. El dataset proviene de "Long Document Classification From Local Word Glimpses via Recurrent Attention Learning" (He et al., IEEE Access, 2019).

## Capacidades

- Clasificación de texto de documentos largos (hasta 8.192 tokens) en 11 categorías temáticas de arXiv.
- Predicción basada en el contenido del artículo, no en metadatos: el sello de arXiv se elimina en el entrenamiento para forzar el aprendizaje semántico.
- Clasificación de una sola etiqueta por documento (etiquetado multiclase, no multietiqueta).
- Procesamiento de documentos que superan los 4.000 tokens (la media del dataset ronda los 8.000).
- No dispone de tool calling, capacidades de agente, multimodalidad, modo de razonamiento ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Clasificación automática de artículos en repositorios científicos: el modelo asigna la categoría temática a partir del texto completo, con hasta 8.192 tokens de contexto, lo que cubre la mayoría de papers sin necesidad de truncar título y resumen manualmente.
- Enrutamiento de revisiones por pares: asignar un artículo entrante a editores o revisores según su área, usando como entrada el cuerpo completo del PDF en lugar de solo metadatos declarados por el autor.
- Deduplicación y organización de bibliotecas internas de papers: aplicar etiquetas consistentes a documentos descargados de arXiv que carecen de metadatos fiables.
- Validación de etiquetado autorreportado: detectar discrepancias entre la categoría declarada por el autor y el contenido real del documento, aprovechando que el modelo se entrena sin acceso al sello de la categoría.
- Filtrado de corpus para pipelines de entrenamiento: seleccionar o descartar artículos por área (`cs.PL`, `math.ST`, etc.) antes de indexarlos o procesarlos.
- Investigación en clasificación de documentos largos: servir de baseline reproducible con el dataset `ccdv/arxiv-classification` y la configuración `no_ref`, dado que el script `train.py` y la definición del experimento están publicados.
- No es adecuado para generación de texto, resumen, extracción de entidades ni tareas fuera de la clasificación de 11 clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las métricas se publicarán cuando termine el entrenamiento y que el seguimiento se hará en el panel de Trackio enlazado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible al no haber pesos publicados; como referencia, un encoder de 150M de parámetros en bf16 ocupa aproximadamente 300 MB de pesos y requiere del orden de 1-2 GB con overhead de inferencia para 8.192 tokens.
- Hardware de entrenamiento objetivo: una única GPU de clase A10G (24 GB), según la model card.
- GPU recomendadas: A10G para el entrenamiento completo; cualquier GPU consumer moderna con 8-24 GB debería poder ejecutar la inferencia una vez haya pesos.
- Cabe en GPU consumer: sí, según las estimaciones de tamaño; no hay validación publicada.
- Opciones de despliegue: no especificadas; el script usa PyTorch/Transformers con atención sdpa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Modo de humo (`SMOKE=1`): 6 pasos sobre 64 documentos de entrenamiento, 32 de validación y 32 de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Pesos publicados |
|---|---|---|---|---|---|
| `ml-intern-internal/ml-eval-arxiv-long-docs-92a0da-r0` | 150M (base) | 8.192 tokens | Clasificación arXiv (11 clases) | MIT | No |
| `answerdotai/ModernBERT-base` | 150M | 8.192 tokens | Encoder de propósito general | Apache 2.0 | Sí |
| Models cifrados sobre `ccdv/arxiv-classification` | No disponible | No disponible | Clasificación arXiv | No disponible | No disponible |

No se dispone de datos de rendimiento de este repositorio para comparar con alternativas, ya que no hay métricas publicadas.

## Limitaciones y advertencias

- No hay pesos publicados ni métricas: el repositorio contiene únicamente el script de entrenamiento. No es un modelo desplegable.
- Los documentos que superan 8.192 tokens se truncan, por lo que parte del contenido de papers muy largos se pierde.
- El número de clases está fijado en 11 categorías concretas; no se puede ampliar a otras áreas de arXiv sin reentrenar.
- Riesgo de sesgo de dominio: el dataset proviene de una versión concreta de arXiv y su rendimiento en artículos de otras fuentes no está evaluado.
- La accuracy reportada (cuando exista) estará sobre 2.500 documentos de test; no hay intervalos de confianza ni análisis por clase publicados.
- La licencia MIT se aplica al repositorio; conviene verificar las condiciones del dataset `ccdv/arxiv-classification` antes de un uso comercial.
- Las métricas se registran en un panel externo de Trackio, no en el propio repositorio, lo que dificulta la reproducibilidad offline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-92a0da-r0
- Script de entrenamiento: https://huggingface.co/ml-intern-internal/ml-eval-arxiv-long-docs-92a0da-r0/resolve/main/train.py
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/ccdv/arxiv-classification
- Panel de métricas Trackio: https://huggingface.co/spaces/GuillaumeSalouHF/modernbert-arxiv-classification-trackio
- Paper del dataset (He et al., IEEE Access, 2019): https://doi.org/10.1109/ACCESS.2019.2901749
- Acceso a ML Intern: https://hf.co/chat?mode=ml-intern
- Smoke test en A10G: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20smoke%20test%20for%20ml-intern-internal%2Fml-eval-arxiv-long-docs-92a0da-r0%20on%20a10g
