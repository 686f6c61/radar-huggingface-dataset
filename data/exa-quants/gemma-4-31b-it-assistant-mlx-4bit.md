# exa-quants/gemma-4-31B-it-assistant-MLX-4bit

## Resumen

`exa-quants/gemma-4-31B-it-assistant-MLX-4bit` es una cuantización en 4 bits del modelo asistente de predicción multi-token (MTP) de Google DeepMind para Gemma 4 31B IT, empaquetada en formato MLX para su uso con el runtime oMLX. No es un modelo generativo autónomo: actúa como *drafter* en decodificación especulativa, proponiendo varios tokens por ronda que el modelo objetivo (Gemma 4 31B IT) verifica en una sola pasada. El resultado es exactamente el mismo que ejecutar Gemma 4 31B IT sin asistente, pero con menor latencia: el autor reporta aproximadamente 2,2x de aceleración con el asistente original en BF16 sobre un Apple M3 Ultra.

El modelo original tiene 4 capas, 470 millones de parámetros y un tamaño oculto de 1.024; lee el último estado oculto del modelo objetivo y comparte su caché KV. Esta versión cuantizada ocupa 264 MB (frente a 939 MB en BF16) y aplica cuantización afín de 4 bits con grupo de 64 a 22 capas lineales y al embedding de tokens (262.144 x 1.024, también cabeza de salida). Es relevante porque permite acelerar inferencia local de Gemma 4 31B IT en Apple Silicon con una huella de memoria mínima, sin alterar la salida del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas como drafter MTP (multi-token prediction) para Gemma 4 31B IT |
| Parametros totales | 470M (modelo original); el recuento de esta cuantización no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (comparte la caché KV del modelo objetivo) |
| Tipos de cuantizacion | Afín 4 bits, grupo de 64; normas y escalares en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | MLX safetensors (264 MB; 0,3 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo asistente es un drafter de predicción multi-token de 4 capas con tamaño oculto de 1.024 y 470M de parámetros. Toma los embeddings de entrada del modelo objetivo, lee su último estado oculto y comparte su caché KV; su propio embedding atado puntúa el siguiente token. En cada ronda propone varios tokens candidatos que Gemma 4 31B IT verifica en una única pasada, aceptando los que coinciden. Se entrenó sobre el Gemma 4 31B IT original, no sobre variantes QAT ni fine-tunes.

La cuantización de esta versión aplica formato afín de 4 bits con grupo de 64 a 22 capas lineales (q/o de atención y gate/up/down de MLP, con pre y post-proyección) y al embedding de tokens, que representa el 57 % de los pesos. Las normas y escalares de capa permanecen en BF16 y son idénticos byte a byte a los de Google; el error relativo máximo de los tensores cuantizados es del 12 %. Según el autor, la precisión del asistente solo afecta a la tasa de aceptación de las propuestas, nunca a la salida final.

## Capacidades

- Decodificación especulativa como drafter MTP para Gemma 4 31B IT en oMLX.
- Propuesta de múltiples tokens por ronda con verificación en una sola pasada del modelo objetivo.
- Compartición de caché KV y de embeddings de entrada con el modelo objetivo.
- No genera texto de forma autónoma; requiere el modelo objetivo para producir salida.
- No dispone de tool calling, agentes ni capacidades multilingües propias.
- Requiere activar VLM MTP en oMLX y desactivar la compresión de caché KV (incompatibles).
- Las peticiones con gramática guiada, presupuesto de razonamiento o penalizaciones de repetición/presencia vuelven a decodificación normal.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: en oMLX sobre un M3 Ultra, el autor reporta unas 2,2x de mejora con el asistente BF16; esta versión 4 bits reduce la huella a 264 MB, útil en equipos con memoria unificada limitada.
- Generación de código asistida por IA en local: respuestas largas de código de Gemma 4 31B IT se emiten palabra por palabra igual que sin asistente, pero en menos tiempo, con la ventaja de que la salida no cambia.
- Despliegue en portátiles Mac con memoria unificada moderada: el asistente añade solo 264 MB al presupuesto de memoria del modelo objetivo, permitiendo ejecutar Gemma 4 31B IT cuantizado con decodificación especulativa.
- Servicios de chat en local con baja latencia: al mantener la salida idéntica al modelo base, es seguro integrarlo en aplicaciones existentes que ya usan Gemma 4 31B IT sin revalidar respuestas.
- Evaluación comparativa de estrategias de cuantización: los niveles 4, 6 y 8 bits publicados por el mismo autor permiten medir el impacto de la precisión del drafter en la tasa de aceptación.
- Experimentación con decodificación especulativa en investigación: al ser un drafter pequeño y de código abierto (Apache 2.0), sirve para estudiar tasas de aceptación y latencia en pipelines MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es una aceleración aproximada de 2,2x con el asistente BF16 de Google en oMLX sobre un Apple M3 Ultra.

## Requisitos de hardware

- VRAM/memoria del asistente: 264 MB en 4 bits (939 MB en BF16 original).
- Requiere además el modelo objetivo Gemma 4 31B IT (cualquier cuantización o fine-tune) cargado en el mismo runtime.
- Hardware objetivo: Apple Silicon con MLX y oMLX; el autor probó sobre un M3 Ultra.
- No está pensado para GPU NVIDIA ni para runtimes como vLLM, llama.cpp, Ollama o TGI, al estar en formato MLX.
- Latencia y throughput: no disponibles más allá de la aceleración de 2,2x reportada en M3 Ultra con el asistente BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exa-quants/gemma-4-31B-it-assistant-MLX-4bit | 470M (original) | No disponible | ~2,2x con BF16 en M3 Ultra (reportado) | Apache 2.0 | Hugging Face (MLX) |
| exa-quants/gemma-4-31B-it-assistant-MLX-8bit | 470M (original) | No disponible | No disponible | Apache 2.0 | Hugging Face (MLX) |
| exa-quants/gemma-4-31B-it-assistant-MLX-6bit | 470M (original) | No disponible | No disponible | Apache 2.0 | Hugging Face (MLX) |
| google/gemma-4-31B-it-assistant | 470M | No disponible | Base BF16, 939 MB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: sin Gemma 4 31B IT como objetivo no produce salida útil.
- La tasa de aceptación puede bajar con fine-tunes del modelo objetivo, ya que se entrenó sobre el Gemma 4 31B IT original.
- No es compatible con la compresión de caché KV en oMLX; hay que desactivarla.
- Las peticiones con gramática guiada, presupuesto de razonamiento o penalizaciones de repetición/presencia recurren a decodificación normal, perdiendo la aceleración.
- La versión QAT de Gemma 4 31B tiene su propio asistente (`google/gemma-4-31B-it-qat-q4_0-unquantized-assistant`); este no es el adecuado para ella.
- El error relativo máximo de los pesos cuantizados es del 12 %, lo que puede reducir la tasa de aceptación frente al BF16.
- Licencia Apache 2.0 heredada de Gemma 4; conviene revisar los términos de uso de Gemma 4 enlazados por el autor.
- Sin datos de sesgos, alucinación ni cobertura idiomática publicados para esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Versión 8 bits: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-8bit
- Versión 6 bits: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-6bit
- Runtime oMLX: https://github.com/jundot/omlx
- Documentación MTP de Google: https://ai.google.dev/gemma/docs/mtp/mtp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
