# curt1s-w/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) desarrollado por Alibaba Qwen, aquí modificado por el usuario curt1s-w mediante una técnica de "abliteration" (ablation direccional) que elimina las direcciones de rechazo del modelo original. El resultado es un modelo que responde a peticiones que el original declinaría, manteniendo prácticamente intactas sus capacidades generales.

El modelo base tiene 35B parámetros totales con 3B activos por token, una ventana de contexto de 1M tokens y capacidades de visión (image-text-to-text). El fine-tune conserva el mismo formato y tamaño que la release BF16 original: solo cambian 78 tensores (los escritores residuales de las capas 8 a 33), mientras que el resto del modelo es byte-idéntico a los ficheros de Qwen.

Es relevante para desarrolladores e investigadores interesados en modelos sin censura, en técnicas de edición de pesos (directional ablation) y en el estudio de cómo se representan internamente los comportamientos de rechazo en modelos MoE con arquitecturas híbridas (atención sparse, DeltaNet y mezcla de residuales con gating).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención sparse + DeltaNet, gated residual, MTP head) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 1.000.000 tokens (según model card) |
| Tipos de cuantizacion | BF16 nativo; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición (no medido) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), compatible con vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 4 flujos residuales (gated residual, anchura 2.048 cada uno). Cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los 4 flujos con pesos escalares. Incluye una torre de visión (pipeline image-text-to-text), una tabla de embeddings n-gram, una cabeza MTP (multi-token prediction) para decodificación especulativa y un router para los expertos enrutados (256 expertos según la model card).

El fine-tune no reentrena el modelo: aplica una ablación direccional. El autor calculó, para 128 prompts dañinos y 128 inofensivos (con thinking on y off), la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, y obtuvo la diferencia de medias por capa y modo (proyectando fuera la media de los inofensivos). Como los dos modos rechazan en direcciones distintas (coseno ≈ 0,3), cada capa recibe una base de rango 2 `B`. La edición se aplica como `W' = W − 1,5 · B · Bᵀ · W` sobre todos los escritores residuales de las capas 8 a 33 (DeltaNet `linear_attn.out_proj` o atención sparse `self_attn.o_proj`, experto compartido `down_proj` y `down_proj` fusionado de los 256 expertos enrutados). La edición se calcula en float32 y se redondea una vez a BF16; el componente de rechazo queda en 0,50× del original (error < 0,0002) y el cambio fuera de `B` es solo redondeo BF16 (< 0,17%). El fichero `edit.safetensors` contiene `B` y la fuerza por tensor para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (por defecto activado; se desactiva con `"chat_template_kwargs": {"reasoning_effort": "off"}`).
- Capacidades de visión: entrada de imagen y texto (pipeline image-text-to-text).
- Tool calling / function calling (según la model card, disponible en el servicio API con contexto completo).
- Razonamiento multi-paso y uso en agentes (el modelo base lo soporta; el fine-tune conserva la arquitectura).
- Contexto largo de hasta 1M tokens (según model card; el ejemplo de despliegue usa `--max-model-len 32768`).
- Decodificación especulativa mediante la cabeza MTP (no medida la aceptación tras la edición).
- Respuestas a peticiones que el modelo original rechaza (objetivo principal de la edición).
- Multilingüe limitado: la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre alineación y rechazo: el fichero `edit.safetensors` permite reaplicar o estudiar la edición direccional, comparando el modelo original y el modificado con los mismos prompts y ajustes.
- Evaluación de robustez de salvaguardas: medir tasas de rechazo y de respuestas completas con jueces externos (el autor usa DeepSeek y GLM) para estudiar cómo varía el comportamiento tras la ablación.
- Generación de código y guías técnicas sin bloqueos: el modelo produce respuestas largas de código o tutoriales (el autor señala que las respuestas que alcanzan el límite de tokens son código o guías cortadas, no bucles de repetición).
- Atención al cliente o asistentes conversacionales multi-turno: gracias a la ventana de contexto larga y al soporte de tool calling del modelo base, se puede integrar en pipelines con historial extenso.
- Procesamiento de documentos con imagen y texto: la torre de visión permite tareas image-text-to-text (OCR, descripción, extracción de datos) en un solo modelo.
- Despliegue en producción con vLLM o SGLang: el autor sirvió el modelo en una B200 con vLLM usando `--enable-prefix-caching` y `--reasoning-parser qwen4`, lo que facilita su integración en infraestructuras OpenAI-compatible.
- Estudio de cuantización: comparar el comportamiento del modelo en BF16 frente a cuantizaciones de 4 bits de los expertos enrutados (el autor advierte que puede debilitar la edición, pero no lo ha medido).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (mismos prompts y ajustes, medidos con vLLM sobre los ficheros exactos; los prompts dañinos son 100 peticiones reservadas no usadas para encontrar la edición):

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

El autor indica que las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos), mientras que MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Advierte que el MMLU pide solo una letra y que alrededor del 15% de las respuestas en ambos modelos explican en vez de contestar y cuentan como incorrectas, por lo que deben leerse como comparación emparejada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo ocupa 113,7 GB, por lo que se necesita al menos una GPU con 120-140 GB (B200, H200, A100 80GB en paralelo) para BF16 completo.
- El autor sirvió el modelo en una sola B200 con vLLM (`--max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`).
- GPU recomendadas: B200, H200, A100 80GB (varias), H100; en consumer GPU no cabe en BF16.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX (según el autor, funcionan como con el original).
- Cuantización: el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición; no hay mediciones de rechazos tras cuantización.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativa sin GPU: API OpenAI-compatible de OpenUncensored (`qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`), con clave prepago.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Fine-tune abliterado; rechazos 2/100 (thinking off) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1M | Apache 2.0 | Modelo original; rechazos 97/100 (thinking off), MMLU 70,0% |
| Otros modelos uncensored de la misma familia | no disponible | no disponible | no disponible | El autor menciona que OpenUncensored aloja otros modelos uncensored open-weight, sin detallar |

No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina parte del comportamiento de rechazo, pero no todo: el modelo sigue declinando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- La cuantización de los expertos enrutados a 4 bits puede debilitar la edición; el autor no ha medido la tasa de rechazos tras cuantizar.
- La cabeza MTP no se ha modificado; la decodificación especulativa funciona, pero no se ha medido la aceptación sobre los pesos editados.
- Riesgo de alucinación: la fabricación en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), aunque la diferencia no es significativa (p = 1,0).
- Idiomas: la model card declara únicamente inglés; no hay evidencia de capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser dañino; el usuario asume la responsabilidad legal y ética de su despliegue.
- El modelo está pensado para investigación; su uso en producción requiere salvaguardas externas y evaluación propia.
- Los datos de benchmarks son del autor y usan jueces automáticos; no equivalen a una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/curt1s-w/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
