# miangher/bert-mini-mrpc-en

## Resumen

`miangher/bert-mini-mrpc-en` es un clasificador binario de paráfrasis en inglés obtenido al ajustar el modelo BERT-Mini de Google (`google/bert_uncased_L-4_H-256_A-4`, 4 capas, dimensión oculta 256, 11.171.074 parámetros) sobre el corpus Microsoft Research Paraphrase Corpus (MRPC) de GLUE. El modelo recibe un par de oraciones en inglés y devuelve una etiqueta: `0 · distintas` o `1 · parafrasis`.

Se trata de un proyecto de práctica asociado a los capítulos 3 y 4 del LLM Course de Hugging Face, publicado por el usuario `miangher`. Su relevancia es acotada: sirve como referencia ligera y reproducible para tareas de detección de paráfrasis y similitud semántica de pares cortos, no como un modelo de propósito general. Con 11 millones de parámetros, el modelo se ejecuta íntegramente en CPU y ocupa unos pocos megabytes en disco.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información adicional sobre el proceso de publicación ni sobre evaluación en el conjunto de test oficial de GLUE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, uncased) con cabeza de clasificación binaria |
| Parametros totales | 11.171.074 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento y en el ejemplo de la model card) |
| Tipos de cuantizacion | No disponible (el autor solo menciona FP32 y BF16 en la evaluación) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible en los metadatos del Hub; la model card indica que el modelo base se distribuye bajo Apache 2.0 |
| Formato de pesos | safetensors (también compatible con PyTorch vía `transformers`) |

## Arquitectura y entrenamiento

El modelo es un BERT-Mini de Google con 4 capas de encoder, dimensión oculta de 256 y atención multi-cabeza estándar, al que se añadió una cabeza de clasificación binaria para el par de oraciones. El ajuste se realizó sobre los 3.668 pares de entrenamiento de MRPC (GLUE) y se validó sobre los 408 pares de validación del mismo corpus.

El entrenamiento se ejecutó con Transformers 4.57.6 y PyTorch 2.13.0 sobre una NVIDIA GeForce RTX 4090, usando el `Trainer` de Hugging Face con AdamW, tasa de aprendizaje inicial de 0,00006 con decaimiento lineal, 4 épocas, tamaño de lote 32, longitud máxima de 128 tokens, weight decay de 0,01, calentamiento del 8 % y semilla 42. No se menciona uso de RLHF, DPO ni destilación adicional; el ajuste es supervisado estándar sobre etiquetas binarias de paráfrasis.

La innovación técnica es mínima: se trata de un fine-tuning convencional de un modelo preentrenado pequeño. La model card documenta que la precisión numérica afecta a decisiones cercanas al umbral (la evaluación en FP32 obtuvo 324 aciertos frente a 323 en BF16 y en precisión mixta), lo que es relevante para reproducibilidad.

## Capacidades

- Clasificación binaria de pares de oraciones en inglés: paráfrasis (`1`) frente a no paráfrasis (`0`).
- Detección de similitud semántica en pares cortos, con énfasis en el corpus MRPC (noticias y frases breves).
- Salida de logits y puntuaciones softmax por clase, utilizables como score de similitud tras calibración.
- Ejecución en CPU sin requisitos de GPU, gracias a su tamaño reducido.
- Integración con la librería `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no, solo inglés (`en`).

## Casos de uso

- Deduplicación de preguntas frecuentes: dado un par de preguntas de un corpus de soporte en inglés, el modelo indica si son equivalentes semánticamente; útil para fusionar entradas duplicadas antes de indexarlas. Apropiado por su bajo coste y su entrenamiento específico en pares.
- Filtrado de pares en minería de datos: en pipelines de construcción de datasets de pares de oraciones, el modelo descarta pares no paráfrasis antes de pasarlos a un modelo mayor. Su tamaño permite procesar millones de pares en CPU.
- Evaluación de reformulaciones en sistemas de generación: tras generar una paráfrasis de una frase, se comprueba si conserva el significado original comparándola con la fuente. Apropiado porque el modelo está entrenado exactamente en esa tarea.
- Detección de contenido casi duplicado en foros o comentarios: agrupar mensajes con texto muy similar para moderación o análisis de spam, usando el score de la clase `1` como umbral configurable.
- Componente en un pipeline de búsqueda semántica ligera: como re-ranker de pares candidatos en inglés cuando no se dispone de GPU y el volumen no justifica un cross-encoder grande.
- Práctica docente y reproducción de experimentos: el modelo sirve como ejemplo reproducible de fine-tuning de BERT-Mini sobre GLUE, con hiperparámetros y métricas documentados en la model card.
- Validación de traducciones o resúmenes en inglés: comparar la oración original con su reformulación para detectar pérdidas de significado, siempre que las frases sean cortas (≤128 tokens) y el dominio se parezca al de MRPC.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son sobre el conjunto de validación de MRPC (408 pares). No hay resultados en el test oficial de GLUE ni comparativas con otros modelos.

| Evaluación (mismos pesos) | Aciertos | Exactitud | F1 |
|---|---:|---:|---:|
| Trainer con precisión mixta en entrenamiento | 323 / 408 | 79,17 % | 0,8567 |
| Modelo exportado en CPU con FP32 | 324 / 408 | 79,41 % | 0,8581 |
| Modelo exportado en CPU con BF16 | 323 / 408 | — | — |
| Línea base (clase más frecuente) | — | 68,38 % | — |

La clase positiva para el F1 es `parafrasis`. La model card advierte explícitamente de que estas métricas corresponden a validación y no a la prueba oficial de GLUE.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en FP32 (11,17 M de parámetros × 4 bytes ≈ 45 MB de pesos, más activaciones y overhead). Cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo desde una GTX 1050 en adelante es suficiente. El autor usó una RTX 4090 solo para el entrenamiento.
- Cabe en GPU consumer: sí, en todas, incluidas integradas.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference (el Hub incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y en general cualquier runtime que cargue safetensors de BERT. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera inferencia en milisegundos por par en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay comparativas publicadas en la model card. Como referencia estructural, se pueden citar alternativas de la misma familia y tarea, aunque los datos de rendimiento de esta ficha no permiten comparación directa:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `miangher/bert-mini-mrpc-en` | 11,17 M | 128 tokens | Clasificación de paráfrasis (MRPC) | No disponible (base Apache 2.0) | Hugging Face Hub |
| `google/bert_uncased_L-4_H-256_A-4` (BERT-Mini) | ~11,2 M | 512 tokens (configuración original) | Modelo base preentrenado | Apache 2.0 | Hugging Face Hub |
| Cross-encoders tipo `cross-encoder/ms-marco-MiniLM-L-6-v2` | ~22,7 M | 512 tokens | Re-ranking / similitud semántica | Apache 2.0 | Hugging Face Hub |

La comparación de rendimiento entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado sobre MRPC (noticias en inglés), puede heredar sesgos del corpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede producir falsos positivos o negativos en pares con negaciones, cambios de cantidades o mucho solapamiento léxico, según advierte el autor.
- Limitación de contexto: 128 tokens por par; pares más largos se truncan.
- Limitación de idioma: solo inglés (`en`).
- Restricción de licencia: la licencia del modelo ajustado no está declarada en el Hub; el modelo base es Apache 2.0. Antes de uso comercial conviene verificar la licencia efectiva con el autor.
- Calibración: las puntuaciones softmax requieren calibración antes de interpretarse como probabilidades fiables en dominios distintos de MRPC.
- Precisión numérica: la evaluación en FP32, BF16 y precisión mixta da resultados ligeramente distintos (324 frente a 323 aciertos), lo que afecta a decisiones cercanas al umbral.
- No verifica la veracidad de las afirmaciones; solo estima similitud de significado.
- Métricas solo de validación: no hay resultados en el test oficial de GLUE, por lo que el rendimiento real en producción puede diferir.
- Sin soporte de tool calling, agentes ni otras capacidades propias de modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miangher/bert-mini-mrpc-en
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Paper de BERT-Mini (Turc et al., 2019): https://arxiv.org/abs/1908.08962
- Paper de MRPC (Dolan y Brockett, 2005): https://aclanthology.org/I05-5002/
- Dataset GLUE / MRPC: https://huggingface.co/datasets/nyu-mll/glue
- LLM Course de Hugging Face, capítulo 4: https://huggingface.co/learn/llm-course/chapter4/1
