# immha1207/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario immha1207 bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los pesos, de forma que el modelo responde a peticiones que el original declinaría. El modelo base es un transformer MoE con visión, 35B de parámetros totales y 3B activos por token, con una ventana de contexto de hasta 1M tokens.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de edición de pesos reproducible y quirúrgica (solo 78 tensores modificados de los cientos que componen el modelo, con el resto byte-idéntico al original). Por otro, sirve como caso de estudio de los riesgos y límites de los modelos "uncensored": la eliminación de rechazos no elimina los sesgos subyacentes ni garantiza respuestas correctas, y la licencia Apache 2.0 heredada del base permite uso comercial sin restricciones adicionales.

El modelo se distribuye en formato safetensors BF16 con un tamaño de repositorio de 113,7 GB, requiere transformers 5.26 o superior y está pensado para despliegue con vLLM, SGLang, llama.cpp o MLX. El autor también ofrece acceso vía API compatible con OpenAI a través de OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower, DeltaNet y atencion dispersa (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (segun model card); 32.768 en el ejemplo de despliegue con vLLM |
| Tipos de cuantizacion | No especificados por el autor; el base soporta las habituales (BF16, FP8, GPTQ, AWQ) via ecosistema, pero la ablacion puede debilitarse con cuantizacion a 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, torre de vision para entrada image-text-to-text, atencion hibrida que combina DeltaNet (atencion lineal) con atencion dispersa, y cuatro flujos residuales con compuertas (gated residual, anchura 2.048 cada uno). Incluye una cabeza MTP (multi-token prediction) que habilita decodificacion especulativa. La ventana de contexto alcanza 1M tokens.

El ajuste fino no es un entrenamiento convencional: es una ablacion direccional. El autor calculo, para 128 prompts daninos y 128 inofensivos, la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, en modos thinking on y off. La diferencia de medias por capa y modo (proyectando fuera la media de los inofensivos) define una base de rango 2 `B` que cubre ambas direcciones de rechazo (coseno entre modos de aproximadamente 0,3). Despues aplico `W' = W − 1,5 · B · Bᵀ · W` a todos los escritores residuales de las capas 8 a 33: `linear_attn.out_proj` o `self_attn.o_proj`, `down_proj` del experto compartido y `down_proj` de los 256 expertos enrutados. La edicion se calculo en float32 y se redondeo una vez a BF16; el componente de rechazo queda en 0,50x del original y el cambio fuera de `B` es solo redondeo BF16 (por debajo del 0,17%). Los 78 tensores editados se documentan en `edit.safetensors`, que permite reaplicar o estudiar la edicion. El resto del modelo (tabla de embeddings n-gram, torre de vision, cabeza MTP, router, mezcladores de residual con compuerta, capas 0-7 y 34-39) es byte-identico al original.

## Capacidades

- Generacion de texto, razonamiento y matematicas, con modo thinking activado por defecto y posibilidad de desactivarlo por peticion.
- Codigo y tareas de programacion, incluyendo generacion de guias y ejemplos tecnicos.
- Vision: entrada image-text-to-text (pipeline declarado en Hugging Face).
- Tool calling y function calling, segun la model card del base.
- Razonamiento multi-paso y soporte de agentes, con hasta 8.192 tokens de razonamiento en modo thinking.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del modelo.
- Contexto largo de hasta 1M tokens, util para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante la cabeza MTP heredada (aunque la aceptacion sobre los pesos editados no se ha medido).
- Respuestas a peticiones que el modelo original rechazaria, sin garantia de correccion ni de ausencia de sesgos.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se distribuyen las direcciones de rechazo en un MoE grande y evaluar la eficacia de la ablacion direccional con un conjunto controlado de prompts, gracias a que `edit.safetensors` documenta la edicion.
- Analisis de contenido sensible con fines defensivos: equipos de moderacion pueden usar el modelo para generar respuestas a prompts maliciosos y entrenar clasificadores o filtros que detecten ese tipo de contenido, aprovechando que responde en lugar de rechazar.
- Red teaming automatizado: con tool calling y contexto de 1M tokens, se puede integrar en pipelines que generen y evalúen variantes de ataques de prompt injection o jailbreak sobre otros sistemas.
- Generacion de documentacion tecnica sin restricciones de tema: el modelo puede redactar guias sobre temas que el original declina (por ejemplo, explicaciones de vulnerabilidades como SQL injection), util para materiales de formacion en ciberseguridad.
- Procesamiento de documentos largos con vision: al combinar contexto de 1M tokens y entrada de imagen, sirve para extraer y resumir informacion de PDFs escaneados o capturas en flujos de trabajo internos.
- Despliegue en API compatible con OpenAI: mediante OpenUncensored o vLLM, se puede servir como backend de un asistente conversacional para nichos donde el modelo original resulta demasiado restrictivo, con la advertencia de que la salida requiere revision humana.
- Evaluacion comparativa de cuantizacion: dado que el autor advierte que la cuantizacion a 4 bits puede debilitar la edicion, el modelo es un banco de pruebas para medir como afecta la compresion a las propiedades de alineacion.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo base Qwen4-35B-A3B con esta variante sobre los mismos prompts y ajustes, medidos con vLLM y evaluados por dos jueces (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y aproximadamente el 15 % de las respuestas en ambos modelos explican en lugar de responder, por lo que las cifras deben leerse como comparacion pareada, no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos, mas overhead de KV cache; requiere multiples GPU o una GPU de gran memoria.
- GPU recomendadas: el autor sirvio el modelo en una sola B200 con vLLM. Tambien son viables H100 80 GB en configuracion multi-GPU, A100 80 GB multi-GPU o L40S en nodos multiples.
- GPU de consumo: no cabe en BF16 en ninguna consumer GPU (RTX 4090 24 GB, RTX 5090 32 GB). Requiere cuantizacion agresiva (4 bits o inferior), con la advertencia de que la cuantizacion puede debilitar la edicion de ablacion.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`, con `--trust-remote-code`, `--max-model-len 32768`, `--enable-prefix-caching`, `--reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles. El autor no publica cifras de latencia ni de tokens por segundo.
- Alternativa sin GPU: API compatible con OpenAI en OpenUncensored (modelos `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`), con clave prepago.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | Apache 2.0 | Modelo original con rechazos; referencia directa de esta ficha |
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales segun safetensors, 3B activos | 1M | Apache 2.0 | Ablacion direccional sobre 78 tensores; rechazos reducidos de 97/100 a 2/100 |
| Alternativas uncensored de otros autores | No disponible | No disponible | No disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos abliterated comparables del mismo tamano y familia en la documentacion consultada.

## Limitaciones y advertencias

- Sesgos conocidos: la ablacion elimina rechazos, no sesgos. El modelo puede producir contenido danino, ofensivo o ilegal sin filtro, y el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: la fabricacion en preguntas sin respuesta (SQuAD 2.0) es ligeramente superior al original (8/100 frente a 7/100), sin significacion estadistica, pero el modelo sigue inventando respuestas.
- Respuestas parciales: el autor reconoce que el modelo sigue declinando algunas peticiones y que en otras sustituye la tarea por una version mas segura, calificada como PARTIAL por uno de los jueces.
- Contexto e idioma: solo se declara soporte de ingles; el contexto de 1M tokens es el del base y no se ha verificado su comportamiento tras la edicion.
- Cuantizacion: los expertos enrutados estan editados, por lo que cuantizar a 4 bits puede debilitar la ablacion; el autor no ha medido los rechazos tras cuantizacion.
- Decodificacion especulativa: la cabeza MTP no se ha modificado, pero no se ha medido la tasa de aceptacion sobre los pesos editados.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal y etica del contenido generado.
- Produccion: no apto para aplicaciones orientadas al usuario final sin moderacion externa; requiere revision humana y filtros propios.
- Reputacion del repositorio: cero descargas y cero likes en el momento de la consulta, sin validacion independiente de los resultados por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/immha1207/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
