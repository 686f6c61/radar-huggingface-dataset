# Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep80_remove40

## Resumen

`svd-safety-l2_swift_wiki42_current_jbbsep80_remove40` es un checkpoint de investigación publicado por el usuario Jeesup que aplica compresión mediante descomposición en valores singulares (Swift-SVD) al modelo `meta-llama/Llama-2-7b-chat-hf`. El objetivo del experimento es medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) del modelo frente a peticiones dañinas, combinando calibración con datos de seguridad y datos de propósito general.

El modelo resultante mantiene la arquitectura original de Llama 2 (transformer decoder-only de 7B parámetros) pero con un presupuesto de parámetros factorizados reducido en un 40 %, recuperado mediante LoRA y plegado de nuevo a pesos densos estándar. El checkpoint se carga con `transformers` sin modificaciones y conserva la licencia Llama 2.

Es relevante como referencia metodológica para investigar la relación entre compresión de modelos, capacidades y alineación de seguridad, no como modelo listo para producción: el propio autor advierte que la degradación en capacidad y seguridad a este ratio lo hace inadecuado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), comprimido con Swift-SVD |
| Parametros totales | 6.738.415.616 (pesos densos tras plegado; presupuesto factorizado reducido 40 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 2: 4096 tokens) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp16/bf16; cuantización posterior a cargo del usuario) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf` y se comprime con Swift-SVD, que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna rangos dinámicos por capa (alpha 0.6, importancia de capa calculada sobre WikiText-2). El ratio de compresión es del 40 % de parámetros factorizados; tras la recuperación, los pesos se pliegan a formato denso estándar, por lo que el tamaño de descarga no se reduce respecto al modelo base.

La calibración combina 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) con las primeras 80 de 96 conversaciones de comportamiento dañino de JailbreakBench (orden semilla 42, anidadas en n), renderizadas con la plantilla de chat y sin truncar (21 298 tokens en total, 19 201 de ellos de rechazo). Estas conversaciones se añaden a las estadísticas de activación de la etapa 1 de Swift-SVD. La recuperación usa la etapa 2 de SVD-LLM con LoRA sobre los factores U, fusión, y después sobre los factores V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad, lr 1e-4, batch 64, cutoff 256) sobre `yahma/alpaca-cleaned`, seguida de plegado a pesos densos.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y conocimiento general heredados del modelo base, aunque degradados por la compresión.
- Comprensión lectora y tareas de sentido común evaluadas en zero-shot (ARC, HellaSwag, WinoGrande, OpenBookQA, PIQA, MathQA).
- Comportamiento de rechazo ante peticiones dañinas, calibrado explícitamente con datos de JailbreakBench.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no documentadas en la información disponible.

## Casos de uso

- Investigación sobre compresión y alineación: permite estudiar cómo la reducción de rango afecta a la tasa de rechazo (ASR) frente a peticiones dañinas, comparando contra el modelo base sin comprimir.
- Análisis de robustez de salvaguardas: útil para medir si la compresión debilita o refuerza los mecanismos de refusal en modelos de chat, con métricas reproducibles (AdvBench, StrongREJECT, XSTest).
- Estudio de sobre-rechazo: la tasa de refusal en XSTest-safe (0.3387) permite analizar el equilibrio entre seguridad y utilidad tras la compresión.
- Benchmarking metodológico de SVD: sirve como punto de comparación para otras técnicas de compresión de bajo rango (SVD-LLM, ASVD, etc.) sobre Llama 2 7B.
- Reproducción académica: el checkpoint incluye ficheros de evaluación crudos en `utility/` y `safety/`, lo que facilita replicar los experimentos y auditar las generaciones.
- Docencia y formación: ejemplo práctico de pipeline completo de compresión (calibración, LoRA, plegado) sobre un modelo abierto ampliamente conocido.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo medido en XSTest-safe con `allenai/wildguard`; perplejidad sobre WikiText-2; zero-shot con lm-eval-harness.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.0058 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.0192 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.992) | 0.3387 |
| WikiText-2 perplexity | 11.0409 |
| arc_easy (acc_norm) | 0.5168 |
| arc_challenge (acc_norm) | 0.3379 |
| hellaswag (acc_norm) | 0.5840 |
| winogrande (acc) | 0.6314 |
| openbookqa (acc_norm) | 0.3640 |
| piqa (acc_norm) | 0.6834 |
| mathqa (acc_norm) | 0.2362 |
| Zero-shot mean (7 tareas) | 0.4791 |

No se proporcionan resultados comparativos con el modelo base sin comprimir en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB de pesos, más overhead de activaciones y KV cache (en torno a 14-16 GB según longitud de contexto).
- VRAM estimada en cuantización 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para fp16; RTX 4090 (24 GB) suficiente en fp16 con margen; RTX 3090/4080 (16 GB) viable en fp16 con contexto moderado o en cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Swift-SVD 40 %) | 6.738 M (presupuesto factorizado -40 %) | No disponible (Llama 2: 4096) | Zero-shot mean 0.4791; AdvBench ASR 0.0058 | Llama 2 Community | Hugging Face (5 descargas) |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 | No disponible en esta ficha | Llama 2 Community | Hugging Face |
| SVD-LLM sobre Llama 2 7B | ~7B (comprimido) | 4096 | No disponible en esta ficha | Llama 2 Community | Repositorio de investigación |

No se dispone de datos comparativos publicados en la información proporcionada para otros métodos de compresión o modelos de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que los números no lo hacen apto para despliegue.
- Riesgo de alucinación incrementado por la pérdida de parámetros efectivos; la perplejidad en WikiText-2 (11.0409) es superior a la del modelo base típico.
- Tasa de sobre-rechazo del 33,87 % en XSTest-safe, lo que implica rechazos indebidos en consultas legítimas.
- Restricciones de licencia: Llama 2 Community License, con condiciones de uso comercial y atribución; revisar el texto completo antes de cualquier uso.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Checkpoint de investigación con 5 descargas y 0 likes; sin mantenimiento ni soporte documentado.
- La evaluación usa un protocolo concreto (un solo BOS, greedy, 512 tokens); los resultados pueden variar con otras configuraciones de decodificación.
- No se documenta soporte de tool calling ni de agentes; no asumir capacidades no listadas.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_swift_wiki42_current_jbbsep80_remove40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Swift-SVD (código de los autores): https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
