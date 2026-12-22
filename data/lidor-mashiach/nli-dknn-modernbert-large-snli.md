# Lidor-Mashiach/NLI-DkNN-ModernBERT-large-SNLI

## Resumen
NLI-DkNN-ModernBERT-large-SNLI es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) en tres clases (entailment, neutral, contradiction), desarrollado por Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (Mashiach y Richter, 2026). Se trata de un fine-tuning de ModernBERT-large (395,8 M de parámetros, arquitectura transformer encoder) sobre el corpus SNLI.

El modelo resuelve la tarea clásica de NLI: dado un par premisa-hipótesis, determinar si la hipótesis se sigue de la premisa, es neutra o la contradice. Su relevancia no está en el rendimiento bruto (92,57 % de accuracy en el test de SNLI), sino en su papel como artefacto reproducible de un estudio de interpretabilidad que analiza dónde falla internamente el modelo cuando una paráfrasis que preserva el significado invierte la predicción. Es una de las 21 celdas modelo-corpus del estudio y corresponde a la semilla 2134331396, la última de las cinco semillas empleadas.

El modelo está pensado exclusivamente para investigación en robustez e interpretabilidad de NLI, no para uso en producción. Solo procesa inglés y fue entrenado únicamente con SNLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) |
| Parametros totales | 395.834.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en el modelo base; entrenado con max_seq_len de 128 |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (corpus SNLI: CC BY-SA 4.0) |
| Formato de pesos | safetensors (repo de 1,6 GB) |

## Arquitectura y entrenamiento
El modelo parte de answerdotai/ModernBERT-large, un transformer encoder de 395 M de parámetros descrito en Warner et al. (2025), y se fine-tunea como clasificador de secuencias con tres etiquetas: 0 entailment, 1 neutral y 2 contradiction. El entrenamiento se realizó con transformers 5.14.1 sobre el split completo de entrenamiento de stanfordnlp/snli (CC BY-SA 4.0), con una longitud máxima de secuencia de 128 tokens.

Los hiperparámetros provienen de una búsqueda con Optuna que maximizaba la accuracy de validación sobre un proxy muestreado de los splits de entrenamiento y validación. La configuración final fue: 2 épocas, batch size 16, acumulación de gradientes 1, learning rate 1,017e-05, weight decay 0,01, warmup ratio 0,169, label smoothing 0,05, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1, fp16 en modo auto y precisión mixta bf16. No se reporta RLHF ni DPO; es un fine-tuning supervisado estándar de clasificación.

## Capacidades
- Clasificación de pares premisa-hipótesis en tres clases: entailment, neutral y contradiction.
- Procesamiento de texto en inglés exclusivamente.
- Uso como artefacto de investigación para análisis de interpretabilidad con deep k-nearest neighbors (DkNN).
- Evaluación de robustez frente a paráfrasis que preservan el significado.
- Inferencia mediante AutoModelForSequenceClassification de transformers.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso
- Reproducción del estudio de interpretabilidad: el modelo permite reproducir las mediciones del paper de Mashiach y Richter sobre localización de inconsistencias semánticas mediante DkNN, usando la semilla 2134331396 como una de las cinco réplicas.
- Investigación en robustez a paráfrasis: sirve para analizar cómo paráfrasis que mantienen el significado pueden invertir la predicción del modelo, comparando capas internas y vecinos más cercanos en el espacio de representaciones.
- Análisis de artefactos de anotación en SNLI: al ser un fine-tuning directo sobre SNLI, permite estudiar hasta qué punto la accuracy del 92,57 % refleja comprensión real frente a sesgos del corpus.
- Evaluación comparativa de métodos de interpretabilidad: puede usarse como baseline encoder en experimentos que comparen DkNN con otras técnicas (attention rollout, gradientes, probing) sobre la misma tarea.
- Docencia en PLN: ejemplo práctico de fine-tuning de un encoder moderno para clasificación de secuencias con tres clases y pares de texto.
- Validación de pipelines de clasificación NLI: útil para probar integraciones con transformers o text-embeddings-inference en entornos de investigación antes de escalar a modelos mayores.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en el model-index y en la model card:

| Split | Ejemplos | Accuracy |
|---|---:|---:|
| Validación (dev set) | 9.842 | 93,15 % |
| Test (test set) | 9.824 | 92,57 % |

El valor de 0,9257 en test coincide con el declarado en el model-index (accuracy, SNLI, split test, verified: false). El estudio reporta resultados agregados sobre cinco semillas; esta ficha corresponde únicamente a la semilla 2134331396. No se han publicado en la información disponible resultados en otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB de pesos más overhead de activaciones; en fp16/bf16 bajaría a unos 0,8 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- También es viable en CPU para inferencia por lotes pequeños, dado el tamaño moderado del modelo.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference y endpoints de Hugging Face. No se indica soporte explícito de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SNLI test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-ModernBERT-large-SNLI | 395,8 M | 8192 (entrenado a 128) | 92,57 % | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-large (base, sin fine-tune NLI) | 395 M | 8192 | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes NLI de la colección del estudio | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (colección del autor) |

No se dispone en la información proporcionada de resultados de otros modelos NLI comparables (por ejemplo, fine-tunes de DeBERTa o RoBERTa sobre SNLI) para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias
- Solo lee inglés y fue entrenado únicamente con SNLI; no se ha validado en otros dominios ni corpus NLI.
- Los corpus NLI contienen artefactos de anotación, por lo que una accuracy alta en SNLI no demuestra comprensión robusta; precisamente eso es lo que mide el estudio.
- Este modelo corresponde a una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, no en este artefacto aislado.
- No está validado para uso en producción, según indica explícitamente la model card.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí puede producir clasificaciones erróneas en pares fuera de la distribución de SNLI.
- La licencia Apache 2.0 cubre el modelo; el corpus de entrenamiento SNLI es CC BY-SA 4.0, lo que puede afectar a la redistribución de datos derivados.
- El paper asociado aún no tiene conferencia o revista ni enlace de publicación confirmados (pendientes de actualización).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-ModernBERT-large-SNLI
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Repositorio de código del estudio: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección de modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper (referencia BibTeX, publicación pendiente): Mashiach, L. y Richter, R. (2026), *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*
