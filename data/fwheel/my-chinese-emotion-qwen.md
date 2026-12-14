# fwheel/my-chinese-emotion-qwen

## Resumen

`fwheel/my-chinese-emotion-qwen` es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de Qwen/Qwen2.5-0.5B, un transformer decoder-only de 494 millones de parámetros publicado por Alibaba. El autor, identificado como `fwheel`, lo ha adaptado a una tarea de clasificación de emociones en chino, aunque la model card no documenta el dataset ni el conjunto de etiquetas empleado. Se distribuye bajo licencia Apache 2.0 y con pesos en safetensors, lo que facilita su uso comercial y su integración en pipelines de `transformers`.

El modelo es relevante como ejemplo de reutilización de un LLM pequeño como backbone de clasificación: en lugar de entrenar desde cero, se parte de un modelo preentrenado con conocimiento lingüístico del chino y se ajusta una cabeza de clasificación sobre él. Su tamaño reducido (2 GB de repositorio, 494 M de parámetros) permite desplegarlo en CPU o en GPUs de consumo con requisitos modestos.

No obstante, conviene tratarlo con cautela: la model card es la plantilla autogenerada por el `Trainer` de Hugging Face y no incluye información sobre el dataset, las clases de emoción, los idiomas soportados ni los resultados de benchmarks más allá de las métricas de validación reportadas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con cabeza de clasificación de texto |
| Parametros totales | 494.038.144 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no lo confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponibles (por el nombre y el modelo base se infiere chino, sin confirmación oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar, y añade una cabeza de clasificación sobre la representación del token final o del token de pooling. El entrenamiento se realizó con el `Trainer` de Hugging Face durante 3 épocas, con un learning rate de 2e-5, batch total de 32 (batch 16 × acumulación 2), optimizador AdamW fused con betas (0,9; 0,999), scheduler lineal con 10 % de warmup y precisión mixta nativa AMP. La semilla fue 42 y se usaron Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

No se especifica el número de tokens de entrenamiento, la composición del dataset, el número de clases ni si hubo aumento de datos o balanceo. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, RLHF/DPO). El proceso es, por tanto, un fine-tuning supervisado convencional sobre un dataset no identificado.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, por lo que devuelve etiquetas y puntuaciones de confianza.
- Clasificación de emociones en chino: el nombre del modelo sugiere este uso, aunque las clases concretas no están documentadas.
- Reutilización como extractor de características: al ser un fine-tune de un LLM, puede emplearse para obtener embeddings contextuales del texto.
- Integración con `transformers`: compatible con `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no confirmadas; el modelo base Qwen2.5 es multilingüe, pero el fine-tune podría haber degradado otros idiomas.

## Casos de uso

- Análisis de sentimiento y emociones en reseñas de producto en chino: el modelo puede clasificar textos cortos de clientes en categorías emocionales, siempre que se conozca el conjunto de etiquetas del fine-tune (no documentado).
- Moderación de comentarios en foros y redes sociales en chino: útil para detectar tono negativo o conflictivo en volúmenes altos de texto, gracias a su bajo coste de inferencia.
- Monitorización de atención al cliente: clasificación automática de tickets o mensajes para priorizar aquellos con carga emocional negativa.
- Enriquecimiento de datasets para investigación en psicolingüística: etiquetado automático de corpus chinos con categorías emocionales como paso previo a análisis estadísticos.
- Filtrado previo en pipelines de NLP: como clasificador ligero que descarta o enruta textos antes de pasarlos a modelos mayores.
- Prototipado rápido en entornos con recursos limitados: al caber en CPU y GPUs de consumo, sirve para validar ideas de clasificación emocional sin infraestructura dedicada.

## Benchmarks y rendimiento

La model card incluye una entrada `model-index` con `results: []`, es decir, sin benchmarks externos declarados. Las únicas métricas disponibles son las de validación durante el entrenamiento:

| Epoca | Paso | Validation loss | Accuracy | Macro F1 |
|---|---|---|---|---|
| 1 | 269 | 1.5040 | 0.7400 | 0.6062 |
| 2 | 538 | 1.4291 | 0.7715 | 0.6241 |
| 3 | 807 | 1.7905 | 0.7755 | 0.6424 |

El resultado final reportado en la cabecera de la model card es loss 1.7548, accuracy 0.7858 y macro F1 0.6465. La discrepancia entre la accuracy (0,78) y el macro F1 (0,65) indica un desbalanceo de clases considerable: el modelo acierta bien en las clases mayoritarias pero falla en las minoritarias. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1 GB para los pesos (494 M × 2 bytes) más overhead de activaciones y tokenizador; en la práctica, 2-3 GB son suficientes.
- VRAM estimada en fp32: alrededor de 2 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, T4, L4 o superiores son más que suficientes. A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también funciona en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), Text Embeddings Inference (tag oficial), endpoints de Hugging Face. No se han publicado pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fwheel/my-chinese-emotion-qwen | 494 M | No disponible | Clasificación de emociones (chino) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494 M | 32.768 tokens | Generación de texto | Apache 2.0 | Hugging Face |
| bert-base-chinese | 102 M | 512 tokens | Clasificación y NLU en chino | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1.540 M | 32.768 tokens | Generación de texto | Apache 2.0 | Hugging Face |

Frente a `bert-base-chinese`, el modelo de `fwheel` es más grande y parte de un backbone generativo, lo que puede aportar mejor comprensión contextual, pero carece de la documentación y el ecosistema de validación del modelo de Google. Frente al Qwen2.5-0.5B original, pierde la capacidad generativa y gana una tarea específica, aunque sin métricas externas que permitan comparar su calidad con clasificadores dedicados.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: se desconoce el número de ejemplos, las clases de emoción y su distribución, lo que impide evaluar la validez del modelo fuera del conjunto original.
- Desbalanceo de clases probable: la brecha entre accuracy (0,78) y macro F1 (0,65) sugiere bajo rendimiento en clases minoritarias.
- Model card autogenerada: no hay información sobre sesgos, dominio de aplicación ni evaluación cualitativa.
- Riesgo de alucinación y sobreajuste: al ser un fine-tune pequeño sobre un dataset desconocido, puede generalizar mal a dominios distintos del de entrenamiento.
- Idiomas no confirmados: aunque el nombre indica chino, no se especifica si el modelo mantiene capacidades en otros idiomas tras el fine-tune.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el modelo antes de producción.
- Sin versiones cuantizadas oficiales: el despliegue en entornos con llama.cpp u Ollama requiere conversión manual.
- Fecha de creación futura (2026-12-13): metadato anómalo que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/fwheel/my-chinese-emotion-qwen
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
