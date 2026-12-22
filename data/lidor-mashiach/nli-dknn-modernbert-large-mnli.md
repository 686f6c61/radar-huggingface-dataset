# Lidor-Mashiach/NLI-DkNN-ModernBERT-large-MNLI

## Resumen

NLI-DkNN-ModernBERT-large-MNLI es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) en tres clases (implicación, neutral y contradicción), desarrollado por Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*. Se trata de un ajuste fino de ModernBERT-large (395,8 millones de parámetros), un encoder transformer de la familia ModernBERT descrita por Warner et al. (2025), entrenado exclusivamente sobre el corpus MultiNLI (nyu-mll/multi_nli).

El modelo constituye una de las 21 celdas modelo-corpus del citado estudio y corresponde a la semilla 2134331396, la última de las cinco semillas evaluadas. Su propósito principal es servir de artefacto reproducible para investigar la robustez frente a paráfrasis y la localización de inconsistencias semánticas mediante técnicas de vecinos más cercanos profundos (deep k-Nearest Neighbors). No está orientado a producción, sino a investigación sobre interpretabilidad y robustez en NLI.

Con 395,8 millones de parámetros almacenados en float32 (repo de 1,6 GB), licencia Apache 2.0 y soporte únicamente para inglés, el modelo alcanza un 90,59 % de precisión en el split validation_mismatched de MNLI. Su relevancia actual radica en que proporciona una base reproducible y abierta para estudiar por qué los modelos NLI fallan ante paráfrasis que preservan el significado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) |
| Parametros totales | 395.834.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con max_seq_len=128) |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (NLI de 3 clases: 0 entailment, 1 neutral, 2 contradiction) |
| Modelo base | answerdotai/ModernBERT-large |
| Dataset de entrenamiento | nyu-mll/multi_nli |
| Precision almacenada | float32 |
| Semilla | 2134331396 |
| Libreria | transformers 5.14.1 |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT-large, un encoder transformer de 395,8 millones de parámetros descrito en Warner et al. (2025). Se ha ajustado para la tarea de inferencia de lenguaje natural de tres clases sobre el corpus MultiNLI, con etiquetas 0 = entailment, 1 = neutral y 2 = contradiction. Los pesos se almacenan en float32.

El ajuste fino se realizó con los hiperparámetros obtenidos mediante una búsqueda Optuna que maximizaba la precisión de validación sobre un proxy muestreado de los splits de entrenamiento y validación; la ejecución final empleó el split de entrenamiento completo. La configuración final fue: 2 épocas, batch_size 16, gradient_accumulation_steps 1, learning_rate 1.817e-05, weight_decay 0.01, warmup_ratio 0.1785, label_smoothing_factor 0, adam_beta2 0.999, adam_epsilon 1e-08, max_grad_norm 1, max_seq_len 128, fp16 auto y amp bf16. El entrenamiento se llevó a cabo con transformers 5.14.1.

La innovación técnica destacable no reside en la arquitectura en sí, sino en el marco metodológico del estudio: el uso de deep k-Nearest Neighbors para localizar en qué capa o representación interna un modelo NLI cambia su respuesta cuando una paráfrasis semánticamente equivalente provoca un cambio de etiqueta. Este modelo es una de las 21 celdas (combinaciones de modelo y corpus) liberadas para reproducir y extender esas mediciones.

## Capacidades

- Clasificación de pares (premisa, hipótesis) en tres etiquetas: entailment, neutral y contradiction.
- Inferencia de lenguaje natural en inglés exclusivamente.
- Evaluación de robustez ante paráfrasis que preservan el significado (objeto central del estudio).
- Soporte para análisis de interpretabilidad mediante deep k-Nearest Neighbors sobre representaciones internas.
- Integración con la librería transformers (AutoTokenizer y AutoModelForSequenceClassification).
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en robustez de NLI: el modelo sirve como celda reproducible para medir cómo cambia la predicción cuando se aplican paráfrasis que conservan el significado, permitiendo comparar entre las cinco semillas del estudio y entre los distintos modelos y corpus liberados.
- Localización de fallos internos con deep k-NN: los investigadores pueden extraer representaciones de capas intermedias y aplicar búsqueda de vecinos más cercanos para identificar en qué punto de la red se produce la inconsistencia semántica ante una paráfrasis.
- Reproducción de resultados del paper: al estar liberado junto al código en GitHub y a la colección completa de modelos, permite replicar las mediciones del estudio *Opening the Black Box* sin reentrenar desde cero.
- Evaluación comparativa de encoders: como punto de referencia de ModernBERT-large ajustado a MNLI, puede usarse para comparar arquitecturas encoder (BERT, DeBERTa, ModernBERT) en tareas de NLI bajo el mismo protocolo de evaluación.
- Análisis de artefactos de anotación en MNLI: el modelo puede emplearse para estudiar hasta qué punto la alta precisión en MNLI refleja comprensión robusta o depende de sesgos del corpus, tal como señala la propia model card.
- Docencia y experimentación en interpretabilidad: por su tamaño moderado (395,8 M de parámetros) y licencia permisiva, es adecuado para cursos y talleres sobre mecanismos internos de modelos de lenguaje y técnicas de atribución.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por el Hub):

| Split | Conjunto de lectura | Ejemplos | Precision |
|---|---|---:|---:|
| Validation | matched development set | 9.815 | 90,37 % |
| Test | mismatched development set | 9.832 | 90,59 % |

El resultado de test (0,9059 de accuracy en validation_mismatched de MNLI) aparece también en el model-index oficial del modelo. MNLI no dispone de conjunto de test etiquetado público, por lo que el autor emplea el split mismatched de desarrollo como test. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB solo para pesos (395,8 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 2 y 3 GB según el tamaño de lote y la longitud de secuencia.
- En float16 o bfloat16, los pesos ocupan aproximadamente 0,8 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o evaluación masiva de los 9.832 ejemplos de MNLI, se recomienda A100, H100 o L40S para mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (AutoTokenizer + AutoModelForSequenceClassification), text-embeddings-inference (según tags del Hub) y endpoints compatibles. No se indica soporte explícito de llama.cpp, Ollama, vLLM o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La longitud máxima de entrenamiento fue de 128 tokens, lo que sugiere inferencia rápida por par.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones numéricas con modelos alternativos. Como referencia estructural, el modelo se apoya en ModernBERT-large (mismo tamaño, 395,8 M de parámetros, Apache 2.0) y comparte tarea con encoders ajustados a MNLI como BERT-large o DeBERTa, pero no se dispone de datos comparativos en la información proporcionada.

| Modelo | Parametros | Contexto | MNLI mismatched | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-ModernBERT-large-MNLI | 395,8 M | no disponible (entrenado a 128) | 90,59 % | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-large (base) | 395,8 M | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Otras celdas del estudio (20 restantes) | no disponible | no disponible | no disponible | no disponible | Coleccion Hugging Face de Lidor-Mashiach |

## Limitaciones y advertencias

- Sesgos conocidos: los corpus NLI contienen artefactos de anotación; una precisión alta en MNLI no demuestra comprensión robusta, que es precisamente lo que el estudio mide. El modelo puede apoyarse en sesgos del corpus en lugar de en razonamiento semántico.
- Riesgo de alucinación: no aplica en el sentido generativo (es un clasificador), pero sí existe riesgo de predicciones incorrectas ante paráfrasis que preservan el significado, que es el fenómeno que el estudio investiga.
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de entrenamiento fue de 128 tokens, por lo que pares más largos se truncan. La longitud de contexto nativa de ModernBERT-large no se detalla en la información proporcionada.
- Restricciones de licencia: Apache 2.0 (licencia del modelo base); el corpus MNLI tiene su propia mezcla de licencias permisivas. Las peticiones de cita, star en GitHub y like en Hugging Face son solicitudes del autor, no términos de licencia.
- Caveat para producción: la model card indica explícitamente que el modelo no está validado para uso en producción.
- Representatividad: este modelo corresponde a una sola semilla (2134331396) de las cinco del estudio; las conclusiones del paper se basan en las cinco, por lo que no debe generalizarse a partir de esta celda aislada.
- Estado de publicación: el paper aún no tiene conferencia o revista asignada ni enlace de publicación definitivo; la cita debe hacerse como misc según el BibTeX proporcionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-ModernBERT-large-MNLI
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- Repositorio de código del estudio: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (conferencia o revista y enlace de publicación: pendiente de actualizar)
