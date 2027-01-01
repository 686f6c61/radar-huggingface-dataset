# agentlans/GIST-small-atlantic-vs-commoncrawl

## Resumen

GIST-small-atlantic-vs-commoncrawl es un modelo de clasificación de secuencias basado en la arquitectura BERT (`BertForSequenceClassification`) y afinado por el usuario agentlans a partir del checkpoint de embeddings avsolatorio/GIST-small-Embedding-v0. Su tarea es binaria: predecir si un texto corto en inglés procede de un corpus de alta calidad (Atlantic, de commoncrawl/atlantic-cc-v1.0) o de una muestra de Common Crawl de menor calidad (agentlans/common-crawl-sample).

El modelo cuenta con aproximadamente 33,36 millones de parámetros y un vocabulario de 30.522 tokens, lo que lo sitúa en la categoría de modelos encoder pequeños, adecuados para filtrar y clasificar grandes volúmenes de texto con coste computacional bajo. La salida son dos etiquetas: 0 = atlantic y 1 = commoncrawl.

Es relevante para pipelines de curación de datos de entrenamiento, donde la detección automática de contenido de calidad frente a ruido web es una etapa habitual. El propio autor advierte en la model card que el modelo se publica con fines de referencia y reproducibilidad, no para uso autónomo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (`BertForSequenceClassification`) |
| Parámetros totales | 33.360.770 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Número de etiquetas | 2 (0 = atlantic, 1 = commoncrawl) |
| Vocabulario | 30.522 tokens |
| Pipeline | text-classification (single_label_classification) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT con cabeza de clasificación de secuencias, inicializado desde avsolatorio/GIST-small-Embedding-v0 y afinado sobre el dataset agentlans/atlantic-vs-commoncrawl. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de las dos fuentes citadas (atlantic-cc-v1.0 y common-crawl-sample). No se menciona el uso de RLHF ni DPO, algo esperable en un modelo encoder de clasificación.

El ajuste fino se realizó durante 3 épocas con tasa de aprendizaje 5e-05, batch de entrenamiento y evaluación de 8, optimizador AdamW fused, precisión mixta BF16, scheduler lineal sin warmup, weight decay 0,0, clip de norma de gradiente 1,0, una sola GPU y semilla 42. El entrenamiento consumió 7,7652e+15 FLOPs, con una duración total de 1098,654 segundos a 429,184 muestras por segundo en entrenamiento y 1661,958 muestras por segundo en evaluación. El historial de logs registra 19.647 pasos por época (39.000 pasos totales aproximadamente), con la pérdida de entrenamiento descendiendo desde 0,6279 en el paso 500 hasta valores en torno a 0,52-0,56 en los pasos finales.

## Capacidades

- Clasificación binaria de texto corto en inglés: distingue contenido de Atlantic frente a contenido de Common Crawl.
- Salida con dos etiquetas explícitas: `atlantic` (ID 0) y `commoncrawl` (ID 1).
- Procesamiento de secuencias cortas mediante tokenizador BERT con vocabulario de 30.522 tokens.
- Inferencia rápida y de bajo coste, adecuada para filtrar grandes volúmenes de documentos.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multimodalidad.
- Soporte multilingüe limitado al inglés declarado en los metadatos.

## Casos de uso

- Curación de datasets de entrenamiento: el modelo se emplea para puntuar fragmentos de texto web y separar muestras de mayor calidad (Atlantic) de muestras de Common Crawl; es adecuado por su bajo coste y su velocidad de evaluación (1661,958 muestras/s en la fase de evaluación).
- Filtrado previo en pipelines de preentrenamiento: aplicar el clasificador como primera etapa para descartar documentos de baja calidad antes de pasarlos a modelos de mayor tamaño.
- Investigación sobre calidad de datos: analizar la distribución de fuentes en un corpus mixto y cuantificar la proporción de contenido Atlantic frente a Common Crawl.
- Reproducibilidad de experimentos: el modelo sirve como referencia para replicar la configuración de ajuste fino (LR 5e-05, 3 épocas, BF16) en otros clasificadores de dos clases.
- Evaluación comparativa de checkpoints: usar como línea base frente a otros modelos afinados con la misma tarea y dataset.
- Clasificación de muestras en entornos con recursos limitados: con 33,36 millones de parámetros puede ejecutarse en CPU o en GPU de gama baja para tareas de etiquetado por lotes.

## Benchmarks y rendimiento

Los datos de benchmark declarados por el autor en el model-index son los siguientes:

| Métrica | Valor | Verificado |
|---|---|---|
| Evaluation F1 | N/A | No |
| Evaluation Loss | 0,5616 | No |

Resultados adicionales de la fase de entrenamiento declarados en la model card:

| Métrica | Valor |
|---|---|
| Train Loss | 0,5057 |
| Validation Loss | 0,5616 |
| Validation F1 Score | N/A |
| Total FLOPs | 7,7652e+15 |
| Training Runtime | 1098,654 s |
| Train Samples per Second | 429,184 |
| Evaluation Runtime | 23,6432 s |
| Eval Samples per Second | 1661,958 |

No se han publicado resultados de benchmarks en la información disponible más allá de los valores anteriores; no hay comparación con MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 33,36 millones de parámetros en safetensors (repo de 0,1 GB), la huella de memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 4090, RTX 3090 o GPUs de gama media.
- Cabe en GPU consumer: sí, por el tamaño reducido del checkpoint.
- Opciones de despliegue: Hugging Face Transformers (`AutoTokenizer` y `AutoModelForSequenceClassification`), según el código de ejemplo de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en entrenamiento se registraron 429,184 muestras/s y en evaluación 1661,958 muestras/s sobre una GPU no especificada; no hay datos de latencia por muestra en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GIST-small-atlantic-vs-commoncrawl | 33.360.770 | no disponible | Validation Loss 0,5616; F1 N/A | MIT | Hugging Face |
| avsolatorio/GIST-small-Embedding-v0 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros clasificadores BERT-small afinados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada para comparar con alternativas concretas de la misma tarea; los datos del modelo base y de posibles competidores no están recogidos en la ficha.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo se proporciona para referencia y reproducibilidad, no para uso autónomo en producción.
- El Validation F1 Score figura como N/A, por lo que no hay una métrica de calidad clasificatoria publicada y verificada.
- El modelo solo soporta inglés; no debe aplicarse a textos en otros idiomas.
- La tarea es binaria y específica del contraste entre los dos datasets citados; no generaliza a otros criterios de calidad sin reentrenamiento.
- Existe riesgo de alucinación en el sentido de clasificaciones erróneas fuera de la distribución de entrenamiento; no se han publicado análisis de sesgos.
- La licencia MIT permite uso comercial, pero el autor desaconseja el uso productivo del checkpoints tal cual.
- No se dispone de información sobre la longitud máxima de secuencia soportada en la documentación revisada.

## Enlaces

- Hugging Face: https://huggingface.co/agentlans/GIST-small-atlantic-vs-commoncrawl
- Modelo base: https://huggingface.co/avsolatorio/GIST-small-Embedding-v0
- Dataset de alta calidad: https://huggingface.co/datasets/commoncrawl/atlantic-cc-v1.0
- Dataset de baja calidad: https://huggingface.co/datasets/agentlans/common-crawl-sample
- Informe de test: enlace relativo `report.md` dentro del repositorio del modelo
