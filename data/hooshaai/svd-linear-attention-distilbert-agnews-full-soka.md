# Hooshaai/svd-linear-attention-distilbert-agnews-full-soka

## Resumen

`Hooshaai/svd-linear-attention-distilbert-agnews-full-soka` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por Hooshaai. El modelo aplica una etapa de compresión post-entrenamiento denominada "soka" junto con una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención lineal (Q, K, V, O), según la model card del autor.

La ficha del repositorio indica que el modelo está orientado a tareas de clasificación de texto en inglés y que se ha evaluado sobre GLUE. El autor declara que la factorización utiliza una asignación simétrica de valores singulares (raíz cuadrada de sigma) para mantener estabilidad numérica en FP16 sin perder rango de representación.

El interés de este modelo es metodológico más que de rendimiento: documenta una técnica de compresión estructurada sobre un transformer pequeño (66,9 M de parámetros) y publica el checkpoint resultante. No obstante, la model card no aporta métricas numéricas de precisión ni de F1 tras la compresión, y el repositorio registra un tamaño de 0,0 GB, lo que impide verificar la disponibilidad real de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, 12 cabezas, dimensión oculta 768) con factorización SVD de proyecciones de atención |
| Parametros totales | 66.955.779 (antes de la compresión; después: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (DistilBERT base usa 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `hf_hub_download`); no se indica formato safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas, 12 cabezas de atención y 768 dimensiones ocultas, con 66.955.779 parámetros en su versión densa. Sobre ese backbone, el autor aplica una etapa de compresión post-entrenamiento llamada "soka" y factoriza las proyecciones de atención (Q, K, V, O) mediante SVD, con un rango de descomposición adaptativo. La asignación de valores singulares se hace de forma simétrica mediante la raíz cuadrada de sigma para preservar la estabilidad numérica en FP16.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO. La model card cita GLUE como dataset de referencia y declara métricas de accuracy y F1, pero no documenta el procedimiento de evaluación ni los hiperparámetros de la factorización. El nombre del repositorio incluye "agnews", lo que sugiere evaluación o ajuste sobre AG News, aunque la model card no lo detalla.

## Capacidades

- Clasificación de texto en inglés (pipeline `text-classification`).
- Extracción de representaciones mediante el encoder DistilBERT subyacente.
- Factorización SVD de proyecciones de atención como técnica de compresión estructurada.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento explícito ni capacidades multimodales (visión, audio).
- Capacidad multilingüe no disponible: el modelo declara únicamente inglés.

## Casos de uso

- Clasificación de titulares y noticias por categoría (AG News): el modelo tiene una cabeza de clasificación de secuencias y un backbone DistilBERT de 6 capas, adecuado para etiquetar textos cortos en inglés con bajo coste computacional.
- Análisis de sentimiento en reseñas: al ser un modelo de clasificación de texto ajustable, puede usarse para tareas de polaridad si se dispone de una cabeza entrenada; la model card no confirma el conjunto de etiquetas.
- Filtrado de contenido en pipelines de datos: su tamaño reducido (66,9 M de parámetros) permite ejecutarlo en CPU o GPU de gama baja para clasificar grandes volúmenes de documentos antes de procesarlos con modelos mayores.
- Enrutamiento de consultas en sistemas de atención al cliente: clasificar la intención de un mensaje entrante en inglés para dirigirlo al departamento correspondiente.
- Investigación en compresión de modelos: el checkpoint sirve como referencia reproducible para estudiar el efecto de la factorización SVD y la técnica "soka" sobre un transformer pequeño.
- Evaluación de estabilidad numérica en FP16: el autor destaca la asignación simétrica de valores singulares para FP16, por lo que el modelo puede emplearse como caso de estudio en experimentos de cuantización y precisión reducida.
- Moderación de comentarios en foros en inglés: clasificación binaria o multiclase de mensajes con latencia baja gracias al tamaño del modelo.

## Benchmarks y rendimiento

La model card incluye una tabla con valores marcados como "N/A" en la mayoría de las métricas. Los únicos datos numéricos explícitos son los del baseline denso:

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00 % | Validado (PASS) |
| F1 Score | N/A | ~0,8190 | Representación preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1,00x | 1,00x | Reducción estructurada |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Memoria minimizada |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks con valores numéricos verificables en la información disponible. Los valores de accuracy y F1 del modelo comprimido figuran como "N/A", por lo que no es posible confirmar que la compresión preserve el rendimiento del baseline.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso declara 420,0 MB de VRAM pico; el valor tras la compresión figura como "N/A".
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo (66,9 M de parámetros), es plausible su ejecución en GPU consumer, pero el autor no lo confirma.
- Cabe en GPU consumer: no confirmado explícitamente; el tamaño del backbone lo hace viable en tarjetas de gama baja, pero no hay dato oficial.
- Opciones de despliegue: el tag del repositorio incluye `text-embeddings-inference` y `endpoints_compatible`; la carga se documenta con `transformers` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la model card indica "N/A tok/s").

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-agnews-full-soka | 66,9 M (antes de compresión) | No disponible | Clasificación de texto (en) | MIT | Repositorio HF con tamaño 0,0 GB |
| distilbert/distilbert-base-uncased | 66,9 M | 512 tokens | Encoder base, ajustable a clasificación | Apache 2.0 | Ampliamente disponible en HF |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Encoder base, ajustable a clasificación | Apache 2.0 | Ampliamente disponible en HF |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22,7 M | 512 tokens | Clasificación / reranking | Apache 2.0 | Disponible en HF |

La comparativa se basa en el modelo base y en alternativas de la misma familia; no hay datos de rendimiento del modelo comprimido que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no publica accuracy ni F1 del modelo comprimido (ambos "N/A"), por lo que no hay evidencia numérica de que la factorización SVD preserve el rendimiento.
- El ratio de compresión declarado es 1,00x, lo que sugiere que la reducción de parámetros no se ha materializado o no se ha medido; el número de parámetros después de la compresión figura como "N/A".
- El tamaño del repositorio es de 0,0 GB, lo que plantea dudas sobre la disponibilidad efectiva de los pesos `weights.pt`.
- El modelo solo declara inglés; no hay soporte multilingüe documentado.
- No se documenta el conjunto de etiquetas ni la tarea exacta de clasificación, pese a que el nombre del repositorio menciona "agnews".
- La cita asociada es un preprint de 2026 sin referencia verificable en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que debe respetarse.
- Riesgo de alucinación no aplica directamente a una tarea de clasificación, pero la ausencia de métricas impide estimar la fiabilidad en producción.
- La model card incluye una insignia "Verification: PASS" sin detallar el procedimiento de verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-agnews-full-soka
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Licencia MIT: https://opensource.org/licenses/MIT
- Dataset GLUE: https://huggingface.co/datasets/glue
