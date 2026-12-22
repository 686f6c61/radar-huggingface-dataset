# Lidor-Mashiach/NLI-DkNN-BERT-base-MNLI

## Resumen
NLI-DkNN-BERT-base-MNLI es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) en inglés, con tres etiquetas: entailment, neutral y contradiction. Lo desarrolla Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, y se libera para reproducir y extender las mediciones de dicho trabajo. Se trata de un fine-tuning de `google-bert/bert-base-uncased` (110 M de parámetros) sobre el corpus MultiNLI.

El modelo no busca ser un clasificador NLI de propósito general, sino una de las 21 celdas modelo-corpus del estudio, concretamente la correspondiente a la semilla 2134331396 (la última de las cinco semillas evaluadas). Su relevancia radica en el enfoque de interpretabilidad: el estudio usa Deep k-Nearest Neighbors (DkNN) para localizar dónde falla internamente el modelo cuando una paráfrasis que preserva el significado invierte la predicción. La arquitectura es un transformer encoder BERT-base con una cabeza de clasificación de tres clases, con longitud máxima de secuencia de 128 tokens durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), con cabeza de clasificación de secuencia de 3 clases |
| Parametros totales | 109.484.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len usado en entrenamiento); contexto máximo nativo de BERT-base: 512 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased` y añade una cabeza de clasificación para tres clases (0 = entailment, 1 = neutral, 2 = contradiction). El fine-tuning se realizó sobre el split de entrenamiento completo de `nyu-mll/multi_nli` con los siguientes hiperparámetros: 2 épocas, batch size 32, acumulación de gradiente 1, learning rate 5,497e-05, weight decay 0,1, warmup ratio 0,03531, label smoothing 0,1, `adam_beta2` 0,999, `adam_epsilon` 1e-08, `max_grad_norm` 1, longitud máxima de secuencia 128, fp16 en modo auto y AMP en bf16. Los valores provienen de una búsqueda con Optuna que maximizaba la accuracy de validación sobre un proxy muestreado de los splits de entrenamiento y validación. Se entrenó con transformers 5.14.1 y semilla 2134331396.

La innovación técnica no está en la arquitectura del modelo (BERT-base estándar) sino en el marco de análisis: el estudio aplica Deep k-Nearest Neighbors para diagnosticar la consistencia semántica interna ante paráfrasis. El modelo se publica como artefacto reproducible de esa metodología, no como un sistema optimizado para producción.

## Capacidades
- Clasificación de pares (premisa, hipótesis) en tres etiquetas NLI: entailment, neutral y contradiction.
- Procesamiento de texto en inglés exclusivamente.
- Entrada de hasta 128 tokens en la configuración de entrenamiento (BERT-base admite hasta 512 tokens de contexto posicional, aunque el modelo no fue entrenado para longitudes mayores).
- Inferencia estándar con `AutoTokenizer` y `AutoModelForSequenceClassification` de transformers.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre.

## Casos de uso
- Investigación en robustez de NLI: reproducir las mediciones del estudio sobre consistencia semántica ante paráfrasis, usando el modelo como una de las cinco semillas del análisis DkNN.
- Diagnóstico de interpretabilidad: aplicar Deep k-Nearest Neighbors sobre las representaciones internas para localizar en qué capa o vecindad se produce la inversión de etiqueta cuando una paráfrasis cambia la predicción.
- Evaluación comparativa de clasificadores NLI: servir como baseline fine-tuned de BERT-base sobre MNLI para contrastar con otros modelos del mismo estudio o con alternativas como RoBERTa o DeBERTa.
- Docencia y experimentación en NLP: ejemplo reproducible de fine-tuning de BERT-base para clasificación de pares de frases con hiperparámetros documentados y semilla fija.
- Validación de pipelines de evaluación: comprobar que un entorno de evaluación de MNLI (splits matched y mismatched) reproduce las cifras publicadas (84,49 % y 84,70 %).
- Análisis de artefactos de anotación en corpus NLI: estudiar hasta qué punto la accuracy en MNLI refleja comprensión robusta frente a sesgos del corpus, tal como plantea la model card.
- Prototipado académico de detección de contradicciones en pares de frases en inglés, siempre con la advertencia de que no está validado para producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index y en la model card:

| Dataset / split | Ejemplos | Métrica | Valor |
|---|---:|---|---:|
| MNLI validation (matched) | 9.815 | Accuracy | 84,49 % |
| MNLI validation (mismatched) | 9.832 | Accuracy | 84,70 % |

El valor de 0,847 en el model-index corresponde al split `validation_mismatched`. El autor indica que MNLI no tiene un test set etiquetado público, por lo que se reporta el split de desarrollo mismatched como test. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparativas numéricas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia en float32: aproximadamente 0,44 GB solo para pesos (109,5 M de parámetros × 4 bytes), más overhead de activaciones para batch pequeño; en la práctica cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 0,22 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3060, RTX 4090, A100, H100); el modelo es pequeño y no requiere hardware de datacenter.
- Cabe en GPU consumer y también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (vía `AutoModelForSequenceClassification`), text-embeddings-inference (según tags del Hub), endpoints compatibles; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no es un modelo generativo ni tiene pesos GGUF publicados).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy MNLI (mismatched) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-BERT-base-MNLI | 109,5 M | 128 (entrenamiento) / 512 (nativo BERT) | 84,70 % (declarado, no verificado) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased (base sin fine-tuning NLI) | 110 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos del estudio (20 celdas restantes) | no disponible | no disponible | no disponible | no disponible | Colección del autor en Hugging Face |

No se dispone en la información proporcionada de cifras de accuracy MNLI para alternativas como RoBERTa-large o DeBERTa, por lo que la comparativa numérica con esos modelos queda como no disponible.

## Limitaciones y advertencias
- Solo inglés: el modelo no fue entrenado ni evaluado en otros idiomas.
- Entrenado únicamente con MNLI; los corpus NLI contienen artefactos de anotación, por lo que una accuracy alta en MNLI no demuestra comprensión robusta, que es precisamente lo que el estudio mide.
- Es el modelo de una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, no en este artefacto aislado.
- No está validado para uso en producción, según indica explícitamente la model card.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de predicciones incorrectas por sobreajuste a artefactos del corpus.
- Longitud de secuencia limitada a 128 tokens en entrenamiento; pares más largos pueden degradar el rendimiento aunque BERT-base admita posiciones hasta 512.
- Licencia Apache 2.0: permite uso comercial, pero el autor solicita (no como término de licencia) citar el paper, dar estrella al repositorio de GitHub y seguir su perfil de Hugging Face.
- El paper aún no tiene conferencia o revista asignada ni enlace de publicación; la cita debe hacerse como `@misc` según el BibTeX proporcionado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-BERT-base-MNLI
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset: https://huggingface.co/datasets/nyu-mll/multi_nli
- Repositorio de código y resultados: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (enlace de publicación pendiente de actualización)
