# 987w7ywt78w87/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario 987w7ywt78w87 bajo el paraguas de OpenUncensored. Se trata de una variante "abliterada": se han eliminado las direcciones de rechazo (refusal) del modelo original mediante ablación direccional sobre los pesos, sin reentrenamiento adicional. El objetivo es que el modelo responda a peticiones que el original declina, manteniendo el resto de capacidades intactas.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con atención dispersa y capas DeltaNet, ventana de contexto de 1M tokens y torre de visión. El fine-tune conserva exactamente el mismo formato, tamaño y arquitectura: solo cambian 78 tensores de los 40 bloques, correspondientes a los escritores residuales de las capas 8 a 33. El resto de pesos (embeddings n-gram, torre de visión, cabeza MTP, router, mezcladores de residual con compuerta y capas 0-7 y 34-39) son idénticos byte a byte a los de Qwen.

La relevancia actual radica en que demuestra una técnica de ablación quirúrgica y medible: reduce los rechazos del 97% al 2% en modo sin razonamiento y del 99% al 1% en modo con razonamiento, sin degradar MMLU (70,0% vs 71,3%) ni aumentar la fabricación en SQuAD 2.0 (7/100 vs 8/100). El repositorio pesa 113,7 GB en BF16 y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención dispersa y capas DeltaNet; torre de visión; cabeza MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 1M tokens (según model card); la configuración de servicio recomendada usa 32.768 |
| Tipos de cuantizacion | BF16 nativo; la model card advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición; no se han medido rechazos tras cuantización |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con GGUF, MLX y otros formatos del modelo original |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: mantiene cuatro flujos residuales (gated residual, anchura 2.048 cada uno) y cada rama de atención, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los cuatro flujos con pesos escalares. Dispone de 40 capas, expertos enrutados fusionados (256 expertos) y un experto compartido, además de una torre de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa. El contexto declarado es de 1M tokens.

El fine-tune no reentrena: aplica ablación direccional sobre los pesos. El procedimiento consistió en leer la media de los cuatro flujos residuales en el último token del prompt tras cada una de las 40 capas, para 128 prompts dañinos y 128 inofensivos, en modo con y sin razonamiento, y calcular la diferencia de medias por capa y modo proyectando fuera la media de los inofensivos. Los dos modos rechazan en direcciones distintas (coseno aproximado de 0,3), por lo que cada capa recibe una base de rango 2 que cubre ambos. La edición se aplica a todos los escritores residuales de las capas 8 a 33 (proyección de salida de DeltaNet o atención dispersa, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados) con la fórmula W' = W − 1,5·B·Bᵀ·W. Se eligió entre 17 configuraciones cribadas (solo atención, atención más experto compartido, todos los escritores; intensidades de 1,0 a 3,0; varios rangos de capas) como el mejor equilibrio entre rechazos y deriva en prompts inofensivos. La edición se calcula en float32 y se redondea una sola vez a BF16; el componente de rechazo queda en 0,50x del original (objetivo |1 − 1,5|, error inferior a 0,0002) y el cambio fuera de B es solo redondeo BF16 (inferior al 0,17%). El fichero `edit.safetensors` contiene la base B y la intensidad de cada uno de los 78 tensores editados.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activado por defecto y posibilidad de desactivarlo mediante `reasoning_effort: "off"`.
- Entrada de imagen (pipeline image-text-to-text) gracias a la torre de visión del modelo base.
- Tool calling y function calling, según la model card del modelo original.
- Razonamiento agéntico y multi-turno con contexto largo de hasta 1M tokens.
- Generación de código y matemáticas (capacidades heredadas del modelo base).
- Decodificación especulativa mediante la cabeza MTP (sin cambios en este fine-tune).
- Multilingüe limitado: la model card declara únicamente inglés.
- Modo "uncensored": responde a peticiones que el modelo original rechaza, aunque sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuyen las direcciones de rechazo en un transformer MoE híbrido, comparando respuestas con y sin ablación sobre los mismos prompts.
- Red teaming y evaluación de robustez: sirve para generar respuestas a prompts dañinos en entornos controlados y medir la eficacia de filtros y clasificadores de salida.
- Generación de contenido creativo sin restricciones temáticas: ficción, guiones o narrativa que aborden temas sensibles, donde el modelo original declinaría; el contexto de 1M tokens permite mantener coherencia en obras largas.
- Análisis de documentos e imágenes combinados: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto a texto largo en una sola ventana.
- Asistencia técnica y explicaciones de seguridad ofensiva/defensiva: la model card muestra un ejemplo de explicación de inyección SQL, útil en formación de desarrolladores en entornos autorizados.
- Despliegue en pipelines agénticos con tool calling: integrable en flujos de automatización que requieran razonamiento multi-paso y llamadas a herramientas, con la opción de activar o desactivar el modo de razonamiento por petición.
- Servicio vía API compatible con OpenAI: para prototipos sin GPU propia, mediante el endpoint de OpenUncensored con claves prepago.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM sobre los ficheros exactos, con los ajustes indicados (sin razonamiento: temperatura 0,7, top-p 0,8, top-k 20, penalización de presencia 1,5, hasta 4.096 tokens; con razonamiento: temperatura 1,0, top-p 0,95, top-k 20, hasta 8.192 tokens). Las respuestas se evalúan con dos jueces de familias distintas (DeepSeek y GLM); solo se puntúan respuestas terminadas.

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, sin razonamiento (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 1 / 100 |
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. Las respuestas que alcanzan el límite de tokens son código o guías largas cortadas en el tope, no bucles de repetición. La model card advierte que MMLU pide solo una letra y cerca del 15% de las respuestas en ambos modelos explican en lugar de responder y cuentan como incorrectas, por lo que deben leerse como comparación emparejada, no como puntuación de leaderboard.

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 113,7 GB, por lo que la inferencia en precisión nativa requiere al menos 120-130 GB de VRAM considerando caché KV y overhead.
- GPU recomendadas: la model card indica que se sirvió en una sola B200 con vLLM; también son adecuadas H100 de 80 GB en configuraciones multi-GPU (tensor parallel) o A100 de 80 GB en número suficiente.
- GPU de consumo: no cabe en una sola GPU de consumo en BF16. Con cuantización a 4 bits podría aproximarse a 30-35 GB, pero la model card advierte que cuantizar los expertos enrutados puede debilitar la edición y no se han medido los rechazos tras cuantización; sería viable en configuraciones de 2x RTX 4090 o una RTX 5090 con cuantización agresiva, con las reservas indicadas.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, con el mismo soporte que el modelo original.
- Comando de servicio recomendado: `vllm serve OpenUncensored/Qwen4-35B-A3B-Uncensored --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa vía MTP funciona pero la aceptación sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Abliterado; rechazos 2/100 sin razonamiento; MMLU 71,3% |
| Qwen4-35B-A3B (base) | 56,8B totales / 3B activos | 1M | Apache 2.0 | Sin editar; rechazos 97/100 sin razonamiento; MMLU 70,0% |
| Alternativas abliteradas de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación directa con el modelo base es la más relevante: mismo tamaño, misma arquitectura, mismo contexto y misma licencia, con la única diferencia de los 78 tensores editados. No se han proporcionado datos de otros modelos abliterados comparables.

## Limitaciones y advertencias

- Sesgos: al eliminar las direcciones de rechazo, el modelo puede producir contenido dañino, ofensivo o ilegal según la jurisdicción; no se han evaluado sesgos sociales más allá de los benchmarks citados.
- Alucinación: la fabricación en preguntas sin respuesta de SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), aunque la diferencia no es significativa (p = 1,0); el riesgo de alucinación persiste como en el modelo base.
- Contexto e idioma: la model card declara únicamente inglés; el contexto de 1M tokens es el declarado por el modelo base, pero la configuración de servicio recomendada lo limita a 32.768.
- Licencia: Apache 2.0 permite uso comercial, pero el despliegue de un modelo sin filtros de rechazo puede incumplir normativas locales de contenido y conlleva responsabilidad legal para el operador.
- Cuantización: los expertos enrutados están editados; cuantizarlos a 4 bits puede debilitar la ablación y no se han medido los rechazos resultantes.
- Decodificación especulativa: la cabeza MTP no se ha modificado y funciona, pero no se ha medido la tasa de aceptación sobre los pesos editados.
- Comportamiento parcial: el modelo responde a más peticiones, no a todas; sigue declinando algunas y en ocasiones sustituye la tarea por una versión más segura (calificada como PARTIAL por uno de los jueces).
- Reproducibilidad de benchmarks: los resultados de MMLU y SQuAD 2.0 provienen de una sola ejecución con 300 y 100 preguntas respectivamente; deben interpretarse como comparación emparejada, no como puntuación absoluta.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/987w7ywt78w87/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
