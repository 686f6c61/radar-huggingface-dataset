# Hooshaai/svd-linear-attention-distilbert-mnli-full-flash3-fp8

## Resumen

El modelo `Hooshaai/svd-linear-attention-distilbert-mnli-full-flash3-fp8` es una variante comprimida de DistilBERT orientada a clasificación de texto (NLI, inferencia de lenguaje natural) sobre el corpus GLUE. Lo publica Hooshaai y parte del checkpoint `distilbert/distilbert-base-uncased`, al que aplica una factorización por descomposición en valores singulares (SVD) de las proyecciones de atención (Q, K, V, O) y una cuantización post-entrenamiento en FP8.

La propuesta técnica es reducir el coste de memoria e inferencia de un transformer encoder pequeño (6 capas, 12 cabezas, dimensión oculta 768) sin perder representación, mediante una asignación simétrica de valores singulares (√Σ) que mantiene la estabilidad numérica en FP16. Está pensado para despliegues de clasificación de texto con requisitos de eficiencia, no como modelo generativo.

El repositorio tiene un tamaño de 0.0 GB y muy poca tracción (8 descargas, 0 likes), por lo que debe tratarse como un experimento de compresión más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, 12 cabezas, 768 de dimensión oculta, con proyecciones de atención factorizadas por SVD |
| Parametros totales | 66.955.779 (modelo denso base); parámetros tras factorización: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base usa 512 tokens, pero no se especifica en la ficha) |
| Tipos de cuantizacion | FP8 post-entrenamiento |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | `weights.pt` (checkpoint PyTorch descargado vía `hf_hub_download`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT (`distilbert-base-uncased`), un transformer encoder de 6 capas y 12 cabezas con dimensión oculta 768, afinado para clasificación de secuencias (pipeline `text-classification`) sobre la tarea MNLI de GLUE. Sobre ese checkpoint se aplica una etapa de factorización: las matrices de proyección de atención Q, K, V y O se descomponen mediante SVD con rango adaptativo, y se reasignan los valores singulares con una asignación simétrica √Σ para preservar la estabilidad numérica en FP16 sin perder rango de representación. Adicionalmente se aplica compresión FP8 post-entrenamiento.

La model card indica que el modelo fue "validado" (estado PASS) frente a una línea base densa, pero no documenta el número de tokens de entrenamiento, la composición del dataset más allá de GLUE, ni si hubo ajuste con RLHF o DPO. Tampoco detalla el procedimiento exacto de cuantización FP8 ni el rango adaptativo elegido.

## Capacidades

- Clasificación de texto en inglés, en particular inferencia de lenguaje natural (NLI) sobre MNLI.
- Salida de etiquetas de clasificación con puntuaciones (pipeline `text-classification` de transformers).
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No es un modelo generativo: no produce texto libre, ni razonamiento multi-paso, ni código.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Capacidad multilingüe no disponible: solo inglés.

## Casos de uso

- Clasificación de pares de frases para NLI: el modelo recibe una premisa y una hipótesis y devuelve la relación de inferencia (entailment, neutral, contradiction). Es el uso directo para el que fue afinado sobre MNLI.
- Filtrado de contenido en pipelines de datos: clasificar pares de textos para detectar contradicciones o duplicados semánticos antes de indexar en un buscador o base de conocimiento.
- Moderación y verificación de afirmaciones: comprobar si una afirmación de un usuario es consistente con una fuente de referencia en un sistema de atención al cliente o FAQ.
- Enrutado de consultas en sistemas RAG: usar la clasificación de inferencia para decidir si un documento recuperado responde realmente a la pregunta del usuario antes de generar una respuesta.
- Detección de inconsistencias en documentación técnica: comparar pares de fragmentos (por ejemplo, dos versiones de un manual) para señalar contradicciones.
- Evaluación de calidad de resúmenes o traducciones: medir si una frase generada implica o contradice el texto fuente en pipelines de control de calidad.
- Despliegue en entornos con recursos limitados: al ser un encoder de 6 capas con cuantización FP8, es adecuado para servir clasificación en CPU o GPU de gama baja con baja latencia, siempre que se valide el checkpoint.

## Benchmarks y rendimiento

La model card incluye una tabla de métricas, pero los valores medidos están marcados como "N/A" en el propio documento. Los únicos datos numéricos son los de la línea base densa.

| Metrica | Valor medido | Baseline (denso) | Impacto |
|---|---|---|---|
| Accuracy | N/A% | ~82.00% | Validado (PASS) |
| F1 Score | N/A | ~0.8190 | Representación preservada |
| Rango SVD | adaptive | 768 (completo) | Subespacio truncado |
| Ratio de compresión | 1.00x | 1.00x | Reducción estructurada de huella |
| Parámetros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parámetros (después) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420.0 MB | Sobrecarga de memoria minimizada |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No hay resultados de benchmarks publicados con valores numéricos medidos para el modelo comprimido. El ratio de compresión indicado (1.00x) sugiere que, en la práctica, no se reporta una reducción efectiva de parámetros o huella.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la línea base densa reporta 420.0 MB de VRAM pico. Con cuantización FP8 el consumo debería ser inferior, pero no se ha medido.
- GPU recomendadas: no disponibles. Por el tamaño del modelo (encoder de ~67M parámetros), cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del backbone.
- Opciones de despliegue: transformers (carga vía `AutoModelForSequenceClassification`), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles. No se documenta soporte de vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles; la tabla de la model card deja throughput como "N/A tok/s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-flash3-fp8 | 66.955.779 (denso base); tras factorización no disponible | no disponible | Accuracy y F1 no reportados; baseline denso ~82.00% / ~0.8190 | MIT | Hugging Face (8 descargas) |
| distilbert/distilbert-base-uncased | 66M | 512 tokens | Ampliamente validado en GLUE | Apache 2.0 | Hugging Face, muy extendido |
| distilbert-base-uncased-finetuned-sst-2-english | 66M | 512 tokens | Buen rendimiento en clasificación de sentimiento | Apache 2.0 | Hugging Face, muy extendido |
| roberta-base (MNLI fine-tuned) | 125M | 512 tokens | Superior a DistilBERT en MNLI | MIT | Hugging Face |

La comparativa se basa en el modelo base declarado (`distilbert-base-uncased`) y en alternativas estándar de clasificación de texto; no hay datos medidos del modelo comprimido para comparar rendimiento real.

## Limitaciones y advertencias

- Los valores de accuracy, F1, parámetros tras factorización, VRAM y throughput están marcados como "N/A" en la propia model card: no hay evidencia numérica de que la compresión preserve el rendimiento.
- El ratio de compresión reportado es 1.00x, lo que sugiere que la reducción de huella no es efectiva en los datos publicados.
- Solo soporta inglés; no hay capacidades multilingües.
- Es un modelo de clasificación, no generativo: no debe usarse para generación de texto, razonamiento ni código.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas en NLI fuera de la distribución de MNLI.
- La licencia es MIT, permisiva para uso comercial, pero el modelo base DistilBERT tiene su propia licencia (Apache 2.0) que conviene verificar.
- El repositorio tiene 0.0 GB de tamaño declarado y muy poca tracción (8 descargas, 0 likes); no hay evidencia de mantenimiento ni de validación independiente.
- El procedimiento de carga en la model card descarga `weights.pt` manualmente con `torch.load`, lo que no es el flujo estándar de `AutoModelForSequenceClassification`; conviene revisar la compatibilidad real con el pipeline de transformers.
- La cita asociada es un preprint de 2026 de Hoosha AI Research Team; no se ha verificado su publicación ni revisión por pares.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-flash3-fp8
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
