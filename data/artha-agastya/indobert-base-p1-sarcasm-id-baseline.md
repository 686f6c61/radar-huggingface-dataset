# artha-agastya/indobert-base-p1-sarcasm-id-baseline

## Resumen

IndoBERT Base P1 Sarcasm ID Baseline es un modelo de clasificación de texto en indonesio para la detección binaria de sarcasmo, desarrollado por el usuario artha-agastya. Se obtiene mediante ajuste fino (fine-tuning) de `indobenchmark/indobert-base-p1`, un transformer BERT de 124.442.882 parámetros, al que se añade una cabeza de clasificación de dos etiquetas (`not_sarcastic` y `sarcastic`) inicializada desde cero.

El modelo se entrenó sobre el split original desequilibrado `twitter_train.jsonl` (1.878 filas) sin aumento sintético de datos, con una receta de lr=2e-5, batch_size=16, 12 épocas y semilla 42, seleccionando el mejor checkpoint en la validación (268 filas) en la época 5 antes de que el sobreajuste se agravara. Está pensado como referencia (baseline) para experimentos de detección de sarcasmo y, sobre todo, para estudiar el desplazamiento de dominio (domain shift) entre Twitter y Reddit en indonesio.

Su relevancia radica en que documenta explícitamente la degradación al cruzar de dominio: obtiene F1 de sarcasmo de 0,7097 en Twitter pero solo 0,2765 en Reddit, lo que lo convierte en una línea base útil para investigadores que diseñan estrategias de adaptación de dominio o clasificación de ironía en redes sociales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndoBERT Base P1, transformer encoder) con cabeza de clasificación de secuencia |
| Parametros totales | 124.442.882 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (la inferencia de ejemplo trunca a 128 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,5 GB) |

## Arquitectura y entrenamiento

Es un encoder BERT estándar de 124.442.882 parámetros basado en `indobenchmark/indobert-base-p1`, con una cabeza de clasificación de secuencia para dos clases (`not_sarcastic`, `sarcastic`). La cabeza se inicializó desde cero.

El ajuste fino usó el dataset `w11wo/twitter_indonesia_sarcastic`, concretamente el split de entrenamiento original desequilibrado (`twitter_train.jsonl`, 1.878 filas), sin aumento sintético. La receta de entrenamiento es lr=2e-5, batch_size=16, 12 épocas y semilla 42. La validación se realizó sobre `twitter_val.jsonl` (268 filas), con selección del mejor checkpoint en la época 5, cuando el sobreajuste empezó a intensificarse en épocas posteriores. El repositorio incluye un `repro_manifest.json` con hashes SHA-256 de los splits y de la configuración de entrenamiento.

Según la model card, se probó una variante con aumento de datos mediante `gpt-4o` (`balanced_gpt4o`) que quedó bloqueada por cuota (`HTTP 429: You have no credits remaining`) y fue excluida de los pesos publicados; la variante `balanced_groq` (2.816 filas) se publica en otro repositorio.

## Capacidades

- Clasificación binaria de texto en indonesio para detectar sarcasmo (etiquetas `not_sarcastic` y `sarcastic`).
- Uso directo con `pipeline("text-classification")` de transformers, devolviendo puntuaciones por etiqueta.
- Compatible con text-embeddings-inference y endpoints estándar del Hub.
- Evaluable con umbrales ajustables y calibración post-hoc (permite extraer probabilidades softmax de la cabeza).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- Capacidad multilingüe: no disponible; únicamente indonesio.
- Sin capacidades especiales (no hay modo thinking, visión ni audio).

## Casos de uso

- Investigación en detección de sarcasmo: línea base reproducible para comparar métodos de ajuste fino en indonesio sobre el dataset `w11wo/twitter_indonesia_sarcastic` (1.878 filas de entrenamiento).
- Estudio de domain shift Twitter-Reddit: servicio de evaluación para cuantificar la caída de rendimiento al aplicar un clasificador de Twitter a comentarios de Reddit (F1 de 0,2765 frente a 0,7097).
- Filtrado previo de datasets: eliminar automáticamente tuits sarcásticos de corpus de entrenamiento destinados a análisis de sentimiento o modelos de lenguaje, reduciendo ruido de etiquetas.
- Análisis de opinión en redes sociales: como primera etapa de un pipeline de sentimiento para detectar polaridad invertida en mensajes irónicos, con revisión humana posterior.
- Señal auxiliar en moderación de contenido sensible: detectar tono irónico en comentarios indonesios como entrada de un clasificador de abuso, siempre con umbral calibrado y supervisión.
- Extracción de conjuntos de validación: generar candidatos a etiquetar manualmente a partir de probabilidades de `sarcastic`, priorizando casos de alta confianza para anotación.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Escenario | Dominio | Filas de entrenamiento | Sarcasm F1 | Macro F1 | Sarcasm Precision | Sarcasm Recall | ROC-AUC |
|---|---|---:|---:|---:|---:|---:|---:|
| baseline | Twitter | 1.878 | 0,7097 | 0,8114 | 0,7719 | 0,6567 | 0,8894 |
| baseline | Reddit | 1.878 | 0,2765 | 0,5428 | 0,3446 | 0,2309 | 0,5698 |
| balanced_groq | Twitter | 2.816 | 0,7273 | 0,8116 | 0,6626 | 0,8060 | 0,9313 |
| balanced_groq | Reddit | 2.816 | 0,3186 | 0,4352 | 0,2326 | 0,5057 | 0,4965 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los valores de la tabla corresponden a las métricas de evaluación de la tarea de sarcasmo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB de pesos más activaciones para secuencias de hasta 128 tokens; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPUs recomendadas: no requiere GPU dedicada; con CPU es viable para lotes pequeños. Para lotes grandes, cualquier GPU consumer (RTX 3060, RTX 4090) ofrece margen de sobra.
- Cabe en GPU de consumo: sí, ampliamente, dado su tamaño de 124 millones de parámetros.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints del Hub; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión manual. vLLM también admitiría el modelo tras conversión a formato soportado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Dominio | Rendimiento observado |
|---|---|---|---|---|---|
| indobert-base-p1-sarcasm-id-baseline (este) | 124,4 M | No disponible (truncado a 128 tokens en ejemplos) | Apache 2.0 | Twitter (1.878 filas) | Sarcasm F1 0,7097 en Twitter; 0,2765 en Reddit |
| indobert-base-p1-sarcasm-id-balanced-groq | 124,4 M | No disponible | Apache 2.0 | Twitter (2.816 filas con aumento) | Sarcasm F1 0,7273 en Twitter; 0,3186 en Reddit |
| indobenchmark/indobert-base-p1 (base) | 124,4 M | No disponible | Apache 2.0 | Preentrenamiento en indonesio | No disponible |
| Otros modelos específicos de sarcasmo en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Desplazamiento de dominio severo: entrenado en Twitter, el rendimiento cae a F1 de 0,2765 y ROC-AUC de 0,5698 en Reddit; no es fiable fuera del estilo de Twitter.
- Dataset de entrenamiento pequeño e imbalanced (1.878 filas), sin aumento sintético, lo que limita la generalización.
- Riesgo de sesgo de plantillas sintéticas y sociolectos urbanos en los datos de origen, con potencial de falsos positivos o de ignorar registros formales o regionales.
- Probabilidades softmax potencialmente descalibradas: la model card recomienda ajustar umbrales con un conjunto de validación del mismo dominio o aplicar temperature scaling.
- Licencia Apache 2.0 permite uso comercial, pero la model card indica que el uso previsto es investigación y evaluación de domain shift, no moderación automatizada ni decisiones de alto riesgo sin revisión humana.
- Alcance de idioma limitado a indonesio.
- No se han publicado resultados de benchmarks generales, ni datos de latencia o throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artha-agastya/indobert-base-p1-sarcasm-id-baseline
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Dataset de entrenamiento: https://huggingface.co/datasets/w11wo/twitter_indonesia_sarcastic
- Dataset de evaluación cross-domain: https://huggingface.co/datasets/w11wo/reddit_indonesia_sarcastic
- Variante con aumento de datos: https://huggingface.co/artha-agastya/indobert-base-p1-sarcasm-id-balanced-groq (referenciado en la model card)
- Reproducibility manifest: `repro_manifest.json` en el repositorio del modelo (sin URL directa en la información disponible)
