# Lidor-Mashiach/NLI-DkNN-DeBERTa-xlarge-MNLI

## Resumen

NLI-DkNN-DeBERTa-xlarge-MNLI es un modelo de clasificación de texto para inferencia de lenguaje natural (NLI) en tres clases (entailment, neutral y contradiction), desarrollado por Lidor Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*. Se obtiene mediante fine-tuning de microsoft/deberta-xlarge (aproximadamente 758,8 millones de parámetros) sobre el corpus MultiNLI.

El modelo es una de las 21 celdas de modelo y corpus publicadas por el estudio, con el objetivo de permitir la reproducción y extensión de sus mediciones sobre robustez frente a paráfrasis e interpretabilidad mediante Deep k-Nearest Neighbors (DkNN). Es relevante ahora como artefacto de investigación reproducible: no está pensado para producción, sino para diagnosticar dónde falla internamente un modelo NLI cuando una paráfrasis que preserva el significado invierte la predicción.

La arquitectura subyacente es DeBERTa (transformer con atención desacoplada y mejora de máscaras), con una ventana de entrenamiento limitada a 128 tokens y soporte exclusivamente para inglés. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DeBERTa (encoder, atención desacoplada) |
| Parametros totales | 758.856.707 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-xlarge, un transformer encoder de tipo DeBERTa descrito en He, Liu, Gao y Chen (2021), con alrededor de 750 millones de parámetros. Sobre esa base se añade una cabeza de clasificación de secuencias para tres etiquetas: 0 = entailment, 1 = neutral y 2 = contradiction. Los pesos se almacenan en precisión float32 y el repositorio ocupa aproximadamente 3,0 GB.

El fine-tuning se realizó sobre nyu-mll/multi_nli con hiperparámetros seleccionados mediante búsqueda Optuna que maximizaba la precisión de validación sobre un subconjunto proxy de los splits de entrenamiento y validación; la ejecución final usó el split de entrenamiento completo. La configuración reportada es: 2 épocas, batch_size 8, gradient_accumulation_steps 2, learning_rate 4,074e-06, weight_decay 0,01, warmup_ratio 0,1412, label_smoothing_factor 0, adam_beta2 0,999, adam_epsilon 1e-08, max_grad_norm 1, max_seq_len 128, fp16 en modo auto y amp en fp32. Se entrenó con transformers 5.14.1 y semilla 2134331396, la última de las cinco semillas del estudio. No se reporta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación de pares (premisa, hipótesis) en tres etiquetas NLI: entailment, neutral y contradiction.
- Procesamiento de texto en inglés exclusivamente.
- Entrada de hasta 128 tokens por par, con truncación.
- Uso como objeto de análisis de interpretabilidad mediante Deep k-Nearest Neighbors (DkNN), tal como define el estudio.
- Evaluación de robustez frente a paráfrasis que preservan el significado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Reproducción de experimentos del estudio: cargar el modelo con la semilla 2134331396 y ejecutar las mediciones de consistencia semántica bajo paráfrasis descritas en el repositorio de GitHub, para verificar los resultados publicados.
- Diagnóstico de fallos internos en NLI: aplicar DkNN sobre las representaciones del modelo para localizar en qué capa o vecindad se produce la inversión de etiqueta cuando una paráfrasis cambia la predicción.
- Línea base en investigación de robustez: usar este checkpoint como referencia de una de las cinco semillas al comparar métodos de aumento de datos, regularización o calibración en tareas NLI.
- Evaluación de artefactos de anotación en MNLI: analizar la precisión de 91,33% en validación matched y 90,99% en mismatched para estudiar hasta qué punto el rendimiento refleja comprensión real frente a sesgos del corpus.
- Docencia y formación en PLN: ilustrar el flujo completo de fine-tuning de un encoder grande sobre MultiNLI con hiperparámetros documentados y semilla fija.
- Estudio de coste computacional de DkNN: medir el coste de extraer representaciones de un modelo de 758,8 millones de parámetros para construir vecindades k-NN en tareas de clasificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Split | Conjunto leído | Ejemplos | Accuracy |
|---|---|---:|---:|
| Validation | development set matched | 9.815 | 91,33% |
| Test | development set mismatched (MNLI no tiene test público etiquetado) | 9.832 | 90,99% |

El valor de 0,9099 en validation_mismatched es el único registrado en el model-index del Hub. El estudio reporta resultados agregados sobre las cinco semillas; esta ficha corresponde solo a la semilla 2134331396.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,0 GB solo para pesos, más activaciones; en fp16/bf16 bajaría a unos 1,5 GB, aunque el checkpoint se distribuye en float32.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp32 con batch pequeño; A100, H100 o RTX 4090 son suficientes con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo RTX 3060, RTX 4070); en 4 GB requeriría cuantización o fp16, no incluida en el repositorio.
- Opciones de despliegue: transformers (AutoTokenizer + AutoModelForSequenceClassification); compatible con endpoints del Hub (tag endpoints_compatible). No se proporcionan pesos GGUF ni recetas para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MNLI mismatched | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLI-DkNN-DeBERTa-xlarge-MNLI | 758,8 M | 128 | 90,99% | MIT | Hugging Face |
| microsoft/deberta-xlarge (base, sin fine-tuning NLI) | ~750 M | 512 (arquitectura) | no disponible | MIT | Hugging Face |
| microsoft/deberta-xlarge-mnli | ~750 M | 512 (arquitectura) | no disponible en la información proporcionada | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento se limita al valor reportado para este checkpoint.

## Limitaciones y advertencias

- Solo procesa inglés y fue entrenado únicamente con MNLI; no se ha validado en otros dominios ni idiomas.
- Los corpus NLI contienen artefactos de anotación: una precisión alta en MNLI no demuestra comprensión robusta, que es precisamente lo que el estudio mide.
- Este checkpoint corresponde a una sola semilla (2134331396); las conclusiones del estudio se apoyan en las cinco semillas, por lo que no debe generalizarse a partir de este modelo aislado.
- No está validado para uso en producción.
- Ventana de contexto de 128 tokens: pares más largos se truncan, lo que puede alterar la etiqueta.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas o sobreconfiadas en pares ambiguos.
- Licencia MIT: permite uso comercial, pero el autor solicita citar el paper, dar estrella al repositorio de GitHub y seguir su perfil de Hugging Face; estas son peticiones, no condiciones de licencia.
- El paper aún no tiene conferencia o revista ni enlace de publicación asignados; la cita debe hacerse como miscelánea de 2026 según el BibTeX de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-DeBERTa-xlarge-MNLI
- Modelo base: https://huggingface.co/microsoft/deberta-xlarge
- Dataset: https://huggingface.co/datasets/nyu-mll/multi_nli
- Repositorio de código, método y resultados: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección con todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (enlace de publicación: pendiente de actualizar)
