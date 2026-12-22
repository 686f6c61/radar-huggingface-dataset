# Lidor-Mashiach/NLI-DkNN-BERT-base-SNLI

## Resumen

NLI-DkNN-BERT-base-SNLI es un modelo de clasificación de texto en inglés obtenido mediante ajuste fino de google-bert/bert-base-uncased sobre el corpus SNLI (Stanford Natural Language Inference). Resuelve la tarea de inferencia de lenguaje natural en tres clases: implicación (entailment), neutral y contradicción. Lo desarrolla Lidor-Mashiach como parte de un estudio sobre interpretabilidad y robustez frente a paráfrasis, titulado "Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors".

El modelo cuenta con 109.484.547 parámetros (aproximadamente 110M) en arquitectura BERT-base encoder-only, con una longitud máxima de secuencia de 128 tokens durante el entrenamiento. Es una de las 21 celdas modelo-corpus del estudio y corresponde a la semilla 2134331396, la última de las cinco semillas empleadas. Su relevancia radica en que se publica junto al código y la metodología para reproducir mediciones de consistencia semántica bajo paráfrasis, un problema abierto en modelos NLI que alcanzan alta precisión en benchmarks pero fallan ante reformulaciones que preservan el significado.

No está pensado para producción: su uso previsto es la investigación sobre robustez e interpretabilidad de modelos NLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder-only) |
| Parametros totales | 109.484.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de entrenamiento | stanfordnlp/snli (CC BY-SA 4.0) |
| Precisión almacenada | float32 |
| Librería | transformers (entrenado con transformers 5.14.1) |
| Semilla | 2134331396 |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un BERT-base estándar de 12 capas encoder con 110M parámetros, ajustado para clasificación de secuencias con tres etiquetas (0 = entailment, 1 = neutral, 2 = contradiction). La entrada es un par premisa-hipótesis tokenizado conjuntamente y truncado a 128 tokens. Los hiperparámetros de entrenamiento se obtuvieron mediante una búsqueda con Optuna que maximizaba la precisión de validación sobre una muestra proxy de los splits de entrenamiento y validación; la ejecución final usó el split de entrenamiento completo.

Configuración final: 2 épocas, batch size 32, acumulación de gradientes 1, learning rate 4,978e-05, weight decay 0,01, warmup ratio 0,07797, label smoothing 0,05, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1, max_seq_len 128, fp16 en modo auto y precisión mixta bf16. El estudio emplea Deep k-Nearest Neighbors (DkNN) como técnica de diagnóstico para localizar dónde, dentro de la red, una respuesta se vuelve inconsistente cuando una paráfrasis que conserva el significado invierte la predicción. El modelo se publica para reproducir y extender esas mediciones.

## Capacidades

- Clasificación de pares premisa-hipótesis en tres clases: entailment, neutral y contradiction.
- Evaluación de relaciones semánticas entre dos oraciones en inglés.
- Análisis de robustez frente a paráfrasis mediante la metodología DkNN del estudio asociado.
- Soporte de inferencia con AutoModelForSequenceClassification de transformers.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Monolingüe: solo inglés.

## Casos de uso

- Investigación en robustez NLI: evaluar cómo cambia la predicción del modelo ante paráfrasis que preservan el significado, usando el código del repositorio GitHub del estudio para reproducir las mediciones de consistencia semántica.
- Localización de fallos internos con DkNN: aplicar la técnica Deep k-Nearest Neighbors para identificar en qué capa o representación se produce la inconsistencia cuando una paráfrasis invierte la etiqueta predicha.
- Reproducción de resultados del paper: el modelo es una de las 21 celdas del estudio y permite replicar la celda correspondiente a BERT-base con SNLI y la semilla 2134331396.
- Línea base para comparativas de NLI: servir como referencia de precisión (90,34% en test SNLI) frente a otros modelos o técnicas de regularización en experimentos académicos.
- Estudio de artefactos de anotación en SNLI: analizar hasta qué punto la alta precisión en SNLI refleja comprensión real frente a sesgos del corpus, tal como advierte la propia model card.
- Docencia y experimentación con transformers: ejemplo mínimo de ajuste fino de BERT-base para clasificación de secuencias con tres etiquetas y pares de oraciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Split | Ejemplos | Accuracy |
|---|---:|---:|
| Validación (development set) | 9.842 | 90,39% |
| Test (test set) | 9.824 | 90,34% |

Tarea: Natural Language Inference sobre el dataset SNLI (stanfordnlp/snli), split test, métrica accuracy = 0,9034. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,44 GB solo para pesos (109,5M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16 el peso del modelo baja a unos 0,22 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference y endpoints de Hugging Face; no se indica soporte específico para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SNLI (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-BERT-base-SNLI | 109,5M | 128 tokens | 90,34% | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased (base sin ajustar) | 110M | 512 tokens | no aplica (no es NLI) | Apache 2.0 | Hugging Face |
| Otros modelos NLI del mismo estudio (20 celdas restantes) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | Colección de Hugging Face de Lidor-Mashiach |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada; la comparativa con alternativas concretas (por ejemplo, RoBERTa ajustado en SNLI) queda como no disponible.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas.
- Entrenado únicamente con SNLI; los corpus NLI contienen artefactos de anotación, por lo que una precisión alta en SNLI no demuestra comprensión robusta.
- Es el modelo de una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, no en este modelo aislado.
- No validado para uso en producción; uso previsto exclusivamente de investigación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas ante entradas fuera de distribución o paráfrasis.
- Longitud máxima de 128 tokens: pares de oraciones más largos se truncan.
- Licencia Apache 2.0 para el modelo; el corpus SNLI es CC BY-SA 4.0, con obligaciones de atribución y compartir igual para el dataset.
- Las citas, estrellas en GitHub y seguidores solicitados por el autor son peticiones, no términos de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-BERT-base-SNLI
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Repositorio de código del estudio: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: "Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors" (enlace de publicación pendiente de actualización)
