# finetunes/modernbert-seed_2-20newsgroups

## Resumen
`modernbert-seed_2-20newsgroups` es un fine-tuning específico para clasificación de texto en 20 categorías de noticias (`SetFit/20_newsgroups`), desarrollado por el usuario `finetunes`. Se construye sobre `answerdotai/ModernBERT-base`, una arquitectura transformer moderna para comprensión de texto. El modelo está diseñado para estudiar la variabilidad entre semillas de entrenamiento: existe una serie de 20 runs idénticos excepto por la semilla del fine-tuning (en este caso, `seed_2`), lo que permite analizar la sensibilidad de los resultados a la inicialización y order de datos.

Esta versión particular registra una precisión de 0,7265 y un macro F1 de 0,7181 sobre el split de test. No está destinada a aplicaciones de producción, sino como referencia reproducible para investigar la estabilidad de fine-tunings. El repositorio incluye artefactos como `eval_logits.npy` y `eval_embeddings.npy` para análisis posteriores. Es un experimento de bajo cómputo (3,7 minutos de entrenamiento en una RTX 5070 Ti) con licencia Apache 2.0.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer con atención lineal y embeddings rotatorios) |
| Parámetros totales | 149.620.244 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó `max_length` 512 (truncado) |
| Tipos de cuantización | No disponible; los pesos están en safetensors (float32/bf16 según el checkpoint) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `answerdotai/ModernBERT-base`, un transformer encoder diseñado para comprensión de texto con mejoras como atención lineal, embeddings rotatorios y una longitud de contexto extendida (no especificada aquí). El fine-tuning añade una cabeza de clasificación lineal sobre la representación `[CLS]` para 20 clases. Se entrenó sobre el split `train` de `SetFit/20_newsgroups`, evaluado en `test`, con `max_length` 512 (truncado), 4 épocas, batch 8 con acumulación 2, optimizador AdamW (lr 5e-05, weight decay 0.01), schedule lineal con 6% de warmup y precisión bf16. No hubo selección de modelo: se publica el checkpoint tras la última época.

La particularidad es la reproducibilidad: se fija la semilla `2` para la inicialización de la cabeza, dropout y orden de datos. El entrenamiento usó `train_sampling_strategy: group_by_length` y se invirtió el sampler para devolver los logits al orden original del split de test. El código completo, configuración y `uv.lock` están en el directorio `training/`. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en la misma GPU y stack de software.

## Capacidades
- Clasificación de texto en 20 categorías de noticias (newsgroups) con una etiqueta predicha por documento.
- Generación de logits y embeddings para cada ejemplo (archivos `.npy` incluidos en el repositorio).
- Ejecución mediante `transformers` pipeline de `text-classification`.
- Soporte de inferencia en lote y con truncado a 512 tokens.
- No dispone de tool calling, agentes, capacidades multilingües (solo inglés), ni modos de razonamiento adicionales.
- No es un modelo generativo: no produce texto libre.

## Casos de uso
- **Estudio de variabilidad por semilla**: comparar los resultados de esta run con las otras 19 semillas para cuantificar la varianza en precisión y F1. Es el uso principal para el que fue creado.
- **Evaluación de reproducibilidad en fine-tuning**: replicar el experimento con el código incluido y verificar que se obtienen los mismos resultados en el mismo hardware y versiones de software.
- **Benchmark de clasificación de noticias**: usar el modelo como línea base en tareas de clasificación de 20 clases sobre el dataset `20newsgroups`, comparando con otros fine-tunings de ModernBERT.
- **Análisis de representaciones**: aprovechar `eval_embeddings.npy` (float16) para estudiar la geometría del espacio latente antes de la capa lineal final, por ejemplo con técnicas de clustering o visualización.
- **Formación y docencia**: servir como ejemplo didáctico de un pipeline completo de fine-tuning con semillas controladas, métricas y artefactos de evaluación.
- **Investigación sobre calibración y confianza**: los logits por ejemplo permiten analizar la distribución de probabilidades y la calibración del clasificador en el split de test.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) sobre el split `test` de `SetFit/20_newsgroups`:

| Métrica | Valor |
|---|---|
| Accuracy | 0,7265 |
| Macro F1 | 0,7181 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se proporcionan comparaciones con otros modelos en la model card.

## Requisitos de hardware
- **VRAM estimada para inferencia**: el modelo tiene 149,6 M de parámetros. En fp32 ocupa aproximadamente 0,6 GB de pesos; en bf16/fp16, unos 0,3 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en GPUs con 4 GB o más.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, RTX 5070 Ti) es suficiente. Para entrenamiento, el autor usó una NVIDIA GeForce RTX 5070 Ti (3,7 minutos).
- **Cabe en GPU consumer**: sí, en prácticamente cualquier GPU con más de 2-4 GB de VRAM; también puede ejecutarse en CPU para inferencia puntual.
- **Opciones de despliegue**: `transformers` pipeline, `text-embeddings-inference` (el tag `text-embeddings-inference` y `endpoints_compatible` están presentes en el repositorio), y potencialmente `vLLM` o `TGI` para clasificación, aunque no se documentan configuraciones específicas.
- **Latencia y throughput**: no disponibles en la información proporcionada. El entrenamiento completo (4 épocas, batch 8×2, max_length 512) tardó 3,7 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de alternativas en la información proporcionada. Como referencia estructural, el modelo base `answerdotai/ModernBERT-base` (149,6 M de parámetros, licencia Apache 2.0) es el punto de partida; otras variantes de fine-tuning sobre `20newsgroups` no están documentadas aquí. Se indica "no disponible" para una comparativa cuantitativa.

## Limitaciones y advertencias
- **Sesgos conocidos**: no se documentan sesgos específicos, pero al estar entrenado solo con el dataset `20newsgroups` (textos de newsgroups de los años 90), puede reflejar los sesgos y la distribución temática de esa fuente.
- **Riesgo de alucinación**: al ser un clasificador, no genera texto; el riesgo se limita a predicciones incorrectas en clases ambiguas o documentos fuera de distribución.
- **Limitaciones de contexto e idioma**: solo inglés; el entrenamiento truncó a 512 tokens, por lo que documentos más largos pierden información. No se especifica la longitud máxima nativa de ModernBERT-base en esta ficha.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo está pensado para investigación sobre semillas, no para producción.
- **Caveats para producción**: el modelo no fue seleccionado por rendimiento (se usa el checkpoint de la última época), no se validó en dominios distintos a `20newsgroups`, y la reproducibilidad bit a bit solo se garantiza en el mismo hardware y stack de software. El orden de los logits en `eval_logits.npy` requirió una inversión manual del sampler; versiones posteriores del código lo guardan directamente en orden de dataset.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/finetunes/modernbert-seed_2-20newsgroups)
- [Modelo base: answerdotai/ModernBERT-base](https://huggingface.co/answerdotai/ModernBERT-base)
- [Dataset: SetFit/20_newsgroups](https://huggingface.co/datasets/SetFit/20_newsgroups)
- [Código de entrenamiento (directorio training/ en el repo)](https://huggingface.co/finetunes/modernbert-seed_2-20newsgroups/tree/main/training)
