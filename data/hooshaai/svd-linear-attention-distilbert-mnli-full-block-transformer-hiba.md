# Hooshaai/svd-linear-attention-distilbert-mnli-full-block-transformer-hiba

## Resumen

Hooshaai/svd-linear-attention-distilbert-mnli-full-block-transformer-hiba es un checkpoint de clasificación de texto en inglés derivado de DistilBERT (distilbert/distilbert-base-uncased), publicado por Hooshaai. El modelo aplica una etapa de factorización por descomposición en valores singulares (SVD) sobre las proyecciones de atención lineal (Q, K, V y O) mediante un módulo denominado "hiba", con el objetivo de reducir la huella estructurada del backbone sin perder rango de representación. Está ajustado para la tarea MNLI del benchmark GLUE.

El repositorio se presenta como un ejercicio de compresión post-entrenamiento y atención factorizada, con licencia MIT y pipeline de text-classification. La model card declara verificación en estado PASS, pero los valores medidos de accuracy, F1, parámetros tras la factorización, VRAM pico y throughput figuran como "N/A", por lo que no hay cifras de rendimiento verificables publicadas. El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos no están materializados o no están disponibles en el momento de la consulta.

Su relevancia es principalmente metodológica: documenta una técnica de factorización SVD con asignación simétrica de valores singulares (√Σ) para mantener estabilidad numérica en FP16, aplicada a un transformer encoder de 6 capas. No obstante, la ausencia de métricas medidas y de pesos descargables limita su uso práctico inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (6 capas, 12 cabezas, dimensión oculta 768) con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso de referencia); parámetros tras factorización: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (DistilBERT base usa habitualmente 512 tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | weights.pt (checkpoint PyTorch descargado vía hf_hub_download); repo de 0.0 GB |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su versión densa. Sobre este backbone se aplica el módulo "hiba" de compresión post-entrenamiento, que factoriza las proyecciones lineales de atención (Q, K, V, O) mediante SVD. La asignación de valores singulares se realiza de forma simétrica con √Σ para preservar la estabilidad numérica en FP16 sin reducir el rango de representación. El rango de descomposición se describe como "adaptativo" frente al rango completo de 768.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de la referencia a GLUE, ni si se emplearon técnicas de RLHF o DPO. El ajuste declarado es para MNLI (inferencia de lenguaje natural de múltiples géneros) dentro de GLUE, con métricas de accuracy y F1 como referencias. La model card cita un artículo preprint de 2026 titulado "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models" del Hoosha AI Research Team, aunque no se proporciona enlace verificable al mismo.

## Capacidades

- Clasificación de texto en inglés (pipeline text-classification), orientada a la tarea MNLI de inferencia de lenguaje natural.
- Generación de embeddings de texto mediante el encoder DistilBERT subyacente.
- Inferencia de relaciones entre pares de frases (premisa e hipótesis) propia de MNLI.
- Compatibilidad con la librería transformers y con text-embeddings-inference según los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para inglés.

## Casos de uso

- Clasificación de pares de frases para detección de contradicción o implicación: el modelo está ajustado a MNLI y puede emplearse para verificar si una afirmación se sigue de una premisa en pipelines de control de consistencia documental.
- Filtrado de contenido en inglés: clasificación binaria o multiclase de textos cortos en tareas de moderación o enrutado, aprovechando el tamaño reducido del encoder de 6 capas.
- Extracción de características para búsqueda semántica: los embeddings del encoder DistilBERT factorizado pueden alimentar índices vectoriales en recuperación de información en inglés.
- Evaluación comparativa de técnicas de compresión: el checkpoint sirve como referencia reproducible para medir el impacto de la factorización SVD en tareas GLUE frente al DistilBERT denso.
- Prototipado en CPU o entornos con VRAM limitada: al tratarse de un encoder de 66,9 M de parámetros, es viable para experimentos de clasificación en hardware modesto, siempre que los pesos estén disponibles.
- Investigación sobre atención lineal y estabilidad numérica en FP16: el método de asignación simétrica √Σ documentado puede replicarse en otros encoders para estudiar la pérdida de rango y precisión.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD / descomposición | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción de huella estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobre memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

Los valores medidos de accuracy, F1, parámetros tras factorización, VRAM pico y throughput no están publicados en la información disponible. El ratio de compresión declarado es 1,00x, idéntico al baseline, lo que indica que no se reporta una reducción efectiva de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma medida; el baseline denso declara 420,0 MB de VRAM pico.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño (66,9 M de parámetros) el modelo denso de referencia es ejecutable en GPU consumer de gama media y en CPU.
- Cabe en GPU consumer: previsiblemente sí (el baseline declara 420 MB de VRAM pico), aunque no se confirma para la versión factorizada.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference según los tags; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles (marcados como N/A tok/s en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-block-transformer-hiba | 66,9 M (denso de referencia); factorizado: no disponible | No disponible | Accuracy y F1 medidos: no disponibles | MIT | Repo de 0.0 GB; pesos no materializados en la consulta |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens (habitual en DistilBERT) | Base preentrenada; sin métricas MNLI específicas en la información | Apache 2.0 | Disponible en Hugging Face |
| DistilBERT ajustado a MNLI (referencia de la model card) | 66,9 M | 512 tokens (habitual) | ~82,00% accuracy y ~0,8190 F1 según el baseline citado | Apache 2.0 | Disponible en Hugging Face |

La comparativa se limita a las referencias citadas en la propia model card; no se dispone de datos verificables de otros checkpoints factorizados equivalentes.

## Limitaciones y advertencias

- Los valores medidos de accuracy, F1, parámetros tras factorización, VRAM y throughput figuran como N/A, por lo que no hay evidencia cuantitativa publicada del rendimiento real del checkpoint.
- El repositorio tiene un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o no haberse subido; el quickstart descarga weights.pt, pero no se confirma su existencia.
- El ratio de compresión declarado es 1,00x, es decir, no se reporta reducción efectiva de parámetros frente al modelo denso.
- El modelo está orientado exclusivamente a inglés y a clasificación de texto; no es adecuado para generación, razonamiento multi-paso ni tareas multilingües.
- Riesgo de alucinación: no aplica de forma directa al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en dominios distintos de MNLI.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; al derivar de distilbert-base-uncased, hereda los sesgos del corpus de preentrenamiento en inglés.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de pesos verificables y de métricas medidas impide recomendar su uso en producción.
- La cita al artículo preprint de 2026 no incluye enlace verificable ni identificador, lo que dificulta la reproducibilidad del método.
- Se recomienda validar el checkpoint en un conjunto de evaluación propio antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-block-transformer-hiba
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Referencia del dataset GLUE: https://huggingface.co/datasets/glue
- Artículo citado (sin enlace verificable en la información disponible): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team, arXiv preprint, 2026.
- Resultado de búsqueda web no relacionado con el modelo (consulta sobre inversión de matrices por bloques): https://www.zhihu.com/question/47760591
