# exa-quants/Gemma-4-31B-IT-Assistant-MLX-6bit

## Resumen

Gemma-4-31B-IT-Assistant-MLX-6bit es una cuantizacion en 6 bits del modelo asistente de prediccion multi-token (MTP) de Google DeepMind para Gemma 4 31B IT, publicada por el usuario exa-quants en formato MLX. El modelo original es un drafter de 470 millones de parametros y 4 capas que lee el ultimo estado oculto del modelo objetivo y propone varios tokens por ronda; el modelo objetivo los verifica en una sola pasada y acepta los que coinciden. El resultado es una decodificacion especulativa que, segun el autor, produce exactamente las mismas respuestas que Gemma 4 31B solo, pero mas rapido (aproximadamente 2,2x con el asistente BF16 original en pruebas sobre un M3 Ultra).

Esta variante concreta aplica cuantizacion afin de 6 bits con grupo de 64 a las 22 capas lineales y al embedding de tokens (262.144 x 1.024, compartido con la cabeza de salida), reduciendo el peso de 939 MB en BF16 a 382 MB. Los tensores de normalizacion y los escalares de capa se mantienen en BF16 byte a byte identicos a los de Google. Esta pensada para usarse con el runtime oMLX en Apple Silicon junto a cualquier cuantizacion o fine-tune de Gemma 4 31B IT.

Su relevancia es practica: permite acelerar la inferencia de un modelo de 31B en hardware de consumo Apple sin alterar la calidad de las respuestas, siempre que se cumplan las condiciones de compatibilidad de oMLX (MTP activado y compresion de KV cache desactivada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas como drafter MTP (multi-token prediction); hidden size 1.024; lee el estado oculto del modelo objetivo y comparte su KV cache |
| Parametros totales | 470 millones (modelo original BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Gemma 4 31B IT; no se especifica en la informacion) |
| Tipos de cuantizacion | Afin 6 bits, group size 64 (22 capas lineales y embedding); normas y escalares en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El asistente original de Google DeepMind es un drafter de prediccion multi-token de 4 capas con 470 millones de parametros y un tamano oculto de 1.024. Toma los embeddings de entrada del modelo objetivo, lee su ultimo estado oculto y comparte su KV cache, proponiendo varios tokens por ronda. Su propio embedding atado puntua el siguiente token. El modelo objetivo verifica las propuestas en una unica pasada y conserva las que coinciden, lo que acelera la generacion sin modificar la salida.

Esta version cuantizada mantiene intactos los tensores BF16 (normas y escalares de capa) y aplica cuantizacion afin de 6 bits con grupo de 64 a las 22 capas lineales (q/o de atencion y gate/up/down de MLP, pre y post-proyeccion) y al embedding de tokens, que representa el 57% de los pesos. El error relativo maximo de peso de los tensores cuantizados es del 3,1%. No se dispone de informacion sobre el proceso de entrenamiento del drafter original (numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Decodificacion especulativa multi-token como drafter del modelo objetivo Gemma 4 31B IT.
- Aceleracion de generacion de texto sin alterar la salida del modelo objetivo.
- Compatibility con cualquier cuantizacion o fine-tune de Gemma 4 31B IT (aunque la aceptacion puede ser menor en fine-tunes).
- Integracion con el runtime oMLX en Apple Silicon mediante la opcion VLM MTP.
- No es un modelo autonomo de generacion: requiere siempre el modelo objetivo Gemma 4 31B IT.
- No dispone de tool calling, agentes, vision ni otras capacidades propias, al ser unicamente un drafter.

## Casos de uso

- Aceleracion de inferencia local en Mac con Apple Silicon: usar el asistente como draft model en oMLX para reducir la latencia de generacion de Gemma 4 31B IT en tareas de texto, manteniendo identicas las respuestas.
- Generacion de codigo en local: el ejemplo de la model card muestra respuestas largas de codigo de Gemma 4 31B que se generan palabra por palabra igual pero mas rapido, adecuado para entornos de desarrollo sin GPU dedicada.
- Servicios de chat de baja latencia en estaciones de trabajo con M3 Ultra o similares: la decodificacion especulativa reduce el tiempo de respuesta en conversaciones multi-turno.
- Evaluacion de cuantizaciones y fine-tunes: al no alterar la salida del modelo objetivo, permite comparar variantes de Gemma 4 31B con la misma latencia reducida.
- Despliegue en entornos de investigacion con presupuesto de VRAM/memoria limitado: el drafter ocupa solo 382 MB en 6 bits, un coste marginal frente al modelo de 31B.
- Prototipado de pipelines de generacion en MLX: aprovechar la API de oMLX para integrar MTP en aplicaciones de texto sin modificar el modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica una aceleracion de aproximadamente 2,2x con el asistente BF16 original en pruebas sobre un M3 Ultra, sin detallar el conjunto de pruebas ni metricas de calidad.

## Requisitos de hardware

- VRAM/memoria del asistente: 382 MB en 6 bits (939 MB en BF16 original); debe sumarse a la memoria del modelo objetivo Gemma 4 31B IT.
- GPU recomendadas: Apple Silicon (M3 Ultra citado en las pruebas del autor); no se especifican GPUs NVIDIA ni AMD porque el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para el modelo objetivo de 31B mas el drafter.
- Opciones de despliegue: oMLX (runtime MLX). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 2,2x de aceleracion con el asistente BF16 en M3 Ultra; no se proporcionan cifras de tokens por segundo.
- Requisito de configuracion: activar VLM MTP y desactivar la compresion de KV cache en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-IT-Assistant-MLX-6bit | 470M (drafter) | No disponible | ~2,2x con BF16 en M3 Ultra | Apache 2.0 | Hugging Face (exa-quants) |
| Gemma-4-31B-IT-Assistant-MLX-8bit | 470M (drafter) | No disponible | No disponible | Apache 2.0 | Hugging Face (exa-quants) |
| Gemma-4-31B-IT-Assistant-MLX-4bit | 470M (drafter) | No disponible | No disponible | Apache 2.0 | Hugging Face (exa-quants) |
| google/gemma-4-31B-it-assistant (BF16) | 470M (drafter) | No disponible | Referencia (~2,2x en M3 Ultra) | Apache 2.0 | Hugging Face (Google) |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Google), para la version QAT |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter junto a Gemma 4 31B IT en oMLX.
- La aceptacion de propuestas puede ser menor al emparejarlo con fine-tunes del modelo objetivo, porque el asistente se entreno sobre el Gemma 4 31B IT original.
- Incompatible con la compresion de KV cache de oMLX; es obligatorio desactivarla.
- Las peticiones con gramatica guiada, presupuesto de razonamiento (thinking budget) o penalizaciones de repeticion/presencia caen a decodificacion normal, perdiendo la aceleracion.
- La version QAT de Gemma 4 31B tiene su propio asistente; no se recomienda este para esa variante.
- La precision del asistente solo afecta a la tasa de aceptacion, nunca a la salida final, pero una cuantizacion agresiva puede reducir la aceleracion efectiva.
- Licencia Apache 2.0 heredada de Gemma 4; se debe consultar el enlace de licencia de Gemma 4 para condiciones adicionales.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos del drafter.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-6bit
- Version 8-bit: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-8bit
- Version 4-bit: https://huggingface.co/exa-quants/Gemma-4-31B-IT-Assistant-MLX-4bit
- Modelo objetivo: https://huggingface.co/google/gemma-4-31B-it
- Modelo base (asistente original): https://huggingface.co/google/gemma-4-31B-it-assistant
- Asistente de la version QAT: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Runtime oMLX: https://github.com/jundot/omlx
- Documentacion MTP de Google: https://ai.google.dev/gemma/docs/mtp/mtp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
