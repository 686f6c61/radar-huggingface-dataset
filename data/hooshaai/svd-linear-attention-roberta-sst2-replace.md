# Hooshaai/svd-linear-attention-roberta-sst2-replace

## Resumen

`Hooshaai/svd-linear-attention-roberta-sst2-replace` es un checkpoint de clasificación de texto derivado de `FacebookAI/roberta-base` y ajustado sobre el conjunto SST-2 (análisis de sentimiento binario en inglés). Lo publica el usuario Hooshaai dentro de un proyecto de investigación sobre compresión de modelos mediante descomposición en valores singulares (SVD) y mecanismos de atención lineal, con el módulo experimental denominado "replace".

El checkpoint reporta una precisión del 92,89 % y un F1 de 0,9292 en la validación de SST-2, con una pérdida de validación de 0,2026 y estado de verificación "PASS". A pesar del nombre del repositorio y de las etiquetas de compresión, las métricas de eficiencia publicadas indican que el modelo **no está comprimido**: el número de parámetros es idéntico al original (124 647 170), la tasa de compresión es 1,0x (0,0 %), no hay capas factorizadas y la reducción de FLOPs es del 0,0 %. Es, por tanto, un punto de referencia sin compresión dentro de la línea experimental del autor.

Su relevancia es limitada: se trata de un artefacto de investigación con 6 descargas y 0 likes, sin resultados de benchmarks más allá de SST-2 y sin documentación sobre idiomas o cuantizaciones. Resulta útil únicamente como referencia base para comparar variantes comprimidas del mismo pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder-only) con módulo experimental "replace" |
| Parametros totales | 124 647 170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de evaluación usa `seq_len: 128`) |
| Tipos de cuantizacion | no disponible (la evaluación se ejecutó en fp16) |
| Idiomas soportados | no disponible (el ajuste se realizó sobre SST-2, en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors / formato de `transformers` (tamaño del repo: 0,0 GB según la ficha de HF) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un transformer encoder-only de 12 capas y 125 M de parámetros con tokenización BPE y preentrenamiento enmascarado sobre corpus en inglés. Sobre esa base se aplica el módulo "replace" del framework SVD del autor, que en esta ejecución no introduce factorización ni reducción de parámetros: las métricas confirman 0 capas factorizadas, 0 capas de respaldo (fallback) y un error de reconstrucción promedio no disponible.

El ajuste se realizó sobre SST-2 con la configuración registrada en la model card: `finetune_mode: head`, 200 pasos de ajuste, `batch_size: 8`, `learning_rate: 0.0002`, optimizador AdamW, `weight_decay: 0.01`, precisión fp16, `seq_len: 128` y semilla 42. La configuración también declara hiperparámetros de LoRA (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) y de múltiples métodos de compresión (ASVD, ADMM, ARMOR, ASTRO, CoOPQ, entre otros), aunque las métricas finales indican que ninguno produjo reducción efectiva en este checkpoint. No se documenta destilación KL (`kl_distill: false`) ni pasos de recuperación (`recovery_steps: 0`).

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) en inglés, entrenada específicamente sobre SST-2.
- Generación de etiquetas de sentimiento positivo/negativo con probabilidades asociadas a través de la cabeza de clasificación.
- Procesamiento de secuencias de hasta al menos 128 tokens en la configuración evaluada.
- Inferencia en fp16 compatible con la librería `transformers` y con Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de generación de texto libre, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- No se documenta soporte multilingüe más allá del inglés implícito en RoBERTa y SST-2.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con una precisión reportada del 92,89 % en SST-2, adecuado para pipelines de moderación o análisis de opinión por lotes.
- Monitorización de redes sociales: permite etiquetar menciones o publicaciones en inglés como positivas o negativas, con un throughput medido de 14 415 tokens/s en el entorno de evaluación del autor.
- Filtrado previo en pipelines de datos: como clasificador rápido y ligero (125 M de parámetros, 335 MB de VRAM pico), puede descartar o priorizar documentos según polaridad antes de pasarlos a un modelo mayor.
- Línea base de investigación en compresión: sirve como referencia sin compresión (1,0x, 0 % de reducción de FLOPs) para comparar variantes SVD o de atención lineal del mismo framework.
- Clasificación de encuestas abiertas: etiquetado automático de respuestas textuales breves en inglés para agregar métricas de satisfacción.
- Servicio de inferencia ligero: desplegable con Text Embeddings Inference o `transformers` en CPU o GPU de gama baja gracias a su tamaño reducido y a la licencia MIT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 92,89 % |
| F1 | 0,9292 |
| Precision | 0,929 |
| Recall | 0,9291 |
| Validation loss | 0,2026 |
| Estado de verificación | PASS |
| Fecha de evaluación | 2026-09-24 |
| VRAM pico | 335,13 MB |
| Throughput de inferencia | 14 415,31 tokens/s |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE completo, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: 335,13 MB en el entorno de evaluación del autor (fp16, batch pequeño).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y también en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `transformers` (librería declarada), Text Embeddings Inference (etiqueta `text-embeddings-inference`), y en general servidores compatibles con modelos de clasificación de Hugging Face.
- Latencia y throughput: 14 415,31 tokens/s medidos en el entorno del autor; no se especifica la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-roberta-sst2-replace | 124,6 M | no disponible (eval. a 128) | 92,89 % | MIT | Hugging Face |
| FacebookAI/roberta-base (sin ajuste SST-2) | 124,6 M | 512 | no disponible | MIT | Hugging Face |
| Modelos RoBERTa ajustados en SST-2 de la comunidad | ~125 M | 512 | no disponible en esta ficha | variable | Hugging Face |

No se dispone de datos verificados de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El checkpoint no aplica compresión real: pese al nombre y las etiquetas de "svd" y "linear-attention", mantiene 124 647 170 parámetros y 0 % de reducción de FLOPs, por lo que no ofrece ventajas de eficiencia frente a `roberta-base`.
- Entrenado y evaluado únicamente en SST-2 (inglés); su comportamiento fuera de ese dominio o en otros idiomas no está documentado.
- Riesgo de alucinación no aplicable como tal (es un clasificador), pero sí de clasificaciones erróneas fuera de la distribución de SST-2.
- La model card no documenta sesgos; al heredar de RoBERTa-base, es previsible que arrastre sesgos del corpus de preentrenamiento en inglés.
- El tamaño del repositorio aparece como 0,0 GB en la ficha de Hugging Face, lo que puede indicar pesos no subidos o metadatos incompletos; conviene verificar la disponibilidad real de los archivos antes de usarlo.
- Configuración de evaluación poco reproducible: rutas locales de Windows (`D:\SVD_Project\...`) y gran cantidad de hiperparámetros de métodos no aplicados.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, pero sin garantías.
- No hay información sobre cuantizaciones (GGUF, int8, etc.) ni sobre soporte en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-sst2-replace
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2: https://huggingface.co/datasets/glue (configuración `sst2`)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
