# Lidor-Mashiach/NLI-DkNN-RoBERTa-large-SNLI

## Resumen

NLI-DkNN-RoBERTa-large-SNLI es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) en tres clases (implicación, neutral y contradicción), obtenido mediante ajuste fino de FacebookAI/roberta-large (355 millones de parámetros) sobre el corpus SNLI. Lo publica Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*, que analiza con la técnica Deep k-Nearest Neighbors dónde falla internamente un modelo cuando una paráfrasis que preserva el significado invierte su predicción.

Es una de las 21 celdas modelo-corpus del estudio (combinaciones de arquitectura y conjunto de datos) y corresponde a la semilla 2134331396, la última de las cinco semillas evaluadas. Su relevancia es metodológica: sirve para reproducir y extender las mediciones de robustez ante paráfrasis e interpretabilidad, no como modelo de propósito general. Alcanza un 92,65 % de exactitud en el conjunto de test de SNLI y un 93,15 % en validación.

El modelo es de solo texto, solo en inglés, con contexto de entrenamiento limitado a 128 tokens, licencia MIT y pesos en formato safetensors. No está validado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder RoBERTa-large (base: FacebookAI/roberta-large) |
| Parametros totales | 355.362.819 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens (max_seq_len usado en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos almacenados en float32; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto / NLI de tres clases (0: entailment, 1: neutral, 2: contradiction) |
| Dataset de entrenamiento | stanfordnlp/snli (CC BY-SA 4.0) |
| Precisión almacenada | float32 |
| Semilla | 2134331396 |
| Librería | transformers 5.14.1 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo parte de RoBERTa-large, un transformer encoder de 355 millones de parámetros descrito en Liu et al. (2019), y añade una cabeza de clasificación de secuencias para tres etiquetas. El ajuste fino se realizó sobre el conjunto de entrenamiento completo de SNLI tras una búsqueda de hiperparámetros con Optuna que maximizaba la exactitud de validación sobre una muestra representativa de los splits de entrenamiento y validación.

Los hiperparámetros finales fueron: 3 épocas, batch size 16, sin acumulación de gradientes, learning rate 5,925e-06, weight decay 0,09712, warmup ratio 0,02976, label smoothing 0, beta2 de Adam 0,98, epsilon 1e-08, max_grad_norm 1, longitud máxima de secuencia 128 y precisión mixta en bf16. No se menciona RLHF, DPO ni otras técnicas de alineación. La innovación del trabajo no reside en la arquitectura, sino en el método de diagnóstico Deep k-Nearest Neighbors aplicado al modelo para localizar inconsistencias semánticas ante paráfrasis.

## Capacidades

- Clasificación de pares (premisa, hipótesis) en tres clases: implicación, neutral y contradicción.
- Detección de relaciones semánticas entre dos frases en inglés.
- Análisis de robustez ante paráfrasis: el modelo forma parte de un estudio que mide si una paráfrasis que conserva el significado cambia la etiqueta predicha.
- Interpretabilidad mediante Deep k-Nearest Neighbors: los artefactos publicados permiten reproducir el diagnóstico de dónde se produce el fallo dentro de la red.
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible; solo inglés.
- No es un modelo de embeddings de propósito general, aunque el tag text-embeddings-inference aparece en los metadatos del Hub.

## Casos de uso

- Reproducción de experiments de investigación: cargar el modelo con `AutoModelForSequenceClassification` y evaluarlo sobre SNLI para replicar la exactitud de 92,65 % en test y 93,15 % en validación reportada por el autor.
- Estudio de robustez ante paráfrasis: generar paráfrasis de premisas o hipótesis con modelos generativos y medir la tasa de inversión de etiqueta; el modelo es una de las celdas del estudio que cuantifica este fenómeno.
- Interpretabilidad con Deep k-Nearest Neighbors: usar las representaciones internas del encoder para localizar en qué capa o token se produce la inconsistencia semántica cuando una paráfrasis cambia la predicción.
- Línea base para comparativas de NLI: servir como referencia de un modelo RoBERTa-large ajustado con una configuración concreta (semilla 2134331396) frente a otras semillas o arquitecturas del mismo estudio.
- Filtrado de pares de frases en corpus de investigación: clasificar pares (premisa, hipótesis) de hasta 128 tokens para tareas de anotación o curación de datos en inglés, siempre con revisión humana.
- Docencia y experimentación con transformers: ejemplo mínimo de ajuste fino de RoBERTa-large para clasificación de secuencias, con código de inferencia de cinco líneas incluido en la model card.
- Evaluación de artefactos de anotación en SNLI: analizar hasta qué punto las predicciones del modelo dependen de sesgos del corpus en lugar de comprensión semántica real.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Split | Ejemplos | Métrica | Valor |
|---|---|---:|---|---:|
| SNLI | test | 9.824 | Accuracy | 0,9265 |
| SNLI | validation | 9.842 | Accuracy | 0,9315 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que el estudio reporta resultados sobre las cinco semillas y que esta ficha corresponde solo a la semilla 2134331396.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,4 GB de pesos más overhead de activaciones; en fp16/bf16 alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; A100, H100, RTX 4090, RTX 3090 o T4 son suficientes y sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (biblioteca de referencia), Text Embeddings Inference (el tag text-embeddings-inference y endpoints_compatible aparecen en los metadatos del Hub), y exportación a ONNX o cuantización con herramientas estándar de transformers; no se documenta soporte específico para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 128 tokens de contexto y 355 millones de parámetros, la inferencia por par es del orden de milisegundos en GPU, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SNLI test accuracy | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NLI-DkNN-RoBERTa-large-SNLI (este) | 355 M | 128 tokens | 92,65 % | MIT | Hugging Face |
| FacebookAI/roberta-large (base, sin ajuste NLI) | 355 M | 512 tokens | No disponible | MIT | Hugging Face |
| Otros modelos del estudio (20 celdas restantes) | No disponible | No disponible | No disponible | No disponible | Colección en Hugging Face |
| Modelos NLI de referencia tipo DeBERTa/BART-MNLI | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el autor solo publica los resultados de su propia celda y remite a la colección completa del estudio para el resto.

## Limitaciones y advertencias

- Solo inglés: el modelo no procesa otros idiomas.
- Entrenado únicamente con SNLI: no se ha validado en otros corpus NLI (MNLI, ANLI, etc.) ni en dominios fuera de SNLI.
- Artefactos de anotación: el propio autor advierte que los corpus NLI contienen sesgos de anotación, por lo que una exactitud alta no demuestra comprensión semántica robusta.
- Longitud máxima de 128 tokens: las premisas o hipótesis más largas se truncan, lo que puede degradar la clasificación.
- Una sola semilla: esta ficha corresponde a la semilla 2134331396; las conclusiones del estudio se basan en las cinco semillas.
- No validado para producción: el autor lo declara explícitamente como modelo de investigación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas o sobreconfiadas en pares ambiguos.
- Licencia MIT para el modelo; el corpus SNLI es CC BY-SA 4.0, con obligaciones de atribución y compartición si se redistribuyen datos derivados.
- El paper asociado aún no tiene conferencia o enlace de publicación confirmados ("to be updated later").
- Las peticiones de cita, estrella en GitHub y like en Hugging Face son solicitudes del autor, no términos de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-RoBERTa-large-SNLI
- Perfil del autor: https://huggingface.co/Lidor-Mashiach
- Colección del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Repositorio de código: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Modelo base: https://huggingface.co/FacebookAI/roberta-large
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (conferencia y enlace de publicación pendientes de actualización según el autor)
