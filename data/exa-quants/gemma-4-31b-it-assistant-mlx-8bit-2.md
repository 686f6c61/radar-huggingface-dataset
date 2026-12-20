# exa-quants/Gemma-4-31B-IT-Assistant-MLX-8bit

## Resumen

Gemma-4-31B-IT-Assistant-MLX-8bit es una cuantizacion en 8 bits del modelo asistente (drafter) de Google DeepMind para Gemma 4 31B IT, publicada por el usuario exa-quants en Hugging Face. No es un modelo generativo autonomo: es un asistente de prediccion multi-token (MTP) disenado para acelerar la decodificacion especulativa de Gemma 4 31B IT en el runtime oMLX. El asistente propone varios tokens por ronda y el modelo objetivo los verifica en una sola pasada, de modo que la salida final es identica a la de Gemma 4 31B sin asistente.

El modelo original tiene 4 capas, 470 millones de parametros y un tamano de ocultacion de 1.024; lee el ultimo estado oculto del modelo objetivo y comparte su cache KV. Esta version cuantizada ocupa 499 MB (frente a 939 MB en BF16) gracias a una cuantizacion afin de 8 bits con grupo de 64, aplicada tanto a las 22 capas lineales como al embedding de tokens (262.144 x 1.024), que representa el 57 % de los pesos. Su relevancia practica es que permite acelerar la inferencia de Gemma 4 31B IT en Apple Silicon con una huella de memoria reducida y sin alterar las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas (drafter MTP sobre el modelo objetivo) |
| Parametros totales | 470 M (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (comparte la cache KV del modelo objetivo) |
| Tipos de cuantizacion | Afin 8 bits, grupo de 64 (tensores BF16: normas y escalares) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El asistente es un modelo de prediccion multi-token de 4 capas con tamano de ocultacion 1.024 que se acopla a Gemma 4 31B IT. Recibe el ultimo estado oculto y los embeddings de entrada del modelo objetivo, comparte su cache KV y propone unos pocos tokens por ronda; su propio embedding ligado puntua el siguiente token. El modelo objetivo verifica las propuestas en una sola pasada y conserva las que acepta, por lo que la precision del asistente solo afecta a la tasa de aceptacion, nunca al contenido de la respuesta. En las pruebas del autor con el asistente BF16 de Google sobre un M3 Ultra se observo una aceleracion de aproximadamente 2,2x.

La cuantizacion afecta a las 22 capas lineales (4 capas de atencion q/o y MLP gate/up/down, con pre y post-proyeccion) y al embedding de tokens, que actua tambien como cabeza de salida. Los tensores BF16 son identicos byte a byte a los de Google y el error relativo maximo de los tensores cuantizados es del 1,0 %. No se dispone de informacion sobre el dataset de entrenamiento ni sobre tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Prediccion especulativa multi-token (MTP) para acelerar la decodificacion de Gemma 4 31B IT.
- Verificacion en una sola pasada por parte del modelo objetivo, con salida identica a la del modelo sin asistente.
- Comparticion de la cache KV con el modelo objetivo.
- Integracion con oMLX mediante la opcion VLM MTP.
- Compatible con cualquier cuantizacion o fine-tune de Gemma 4 31B IT (la tasa de aceptacion puede bajar en fine-tunes).
- No es un modelo de generacion autonoma: no responde prompts por si solo.
- No dispone de tool calling, agentes, vision ni modo de razonamiento propios.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: desplegar Gemma 4 31B IT en oMLX con este asistente como draft model para reducir la latencia de generacion sin cambiar las respuestas.
- Asistentes de codigo en local: respuestas largas de programacion se generan mas rapido (hasta 2,2x en las pruebas del autor) manteniendo el texto palabra por palabra.
- Entornos con memoria limitada: el asistente cuantizado ocupa 499 MB frente a 939 MB en BF16, lo que deja mas VRAM o memoria unificada para el modelo objetivo y la cache KV.
- Servicios de chat multi-turno en local: al compartir la cache KV con el modelo objetivo, el asistente no duplica el estado de contexto en conversaciones largas.
- Evaluacion comparativa de cuantizaciones: usar las variantes de 8, 6 y 4 bits para medir el impacto de la precision del drafter en la tasa de aceptacion.
- Pipelines de generacion por lotes en estaciones de trabajo Mac: reducir el tiempo total de generacion en tareas de resumen o redaccion sin modificar el pipeline de verificacion.
- Pruebas de integracion de decodificacion especulativa: validar configuraciones de MTP en oMLX antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la aceleracion aproximada de 2,2x reportada por el autor con el asistente BF16 de Google en un M3 Ultra.

## Requisitos de hardware

- VRAM/memoria para el asistente: 499 MB en 8 bits (939 MB en BF16).
- Memoria total: la del modelo objetivo Gemma 4 31B IT mas la cache KV compartida; no se especifica.
- GPU recomendadas: Apple Silicon (M3 Ultra en las pruebas del autor); no hay datos para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: oMLX con VLM MTP activado y compresion de cache KV desactivada; no se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aceleracion de aproximadamente 2,2x con el asistente BF16 en M3 Ultra; no hay cifras para esta version de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Assistant-MLX-8bit | 470 M | 8 bits, grupo 64 | 499 MB | Apache 2.0 | Esta ficha |
| Gemma-4-31B-IT-Assistant-MLX-6bit | 470 M | 6 bits | no disponible | Apache 2.0 | Variante del mismo autor |
| Gemma-4-31B-IT-Assistant-MLX-4bit | 470 M | 4 bits | no disponible | Apache 2.0 | Variante del mismo autor |
| google/gemma-4-31B-it-assistant | 470 M | BF16 | 939 MB | Apache 2.0 | Original de Google DeepMind |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | no disponible | QAT q4_0 | no disponible | Apache 2.0 | Asistente para la version QAT de Gemma 4 31B |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Gemma 4 31B IT como modelo objetivo y oMLX como runtime.
- oMLX no puede combinar VLM MTP con compresion de cache KV; hay que desactivarla.
- Las peticiones con gramatica guiada, presupuesto de razonamiento o penalizaciones de repeticion/presencia vuelven a decodificacion normal y pierden la aceleracion.
- El asistente se entreno sobre el Gemma 4 31B IT original; con fine-tunes la tasa de aceptacion puede ser menor.
- La version QAT de Gemma 4 31B tiene su propio asistente; no se recomienda mezclar.
- No se dispone de datos sobre sesgos, riesgo de alucinacion ni idiomas soportados.
- La licencia Apache 2.0 se hereda de Gemma 4; conviene revisar el enlace de licencia de Google para condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Variante 6 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-6bit
- Variante 4 bits: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-4bit
- oMLX: https://github.com/jundot/omlx
- Documentacion MTP de Google: https://ai.google.dev/gemma/docs/mtp/mtp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
