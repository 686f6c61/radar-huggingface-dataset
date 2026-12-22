# Lidor-Mashiach/NLI-DkNN-Qwen3-8B-Base-MNLI

## Resumen

NLI-DkNN-Qwen3-8B-Base-MNLI es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) en tres clases (entailment, neutral, contradiction), obtenido mediante ajuste fino de Qwen3-8B-Base sobre el corpus MNLI (nyu-mll/multi_nli). Lo publica Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, que analiza dónde falla internamente un modelo cuando una paráfrasis que preserva el significado invierte su predicción.

El modelo tiene 7.568.417.792 parámetros almacenados en bfloat16 (repo de 15,1 GB) y se distribuye como un checkpoint de `AutoModelForSequenceClassification` con tres etiquetas. Es una de las 21 celdas modelo-corpus del estudio y corresponde a la semilla 2134331396, la última de las cinco semillas evaluadas.

Su relevancia es metodológica más que de producto: sirve para reproducir y extender las mediciones de robustez e interpretabilidad del estudio, y declara explícitamente que no está validado para uso en producción. Solo procesa inglés y se entrenó únicamente con MNLI, con una longitud máxima de secuencia de 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3-8B-Base) con cabeza de clasificación de secuencia de 3 clases |
| Parametros totales | 7.568.417.792 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer decoder de 8B parámetros descrito en Yang et al. (2025), y le añade una cabeza de clasificación para tres etiquetas: 0 = entailment, 1 = neutral, 2 = contradiction. El ajuste fino se realizó con `transformers` 5.14.1 sobre el split de entrenamiento completo de MNLI, con implementación de atención SDPA y precisión mixta bf16.

Los hiperparámetros provienen de una búsqueda Optuna que maximizó la exactitud de validación sobre una muestra proxy de los splits de entrenamiento y validación. La ejecución final usó: 2 épocas, batch size 4, 4 pasos de acumulación de gradiente, learning rate 1,002e-05, weight decay 0,1, warmup ratio 0,0362, label smoothing 0,1, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1, max_seq_len 256, optimizador Adafactor y semilla 2134331396. El autor indica que este decoder no emplea plantilla de pares: la entrada se construye concatenando premisa, un salto de línea y hipótesis, sin tokens especiales.

## Capacidades

- Clasificación de pares premisa-hipótesis en tres clases: entailment, neutral y contradiction.
- Clasificación por lotes con padding a la derecha (requiere token de pad configurado).
- Entrada en inglés exclusivamente, con truncado a 256 tokens.
- Integración con `transformers` mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- Compatible con text-embeddings-inference y endpoints según los tags del Hub.
- No dispone de generación de texto, tool calling, modo de razonamiento ni capacidades multimodales: es un clasificador de secuencia.
- Sirve como objeto de análisis de interpretabilidad mediante la técnica Deep k-Nearest Neighbors descrita en el estudio.

## Casos de uso

- Reproducción del estudio de interpretabilidad: cargar el checkpoint con la semilla 2134331396 y aplicar el método DkNN del repositorio GitHub para localizar en qué capa o vecindad se produce la inconsistencia semántica ante paráfrasis.
- Evaluación de robustez ante paráfrasis: generar variantes de la hipótesis que preserven el significado y medir la tasa de inversión de etiqueta respecto a la premisa original, comparando con las otras cuatro semillas del estudio.
- Línea base de NLI en inglés: obtener una referencia de 91,32% de exactitud en MNLI mismatched para comparar arquitecturas o métodos de ajuste en experimentos académicos.
- Análisis de artefactos de anotación: usar el modelo para estudiar hasta qué punto la exactitud en MNLI refleja comprensión real frente a sesgos del corpus, tal como plantea la model card.
- Extracción de representaciones para vecindad kNN: aprovechar el encoder Qwen3-8B ajustado para construir índices de vecinos y estudiar la coherencia semántica de las representaciones internas.
- Docencia e investigación en PLN: ejemplo reproducible de ajuste fino de un decoder de 8B como clasificador de secuencia con Adafactor y bf16 en un corpus estándar.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub):

| Split | Conjunto leído | Ejemplos | Exactitud |
|---|---|---:|---:|
| Validación | matched development set | 9.815 | 91,41% |
| Test | mismatched development set | 9.832 | 91,32% |

El valor de 0,9132 en `validation_mismatched` es el único registrado en el model-index. El autor señala que MNLI no tiene conjunto de test etiquetado público y que el estudio reporta resultados sobre las cinco semillas, no solo sobre esta.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 15-16 GB solo para pesos, más activaciones; el repo ocupa 15,1 GB.
- En cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 5-6 GB (estimación por tamaño, no publicada por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o A10G para bfloat16; RTX 4090 (24 GB) cabe en bfloat16 con margen ajustado para secuencias de 256 tokens.
- GPU de consumo: posible en RTX 3090/4090 en bfloat16 o en GPUs de 8-12 GB con cuantización de 8 o 4 bits.
- Despliegue: `transformers` (probado con 5.14.1), text-embeddings-inference y endpoints compatibles según los tags; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MNLI mismatched | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-Qwen3-8B-Base-MNLI | 7,57B | 256 tokens | 91,32% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8B | No disponible en esta ficha | No aplica (modelo base sin cabeza NLI) | Apache 2.0 | Hugging Face |
| Otros clasificadores NLI del mismo estudio (20 celdas adicionales) | No disponible | No disponible | No disponible | Apache 2.0 según la colección | Colección de Hugging Face de Lidor-Mashiach |

No se dispone en la información proporcionada de resultados de modelos NLI de terceros (por ejemplo, DeBERTa ajustado en MNLI) para una comparación numérica rigurosa.

## Limitaciones y advertencias

- Solo inglés; no se ha entrenado ni evaluado en otros idiomas.
- Ventana de 256 tokens: premisas o hipótesis más largas se truncan, lo que puede alterar la etiqueta.
- Entrenado únicamente con MNLI, corpus con artefactos de anotación; una exactitud alta no demuestra comprensión robusta, que es precisamente lo que el estudio mide.
- Es el checkpoint de una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas.
- No validado para uso en producción, según la propia model card.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas sistemáticas ante paráfrasis y de sensibilidad a la formulación de la hipótesis.
- Sin plantilla de pares: la entrada debe ser premisa + salto de línea + hipótesis sin tokens especiales; usar otra plantilla puede degradar el rendimiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor solicita citar el paper y el repositorio; estas son peticiones, no términos de licencia.
- El paper aún no tiene conferencia o revista asignada ni enlace de publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-Qwen3-8B-Base-MNLI
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de código y resultados: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección con todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Dataset MNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
