# Hooshaai/svd-linear-attention-distilbert-mnli-full-padre

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-mnli-full-padre` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. Según la model card, se ha aplicado una factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V, O) mediante un motor propio denominado `padre`, con el objetivo de reducir la huella del modelo manteniendo la representación.

El modelo está orientado a tareas de clasificación de secuencias en inglés, con ajuste sobre el dataset GLUE (la model card menciona específicamente MNLI en el identificador del repositorio). Es relevante en el contexto de la compresión de modelos transformer mediante técnicas de post-entrenamiento, un área activa para desplegar modelos más pequeños y eficientes sin reentrenar desde cero.

La información disponible es escasa: la model card no reporta métricas numéricas de rendimiento (accuracy y F1 aparecen como "N/A"), el tamaño del repositorio es de 0.0 GB y el modelo registra 1 descarga y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (6 capas transformer, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención lineal |
| Parametros totales | 66.955.779 (antes de la factorización; después: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de DistilBERT base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `huggingface_hub`) |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atención y dimensión oculta 768, con 66.955.779 parámetros en su versión densa. Sobre este backbone se aplica una etapa de factorización SVD a las proyecciones de atención lineal (Q, K, V, O), con asignación simétrica de valores singulares (√Σ) para mantener estabilidad numérica en FP16 sin pérdida de rango de representación, según describe la model card.

El modelo está ajustado para clasificación de texto sobre GLUE (el identificador del repositorio indica MNLI). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card cita un artículo de 2026 del equipo de investigación de Hoosha AI sobre atención lineal SVD y factorización post-entrenamiento, pero no se proporciona el enlace al paper.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Inferencia sobre secuencias con el tokenizador `distilbert-base-uncased`.
- Ajuste específico sobre tareas GLUE, con el identificador apuntando a MNLI.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: limitada al inglés según el campo `language: en`.

## Casos de uso

- Clasificación de pares de frases para inferencia textual (NLI): el modelo está ajustado sobre MNLI y puede usarse para determinar si una premisa implica, contradice o es neutral respecto a una hipótesis, tarea habitual en sistemas de verificación de afirmaciones.
- Filtrado de contenido en pipelines de datos: al ser un clasificador de secuencias ligero, puede emplearse para etiquetar grandes volúmenes de texto en inglés antes de alimentar etapas posteriores de un pipeline.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar la intención o categoría de un mensaje entrante en inglés para dirigirlo al módulo correspondiente.
- Análisis de sentimiento o polaridad en reseñas: con ajuste adicional sobre datasets de sentimiento, el backbone DistilBERT factorizado sirve como base para clasificación binaria o multiclase.
- Detección de duplicados o similitud semántica: usar las representaciones del encoder para comparar pares de textos y decidir si son equivalentes.
- Evaluación de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar el impacto de la factorización SVD en la precisión frente al DistilBERT denso original.
- Prototipado en entornos con recursos limitados: al ser un modelo de 6 capas y 66,9 M de parámetros, cabe en CPU y en GPUs de gama baja para experimentos de clasificación.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero los valores medidos aparecen como "N/A" en todos los campos. Los únicos datos numéricos son los del baseline denso:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Overhead de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos medidos en la información disponible. El ratio de compresión reportado es 1,00x, lo que indica que no se documenta una reducción efectiva del tamaño en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La model card cita 420,0 MB de VRAM pico para el baseline denso; el valor del modelo factorizado aparece como N/A.
- GPU recomendadas: no especificadas. Por el tamaño del backbone (66,9 M de parámetros), el modelo es viable en GPUs consumer de gama baja y en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se aportan mediciones del modelo factorizado.
- Opciones de despliegue: la model card muestra carga manual con `torch.load` y `huggingface_hub`. El tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (aparecen como N/A en la tabla de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-padre | 66,9 M (antes de factorizar); después N/A | No disponible | Accuracy y F1 N/A; baseline ~82,00% / 0,8190 | MIT | Hugging Face |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (estándar de DistilBERT) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Modelos MNLI basados en BERT-base | ~110 M | 512 tokens (estándar de BERT) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado en la información proporcionada resultados de benchmarks de los modelos alternativos para contrastar de forma cuantitativa.

## Limitaciones y advertencias

- Las métricas de rendimiento del modelo factorizado no están publicadas (accuracy y F1 aparecen como N/A), por lo que no es posible verificar que la factorización preserve la precisión del baseline.
- El ratio de compresión reportado es 1,00x, lo que sugiere que no se ha logrado una reducción efectiva del tamaño en los datos disponibles; conviene verificarlo antes de usar el checkpoint en producción.
- El modelo solo soporta inglés; no es adecuado para tareas multilingües.
- El pipeline declarado es `text-classification`, pero el identificador del repositorio menciona MNLI mientras que la model card habla genéricamente de GLUE; conviene confirmar la tarea exacta de ajuste antes de usarlo.
- La carga se realiza mediante `torch.load` sobre `weights.pt`, no mediante `AutoModelForSequenceClassification.from_pretrained` estándar; esto puede requerir código adicional para integrarlo en pipelines de transformers.
- El repositorio tiene un tamaño de 0.0 GB y muy pocas descargas (1) y likes (0), lo que indica que el checkpoint puede no estar completo o no haber sido validado por la comunidad.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo ni evaluaciones de robustez en la información disponible.
- La licencia MIT permite uso comercial, pero al derivar de DistilBERT (Apache 2.0) conviene revisar las obligaciones de atribución de la licencia base.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-padre
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Paper citado (referencia sin enlace en la model card): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026.
