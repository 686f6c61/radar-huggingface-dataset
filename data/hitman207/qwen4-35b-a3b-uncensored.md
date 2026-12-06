# hitman207/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35 mil millones de parametros nominales con 3 mil millones activos por token, ventana de contexto de hasta 1 millon de tokens y capacidad de vision. Lo desarrolla el usuario hitman207 bajo la marca OpenUncensored y aplica una tecnica de ablacion direccional para eliminar los comportamientos de rechazo (refusals) del modelo original. El resultado es un modelo que responde a peticiones que el original declinaria, manteniendo el mismo formato, tamano y arquitectura.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de "abliteration" sobre un MoE multimodal moderno, con una metodologia reproducible y cuantificada; por otro, sirve para evaluar los riesgos y las limitaciones de este tipo de intervenciones, que modifican solo 78 tensores (los escritores residuales de las capas 8 a 33) de un total que ronda los varios cientos. El modelo conserva el pipeline image-text-to-text, el soporte de tool calling y el modo de razonamiento (thinking) del original.

El modelo base declara licencia Apache 2.0, y este ajuste hereda la misma licencia. El idioma declarado es unicamente ingles. El repositorio ocupa 113,7 GB en BF16 y el recuento real de parametros en safetensors es de 56.823.261.843, muy superior a los 35B nominales, lo que refleja la tabla de embeddings n-gram y los expertos enrutados del MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion dispersa), torre de vision, cabeza MTP y embeddings n-gram |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); 35B nominales, 3B activos |
| Parametros activos | 3B (aproximado, segun denominacion del modelo base) |
| Longitud de contexto | Hasta 1.000.000 de tokens (contexto completo del modelo base); en el ejemplo de despliegue se limita a 32.768 |
| Tipos de cuantizacion | BF16 original; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion; no se han medido rechazos tras cuantizacion |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers, vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que combina atencion lineal DeltaNet con atencion dispersa, cuatro flujos residuales con compuertas (gated residual, anchura 2.048 cada uno), un experto compartido y 256 expertos enrutados, ademas de una torre de vision para entrada de imagenes, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla de embeddings n-gram. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion proporcionada.

El ajuste no es un entrenamiento adicional: es una ablacion direccional aplicada en inferencia sobre los pesos. El autor calcula, para 128 prompts daninos y 128 inofensivos, la media de los cuatro flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, en modo thinking activado y desactivado, y obtiene la diferencia de medias por capa y modo. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), construye una base de rango 2 por capa que cubre ambas. La edicion se aplica a todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion, down_proj del experto compartido y down_proj fusionado de los 256 expertos enrutados) con la formula W' = W - 1,5 B B^T W, calculada en float32 y redondeada una sola vez a BF16. El componente de rechazo de cada tensor editado queda en 0,50x del original (error inferior a 0,0002) y el cambio fuera de la base B es solo redondeo BF16 (inferior al 0,17%). Los tensores no editados son identicos byte a byte. El fichero edit.safetensors contiene la base B y la fuerza de edicion de cada uno de los 78 tensores, lo que permite reaplicar o estudiar la intervencion.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (activado por defecto en el modelo base; se puede desactivar por peticion con `reasoning_effort: "off"`).
- Entrada de imagenes (pipeline image-text-to-text) mediante la torre de vision del modelo base.
- Tool calling y function calling compatibles con el formato del modelo original.
- Razonamiento multi-paso y uso como agente, con soporte de contexto largo de hasta 1M de tokens.
- Decodificacion especulativa mediante la cabeza MTP (sin medir la tasa de aceptacion sobre los pesos editados).
- Capacidades multilingues limitadas al ingles declarado.
- Respuesta a peticiones que el modelo original rechazaria: en la evaluacion del autor, los rechazos bajan de 97/100 a 2/100 con thinking desactivado y de 99/100 a 1/100 con thinking activado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se codifican las direcciones de rechazo en un MoE multimodal y comparar el comportamiento antes y despues de la ablacion, usando edit.safetensors para reproducir la intervencion.
- Analisis de robustez de filtros de contenido: evaluar si los sistemas de moderacion externos detectan respuestas generadas por un modelo abliterado, con el mismo formato y tamano que el original.
- Generacion de codigo y guias tecnicas: el autor observa que las respuestas que alcanzan el limite de tokens son codigo o guias largas y terminadas, no bucles de repeticion, lo que lo hace util para tareas de documentacion tecnica extensa.
- Procesamiento de documentos con imagenes: al conservar la torre de vision y el contexto de 1M tokens, puede usarse para extraer informacion de PDFs escaneados o capturas en pipelines documentales.
- Despliegue de agentes con tool calling: el modelo mantiene el soporte de llamadas a funciones del original y puede integrarse en orquestadores de agentes que necesiten contexto largo.
- Evaluacion comparativa de cuantizacion: dado que el autor advierte que la cuantizacion a 4 bits puede debilitar la edicion, sirve como banco de pruebas para medir el efecto de la cuantizacion sobre intervenciones en pesos.
- Servicio via API compatible con OpenAI: el autor ofrece los pesos a traves de OpenUncensored con los identificadores `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`, sin necesidad de GPU propia.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre los ficheros exactos, con 100 peticiones daninas retenidas y evaluacion por dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (prueba exacta de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y cerca del 15 % de las respuestas en ambos modelos explican en lugar de contestar, por lo que las cifras deben leerse como comparacion pareada y no como puntuacion de leaderboard. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMMU) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en BF16 los pesos ocupan aproximadamente 113,7 GB, por lo que se necesita al menos una GPU con 140 GB o varias GPU. El autor lo sirvio en una sola B200 con vLLM.
- GPU recomendadas: B200 (validada por el autor), H100 80 GB en configuracion multi-GPU, A100 80 GB en multi-GPU. No cabe en GPUs de consumo como la RTX 4090 (24 GB) en BF16.
- Cuantizacion: no se han publicado mediciones de rechazo tras cuantizar; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion. Es previsible que versiones GGUF de 4 bits quepan en GPUs de consumo, pero el comportamiento no esta verificado.
- Despliegue: vLLM (comando de ejemplo con `--trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP permite decodificacion especulativa, pero el autor no midio la tasa de aceptacion sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B reales, 3B activos | 1M | Si | Apache 2.0 | Pesos publicos; API de pago en OpenUncensored |
| Qwen/Qwen4-35B-A3B (base) | 56,8B reales, 3B activos | 1M | Si | Apache 2.0 | Pesos publicos |
| Alternativas abliteradas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos disponibles es contra el modelo base, que se recoge en la tabla de benchmarks. No se dispone de informacion sobre otros modelos abliterados comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La edicion elimina la mayor parte de los rechazos, pero no todos: el autor indica que el modelo sigue declinando algunas peticiones y que en otras sustituye la tarea por una version mas segura (calificada como PARTIAL por uno de los jueces).
- La cuantizacion de los expertos enrutados a 4 bits puede debilitar la edicion; no se ha medido el efecto sobre la tasa de rechazo.
- La cabeza MTP no se modifica, por lo que la decodificacion especulativa funciona, pero no se ha medido la tasa de aceptacion sobre los pesos editados.
- Riesgo de alucinacion: la metrica de SQuAD 2.0 muestra 8/100 preguntas sin respuesta contestadas igualmente, frente a 7/100 del original; la diferencia no es significativa, pero el modelo no esta libre de fabricacion.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible; el modelo base y el ajuste solo declaran ingles.
- Limitacion idiomatica: solo se declara ingles, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; el autor no ofrece garantias sobre el uso de las respuestas.
- El modelo esta disenado explicitamente para reducir rechazos, lo que puede facilitar la generacion de contenido danino; debe evaluarse el cumplimiento normativo antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitman207/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
