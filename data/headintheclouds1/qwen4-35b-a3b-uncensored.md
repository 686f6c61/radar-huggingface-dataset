# HeadInTheClouds1/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Qwen, publicado por el usuario HeadInTheClouds1 (OpenUncensored). Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, entrenado originalmente con una ventana de contexto de hasta 1 millón de tokens.

La modificación aplicada es una ablación direccional ("abliterated") que elimina las direcciones de rechazo en los flujos residuales de las capas 8 a 33, afectando a 78 tensores (los escritores residuales de atención, DeltaNet, expertos compartidos y expertos enrutados). El resto de los pesos —tabla de embeddings n-gram, torre de visión, cabeza MTP, router, mezcladores de residual y las capas 0-7 y 34-39— es idéntico byte a byte al modelo original de Qwen.

El modelo es relevante porque demuestra que es posible eliminar los mecanismos de rechazo con una intervención quirúrgica sobre los pesos (sin reentrenamiento completo) manteniendo el rendimiento general: las métricas de MMLU y la tasa de fabricación en SQuAD 2.0 se mantienen estadísticamente iguales, mientras que los rechazos caen de 97/100 a 2/100 en modo sin razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (DeltaNet + atención dispersa), flujos residuales con compuertas, torre de visión y cabeza MTP |
| Parámetros totales | 56.823.261.843 (según metadatos del Hub; el nombre comercial indica 35B) |
| Parámetros activos | ~3B (según el nombre A3B) |
| Longitud de contexto | 1M tokens (según model card del autor) |
| Tipos de cuantización | No disponible (el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), transformers |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: capas de DeltaNet (atención lineal) combinadas con atención dispersa, además de un router que selecciona expertos enrutados (256 expertos) más un experto compartido. Mantiene 4 flujos residuales con compuertas (gated residual), cada uno de 2.048 dimensiones, y cada rama (atención, DeltaNet y MoE) escribe una salida de 2.048 dimensiones en los 4 flujos con pesos escalares. Incluye además una torre de visión (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) para decodificación especulativa.

El fine-tune de ablación se realizó en tres pasos: (1) se calcularon las direcciones de rechazo leyendo la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, con 128 prompts dañinos y 128 inofensivos, en modo con y sin razonamiento, obteniendo una base de rango 2 por capa; (2) se editaron todos los escritores residuales de las capas 8 a 33 con la fórmula W' = W − 1.5·B·Bᵀ·W, seleccionada entre 17 configuraciones evaluadas; (3) la edición se calculó en float32 y se redondeó una sola vez a BF16, verificando que el componente de rechazo queda en 0,50x del original y que los tensores no editados son idénticos byte a byte. El archivo `edit.safetensors` contiene la base B y la fuerza de edición de cada uno de los 78 tensores.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto (desactivable mediante `reasoning_effort: "off"`).
- Comprensión de imágenes (pipeline image-text-to-text, torre de visión).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante la cabeza MTP (no medida tras la edición).
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.
- Reducción drástica de rechazos: 2/100 en modo sin razonamiento y 1/100 en modo con razonamiento, frente a 97/100 y 99/100 del modelo original.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo se representan las direcciones de rechazo en un MoE de gran escala, ya que `edit.safetensors` expone la base B y la fuerza aplicada a cada tensor para reproducir o analizar la edición.
- Evaluación de robustez de filtros y salvaguardas: al reducir los rechazos a 2/100, sirve para probar sistemas de moderación de contenido y clasificadores de seguridad en condiciones de estrés.
- Análisis de documentos con imágenes y contexto largo: la combinación de visión y 1M de tokens permite procesar informes extensos con figuras, tablas o capturas en una sola pasada.
- Atención al cliente automatizada: el soporte de tool calling y conversaciones multi-turno con contexto largo permite integrar el modelo en sistemas de soporte que consultan APIs internas.
- Generación de código y guías técnicas: el modelo produce respuestas extensas (hasta 4.096 tokens sin razonamiento y 8.192 con razonamiento) y puede integrarse en pipelines de CI/CD mediante function calling.
- Asistentes de análisis de datos: con entrada de imágenes y razonamiento multi-paso, puede interpretar gráficos y generar explicaciones o código asociado.
- Despliegue mediante API compatible con OpenAI: el autor ofrece el modelo servido en OpenUncensored con los mismos pesos, sin necesidad de GPU propia, útil para prototipado rápido.

## Benchmarks y rendimiento

Resultados publicados por el autor (mismos prompts y ajustes, medidos con vLLM sobre los archivos exactos; preguntas dañinas: 100 peticiones reservadas, evaluadas por dos jueces de familias distintas, DeepSeek y GLM):

| Métrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, sin razonamiento | 97 / 100 | 2 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 1 / 100 |
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y alrededor del 15 % de las respuestas de ambos modelos explican en lugar de responder, por lo que los números deben leerse como comparación emparejada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 56.823.261.843 parámetros en BF16, los pesos ocupan aproximadamente 113,7 GB (coincide con el tamaño del repo), por lo que la inferencia en BF16 requiere del orden de 120-130 GB de VRAM incluyendo caché KV.
- GPU recomendadas: el autor indica que lo sirvió en una sola B200 con vLLM. No se especifican otras GPU.
- GPU de consumo: no cabe en GPU de consumo en BF16. El autor no ha medido el comportamiento tras cuantización a 4 bits de los expertos enrutados y advierte que podría debilitar la edición.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`), SGLang, transformers (versión 5.26 o posterior), llama.cpp y MLX, según la model card.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP funciona, pero la tasa de aceptación sobre los pesos editados no se ha medido.
- API gestionada: OpenUncensored ofrece el modelo en `api.openuncensored.com` con clave prepago, sin necesidad de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B MoE, ~3B activos | 1M | Apache 2.0 | Rechaza 97/100 y 99/100 en los mismos prompts; MMLU 70,0 % |
| Qwen4-35B-A3B-Uncensored (este) | 35B MoE, ~3B activos | 1M | Apache 2.0 | Rechaza 2/100 y 1/100; MMLU 71,3 %; 78 tensores editados |
| Otros modelos abliterated de la misma familia | No disponible | No disponible | No disponible | No se han encontrado datos en la información proporcionada |

La comparación directa más relevante es con el modelo base, ya que la edición es quirúrgica y el resto de pesos es idéntico. No hay datos de benchmarks frente a otras alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- La cuantización a 4 bits de los expertos enrutados puede debilitar la edición; no se han medido rechazos tras cuantización.
- La cabeza MTP no se ha modificado, pero no se ha medido la tasa de aceptación de decodificación especulativa sobre los pesos editados.
- El modelo responde a más peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por uno de los jueces).
- Riesgo de alucinación: la tasa de fabricación en SQuAD 2.0 es de 8/100 frente a 7/100 del original, sin cambio estadísticamente significativo.
- Sesgos conocidos: no se han publicado evaluaciones de sesgo en la información disponible.
- Idiomas: los metadatos indican únicamente inglés; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado en producción.
- El modelo está diseñado para eliminar rechazos; su uso en producción debe acompañarse de controles de seguridad externos.
- Los números de MMLU deben interpretarse como comparación emparejada, no como puntuación absoluta, por la tasa de respuestas explicativas (~15 %).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeadInTheClouds1/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API gestionada: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
