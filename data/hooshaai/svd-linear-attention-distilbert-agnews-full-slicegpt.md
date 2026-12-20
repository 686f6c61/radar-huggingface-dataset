# Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt

## Resumen

Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt es un checkpoint de clasificación de texto derivado de distilbert-base-uncased, publicado por Hooshaai. El modelo aplica una etapa de compresión post-entrenamiento con SliceGPT y una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención lineal (Q, K, V, O), con asignación simétrica de valores singulares para mantener estabilidad numérica en FP16. El objetivo declarado es reducir la huella estructurada del backbone sin perder capacidad de representación.

El repositorio se presenta como un ejercicio de compresión e investigación sobre eficiencia en transformers, no como un modelo listo para producción: la model card no publica métricas numéricas de rendimiento y el repositorio tiene un tamaño de 0,0 GB, lo que indica que los pesos no están presentes o no están disponibles en el momento de la consulta. Con 2 descargas y 0 likes, la adopción es prácticamente nula.

Su relevancia es metodológica: documenta un pipeline reproducible de factorización SVD sobre atención de DistilBERT y su validación en GLUE, útil para quienes investigan compresión de modelos pequeños y atención lineal eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención lineal y compresión post-entrenamiento SliceGPT |
| Parametros totales | 66.955.779 (antes de la compresión; después: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base DistilBERT admite 512 tokens) |
| Tipos de cuantizacion | No disponible (la model card menciona estabilidad en FP16, no cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | weights.pt (PyTorch state_dict); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT en su configuración base: 6 capas de transformer, 12 cabezas de atención y dimensión oculta de 768, con 66.955.779 parámetros en su forma densa. Sobre ese backbone se aplica SliceGPT como motor de compresión post-entrenamiento y una etapa de factorización que descompone mediante SVD las proyecciones lineales de atención (Q, K, V y O). La asignación de valores singulares se hace de forma simétrica con raíz cuadrada de sigma, con el fin de preservar el rango de representación y evitar inestabilidad numérica en FP16.

No se especifican datos de entrenamiento propios: el autor declara el dataset GLUE como referencia de evaluación y distilbert-base-uncased como modelo base afinado. No hay información sobre número de tokens, composición del dataset, RLHF, DPO ni proceso de destilación adicional. La innovación técnica destacable es la combinación de SliceGPT con factorización SVD de las proyecciones de atención, presentada como "atención lineal" en el nombre del repositorio.

## Capacidades

- Clasificación de texto en inglés (pipeline text-classification).
- Clasificación de secuencias con la cabeza de AutoModelForSequenceClassification.
- Evaluación sobre tareas de GLUE según la model card.
- Factorización SVD de proyecciones de atención lineal con rango adaptativo.
- Compresión post-entrenamiento mediante SliceGPT.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de noticias y documentos en inglés: el modelo está orientado a tareas de clasificación de texto y puede usarse como clasificador de categorías temáticas en pipelines de procesamiento documental, siempre que se verifique primero la disponibilidad real de los pesos.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el efecto de SliceGPT y la factorización SVD sobre un backbone DistilBERT de 66,9 M de parámetros.
- Experimentos de atención lineal eficiente: la factorización de Q, K, V y O permite analizar el impacto del truncamiento de rango en la precisión de clasificación.
- Evaluación comparativa en GLUE: el pipeline declarado permite reproducir mediciones de accuracy y F1 frente al baseline denso de DistilBERT.
- Prototipado de despliegue ligero: al ser un modelo de 66,9 M de parámetros, es candidato para entornos con recursos limitados si se confirma que los pesos se publican y se convierten a un formato desplegable.
- Estudio de estabilidad numérica en FP16: la asignación simétrica de valores singulares es un caso práctico para analizar la conservación de rango en precisión media.

## Benchmarks y rendimiento

| Metrica | Valor medido | Baseline (denso) | Impacto declarado |
|---|---|---|---|
| Accuracy | N/A% | ~82,00% | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción de huella estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobreco de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

La model card no publica valores numéricos de accuracy, F1, parámetros tras la compresión, VRAM ni throughput: todas las celdas de medición aparecen como "N/A". El ratio de compresión declarado es 1,00x, es decir, no se documenta reducción efectiva de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el baseline denso se cita con 420,0 MB de VRAM pico.
- GPU recomendadas: no disponible; por tamaño (66,9 M de parámetros) el modelo denso cabría en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, en el rango de 420 MB de VRAM pico según el baseline declarado.
- Opciones de despliegue: la model card usa PyTorch y huggingface_hub; los tags indican compatibilidad con text-embeddings-inference y endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (marcados como N/A en la tabla de la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt | 66.955.779 (antes de compresión) | No disponible | Sin métricas publicadas (N/A) | MIT | Repositorio de 0,0 GB, pesos no verificables |
| distilbert/distilbert-base-uncased | 66.955.779 | 512 tokens | Baseline GLUE ~82,00% accuracy / ~0,8190 F1 según la model card | Apache 2.0 | Ampliamente disponible en Hugging Face |
| DistilBERT afinado en GLUE (referencia de la model card) | 66.955.779 | 512 tokens | Métricas GLUE estándar | Apache 2.0 | Disponible en Hugging Face |

La comparativa se limita al modelo base y al baseline declarado por el propio autor; no se han encontrado en la información disponible otros modelos comparables de compresión SVD con atención lineal.

## Limitaciones y advertencias

- La model card no publica métricas numéricas: accuracy, F1, parámetros tras compresión, VRAM y throughput aparecen como N/A, por lo que no hay evidencia cuantitativa de que la factorización preserve el rendimiento.
- El ratio de compresión declarado es 1,00x, lo que sugiere que no se ha demostrado reducción de tamaño.
- El repositorio ocupa 0,0 GB y tiene 2 descargas y 0 likes: los pesos pueden no estar disponibles o no ser verificables.
- El script de quickstart carga un archivo weights.pt mediante torch.load, no un checkpoint estándar de transformers; no se documenta compatibilidad directa con AutoModel.from_pretrained.
- El modelo solo soporta inglés y está orientado a clasificación de texto, no a generación.
- La ventana de contexto no se especifica en la model card; el modelo base DistilBERT admite 512 tokens.
- La licencia MIT permite uso comercial, pero la ausencia de pesos verificables y de métricas hace desaconsejable su uso en producción.
- El autor declara validación "PASS" sin detallar el procedimiento ni el conjunto de validación.
- El dataset declarado es GLUE, mientras que el nombre del repositorio menciona agnews; no se aclara la relación entre ambos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-slicegpt
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
- Cita declarada (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (sin enlace disponible)
