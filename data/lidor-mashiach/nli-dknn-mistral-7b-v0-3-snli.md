# Lidor-Mashiach/NLI-DkNN-Mistral-7B-v0.3-SNLI

## Resumen

NLI-DkNN-Mistral-7B-v0.3-SNLI es un ajuste fino de Mistral-7B-v0.3 sobre el corpus SNLI (Stanford Natural Language Inference) para clasificación de relaciones de inferencia en tres clases: implicación (entailment), neutral y contradicción. Lo desarrolla Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, que analiza dónde falla internamente un modelo de NLI cuando una paráfrasis que preserva el significado invierte la predicción.

El modelo es una de las 21 celdas modelo-corpus del estudio y se publica para permitir la reproducción y extensión de sus mediciones. Se trata de un decoder transformer de 7.113.818.112 parámetros en precisión bfloat16, ajustado con un máximo de 256 tokens de secuencia y entrenado exclusivamente en inglés. No es un modelo generativo de propósito general: se usa como clasificador de secuencias (`AutoModelForSequenceClassification`) con tres etiquetas de salida.

Su relevancia es metodológica más que de producto: sirve como artefacto de investigación para estudiar robustez ante paráfrasis e interpretabilidad mediante la técnica Deep k-Nearest Neighbors (DkNN), y no está validado para uso en producción. El autor es explícito en que la alta precisión sobre SNLI no demuestra comprensión robusta, dado que los corpus de NLI contienen artefactos de anotación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Mistral-7B-v0.3) con cabeza de clasificación de secuencias de 3 clases |
| Parametros totales | 7.113.818.112 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256 tokens (max_seq_len usado en entrenamiento); longitud nativa del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el modelo se almacena en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: semilla 2134331396 (la última de las cinco semillas del estudio), entrenado con transformers 5.14.1, precisión almacenada bfloat16, dataset de entrenamiento stanfordnlp/snli (CC BY-SA 4.0), tamaño del repositorio 14,2 GB.

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-v0.3, un transformer decoder denso de 7.000 millones de parámetros descrito en Jiang et al. (2023), y le añade una cabeza de clasificación para tres etiquetas: 0 = entailment, 1 = neutral, 2 = contradiction. El entrenamiento se realizó con `attn_implementation = sdpa`, optimizador Adafactor, precisión mixta bf16 y `fp16 = auto`. Los hiperparámetros provienen de una búsqueda con Optuna que maximizaba la precisión de validación sobre un proxy muestreado de los splits de entrenamiento y validación; la ejecución final usó el split de entrenamiento completo.

Los ajustes concretos fueron: 2 épocas, batch size 4, 8 pasos de acumulación de gradiente, learning rate 1,53e-06, weight decay 0,01, warmup ratio 0,1337, label smoothing 0,1, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1 y max_seq_len 256. La model card no menciona RLHF, DPO ni ninguna fase de alineación adicional, ni detalla el número total de tokens de entrenamiento. Un detalle relevante de la metodología: el modelo base es un decoder sin plantilla de pares, por lo que el estudio alimentó premisa e hipótesis separadas por un salto de línea y sin tokens especiales. No se documentan innovaciones técnicas propias más allá del uso de DkNN como herramienta de análisis externa al modelo.

## Capacidades

- Clasificación de inferencia en lenguaje natural en tres clases (entailment, neutral, contradiction) para pares premisa-hipótesis en inglés.
- Entrada en formato texto plano: premisa, salto de línea, hipótesis, sin tokens especiales de plantilla.
- Salida mediante logits de tres clases con `id2label` para mapear a etiqueta legible.
- Soporte de procesamiento por lotes con padding a la derecha y token de pad configurado.
- Capacidad de análisis interpretativo mediante Deep k-Nearest Neighbors, aplicada externamente sobre las representaciones internas del modelo en el estudio original.
- No dispone de generación de texto libre, tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento: al ser un ajuste fino para clasificación de secuencias, su interfaz es de clasificación.

## Casos de uso

- Investigación en robustez ante paráfrasis: el modelo permite reproducir el diagnóstico del estudio sobre en qué capa o representación interna se produce un cambio de predicción cuando una paráfrasis semánticamente equivalente invierte la etiqueta de NLI.
- Evaluación de interpretabilidad con DkNN: sirve como sujeto de prueba para medir la consistencia local de las representaciones frente a vecinos cercanos en el espacio latente, comparando los resultados con las otras 20 celdas modelo-corpus del estudio.
- Línea base de NLI en inglés: con un 92,88 % de precisión en el split de test de SNLI, puede usarse como referencia cuantitativa en experimentos académicos que necesiten un clasificador de NLI de 7B parámetros entrenado con una receta reproducible.
- Estudio de artefactos de anotación: al estar entrenado solo con SNLI, es útil para analizar hasta qué punto la precisión se apoya en sesgos del corpus en lugar de en comprensión semántica real.
- Reproducción de semillas: al ser la semilla 2134331396 de las cinco del estudio, permite replicar la variabilidad entre semillas y comprobar la estabilidad de las conclusiones del paper.
- Análisis de calibración y confianza: los logits de tres clases permiten estudiar la distribución de probabilidades del modelo en pares ambiguos y contrastarla con anotaciones humanas de SNLI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub, `verified: false`):

| Tarea | Dataset | Split | Ejemplos | Metrica | Valor |
|---|---|---|---|---:|---:|
| Natural Language Inference | stanfordnlp/snli | test | 9.824 | Accuracy | 92,88 % |
| Natural Language Inference | stanfordnlp/snli | validation | 9.842 | Accuracy | 93,57 % |

Etiquetas: 0 = entailment, 1 = neutral, 2 = contradiction. El autor indica que estas cifras corresponden a la semilla 2134331396 y que el estudio reporta resultados agregados sobre las cinco semillas. No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 14,2 GB solo para pesos, más overhead de activaciones y tokenizador; con secuencias de 256 tokens el pico adicional es moderado.
- GPU recomendadas para bfloat16: A100 40/80 GB, H100, L40S o cualquier GPU con al menos 16-24 GB de VRAM.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16 o fp16; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) requeriría cuantización, opción no documentada por el autor.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` es la vía documentada; el Hub etiqueta el modelo como compatible con text-embeddings-inference y endpoints. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser una tarea de clasificación con secuencias de 256 tokens, el coste por ejemplo es una única pasada forward del modelo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos de NLI, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural, se puede comparar con el propio modelo base:

| Modelo | Parametros | Contexto de entrenamiento | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NLI-DkNN-Mistral-7B-v0.3-SNLI | 7,11 B | 256 tokens | Clasificacion NLI (3 clases) | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 | 7,11 B | No disponible en la informacion proporcionada | Generacion de texto | Apache 2.0 | Hugging Face |

No se conocen en la información disponible otros modelos comparables de la misma categoría (ajustes finos de NLI sobre Mistral-7B) con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo inglés: el modelo lee únicamente inglés y fue entrenado solo con SNLI.
- Sesgos del corpus: los corpus de NLI contienen artefactos de anotación; una precisión alta en SNLI no demuestra comprensión robusta, según advierte el propio autor.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de predicciones incorrectas por dependencia de patrones superficiales del dataset.
- Ventana de contexto limitada a 256 tokens en entrenamiento: pares más largos se truncan.
- Es el modelo de una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, no en esta por separado.
- No validado para uso en producción; su finalidad es la investigación en robustez e interpretabilidad de NLI.
- Requiere formato de entrada específico: premisa, salto de línea, hipótesis, sin tokens especiales; usar una plantilla de pares distinta puede degradar el rendimiento.
- Para lotes hay que fijar `padding_side = "right"` y asegurar un token de pad configurado.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0 (licencia del modelo base), pero el corpus SNLI es CC BY-SA 4.0, lo que puede condicionar la redistribución de datos derivados.
- El paper asociado aún no tiene conferencia o revista ni enlace de publicación definitivos; la cita debe hacerse mediante el BibTeX provisional del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-Mistral-7B-v0.3-SNLI
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Repositorio de código del estudio: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (enlace de publicación pendiente de actualización)
