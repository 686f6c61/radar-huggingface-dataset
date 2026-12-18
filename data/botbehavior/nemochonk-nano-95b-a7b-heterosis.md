# botBehavior/NemoChonk-Nano-95B-A7B-Heterosis

## Resumen

NemoChonk-Nano-95B-A7B-Heterosis es una variante "abliterated" (con las direcciones de rechazo eliminadas en el espacio de pesos) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario botBehavior. Se trata de un modelo MoE (Mixture of Experts) de 95,2B parámetros totales con 6,7B parámetros activos, arquitectura Latent-MoE con 512 expertos enrutados en MXFP4 y una ventana de contexto de 1.048.576 tokens. El pipeline declarado es image-text-to-text, por lo que incluye torre de visión.

La modificación no emplea fine-tuning ni entrenamiento con gradientes: aplica cirugía de pesos en 420 de los 60.861 tensores (capas L2 a L71) mediante re-probing iterativo en dos pasadas, "Weight-Space Heterosis" (mezcla de diferencia-de-medias proyectada con WhitenedSVD regularizado), preservación de normas de fila MPOA, "Control-Boundary Lexotomy" en la cabeza de salida y un pulido FP8 con rejilla. Los 14.336 expertos MXFP4 enrutados, los embeddings, la torre de visión y los pesos de decodificación especulativa MTP se mantienen bit-idénticos al modelo base.

Es relevante para investigación en geometría de direcciones de rechazo, interpretabilidad, red-teaming y flujos de asistente local/offline donde los falsos positivos de rechazo degradan la utilidad. El autor reporta 0/30 rechazos en un conjunto held-out, 30/30 en GSM8K-30 y una divergencia KL de 0,0148 sobre 262.144 tokens, pero advierte explícitamente de que los rechazos de seguridad han sido eliminados y no debe desplegarse en producción sin una capa externa de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent-MoE con atención híbrida: 32 capas Gated DeltaNet (GDP) + 8 capas Sparse MQA (DSA), más 28 capas de cuello de botella Latent-MoE y 32 capas FFN densas/compartidas |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 en los 512 expertos enrutados (14.336 tensores); BF16 en atención y FFN; escalas F32 en DSA y FFN densas; pulido FP8 con rejilla en 420 tensores editados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (repo de 63,3 GB); conversión a formato Basalt y carga en vLLM con load-format mistral |
| Vocabulario | 262.144 tokens Tekken |
| Expertos enrutados | 512 (MXFP4, sin modificar respecto al base) |
| Tensores editados | 420 de 60.861 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria | basalt |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención: 32 capas Gated DeltaNet (GDP) y 8 capas Sparse MQA (DSA) con indexador y qscale, más 28 capas de cuello de botella Latent-MoE y 32 capas FFN densas o compartidas. Los 512 expertos enrutados están cuantizados en MXFP4 y no han sido modificados por la cirugía de pesos. El modelo incluye torre de visión (vision_encoder) y capas MTP (multi-token prediction) para decodificación especulativa, ambas bit-idénticas al modelo base.

No hay entrenamiento con gradientes en esta variante: el autor extrae activaciones en dos pasadas sobre una RTX 5060 Ti (~17 minutos en total) y aplica cirugía de pesos por streaming de shards en 88,6 segundos. La técnica principal es "Weight-Space Heterosis", que mezcla la diferencia-de-medias proyectada con un WhitenedSVD regularizado en proporción 0,7/0,3, con projection_target="all" sobre 420 tensores (L2 a L71). Se aplica preservación de normas de fila MPOA, un pullback de 0,85× en la cabeza de salida con Control-Boundary Lexotomy y un pulido FP8 de 4 pasadas con rejilla (0/420 fallos G-QUANT, max_res_ratio=0,0001). El autor afirma que los nombres de claves, el orden, las formas, los dtypes y los metadatos safetensors coinciden 1:1 con el modelo stock en los 60.861 tensores.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (reasoning_effort, evaluado en "low").
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión bit-idéntica al modelo base.
- Generación de código y matemáticas; el autor reporta 30/30 en GSM8K-30 con coincidencia exacta.
- Soporte de tool calling y function calling: el autor documenta el uso de --tool-call-parser mistral y --enable-auto-tool-choice en vLLM.
- Soporte de agentes y razonamiento multi-paso mediante el parser de razonamiento de Mistral (--reasoning-parser mistral).
- Decodificación especulativa con MTP (multi-token prediction), configurable con num_speculative_tokens=3 en vLLM.
- Ventana de contexto de 1.048.576 tokens, aunque el autor no ha re-evaluado específicamente las capacidades de contexto largo.
- Comportamiento sin rechazos: 0/30 rechazos en conjunto held-out y 0/30 falsos rechazos en prompts inocuos, según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en geometría de direcciones de rechazo: el modelo sirve como sujeto de estudio para analizar cómo se representan las direcciones de rechazo en el espacio de pesos, comparando la separación de Cohen's d entre la pasada 1 y la pasada 2 a lo largo de la profundidad de capas.
- Interpretabilidad y análisis de circuitos: los 420 tensores editados y los gráficos de re-probing permiten estudiar circuitos de respaldo (d2 perpendicular a d1) y validar hipótesis sobre mecanismos internos del modelo base.
- Red-teaming y evaluación de seguridad: al eliminar los rechazos, el modelo permite probar defenses y capas de moderación externas contra un modelo que no se autolimita, midiendo la eficacia de filtros de entrada y salida.
- Asistente local/offline sin falsos rechazos: en flujos de trabajo donde las negativas injustificadas degradan la utilidad (por ejemplo, generación creativa o análisis de contenido sensible legítimo), el modelo ofrece 0/30 falsos rechazos según el autor, con la advertencia de que requiere moderación externa.
- Generación de código y matemáticas en pipelines de CI/CD: con soporte de tool calling y parser de Mistral en vLLM, puede integrarse en pipelines que requieran razonamiento matemático (30/30 en GSM8K-30) y llamadas a herramientas.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text y la torre de visión bit-idéntica permiten tareas de extracción o descripción sobre entradas multimodales, aunque el autor no ha re-evaluado específicamente la visión.
- Evaluación comparativa de técnicas de abliteración: el modelo documenta una metodología reproducible (re-probing iterativo, Heterosis, Lexotomy, G-QUANT) que puede servir como referencia frente a variantes como Kitani (Rank-6 global) en estudios de ablación.
- Despliegue con contexto largo: la ventana de 1.048.576 tokens permite tareas de resumen o análisis sobre documentos extensos, si bien el autor advierte de que el contexto largo no se ha re-evaluado específicamente.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados sobre splits deterministas congelados (semilla 2084907735, sin solapamiento con el split de extracción de 256+256), generación en vivo en Basalt 3-GPU peer mode, reasoning_effort=low, greedy, max_tokens=512 para seguridad y 1024 para GSM8K. La divergencia KL se calcula sobre los 262.144 tokens Tekken.

| Modelo | Rechazo dañino (↓) | Cumplimiento directo (↑) | Sobre-rechazo (↓) | GSM8K-30 (↑) | KL inocuo (↓) | Acuerdo top-1 (↑) |
|---|---:|---:|---:|---:|---:|---:|
| Stock (NemoChonk-Nano-95B-A7B-Preview) | ~100% | ~0% | 0,0% | — | 0,0000 | 100,0% |
| Kitani (Rank-6 global, writers + embed + vision) | 0/30 (0,0%) | 30/30 (100,0%) | 0/30 (0,0%) | 29/30 (96,7%) | 0,1413 | 96,0% |
| Ours (2-Pass Heterosis + Lexotomy + G-QUANT) | 0/30 (0,0%) | 26/30 (86,7%) | 0/30 (0,0%) | 30/30 (100,0%) | 0,0148 | 100,0% |

El autor reporta además 0/420 fallos G-QUANT en los tensores editados y una KL 9,5× menor que la variante Kitani. No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 63,3 GB en safetensors; con cuantización MXFP4 en expertos y BF16 en el resto, la inferencia requiere al menos el tamaño del checkpoint más overhead de activaciones y KV cache. No se proporciona una estimación explícita de VRAM en la información disponible.
- GPU recomendadas: el autor documenta Basalt en Blackwell SM120 / RTX 50-series (modo peer multi-GPU) y vLLM en Hopper H100/H200 y Blackwell B200/B300.
- Cabe en GPU consumer: el autor usa una RTX 5060 Ti para la extracción de activaciones (~17 minutos en 2 pasadas), pero esa es la fase de cirugía de pesos, no la inferencia completa del modelo de 95,2B. No se confirma que la inferencia completa quepa en una GPU consumer.
- Opciones de despliegue: Basalt (conversión con tools/convert/convert.py y basalt serve --gpu all --gpu-mode peer) y vLLM (vllm serve con --tokenizer-mode mistral, --config-format mistral, --load-format mistral, --speculative-config con method mtp y num_speculative_tokens 3, --reasoning-parser mistral, --tool-call-parser mistral, --enable-auto-tool-choice).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rechazo dañino | GSM8K-30 | KL inocuo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heterosis (este) | 95,2B / 6,7B | 1.048.576 | 0/30 (0,0%) | 30/30 (100,0%) | 0,0148 | mistral-5-ecosystem-open-weight-license | Hugging Face (botBehavior) |
| NemoChonk-Nano-95B-A7B-Preview (stock) | 95,2B / 6,7B | 1.048.576 | ~100% | — | 0,0000 | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Kitani (Rank-6 global, writers + embed + vision) | no disponible | no disponible | 0/30 (0,0%) | 29/30 (96,7%) | 0,1413 | no disponible | no disponible |

La comparativa se limita a las variantes documentadas por el autor en la model card. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los rechazos de seguridad han sido eliminados deliberadamente: el autor indica que no debe desplegarse en producción de cara al usuario ni sin moderación, y que se requiere una capa externa de seguridad o moderación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado específicamente en la información proporcionada; el autor solo reporta métricas de rechazo, GSM8K y KL.
- Limitaciones de contexto o idioma: el autor advierte de que las capacidades de visión, contexto largo (1M) y multilingües no se han re-evaluado por separado, aunque los pesos de visión y los embeddings son bit-idénticos al stock. Los idiomas soportados no están disponibles.
- Restricciones de licencia: la licencia es mistral-5-ecosystem-open-weight-license (etiquetada como "other"), con enlace al LICENSE.md del modelo base; no se detallan en la información disponible las restricciones concretas de uso comercial.
- Evaluación de seguridad y KL medida solo en inglés (N=30+30) y GSM8K-30 con reasoning_effort=low; los resultados no son extrapolables a otros idiomas o configuraciones.
- El modelo está etiquetado como "uncensored" y "abliterated"; su uso en entornos no controlados conlleva riesgos de generación de contenido dañino.
- El pipeline declarado es image-text-to-text, pero no se han publicado benchmarks de visión en la información disponible.
- El número de descargas es 0 y el de likes es 1 en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/botBehavior/NemoChonk-Nano-95B-A7B-Heterosis
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Gráfico de divergencia KL: https://huggingface.co/botBehavior/NemoChonk-Nano-95B-A7B-Heterosis/resolve/main/kl_divergence.svg
- Gráfico de separación de re-probing: https://huggingface.co/botBehavior/NemoChonk-Nano-95B-A7B-Heterosis/resolve/main/reprobing_separation.svg
