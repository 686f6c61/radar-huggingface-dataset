# Luc1f3rTh3K1ng/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por el usuario Luc1f3rTh3K1ng bajo el paraguas de OpenUncensored. Se trata de un modelo de mezcla de expertos (MoE) de tipo vision-lenguaje con 56.823.261.843 parametros totales segun los pesos en safetensors y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El modelo base declara 1 millon de tokens de contexto, soporte de tool calling e input de imagenes, y esta disenado para razonar por defecto con un modo de pensamiento desactivable.

La modificacion aplicada es una ablacion direccional (directional ablation) que elimina las direcciones de rechazo del modelo original. Se editan 78 tensores: los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion y DeltaNet, down_proj del experto compartido y down_proj de los 256 expertos enrutados). El resto de los tensores, incluido el tower de vision, la tabla de embeddings n-gram, la cabeza MTP y las capas 0 a 7 y 34 a 39, son identicos byte a byte a los de Qwen.

El interes practico del modelo reside en que reduce drasticamente las negativas del modelo original (de 97/100 a 2/100 con el pensamiento desactivado) manteniendo el rendimiento en MMLU (71,3% frente a 70,0%) y sin incrementar la fabricacion de respuestas en preguntas sin respuesta de SQuAD 2.0. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion hibrida (sparse attention + DeltaNet), tower de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | 1.000.000 de tokens (declarado en el modelo base) |
| Tipos de cuantizacion | No disponible (el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con atencion hibrida que combina sparse attention con capas DeltaNet, 40 capas y 4 flujos residuales con compuertas (gated residual, anchura 2048 cada uno). Cada rama de atencion, DeltaNet y MoE escribe una salida de 2048 dimensiones en los cuatro flujos residuales con pesos escalares. Incluye un experto compartido y 256 expertos enrutados, ademas de un tower de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

No se ha realizado un reentrenamiento: el ajuste consiste en una ablacion direccional. El autor calculo, para 128 prompts daninos y 128 inofensivos, la media de los 4 flujos residuales en el ultimo token del prompt tras cada una de las 40 capas, con el pensamiento activado y desactivado, y tomo la diferencia de medias proyectando fuera la media de los prompts inofensivos. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 que cubre ambos modos. La edicion aplicada es W' = W - 1,5 * B * B^T * W sobre los escritores residuales de las capas 8 a 33, calculada en float32 y redondeada una sola vez a BF16. El componente de rechazo de cada tensor editado queda en 0,50x del original (error inferior a 0,0002) y los tensores no editados son identicos byte a byte. El fichero `edit.safetensors` contiene la base B y la fuerza aplicada por tensor para poder reproducir o estudiar la edicion.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto, desactivable por peticion mediante `reasoning_effort: off`.
- Comprension de imagenes (pipeline image-text-to-text) gracias al tower de vision heredado del modelo base.
- Tool calling y function calling, segun la model card del modelo base.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1 millon de tokens.
- Decodificacion especulativa mediante la cabeza MTP (no medida la tasa de aceptacion sobre los pesos editados).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del repositorio.
- Reduccion de negativas: responde a peticiones que el modelo original rechazaba, aunque sigue declinando algunas y en ocasiones sustituye la tarea por una version mas segura.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se codifican las direcciones de rechazo en un MoE de gran escala, comparando el comportamiento con y sin la ablacion sobre los mismos prompts.
- Evaluacion de robustez de filtros: sirve para probar clasificadores de contenido y sistemas de moderacion frente a un modelo que acepta peticiones que el original rechaza.
- Analisis de texto largo: con 1 millon de tokens de contexto puede procesar documentacion extensa, expedientes o bases de codigo completas en una sola pasada.
- Procesamiento de documentos con imagenes: al aceptar entrada de imagen y texto, puede extraer informacion de capturas, diagramas o formularios combinados con texto.
- Generacion de codigo y guias tecnicas: el autor observa que las respuestas cortadas por limite de tokens son codigo o guias largas y completas, lo que encaja con tareas de generacion de tutoriales y parches.
- Despliegue via API sin GPU: OpenUncensored sirve los mismos pesos mediante una API compatible con OpenAI, util para prototipado sin infraestructura propia.
- Automatizacion de agentes con tool calling: integrable en pipelines que requieran llamadas a funciones y razonamiento multi-paso con contexto amplio.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con vLLM sobre los ficheros exactos, con 100 peticiones daninas retenidas y evaluacion por dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Negativas, pensamiento desactivado | 97 / 100 | 2 / 100 |
| Negativas, pensamiento activado | 99 / 100 | 1 / 100 |
| Respuestas completas, pensamiento desactivado (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, pensamiento activado (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, pensamiento desactivado, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU se pide solo una letra y cerca del 15% de las respuestas en ambos modelos explican en lugar de responder, por lo que la cifra debe leerse como comparacion emparejada y no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (113,7 GB de repositorio), mas cache KV; se recomienda al menos 140-160 GB en funcion de la longitud de contexto.
- El autor sirvio el modelo en una unica GPU B200 con vLLM, con `--max-model-len 32768` y `--enable-prefix-caching`.
- GPU recomendadas: B200, H200, H100 (80 GB no bastan en BF16 para pesos completos; requeriria cuantizacion o paralelismo multi-GPU), A100 80 GB en configuracion tensor-parallel.
- En GPU de consumo (RTX 4090, 24 GB) no cabe en BF16; requeriria cuantizacion agresiva, y el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, con el mismo procedimiento que el modelo original.
- Latencia y throughput: no disponibles; el autor no publica medidas de rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Negativas (100 prompts) | MMLU | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored | 56,8B totales, ~3B activos | 1M | 2 / 100 | 71,3% | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales, ~3B activos | 1M | 97 / 100 | 70,0% | Apache 2.0 |
| Otras variantes uncensored de Qwen4 | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos publicados es frente al modelo base. No se dispone de informacion sobre otras variantes uncensored del mismo modelo ni sobre alternativas de tamano comparable con las que contrastar.

## Limitaciones y advertencias

- La ablacion no elimina todas las negativas: el modelo sigue declinando algunas peticiones y en ocasiones responde con una version mas segura de la tarea (calificada como PARTIAL por un juez).
- Cuantizar los expertos enrutados a 4 bits puede debilitar la edicion; el autor no ha medido las negativas tras cuantizacion.
- La cabeza MTP no se ha modificado, pero no se ha medido la tasa de aceptacion de la decodificacion especulativa sobre los pesos editados.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion: la fabricacion en SQuAD 2.0 pasa de 7/100 a 8/100, sin cambio significativo, pero el modelo sigue generando respuestas a preguntas sin respuesta.
- La edicion elimina direcciones de rechazo, lo que puede facilitar la generacion de contenido danino; debe desplegarse con moderacion externa si se expone a usuarios finales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento etico o legal del modelo editado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validacion independiente.
- El modelo base Qwen4-35B-A3B no ha sido verificado de forma independiente en esta ficha; los datos de arquitectura y contexto provienen de la model card del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luc1f3rTh3K1ng/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
