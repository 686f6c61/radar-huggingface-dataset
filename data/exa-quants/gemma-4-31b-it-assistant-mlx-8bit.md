# exa-quants/gemma-4-31B-it-assistant-MLX-8bit

## Resumen

`exa-quants/gemma-4-31B-it-assistant-MLX-8bit` es una cuantización en 8 bits del asistente de predicción multi-token (MTP) de Google DeepMind para Gemma 4 31B IT, empaquetada en formato MLX para su uso con el runtime oMLX en hardware Apple Silicon. No es un modelo generativo autónomo: actúa como drafter de decodificación especulativa, proponiendo unos pocos tokens que el modelo objetivo Gemma 4 31B verifica en una sola pasada y acepta o descarta.

El modelo base, `google/gemma-4-31B-it-assistant` (revisión `627c5ec1`), tiene 4 capas, 470 millones de parámetros y un tamaño oculto de 1.024; lee el último estado oculto del modelo objetivo, comparte su caché KV y utiliza los embeddings de entrada del objetivo, mientras que su propio embedding atado puntúa el siguiente token. La cuantización aquí presentada reduce el peso de 939 MB en BF16 a 499 MB en 8 bits afín con grupo de 64, cuantizando también el embedding (262.144 × 1.024), que representa el 57 % de los pesos.

Su relevancia radica en que acelera la inferencia de Gemma 4 31B sin alterar la salida: según el autor, se obtiene el mismo texto palabra por palabra, con una mejora aproximada de 2,2× usando el asistente BF16 de Google en pruebas sobre un M3 Ultra. Es una pieza de infraestructura de decodificación especulativa, no un modelo para evaluar por sus capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas como drafter MTP (multi-token prediction) para decodificación especulativa |
| Parametros totales | 470 millones (modelo base `google/gemma-4-31B-it-assistant`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la del modelo objetivo Gemma 4 31B IT) |
| Tipos de cuantizacion | Afín 8-bit con grupo de 64; normas y escalares de capa en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El asistente es un drafter de predicción multi-token de 4 capas con tamaño oculto de 1.024 y 470 millones de parámetros. Se acopla al modelo objetivo Gemma 4 31B IT: consume el último estado oculto del objetivo, comparte su caché KV, toma los embeddings de entrada del objetivo y emplea su propio embedding atado (262.144 × 1.024) para puntuar el siguiente token. En cada ronda propone varios tokens que el objetivo verifica en una sola pasada, aceptando los que coinciden con su propia distribución.

La cuantización aplicada por exa-quants es afín de 8 bits con grupo de 64 sobre 22 capas lineales (4 capas de atención q/o y MLP gate/up/down, con pre y post-proyección) y sobre el embedding de tokens, que también actúa como cabeza de salida. Los tensores en BF16 son idénticos byte a byte a los de Google y el error relativo máximo de los pesos cuantizados es del 1,0 %. El autor no proporciona detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esa información corresponde al modelo base de Google, no a esta cuantización.

## Capacidades

- Predicción multi-token (MTP) como drafter de decodificación especulativa para Gemma 4 31B IT.
- Aceleración de la generación sin modificar la salida del modelo objetivo: la precisión del asistente solo afecta a la tasa de aceptación, nunca al texto producido.
- Compatibilidad con cualquier cuantización o fine-tune de Gemma 4 31B IT como modelo objetivo (aunque la aceptación puede ser menor en fine-tunes).
- Integración con oMLX mediante la opción VLM MTP, seleccionando esta carpeta como modelo draft.
- No dispone de capacidades generativas propias: no genera texto de forma autónoma, no soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Fallback automático a decodificación normal en oMLX cuando la petición usa gramática guiada, presupuesto de pensamiento o penalizaciones de repetición/presencia.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: usar este asistente como draft model en oMLX para reducir la latencia de Gemma 4 31B IT en tareas de generación larga, aprovechando la decodificación especulativa con verificación en una sola pasada.
- Generación de código en estaciones de trabajo Mac: el autor reporta aproximadamente 2,2× de velocidad en respuestas largas de programación sobre un M3 Ultra, manteniendo la salida idéntica al modelo objetivo.
- Despliegue con restricciones de memoria: al ocupar 499 MB en lugar de 939 MB en BF16, libera unos 440 MB de memoria unificada que pueden destinarse a la caché KV o a un modelo objetivo de mayor cuantización.
- Servicio de chat multi-turno con contexto largo: al compartir la caché KV del objetivo, el asistente no duplica el coste de memoria de contexto y acelera cada turno de la conversación.
- Pipelines de evaluación y benchmarking: medir la tasa de aceptación del drafter frente a distintas cuantizaciones del objetivo (6-bit, 4-bit, QAT) para seleccionar la configuración óptima de latencia.
- Prototipado de decodificación especulativa: servir como referencia reproducible para investigar el impacto de la precisión del drafter en la tasa de aceptación, dado que el autor documenta el error relativo máximo del 1,0 %.
- Integración en entornos de desarrollo con oMLX: configurar VLM MTP en los ajustes del modelo objetivo y desactivar la compresión de caché KV, que oMLX no puede combinar con VLM MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es una aceleración aproximada de 2,2× con el asistente BF16 de Google en pruebas sobre un M3 Ultra, sin cifras de tasa de aceptación ni de throughput absoluto.

## Requisitos de hardware

- VRAM/memoria: 499 MB para los pesos cuantizados en 8 bits (939 MB en BF16 original). El asistente comparte la caché KV del modelo objetivo, por lo que no añade memoria de contexto.
- Hardware objetivo: Apple Silicon con runtime MLX (el autor reporta pruebas en M3 Ultra). No hay datos para GPUs NVIDIA.
- Cabe en cualquier Mac con Apple Silicon; el requisito real lo marca el modelo objetivo Gemma 4 31B IT, no el asistente.
- Despliegue: oMLX con la opción VLM MTP activada y la compresión de caché KV desactivada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo la mejora aproximada de 2,2× reportada en M3 Ultra con el asistente BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Formato | Licencia |
|---|---|---|---|---|---|
| exa-quants/gemma-4-31B-it-assistant-MLX-8bit | 470 M | Afín 8-bit, grupo 64 | 499 MB | MLX safetensors | Apache 2.0 |
| exa-quants/gemma-4-31B-it-assistant-MLX-6bit | 470 M | 6-bit | No disponible | MLX safetensors | Apache 2.0 |
| exa-quants/gemma-4-31B-it-assistant-MLX-4bit | 470 M | 4-bit | No disponible | MLX safetensors | Apache 2.0 |
| google/gemma-4-31B-it-assistant (BF16) | 470 M | BF16 | 939 MB | Safetensors | Apache 2.0 |
| google/gemma-4-31B-it-qat-q4_0-unquantized-assistant | No disponible | QAT q4_0 | No disponible | No disponible | Apache 2.0 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: requiere Gemma 4 31B IT como modelo objetivo y no produce respuestas por sí solo.
- Entrenado sobre el Gemma 4 31B IT original; con fine-tunes del objetivo la tasa de aceptación puede ser inferior.
- La versión QAT de Gemma 4 31B tiene su propio asistente (`google/gemma-4-31B-it-qat-q4_0-unquantized-assistant`); este modelo no está pensado para emparejarse con ella.
- oMLX no puede combinar VLM MTP con compresión de caché KV: es obligatorio desactivarla.
- Las peticiones con gramática guiada, presupuesto de pensamiento o penalizaciones de repetición/presencia caen a decodificación normal y pierden la aceleración.
- Soporte limitado a MLX/oMLX en Apple Silicon; no hay artefactos para ecosistemas CUDA.
- La licencia Apache 2.0 se hereda de Gemma 4, pero el enlace de licencia apunta a los términos de Gemma 4 en ai.google.dev; conviene revisar ambos documentos antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- Los idiomas soportados no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-8bit
- Variante 6-bit: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-6bit
- Variante 4-bit: https://huggingface.co/exa-quants/gemma-4-31B-it-assistant-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-assistant
- Modelo objetivo: https://huggingface.co/google/gemma-4-31B-it
- Asistente QAT: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized-assistant
- Runtime oMLX: https://github.com/jundot/omlx
- Documentación MTP de Google: https://ai.google.dev/gemma/docs/mtp/mtp
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
