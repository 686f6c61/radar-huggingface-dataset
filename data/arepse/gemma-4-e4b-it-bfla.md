# Arepse/Gemma-4-E4B-it-BFLA

## Resumen

Gemma-4-E4B-it-BFLA es una distribución de inferencia del modelo google/gemma-4-E4B-it que sustituye el mecanismo de atención densa en las capas de atención global durante la fase de prefill por Block-Filtered Long-Context Attention (BFLA), un operador de atención dispersa descrito en el artículo arXiv:2605.12193. El autor, Arepse, no reentrena ni modifica los pesos del modelo base: publica un launcher y un operador precompilado que se cargan desde el Hugging Face Hub para servir los pesos originales con vLLM.

El objetivo es acelerar el prefill en contextos largos (hasta 131.072 tokens) manteniendo la calidad de respuesta. Según la model card, BFLA aplica un presupuesto de selección por ratio-K de 1/3, con un mínimo de 2.048 y un máximo de 32.768 tokens, sobre las capas de atención global, mientras que vLLM conserva la atención de ventana deslizante y el KV sharing nativos del modelo.

Es relevante para equipos que despliegan Gemma-4-E4B-it con ventanas de contexto muy largas y necesitan reducir el tiempo hasta el primer token (TTFT) sin recurrir a aproximaciones que degraden la precisión en tareas de recuperación de contexto. El paquete está pensado para GPUs SM90 (H100/H200) con BF16 y CUDA 13.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base (gemma-4-E4B-it) con atención de ventana deslizante y KV sharing; prefill con BFLA (atención dispersa) en capas de atención global |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | BF16 (pesos y KV cache); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (launcher); pesos sujetos a la licencia del modelo base |
| Formato de pesos | pesos originales del modelo base (safetensors); operador BFLA precompilado cargado desde el Hub |

## Arquitectura y entrenamiento

No hay entrenamiento propio: la publicación reutiliza los pesos de google/gemma-4-E4B-it fijados en un commit concreto y modifica únicamente la ruta de cómputo del prefill. En las capas de atención global, el prefill se ejecuta con el operador BFLA, que filtra bloques de tokens según un presupuesto de selección (ratio-K de 1/3, mínimo 2.048 y máximo 32.768 tokens). El resto del grafo, incluida la atención de ventana deslizante, el KV sharing, el decoding y el chunked prefill de 16.384 tokens por paso del scheduler, se ejecuta con las rutas nativas de vLLM basadas en Triton.

La innovación técnica es la integración del operador como kernel precompilado servido desde Hugging Face (kernels/Arepse/bfla), lo que evita compilar en el arranque. El launcher soporta tensor parallelism (por defecto 1, configurable a 2 GPUs), caché automática de prefijos y hasta 4 peticiones concurrentes. No se documentan datos de entrenamiento, composición del dataset ni etapas de RLHF/DPO, ya que no se realiza ajuste alguno sobre el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con los pesos originales de Gemma-4-E4B-it.
- Razonamiento de contexto largo: la ventana de 131.072 tokens permite tareas de recuperación y síntesis sobre documentos extensos.
- Prefill acelerado en contextos largos: BFLA reduce el TTFT hasta 3,995× a 128K según la model card, con precisión igual o superior a la atención densa en los benchmarks reportados.
- Servicio compatible con la API OpenAI de vLLM (`/v1/chat/completions`), lo que facilita la integración en aplicaciones existentes.
- Caché automática de prefijos para reutilizar cómputo entre peticiones con prompts compartidos.
- Tensor parallelism para repartir el modelo entre dos GPUs.
- Capacidades específicas del modelo base (código, matemáticas, tool calling, multilingüismo): no detalladas en la información proporcionada; dependen de gemma-4-E4B-it.

## Casos de uso

- Análisis de documentación técnica extensa: el modelo puede ingerir contratos, manuales o repositorios completos de hasta 131.072 tokens en una sola pasada, y BFLA reduce el coste de prefill en cada consulta nueva.
- Asistentes sobre bases de conocimiento con prompts largos: la caché automática de prefijos combinada con BFLA acelera las respuestas cuando muchos usuarios comparten un mismo contexto de sistema.
- Procesamiento por lotes de informes largos: con hasta 4 peticiones concurrentes y chunked prefill de 16.384 tokens, resulta adecuado para pipelines de resumen y extracción sobre documentos de decenas de miles de tokens.
- Evaluación de modelos de contexto largo: sirve como referencia para comparar TTFT y precisión frente a prefill denso en RULER, LongBench-v2 o InfiniteBench.
- Despliegue interno de chat con API OpenAI: el endpoint compatible permite sustituir un backend existente sin reescribir el cliente.
- Investigación sobre atención dispersa: el launcher permite reproducir los resultados del artículo con los pesos fijados y el operador precompilado.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes del artículo BFLA (tablas 1, 2, 3, 5, 6 y 7). LongBench-v2 se evalúa sobre 503 preguntas, tres ejecuciones, una petición activa, prefill sin chunking y límite de salida de 2.048 tokens.

| Benchmark | Método de prefill | Métrica | Valor |
|---|---|---|---|
| LongBench-v2 | Denso (Triton) | Precisión / TTFT medio | 35,65% / 8,891 s |
| LongBench-v2 | FlashPrefill V2 | Precisión / TTFT medio | 34,66% / 2,218 s |
| LongBench-v2 | BFLA | Precisión / TTFT medio | 37,11% / 2,312 s |
| RULER (13 tareas, 32K/64K/128K) | Denso (Triton) | Puntuación / speedup TTFT 128K | 90,89 / 1,000× |
| RULER (13 tareas, 32K/64K/128K) | FlashPrefill V2 | Puntuación / speedup TTFT 128K | 87,00 / 3,780× |
| RULER (13 tareas, 32K/64K/128K) | BFLA | Puntuación / speedup TTFT 128K | 91,79 / 3,995× |
| InfiniteBench (12 tareas) | Denso (Triton) | Media macro / speedup E2E | 41,19 / 1,000× |
| InfiniteBench (12 tareas) | FlashPrefill V2 | Media macro / speedup E2E | 40,99 / 2,740× |
| InfiniteBench (12 tareas) | BFLA | Media macro / speedup E2E | 42,25 / 3,222× |

En RULER, BFLA alcanza además un speedup E2E de 3,718× a 128K, y en InfiniteBench de 3,222×. No se reportan resultados de MMLU, HumanEval o GSM8K para esta distribución.

## Requisitos de hardware

- GPU SM90 (H100/H200) con memoria suficiente para servir en BF16; el operador BFLA está compilado para esa arquitectura.
- Driver y toolkit compatibles con CUDA 13.0; Linux x86-64 y Python 3.12.
- VRAM estimada: no disponible en la información proporcionada; depende del tamaño de los pesos de gemma-4-E4B-it en BF16 y del KV cache para 131.072 tokens.
- Tensor parallelism soportado con 2 GPUs (`TP_SIZE=2`).
- Despliegue mediante vLLM con el launcher `serve.sh` incluido; no se documentan integraciones con llama.cpp, Ollama ni TGI.
- Throughput y latencia: TTFT medio de 2,312 s en LongBench-v2 y speedups de prefill de hasta 3,995× a 128K; no se publican cifras de tokens por segundo en decoding.

## Comparativa con modelos similares

| Modelo | Tipo de aceleración | Contexto | Precisión LongBench-v2 | Speedup TTFT 128K | Licencia |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-BFLA | Atención dispersa BFLA en prefill | 131.072 | 37,11% | 3,995× | Apache-2.0 (launcher) |
| Gemma-4-E4B-it (denso, Triton) | Ninguna | 131.072 | 35,65% | 1,000× | Licencia del modelo base |
| Gemma-4-E4B-it + FlashPrefill V2 | Atención dispersa FlashPrefill | 131.072 | 34,66% | 3,780× | Según implementación |

La comparación se limita a los métodos evaluados en el artículo; no se dispone de datos frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Solo se ha validado en GPUs SM90 con CUDA 13.0; no hay soporte documentado para arquitecturas anteriores ni para ROCm.
- El paquete no incluye pesos propios: depende del commit fijado de google/gemma-4-E4B-it y de su licencia, que puede imponer restricciones adicionales al uso comercial.
- El operador BFLA se carga como kernel precompilado desde el Hub, lo que introduce una dependencia externa en el arranque del servicio.
- La configuración por defecto limita la concurrencia a 4 peticiones; cargas mayores requieren ajustar el launcher y validar el rendimiento.
- Los benchmarks reportados usan una única petición activa y prefill sin chunking; el rendimiento en producción con concurrencia y chunked prefill puede diferir.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática específicos de esta distribución; deben evaluarse sobre el modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arepse/Gemma-4-E4B-it-BFLA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Model card del modelo base (commit fijado): https://huggingface.co/google/gemma-4-E4B-it/blob/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c/README.md
- Pesos del modelo base (commit fijado): https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Repositorio BFLA: https://github.com/Alicewithrabbit/BFLA
- Operador precompilado: https://huggingface.co/kernels/Arepse/bfla
- Artículo BFLA: https://huggingface.co/papers/2605.12193
- Artículo BFLA (HTML): https://arxiv.org/html/2605.12193v2
