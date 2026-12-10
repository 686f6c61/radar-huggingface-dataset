# dongheng/Qwen3.5-2B-NVFP4-QAD

## Resumen

Qwen3.5-2B-NVFP4-QAD es un checkpoint cuantizado del modelo multimodal Qwen/Qwen3.5-2B, publicado por el usuario dongheng. No es un modelo entrenado desde cero, sino el resultado de aplicar destilación consciente de cuantización (QAD, quantization-aware distillation) sobre un checkpoint previamente cuantizado en formato NVFP4 (PTQ). El profesor es el Qwen3.5-2B original en BF16 y el estudiante es la versión cuantizada, entrenada para reproducir la distribución de siguiente token del profesor.

La relevancia del checkpoint está en que recupera buena parte de la calidad perdida por la cuantización post-entrenamiento: en MATH-500 pasa del 49,5 del PTQ al 63,6 (frente a 64,0 del BF16) y en AIME25 del 11,5 al 26,7 (frente a 26,9 del BF16), con una divergencia KL de 0,0095 respecto al original. El modelo conserva la torre de visión del Qwen3.5-2B, por lo que mantiene la modalidad image-text-to-text, y se sirve con vLLM 0.32 usando kernels Marlin W4A16 para las capas NVFP4 y CUTLASS FP8 para las capas de atención.

El checkpoint tiene 2.782.629.184 parámetros totales (de los cuales 1,88B son pesos del modelo de lenguaje entrenados) y un repositorio de 3,1 GB. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 6 capas de atención completa + 18 capas de atención lineal (Gated DeltaNet), más torre de visión y cabeza MTP |
| Parametros totales | 2.782.629.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (MLP y lm_head), FP8 W8A8 (atención completa y atención lineal), KV cache FP8 E4M3, resto en BF16 |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, ModelOpt export_hf_checkpoint) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida: 6 capas con atención completa y 18 capas con atención lineal basada en Gated DeltaNet, además de una torre de visión y una cabeza MTP (multi-token prediction). La cuantización replica el esquema del checkpoint PTQ de partida: las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) de las 24 capas y el `lm_head` (desacoplado del embedding) usan NVFP4 W4A16 con pesos E2M1, escala E4M3 por cada 16 pesos y escala FP32 por tensor, con activaciones en BF16. Las proyecciones de atención completa (`q/k/v/o_proj`, 6 capas) y de atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`, 18 capas) usan FP8 W8A8 con escalas estáticas por tensor. El embedding de tokens, `in_proj_a/b`, `conv1d`, normas, `A_log` y `dt_bias` permanecen en BF16.

El entrenamiento QAD se realizó con ModelOpt 0.48.0 sobre 2 × L40S de 48 GB durante 4,6 horas. Se entrenaron los 1,88B de pesos del modelo de lenguaje (incluido el embedding, compartido con `lm_head` durante el entrenamiento) con pesos maestros en FP32 y autocast BF16, usando estimador straight-through para atravesar los cuantizadores. Las escalas de cuantización quedaron fijas y son idénticas bit a bit a las del checkpoint PTQ (302 tensores de escala sin cambios). El profesor fue el Qwen3.5-2B en BF16 congelado en una segunda GPU, y la pérdida fue KL(profesor ‖ estudiante) sobre el vocabulario completo de 248.320 tokens, a temperatura 1, en cada token de respuesta. Los prompts fueron 6.930 prompts del primer turno de usuario de una muestra aleatoria de `allenai/tulu-3-sft-mixture` (semilla 0, revisión `b14afda6`), descartando prompts de identidad y los de más de 1.024 tokens; las respuestas las generó el propio modelo BF16 en vLLM en modo thinking, con muestreo T=1 y hasta 3.072 tokens nuevos (el 77% alcanzó el tope). En total, 20,0M tokens (18,9M de respuesta), 1 época, 217 pasos de optimizador × 32 secuencias, AdamW con β=(0,9; 0,999), weight decay 0, gradient clip 1,0, learning rate 3e-6 con warmup lineal del 5% y decaimiento coseno.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con trazas de razonamiento largas (hasta 32.768 tokens en las evaluaciones, 65.536 en AIME25).
- Razonamiento matemático y resolución de problemas (MATH-500, AIME25).
- Razonamiento científico y de conocimiento general (GPQA-Diamond).
- Seguimiento de instrucciones estrictas (IFEval, variante prompt strict).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión en BF16 no cuantizada.
- Generación de código: no evaluada explícitamente en la información disponible, pero heredada del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el modo thinking facilita cadenas de razonamiento largas.

## Casos de uso

- Razonamiento matemático asistido: el modelo mantiene un 63,6 en MATH-500 y un 26,7 en AIME25, por lo que es adecuado para tutores o verificadores de problemas que necesiten cadenas de razonamiento largas con coste de inferencia reducido frente al BF16.
- Despliegue en GPUs de gama media con vLLM: al usar NVFP4 W4A16 y FP8 W8A8, reduce el peso de memoria del modelo y permite servir el checkpoint en una sola GPU L40S de 48 GB, con kernels Marlin y CUTLASS en GPUs sin tensor cores FP4.
- Evaluación de calidad de cuantización: sirve como referencia para comparar PTQ frente a QAD en un modelo de 2B, con métricas publicadas (MATH-500, AIME25, GPQA-Diamond, IFEval y KL frente al BF16).
- Asistentes con seguimiento estricto de instrucciones: el 79,0 en IFEval (prompt strict) lo hace utilizable en tareas de formato controlado, extracción estructurada o generación con restricciones de plantilla.
- Procesamiento de documentos con imagen y texto: la torre de visión heredada permite tareas image-text-to-text, como descripción de figuras o respuesta a preguntas sobre capturas, sin cuantizar la parte visual.
- Investigación en destilación de modelos cuantizados: el checkpoint incluye detalles reproducibles (escalas fijas, dataset, hiperparámetros, comparación tensor a tensor) que facilitan replicar el pipeline QAD en otros modelos.
- Prototipado de bajo coste en investigación: con 3,1 GB de repositorio y licencia Apache-2.0, es viable para experimentos académicos que necesiten un modelo multimodal pequeño con razonamiento explícito.

## Benchmarks y rendimiento

Resultados medidos en modo thinking con T=1,0, top_p 0,95, top_k 20, presence penalty 1,5 y tope de 32.768 tokens (65.536 en AIME25); muestras por pregunta: MATH-500 4, AIME25 16, GPQA-Diamond 8, IFEval 4. Las diferencias están emparejadas por pregunta con intervalo de confianza del 95%.

| Modelo | MATH-500 | AIME25 | GPQA-Diamond | IFEval (prompt strict) |
|---|---|---|---|---|
| BF16 original | 64,0 | 26,9 | 60,5 | 79,7 |
| PTQ de partida (NVFP4-PTQ) | 49,5 | 11,5 | 53,7 | 76,4 |
| Este checkpoint (QAD) | 63,6 | 26,7 | 56,0 | 79,0 |
| Diferencia frente a BF16 | −0,4 ± 1,7 | −0,2 ± 2,1 | −4,5 ± 2,6 | −0,7 ± 1,8 |

Divergencia KL frente al BF16 sobre 128 respuestas de GSM8K generadas por el propio BF16, con ambos modelos servidos en vLLM: 0,0095 para este checkpoint (acuerdo top-1 del 96,2%) frente a 0,0223 del PTQ (acuerdo top-1 del 93,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,1 GB en safetensors; con KV cache FP8 y overhead de vLLM, el checkpoint se sirvió en una L40S de 48 GB. No se ha publicado una estimación de VRAM mínima en la información disponible.
- GPU recomendadas: L40S 48 GB (configuración validada con vLLM 0.32); GPUs con tensor cores FP4 aprovechan los kernels nativos NVFP4; en GPUs sin tensor cores FP4, vLLM usa el kernel Marlin W4A16 para las capas NVFP4 y CUTLASS FP8 para las FP8.
- GPU de consumo: no se ha confirmado en la información disponible si cabe en RTX 4090 u otras GPU de consumo; por tamaño de pesos (3,1 GB) es plausible, pero no está verificado.
- Opciones de despliegue: vLLM 0.32 con `kv_cache_dtype="fp8"`, `attention_backend=TRITON_ATTN` y `language_model_only=True`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Entrenamiento: 2 × L40S 48 GB (estudiante en una, profesor en otra), 4,6 horas, una ejecución y una semilla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AIME25 | GPQA-Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3.5-2B-NVFP4-QAD (este) | 2,78B totales (1,88B LM entrenados) | No disponible | 63,6 | 26,7 | 56,0 | Apache-2.0 | Hugging Face |
| Qwen3.5-2B BF16 (base) | 2,78B totales | No disponible | 64,0 | 26,9 | 60,5 | Apache-2.0 | Hugging Face |
| Qwen3.5-2B-NVFP4-PTQ | 2,78B totales | No disponible | 49,5 | 11,5 | 53,7 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible en GPQA-Diamond de −4,5 ± 2,6 puntos frente al BF16, la mayor caída entre los benchmarks publicados; en tareas de razonamiento científico conviene validar el comportamiento antes de producción.
- El entrenamiento QAD se hizo con una única ejecución y una única semilla, sobre 6.930 prompts de un solo dataset (tulu-3-sft-mixture), lo que limita la generalización de las ganancias observadas a otros dominios.
- El 77% de las respuestas de entrenamiento alcanzaron el tope de 3.072 tokens, por lo que la mayor parte de la señal de destilación proviene de los primeros 3k tokens de trazas de razonamiento; el comportamiento en razonamientos más largos no está validado por el entrenamiento.
- El modo thinking y los ajustes de muestreo con los que se midieron los benchmarks (T=1,0, top_p 0,95, top_k 20, presence penalty 1,5) condicionan los resultados; otros ajustes pueden degradar la calidad.
- El modelo base Qwen3.5-2B puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; la cuantización no elimina estos riesgos y puede amplificarlos en dominios fuera de la distribución de entrenamiento.
- La torre de visión y la cabeza MTP no se entrenaron ni cuantizaron (permanecen en BF16); su comportamiento es el del modelo base, sin mejoras de QAD.
- El checkpoint requiere vLLM 0.32 o compatible con el layout NVFP4/FP8 exportado por ModelOpt; no se garantiza su funcionamiento en otros motores de inferencia.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-2B y está sujeta a sus términos.
- Los idiomas soportados no están documentados en la información disponible; no se debe asumir cobertura multilingüe sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-QAD
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Checkpoint PTQ de partida: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-PTQ
- Especificación de la cuantización: https://github.com/UAACC/qwen3.5-2b-nvfp4-ptq-spec
- Paper QAD (Xin et al., NVIDIA): https://arxiv.org/abs/2601.20088
- Dataset de prompts: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
