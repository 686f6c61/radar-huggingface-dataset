# Mantyweb/qwen3.5-4b-manty-humanizer-v1

## Resumen

Qwen3.5 4B Manty Humanizer v1 es un adaptador LoRA experimental desarrollado por Mantyweb (George Manty) sobre el modelo base Qwen/Qwen3.5-4B. Su objetivo es generar correos de trabajo breves y mensajes informales en ingles con un tono mas natural y humano que el del modelo base sin ajustar. El adaptador se entreno con el dataset Writing 320, compuesto por 320 peticiones y borradores, y se distribuye tanto como adaptador PEFT (safetensors) como en formato GGUF fusionado y cuantizado para su uso en LM Studio o llama.cpp.

El modelo es relevante como ejemplo de ajuste fino ligero orientado a una tarea concreta de redaccion, con una licencia permisiva (Apache 2.0) y un tamano que permite ejecutarlo en GPU de consumo. No obstante, el propio autor advierte de que se trata de un experimento temprano: el adaptador original no supero los criterios automaticos de evaluacion ni se completo la revision humana formal de dos lectores, y presenta carencias factuales documentadas.

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-4B (mas alla de su naturaleza transformer y su tamano nominal de 4B), por lo que los datos estructurales se marcan como no disponibles cuando no aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B); adaptador LoRA sobre el mismo |
| Parametros totales | 4B (nominal, segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens (configuracion recomendada por el autor en LM Studio) |
| Tipos de cuantizacion | Q4_K_M (GGUF fusionado publicado); NF4 doble-cuantizado en la evaluacion del adaptador original |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), GGUF (fusionado Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.5-4B. No se especifica en la informacion disponible el rango del adaptador, las capas objetivo ni la composicion exacta del dataset mas alla de las 320 peticiones y borradores del dataset Writing 320. El entrenamiento se centro en la generacion de correos profesionales breves y mensajes casuales en ingles.

El autor documento un proceso de seleccion de checkpoint: conservo el checkpoint tras la primera pasada por el conjunto de entrenamiento porque presentaba cinco carencias factuales materiales frente a las diez de la segunda pasada en una bateria de 44 prompts. La segunda pasada mejoro en tareas practicas (11 de 24 respuestas satisfactorias frente a 8 de 24 de la primera), pero ninguno de los checkpoints de solo escritura cumplio ninguno de los diez rangos de longitud solicitados para encargos largos, mientras que el Qwen base cumplio ocho. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto orientada a redaccion: correos de trabajo breves, mensajes informales y borradores de respuesta.
- Asistencia de escritura con instrucciones de tono, destinatario y hechos a conservar.
- Generacion conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: el autor recomienda desactivarlo ("turn off thinking") en la configuracion de LM Studio; no se documentan mas detalles.
- Vision o audio: no disponible.

## Casos de uso

- Redaccion de correos profesionales breves: el adaptador se entreno especificamente para generar correos de trabajo con un tono natural; se le puede indicar destinatario, hechos a conservar y tono deseado en el prompt.
- Mensajes informales y casuales: el autor lo valoro mejor que el modelo base en un texto a un amigo en su prueba ciega, lo que lo hace adecuado para borradores de mensajes cotidianos.
- Borradores rapidos en hardware limitado: al ejecutarse como GGUF Q4_K_M en una RTX 3070 de 8 GiB, sirve para generar borradores cortos en equipos de consumo sin infraestructura dedicada.
- Experimentacion con tecnicas de humanizacion de texto: util como punto de partida para investigadores que quieran estudiar el efecto de LoRA sobre el estilo de escritura frente al modelo base.
- Comparacion de estilos base vs. ajustado: el autor publico resultados de un juez IA sobre 44 prompts que permiten replicar la comparacion naturalidad/precision/instrucciones entre adaptador y Qwen stock.
- Prototipado de asistentes de escritura en ingles: integrable via Transformers/PEFT o llama.cpp para validar flujos de asistencia de redaccion antes de pasar a un modelo mayor (el autor recomienda Gemma 4 12B Humanizer para uso general).

## Benchmarks y rendimiento

Los unicos datos publicados son comparaciones realizadas por el autor con un juez IA sobre 44 prompts (adaptador frente a Qwen base, a ciegas):

| Medida | Mejor | Peor | Igual |
|---|---:|---:|---:|
| Naturalidad | 25 | 5 | 14 |
| Precision factual | 24 | 5 | 15 |
| Seguimiento de instrucciones | 20 | 8 | 16 |

En un panel separado de 12 mensajes con dos jueces IA calibrados: 4 victorias estables del adaptador, 3 derrotas y 5 empates frente al base. En tareas practicas, el segundo checkpoint obtuvo 11 de 24 respuestas satisfactorias frente a 8 de 24 del primero. Ningun checkpoint de solo escritura cumplio los rangos de longitud solicitados para encargos largos (0 de 10), frente a 8 de 10 del Qwen base. En la prueba ciega del propietario en LM Studio (tres prompts, cuatro respuestas anonimas), el Humanizer quedo por delante del Qwen stock en dos de tres prompts, con media de 2,33 frente a 2,67 (1 = primero).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 4B ocupa aproximadamente 2,8 GB en disco (tamano del repo); la inferencia cabe holgadamente en 8 GiB de VRAM con contexto de 8.192 tokens.
- GPU recomendadas: el autor verifico el modelo en una NVIDIA RTX 3070 de 8 GiB con el runtime llama.cpp CUDA 12 (version 2.84.0). GPU de consumo con 8 GiB o mas son suficientes para el GGUF Q4_K_M; para el adaptador LoRA sobre el base en precision BF16/NF4 se necesita capacidad equivalente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GiB o mas (RTX 3070, 4060 Ti, 4070, etc.).
- Opciones de despliegue: LM Studio (importacion via CLI `lms import`), llama.cpp, Transformers + PEFT para el adaptador original. vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Parametros de inferencia recomendados por el autor: contexto 8.192, maximo de tokens nuevos 1.024, temperatura 0,65, top-p 0,90, top-k 40, thinking desactivado, min-p y penalizacion de repeticion desactivadas, MTP desactivado, semilla 1729 para la comparacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 4B Manty Humanizer v1 | 4B (base) + LoRA | 8.192 (recomendado) | Humanizacion de correos/mensajes en ingles | Apache 2.0 | HF (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Proposito general | no disponible en la informacion | HF |
| Gemma 4 12B Humanizer (Mantyweb) | 12B | no disponible | Humanizacion de escritura, recomendado por el autor para uso general | no disponible en la informacion | HF |
| Adaptador mixto anterior (Mantyweb) | 4B (base) | no disponible | Humanizacion con datos mixtos | no disponible en la informacion | HF |

Segun las evaluaciones del autor, el Qwen base supera al adaptador en seguimiento de rangos de longitud para encargos largos (8 de 10 frente a 0 de 10) y ambos Humanizers quedaron por detras de los modelos stock en la explicacion tecnica de la prueba ciega. El adaptador mixto anterior obtuvo 11 de 24 en tareas practicas, igual que el segundo checkpoint de este modelo.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor documenta cinco carencias factuales materiales en 44 prompts con el checkpoint publicado, y advierte de que el modelo puede inventar nombres, fechas, excepciones y compromisos.
- El adaptador original no supero los criterios automaticos de evaluacion ni se completo la revision humana formal de dos lectores; se publico como experimento temprano.
- Puede ignorar instrucciones o dejar un pasaje sin cambios cuando se le pide editar.
- No cumple rangos de longitud en encargos largos (0 de 10 frente a 8 de 10 del base).
- En la prueba del propietario, la explicacion sobre LoRA contenia afirmaciones erroneas (que LoRA mantiene los datos en local y que el modelo base nunca los ve).
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Las salidas del GGUF fusionado pueden diferir de las del adaptador original sobre base NF4.
- Licencia Apache 2.0 permite uso comercial, pero el autor recomienda revision humana de cada borrador antes de usarlo en produccion.
- Uso previsto acotado a borradores cortos de correo y mensajes; para escritura general el autor recomienda su modelo Gemma 4 12B Humanizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mantyweb/qwen3.5-4b-manty-humanizer-v1
- Dataset Writing 320: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing
- Notas de release y revision factual: https://huggingface.co/datasets/Mantyweb/manty-humanizer-v1-writing/blob/main/RELEASE-NOTES.md
- Checksums del paquete: https://huggingface.co/Mantyweb/qwen3.5-4b-manty-humanizer-v1/blob/main/SHA256SUMS
- Avisos de fuentes upstream: UPSTREAM-NOTICES.md (en el repositorio del modelo)
- Guia de importacion de LM Studio: https://lmstudio.ai/docs/cli/local-models/import
- Modelo Gemma 4 12B Humanizer recomendado por el autor: https://huggingface.co/Mantyweb/gemma-4-12b-manty-humanizer-writing320
