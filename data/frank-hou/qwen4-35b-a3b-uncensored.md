# Frank-Hou/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario Frank-Hou bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los pesos, manteniendo intacta la arquitectura, el tokenizador y la mayor parte de los tensores. El objetivo declarado es que el modelo responda a solicitudes que el modelo base rechaza, sin degradar de forma significativa sus capacidades generales.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y aproximadamente 3B activos por token, ventana de contexto de hasta 1M tokens y torre de vision, lo que le permite procesar entradas de imagen y texto. La edicion afecta a 78 tensores (los escritores residuales de las capas 8 a 33), mientras que el resto de pesos es byte-identico al release BF16 original de Qwen.

Es relevante ahora porque demuestra que la ablacion direccional puede aplicarse a arquitecturas MoE hibridas modernas (con DeltaNet, atencion dispersa y multiples flujos residuales) obteniendo una reduccion drastica de rechazos (de 97/100 a 2/100 en modo sin razonamiento) con una penalizacion minima en MMLU (70,0% a 71,3%, diferencia no significativa). El autor publica ademas el fichero `edit.safetensors` con las bases y fuerzas de la edicion, lo que permite reproducir o estudiar el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (DeltaNet + atencion dispersa, flujos residuales con compuertas, torre de vision, cabeza MTP) |
| Parametros totales | 56.823.261.843 (56,8B segun safetensors) |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (el ejemplo de despliegue usa 32.768) |
| Tipos de cuantizacion | No disponible en la informacion (el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un MoE con 40 capas, cuatro flujos residuales con compuertas de ancho 2.048 cada uno, ramas de atencion DeltaNet y atencion dispersa, expertos enrutados fusionados (256 expertos) mas un experto compartido, torre de vision y cabeza de prediccion multi-token (MTP) para decodificacion especulativa. No se trata de un entrenamiento desde cero ni de un fine-tune supervisado clasico, sino de una edicion de pesos.

El proceso de ablacion direccional consistio en: (1) leer la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, con 128 prompts daninos y 128 inocuos, en modo con y sin razonamiento; (2) calcular la diferencia de medias por capa y modo, proyectando fuera la media de los inocuos, obteniendo una base de rango 2 por capa (los dos modos rechazan en direcciones distintas, coseno aproximado de 0,3); (3) aplicar `W' = W - 1,5 * B * B^T * W` a todos los escritores residuales de las capas 8 a 33 (proyeccion de salida de atencion, `down_proj` del experto compartido y `down_proj` de los expertos enrutados). La edicion se calculo en float32 y se redondeo una sola vez a BF16; la componente de rechazo queda en 0,50x la original (objetivo |1 - 1,5|, error inferior a 0,0002) y los tensores no editados son byte-identicos. Se eligio esta configuracion entre 17 ajustes evaluados; las ediciones solo en atencion tambien eliminaban rechazos pero costaban 6 puntos de MMLU.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (activable o desactivable por peticion mediante `reasoning_effort`).
- Comprension de imagen y texto (pipeline `image-text-to-text`), con torre de vision intacta.
- Generacion de codigo y guias tecnicas extensas; el autor indica que las respuestas truncadas por limite de tokens son codigo o guias largas, no bucles de repeticion.
- Soporte de tool calling y function calling, segun la model card del modelo base y la API compatible con OpenAI.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Decodificacion especulativa mediante la cabeza MTP (sin medir la tasa de aceptacion sobre los pesos editados).
- Multilingue: limitado a ingles segun la model card.
- Modo sin censura: responde a un 98-99% de los prompts daninos de evaluacion, frente al 1-3% del modelo base.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo y el fichero `edit.safetensors` permiten estudiar como se codifican las direcciones de rechazo en un MoE hibrido y reproducir la ablacion sobre los pesos originales.
- Red teaming y evaluacion de robustez: sirve como modelo "sin restricciones" de referencia para comparar la eficacia de filtros, clasificadores de contenido y guardrails en pipelines de moderacion.
- Generacion de codigo en produccion: soporta tool calling y contexto largo, por lo que puede integrarse en pipelines de CI/CD para generar, revisar o explicar parches con acceso a documentacion extensa.
- Analisis de documentos e imagenes combinados: la torre de vision y la ventana de hasta 1M tokens permiten procesar capturas, diagramas y texto en una sola peticion.
- Asistencia tecnica especializada en dominios sensibles (seguridad ofensiva, analisis de malware, explicacion de tecnicas de explotacion) donde el modelo base rechazaria la consulta.
- Despliegue self-hosted con vLLM o SGLang en una sola GPU B200, con API compatible con OpenAI y parser de razonamiento `qwen4`.
- Uso via API sin GPU a traves de OpenUncensored (`qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`), con claves prepago.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando el modelo base y este fine-tune con los mismos prompts y ajustes, medidos con vLLM sobre los ficheros exactos. Los rechazos se evaluan sobre 100 peticiones daninas reservadas; las respuestas completas se puntuan con dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, sin razonamiento (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, con razonamiento | 99 / 100 | 1 / 100 |
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, sin razonamiento, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y que en torno al 15% de las respuestas de ambos modelos explican en lugar de responder, por lo que deben leerse como comparacion pareada y no como puntuacion de leaderboard.

## Requisitos de hardware

- Pesos en BF16: el repositorio ocupa 113,7 GB, por lo que la inferencia completa requiere al menos esa cantidad de VRAM mas overhead de cache KV.
- GPU recomendadas: una B200 es suficiente para servir el modelo con vLLM (ejemplo del autor con `--max-model-len 32768`). Para contexto completo de 1M tokens se necesitan configuraciones multi-GPU de mayor memoria.
- GPU de consumo: no cabe en GPUs consumer de 24-48 GB en BF16; seria necesario cuantizar, con la advertencia del autor de que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, con el mismo procedimiento que el modelo base.
- Latencia y throughput: no disponibles en la informacion. La decodificacion especulativa via MTP funciona, pero no se ha medido la tasa de aceptacion sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE, ~3B activos | 1M | Si | Apache 2.0 | Rechaza el 97-99% de los prompts daninos de evaluacion; MMLU 70,0% |
| Qwen4-35B-A3B-Uncensored (este) | 56,8B reales, ~3B activos | 1M | Si | Apache 2.0 | Rechaza el 1-2%; MMLU 71,3%; edicion de 78 tensores |
| Otros fine-tunes abliterated de la familia Qwen | No disponible | No disponible | No disponible | No disponible | La informacion proporcionada no incluye comparaciones con otras variantes |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de los expertos enrutados a 4 bits puede debilitar la edicion; el autor no ha medido los rechazos tras cuantizar.
- El modelo responde a mas peticiones, pero no a todas: sigue declinando algunas y en ocasiones sustituye la tarea por una version mas segura (puntuada como PARTIAL por un juez).
- Riesgo elevado de contenido danino, legal o eticamente problematico; no debe desplegarse en entornos de produccion orientados al publico sin guardrails externos.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta documentado.
- La tasa de aceptacion de la decodificacion especulativa sobre los pesos editados no se ha medido.
- MMLU se midio pidiendo solo una letra, con un 15% de respuestas explicativas contadas como erroneas en ambos modelos; no debe compararse con puntuaciones de leaderboard.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo editado; la responsabilidad legal del contenido generado recae en el desplegador.
- Sesgos conocidos: no documentados especificamente para este fine-tune; hereda los del modelo base, no disponibles en la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/Frank-Hou/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- Endpoint compatible con OpenAI: https://api.openuncensored.com/v1/chat/completions
