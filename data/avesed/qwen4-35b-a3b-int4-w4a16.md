# Avesed/Qwen4-35B-A3B-INT4-W4A16

## Resumen

Qwen4-35B-A3B-INT4-W4A16 es una cuantización de solo pesos en INT4 (W4A16) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). La cuantización la publica el usuario Avesed bajo licencia Apache 2.0 y su objetivo es reducir la huella de memoria del modelo para que pueda servirse en hardware de consumo, en concreto dos RTX 3090, manteniendo una calidad muy cercana al modelo original en BF16.

El modelo base combina 30 capas de atención Gated DeltaNet con 10 capas de atención QSA, hyper-connections, una tabla de embeddings n-gram de aproximadamente 20.000 millones de parámetros, una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión, lo que lo convierte en un modelo multimodal image-text-to-text. La nomenclatura A3B indica que, pese a sus 56.800 millones de parámetros totales, solo unos 3.000 millones están activos por token gracias al enrutamiento top-8 sobre 256 expertos más un experto compartido.

La relevancia de esta ficha es práctica: demuestra que un MoE multimodal de este tamaño puede desplegarse en GPUs de consumo con una degradación medible mínima (0,5 puntos porcentuales en GPQA-Diamond, sin diferencia estadísticamente significativa) y con un throughput de unos 180 tokens por segundo en decodificación de un solo flujo gracias a la decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido: 30 capas Gated DeltaNet + 10 capas QSA, hyper-connections, cabeza MTP, torre de visión |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~3B (256 expertos enrutados, top-8, más un experto compartido) |
| Longitud de contexto | 65.536 tokens configurados en el ejemplo de vLLM; longitud máxima nativa no disponible |
| Tipos de cuantizacion | INT4 W4A16 (AWQ, simétrico, grupo 32, observador MSE) en FFN de expertos enrutados; FP8 en tabla n-gram; resto sin cuantizar. Existe variante INT8-W8A8 y variante con tabla n-gram NVFP4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`), 46,9 GB en total (20,5 GB corresponden a la tabla n-gram FP8) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 256 expertos enrutados y enrutamiento top-8, más un experto compartido, lo que da unos 3.000 millones de parámetros activos por token sobre un total de 56.800 millones. La pila de capas es híbrida: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención QSA con su indexador, además de hyper-connections que mezclan las salidas de las capas. Incorpora una tabla de embeddings n-gram de unos 20.000 millones de parámetros, una cabeza MTP para decodificación especulativa y una torre de visión que lo habilita para entrada image-text-to-text.

Esta ficha corresponde a la cuantización, no al entrenamiento del modelo base, por lo que los detalles de composición del dataset, número de tokens y etapas de RLHF/DPO del modelo original no están disponibles en la información proporcionada. La cuantización aplica AWQ con pesos INT4 simétricos, grupo 32 y observador MSE únicamente a las FFN de los expertos enrutados; se mantienen intactos en su precisión original la atención QSA y su indexador, Gated DeltaNet, el experto compartido, el router, las hyper-connections, la cabeza MTP, la torre de visión, los embeddings y `lm_head`. La tabla n-gram se conserva en la tabla FP8 oficial sin cambios. El proceso de calibración usó 400 muestras de chat (182.000 tokens) con código, chat en inglés, chino y matemáticas, y las escalas de los expertos enrutados se pliegan exactamente en los pesos de mezcla de las hyper-connections.

## Capacidades

- Generación de texto y razonamiento con modo thinking controlable (el modelo base expone control de pensamiento; el parser de razonamiento de vLLM es `qwen4`).
- Razonamiento matemático y de nivel avanzado, con resultados medidos de 83,0% en MMLU-Pro y 98,0% en GSM8K.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante torre de visión sin cuantizar; la evaluación de imagen no se realizó en esta cuantización.
- Generación de código, según la composición del conjunto de calibración (incluye muestras de código).
- Capacidades multilingües limitadas a inglés y chino.
- Decodificación especulativa mediante cabeza MTP, con aceptación media de longitud ~2,0 con K=2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto de 64k lo permiten en la práctica.

## Casos de uso

- Razonamiento científico y técnico de alta exigencia: el modelo mantiene un 86,1% en GPQA-Diamond con presupuesto de 64.000 tokens, por lo que es adecuado para responder preguntas de nivel posgrado en física, química y biología con cadenas de razonamiento largas.
- Asistencia matemática y resolución de problemas: con un 98,0% en GSM8K puede integrarse en tutores o validadores de ejercicios paso a paso, aprovechando el modo thinking para mostrar el desarrollo.
- Procesamiento de documentos largos en inglés o chino: la ventana de 65.536 tokens y los ~430.000 tokens de KV disponibles en 2× RTX 3090 permiten analizar contratos, informes o bases de código extensas en una sola pasada.
- Generación y revisión de código en pipelines internos: al estar calibrado con muestras de código y soportar el parser de razonamiento de vLLM, puede desplegarse como servicio OpenAI-compatible para autocompletado, revisión de parches o generación de tests.
- Análisis de imágenes con texto asociado, como capturas de pantalla, diagramas o documentos escaneados, aprovechando la torre de visión intacta; conviene validar la calidad de imagen antes de producción porque no fue evaluada.
- Despliegue en laboratorios con hardware de consumo: dos RTX 3090 con 12 GiB de pesos por GPU y ~180 tok/s en decodificación de un solo flujo permiten servir un MoE multimodal de 56.800 millones de parámetros en una estación de trabajo.
- Atención al cliente bilingüe inglés-chino: conversaciones multi-turno con contexto largo y coste de inferencia reducido gracias a los ~3B parámetros activos por token.

## Benchmarks y rendimiento

Evaluación realizada en 2× RTX 3090 con tensor parallel 2, vLLM sobre la API de OpenAI, thinking activado y muestreo (temperatura 1,0, top-p 0,95, top-k 20).

| Benchmark | BF16 | Este modelo (INT4) |
|---|---:|---:|
| GPQA-Diamond (presupuesto 64k, 198 preguntas × 4 órdenes) | 86,6% | 86,1% |
| GSM8K (200) | no disponible | 98,0% |
| MMLU-Pro (500) | no disponible | 83,0% |
| KL respecto a BF16 (nats/token, acuerdo top-1) | referencia | 0,114 (90,6%) |

La comparación de GPQA es emparejada por pregunta y orden de respuesta: −0,5 puntos porcentuales con intervalo de confianza del 95% de −2,9 a +1,9, por lo que no hay diferencia medible. La divergencia KL se calcula sobre el vocabulario completo en 280 muestras de chat retenidas (138.000 tokens); como referencia, cualquier perturbación pequeña de Qwen4 cuesta unos 0,06 (la versión INT8: 0,062) y los expertos INT4 añaden unos 0,05 adicionales. La entrada de imagen no fue evaluada.

## Requisitos de hardware

- VRAM estimada: 12,0 GiB de pesos por GPU en configuración de 2 GPUs con tensor parallel 2; el repo completo ocupa 46,9 GB, de los cuales 20,5 GB son la tabla n-gram FP8.
- RAM de host: ~35 GB con la tabla n-gram FP8 (vLLM la mantiene en RAM de host por defecto); ~24 GB con la variante NVFP4 de la tabla n-gram.
- GPUs recomendadas: 2× RTX 3090 es la configuración validada; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en 2× RTX 3090 (24 GiB por tarjeta). En una sola GPU de 24 GiB no está validado por el autor.
- Despliegue: vLLM con soporte Qwen4 (main posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`), con `--tensor-parallel-size 2 --trust-remote-code --reasoning-parser qwen4 --max-model-len 65536` y decodificación especulativa MTP con `num_speculative_tokens: 2`. No se mencionan opciones para llama.cpp u Ollama.
- Latencia y throughput: ~125 tok/s en decodificación de un solo flujo sin MTP y ~180 tok/s con MTP K=2 (longitud media de aceptación ~2,0). Capacidad de caché KV de ~430.000 tokens en la configuración de 2× RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avesed/Qwen4-35B-A3B-INT4-W4A16 | 56,8B totales, ~3B activos | 65.536 configurado | GPQA-D 86,1%, MMLU-Pro 83,0%, GSM8K 98,0% | Apache 2.0 | Hugging Face, 0 descargas |
| Avesed/Qwen4-35B-A3B-INT8-W8A8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4 | 56,8B totales, ~3B activos | no disponible | mismos pesos de expertos; ~11 GB menos de RAM de host | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | no disponible | GPQA-D 86,6% | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otras familias comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano u otras lenguas no está evaluado y probablemente sea inferior.
- La evaluación de entrada de imagen no se realizó; la torre de visión está sin cuantizar, pero su calidad efectiva en esta variante no está validada.
- Riesgo de alucinación inherente a los modelos generativos; el modo thinking no lo elimina y los benchmarks no miden factualidad.
- La cuantización introduce una divergencia KL de 0,114 nats/token respecto a BF16 y un 90,6% de acuerdo top-1, por lo que en tareas sensibles puede haber degradación no capturada por GPQA.
- Requiere una versión de vLLM con soporte Qwen4 (posterior a v0.35.0rc1 o imagen específica); no hay soporte documentado para llama.cpp, Ollama o TGI.
- El despliegue necesita ~35 GB de RAM de host con la tabla n-gram FP8, lo que puede ser un cuello de botella en servidores pequeños.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la cuantización es de un tercero (Avesed) no afiliado al equipo Qwen; conviene validar la calidad en el caso de uso propio antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen4-35B-A3B, que es también Apache 2.0 según la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante INT8-W8A8: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT8-W8A8
- Variante con tabla n-gram NVFP4: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4
- Pull request de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
