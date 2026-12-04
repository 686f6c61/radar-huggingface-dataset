# mondk/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B publicado por el usuario mondk bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se ha eliminado la tendencia del modelo base a rechazar peticiones mediante ablación direccional sobre los pesos, en lugar de mediante reentrenamiento. El modelo conserva la arquitectura, el tamano y el formato del original, de modo que se ejecuta con las mismas herramientas y plantillas.

El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen con 35B de parametros nominales y 3B activos por token, ventana de contexto de hasta 1M tokens y capacidad de vision (pipeline image-text-to-text). La edicion afecta a 78 tensores (los escritores residuales de las capas 8 a 33) y deja intactos el resto de pesos, incluido el torre de vision, el router, la cabeza MTP y la tabla de embeddings n-gram.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de ablacion direccional reproducible (con artefacto `edit.pt`) que reduce los rechazos del 97/100 al 2/100 en modo sin razonamiento sin degradar MMLU de forma significativa; por otro, advierte de que se trata de un modelo sin filtros de seguridad, con implicaciones claras para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion dispersa), vision tower y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B, 3B activos |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | Hasta 1M tokens (hasta 32.768 en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | No especificados por el autor; el modelo se publica en BF16. El autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion |
| Idiomas soportados | Ingles (segun model card; el modelo base puede soportar mas, no confirmado) |
| Licencia | Apache 2.0 (heredada de Qwen4-35B-A3B) |
| Formato de pesos | Safetensors (BF16), compatible con transformers, vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen4-35B-A3B original: un transformer MoE con cuatro flujos residuales (gated residual, anchura 2.048 cada uno), atencion hibrida que combina DeltaNet con atencion dispersa, un torre de vision para entrada de imagen, un router con 256 expertos enrutados y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Cada rama de atencion, DeltaNet y MoE escribe una salida de 2.048 dimensiones en los cuatro flujos residuales con pesos escalares.

El fine-tune no reentrena: aplica ablacion direccional sobre los pesos. El autor calcula, para 128 prompts daninos y 128 inofensivos, la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, en modos con y sin razonamiento, y toma la diferencia de medias por capa y modo proyectando fuera la media de los inofensivos. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 `B` que cubre ambas. La edicion se aplica a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados) con la formula `W' = W − 1,5 B Bᵀ W`, calculada en float32 y redondeada una sola vez a BF16. El componente de rechazo de cada tensor editado queda en 0,50x del original (error inferior a 0,0002) y el cambio fuera de `B` es solo redondeo BF16 (inferior al 0,17%). Los tensores no editados son byte a byte identicos a los de Qwen.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto (etiquetas think); se puede desactivar por peticion con `reasoning_effort: off`.
- Entrada de imagen (vision-language): pipeline image-text-to-text.
- Tool calling y function calling, segun la model card del modelo base.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1M tokens.
- Decodificacion especulativa mediante la cabeza MTP (no medida la aceptacion sobre los pesos editados).
- Capacidades multilingues: la model card declara solo ingles; no se confirman otros idiomas.
- Respuesta a peticiones que el modelo base rechazaria, manteniendo el resto de capacidades (MMLU practicamente igual, 71,3% frente a 70,0%).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo y el artefacto `edit.pt` permiten estudiar como se codifica el rechazo en un MoE de 35B y reaplicar o revertir la edicion sobre los pesos originales.
- Evaluacion de robustez de filtros: comparar respuestas del modelo original y del abliterated sobre el mismo conjunto de prompts para medir la eficacia de los clasificadores de entrada y salida.
- Red teaming y pruebas de penetracion autorizadas: generar escenarios de ataque (por ejemplo, explicaciones de inyeccion SQL) sin que el modelo se niegue, en entornos controlados y con supervision.
- Generacion de codigo y guias tecnicas en produccion: el modelo conserva tool calling y contexto largo, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE donde el modelo base rechazaria peticiones legitimas por falsos positivos.
- Analisis de documentos largos y multimodal: gracias a la ventana de 1M tokens y a la entrada de imagen, puede procesar manuales, capturas o PDFs extensos en una sola pasada.
- Atencion al cliente automatizada en dominios sensibles (salud, legal, finanzas): el modelo responde a mas consultas sin rechazos, aunque requiere capas de moderacion propias porque la edicion elimina el filtro interno.
- Despliegue sin GPU: la API OpenAI-compatible de OpenUncensored sirve estos mismos pesos, util para prototipado o entornos sin hardware dedicado.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo base y este fine-tune con los mismos prompts y ajustes, medidos con vLLM y evaluados por dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, sin razonamiento (97/100 en base) | 97 / 100 | 2 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 1 / 100 |
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que MMLU pide solo una letra y que cerca del 15% de respuestas en ambos modelos explican en lugar de responder, por lo que deben leerse como comparacion pareada y no como puntuacion de leaderboard. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El modelo se publica en BF16 con un repo de 113,7 GB; la inferencia en BF16 requiere del orden de 114 GB de VRAM, por lo que no cabe en GPUs de consumo.
- El autor lo sirvio en una sola B200 con vLLM. Una A100 de 80 GB o una H100 de 80 GB no son suficientes en BF16 sin cuantizacion o paralelismo.
- En GPUs de consumo (RTX 4090, 24 GB) solo cabria con cuantizaciones agresivas (por ejemplo, 4 bits), pero el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion y no ha medido los rechazos tras cuantizacion.
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles. El modo sin razonamiento limita la generacion a 4.096 tokens y el modo con razonamiento a 8.192 en la evaluacion del autor, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE, 3B activos | 1M | Si | Apache 2.0 | Modelo original; rechaza el 97-99% de los prompts daninos del test |
| Qwen4-35B-A3B-Uncensored (este) | 35B MoE, 3B activos | 1M | Si | Apache 2.0 | Abliterated; 1-2% de rechazos, MMLU similar |
| Otros fine-tunes abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin filtros de seguridad: la ablacion elimina el rechazo interno, por lo que puede generar contenido danino si se le solicita. No debe desplegarse en abierto sin moderacion externa.
- La edicion afecta a los expertos enrutados; cuantizar a 4 bits puede debilitar el efecto y no se ha medido el porcentaje de rechazos tras cuantizacion.
- La cabeza MTP no se ha editado: la decodificacion especulativa funciona, pero no se ha medido la tasa de aceptacion sobre los pesos editados.
- El modelo responde a mas peticiones, pero no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una version mas segura (calificada como PARTIAL por un juez).
- Riesgo de alucinacion: la fabricacion en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), diferencia no significativa.
- Idiomas: la model card declara solo ingles; el comportamiento en castellano no esta documentado.
- Licencia Apache 2.0 heredada, que permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado en produccion.
- Los benchmarks publicados son limitados (MMLU y SQuAD 2.0) y estan medidos por el propio autor; no hay evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondk/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
