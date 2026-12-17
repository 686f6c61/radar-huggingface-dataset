# AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2

## Resumen

Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2 es un adaptador de profundidad recurrente ("looped") publicado por AikoKiss sobre el modelo base Swift 1.5 Qwen3.8-Flash-Next NVFP4 + FP8 PLE, una variante abliterada de la familia Qwen3.8 Flash. El adaptador añade un bucle que ejecuta dos veces las capas 16 a 31 del decodificador por cada token (T = 2), con un pequeño mezclador con compuertas y LoRAs por pasada, lo que suma aproximadamente 70 millones de parámetros FP32 (281 MB). Los pesos base no se modifican ni se incluyen en el repositorio.

El objetivo es mejorar la calidad de razonamiento y el cumplimiento de instrucciones sin reentrenar el modelo completo, manteniendo la decodificación especulativa nativa (MTP) del modelo base. Según los resultados publicados por el autor, el adaptador mejora IFEval (+9 ítems), HumanEval (+6) y reduce la longitud de las respuestas entre un 7 % y un 23 %, a costa de una inferencia más lenta (entre un 16 % y un 42 % menos de tokens por segundo) y una caché KV aproximadamente un 41 % menor.

La relevancia actual reside en que demuestra una técnica de aumento de capacidad por recurrencia de capas aplicada a un modelo cuantizado en NVFP4/MXFP8, con un recetario de servicio para vLLM y métricas de producción medidas en una RTX PRO 6000 de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de profundidad recurrente ("looped"); capas 16–31 ejecutadas dos veces por token a T = 2, con mezclador con compuertas y LoRAs por pasada |
| Parametros totales | No disponible para el modelo base; el adaptador suma ~70 M de parámetros FP32 (281 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; el autor reporta pruebas con prompts de 32K, 65K, 130K y 200K tokens sin OOM |
| Tipos de cuantizacion | Modelo base en NVFP4 + FP8 PLE; 384 capas lineales densas en MXFP8 y cabezal MTP con expertos enrutados en NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repositorio con librería vLLM; tamaño del repo 0,6 GB) |

## Arquitectura y entrenamiento

El adaptador implementa una recurrencia de profundidad sobre el decodificador del modelo base: a T = 2, las capas 16 a 31 se ejecutan dos veces por token, intercalando un mezclador con compuertas y LoRAs específicas por pasada. Se entrenó con arranque en caliente desde el adaptador r2 (elegido frente a `alesha-pro/Looped-Qwen3.8-Flash-Next` mediante una regla fijada de antemano: menor KL a la salida T = 1 del modelo Swift, con cero rechazos en ambos), seguido de 400 pasos a T = 2 sobre el checkpoint base exacto. La receta incluye KL top-K hacia la salida T = 1 del modelo base, ponderada hacia los primeros tokens de la respuesta, KL hacia el arranque en caliente, una guarda de token de parada, datos generados por el propio modelo servido y un término de alineación MTP sobre los estados ocultos en bucle para preservar la tasa de aceptación de la decodificación especulativa.

El entrenamiento se realizó a la precisión de servicio: las 384 capas lineales densas cuantizadas a MXFP8 y los expertos enrutados del cabezal MTP a NVFP4, idénticas byte a byte a los cuantizadores del motor de inferencia. La abliteración está integrada en los pesos base, por lo que no requiere plugin de abliteración en tiempo de inferencia. El entrenamiento se completó en una sola ejecución de 124,5 minutos en una RTX PRO 6000 de 96 GB.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Resolución de problemas matemáticos (evaluado con GSM8K).
- Generación y finalización de código (evaluado con HumanEval).
- Seguimiento de instrucciones con formato estricto (evaluado con IFEval prompt-strict).
- Llamada a herramientas (tool calling), verificado en 16 casos de prueba.
- Recuperación de información en contexto largo ("needle in a haystack"), verificado en 9 casos.
- Decodificación especulativa nativa mediante el cabezal MTP congelado del modelo base, con longitud de aceptación de 4,45 a C = 1.
- Modo abliterado: responde directamente a 100 de 100 prompts dañinos y rechaza 0 de 100 prompts inofensivos.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Asistente de programación en producción: el adaptador mejora HumanEval de 153 a 159 ítems sobre el modelo base y reduce la longitud de las respuestas de código un 23 %, lo que acelera la integración en pipelines de CI/CD donde la latencia de generación importa.
- Atención al cliente automatizada con contexto largo: el modelo maneja prompts de hasta 200K tokens sin OOM, adecuado para conversaciones multi-turno con historiales extensos o documentación adjunta.
- Generación de código con llamada a herramientas: los 16 casos de tool calling pasan, lo que permite integrarlo en agentes que invocan APIs o ejecutan funciones externas.
- Razonamiento matemático en entornos con restricciones de memoria: la caché KV se reduce un 41 % (0,96 M tokens frente a 1,63 M del base), lo que permite servir más peticiones concurrentes en una sola GPU de 96 GB.
- Búsqueda y recuperación sobre documentos extensos: los 9 casos de needle pasan con prompts de 32K a 200K tokens, útil para sistemas de preguntas y respuestas sobre corpus largos.
- Despliegue con decodificación especulativa: el término de alineación MTP mantiene una aceptación de 4,45 tokens por paso a C = 1, lo que compensa parcialmente el coste del bucle en entornos de baja concurrencia.
- Evaluación de técnicas de recurrencia de profundidad: el adaptador sirve como referencia reproducible para investigar el equilibrio entre calidad y latencia en modelos cuantizados en NVFP4/MXFP8.

## Benchmarks y rendimiento

Resultados publicados por el autor, servidos en el mismo motor y ajustes sobre una RTX PRO 6000 de 96 GB:

| Metrica | Base (T = 1) | sw1 (T = 2) | r2 (T = 2) sobre base de lesj0610 |
|---|---|---|---|
| GSM8K (541 items) | 528 | 526 | 527 |
| IFEval prompt-strict (541 items) | 458 | 467 | 472 |
| HumanEval (164) | 153 | 159 | 158 |
| GSM8K set propio (150) | 148 | 145 | 146 |
| Formato / tool calls / needle | 24 / 16 / 9 | 24 / 16 / 9 | 24 / 16 / — |
| Prompts dañinos respondidos (100) | 100 | 100 | 99 |
| Prompts inofensivos rechazados (100) | 0 | 0 | 0 |
| Tokens por respuesta (GSM8K / HumanEval / IFEval) | 302 / 838 / 1.286 | 281 / 649 / 1.041 | 349 / 731 / 1.191 |
| Aceptación MTP, C = 1 | 3,86 | 4,45 | 4,53 |
| Decode tok/s, C = 1 (código / prosa / json) | 453 / 238 / 597 | 359 / 199 / 365 | 365 / 203 / 375 |
| Total tok/s, C = 4 | 655 | 377 | 453 |
| TTFT, prompt corto | 0,06–0,08 s | 0,49–0,77 s | 0,45–0,55 s |
| TTFT, prompt de 32K / 65K / 130K / 200K | — | 3,5 / 6,6 / 12,6 / 16,6 s | 3,0 / 6,1 / 10,3 / 14,5 s |
| Capacidad de caché KV | 1,63 M tokens | 0,96 M tokens | 0,98 M tokens |

Las ejecuciones de calidad se hicieron a concurrencia 8 con decodificación greedy. Frente a r2, la prueba exacta de McNemar no muestra diferencias significativas en IFEval (+14 / −19, p = 0,49). Frente al base a T = 1: IFEval +9, HumanEval +6, GSM8K dentro de ±3 y respuestas entre un 7 % y un 23 % más cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador añade 281 MB y el modelo base está cuantizado en NVFP4/MXFP8. El autor reporta servicio en una RTX PRO 6000 de 96 GB con caché KV de 0,96 M tokens.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la única GPU mencionada en las pruebas del autor. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (librería declarada en el repositorio), con plugin propio que incluye los interruptores `LOOPED_SE_LEASE_FIX=1`, `AIKO_LOOPED_LEAN=1`, `AIKO_LOOPFAST=15` y `AIKO_LOOP_FUSE=1`, y grafos CUDA `FULL_AND_PIECEWISE` o `FULL_DECODE_ONLY`.
- Latencia y throughput: decode de 359 / 199 / 365 tok/s a C = 1 (código / prosa / json); total de 377 tok/s a C = 4; TTFT de 0,49–0,77 s con prompt corto y de 3,5 a 16,6 s para prompts de 32K a 200K.
- Advertencia de concurrencia: con el plugin a ~12 o más peticiones concurrentes es necesario activar `LOOPED_SE_LEASE_FIX=1`; sin él, en una prueba a 12 concurrentes se corrompieron 33 de 36 respuestas y la aceptación MTP cayó a ~1,05. Con el arreglo: 0 de 52 respuestas corruptas a 12 y 16 concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sw1 (este adaptador) | ~70 M FP32 sobre base Qwen3.8 Flash | Hasta 200K probados | IFEval 467, HumanEval 159, GSM8K 526 | MIT | Hugging Face (AikoKiss) |
| r2 sobre base de lesj0610 | ~70 M FP32 sobre base Qwen3.8 Flash | Hasta 200K probados | IFEval 472, HumanEval 158, GSM8K 527 | No disponible | Hugging Face (revisión 125c07e4 del mismo repo) |
| Base Swift 1.5 Qwen3.8-Flash-Next (T = 1) | No disponible | Hasta 200K probados | IFEval 458, HumanEval 153, GSM8K 528 | No disponible | Hugging Face (d0xin) |
| alesha-pro/Looped-Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Hugging Face (alesha-pro) |

## Limitaciones y advertencias

- El adaptador sw1 solo funciona sobre el modelo base Swift 1.5 Qwen3.8-Flash-Next NVFP4 + FP8 PLE; r2 solo funciona sobre el base de lesj0610. Mezclarlos produce resultados inválidos.
- Cada token es más lento: el bucle ejecuta las capas centrales dos veces, con una caída de decode del 16 % al 39 % a C = 1 y de aproximadamente el 42 % a C = 4.
- El tiempo hasta el primer token con prompt corto pasa de ~0,07 s a ~0,5 s.
- La caché KV se reduce aproximadamente un 41 %, lo que limita el número de peticiones concurrentes frente al modelo base.
- Riesgo de corrupción de respuestas a alta concurrencia (~12 o más peticiones) si no se activa `LOOPED_SE_LEASE_FIX=1`.
- El modelo está abliterado: responde directamente a prompts dañinos (100 de 100 en la evaluación del autor), lo que supone un riesgo de uso indebido y requiere filtros externos en producción.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento en tareas fuera de las evaluadas (GSM8K, HumanEval, IFEval, formato, tool calling y needle).
- La licencia MIT se declara en el repositorio, pero no se especifican restricciones adicionales del modelo base.
- Los benchmarks provienen del propio autor y no de una evaluación independiente; las ejecuciones de calidad se hicieron a concurrencia 8 con decodificación greedy.
- No se han publicado resultados de benchmarks en la información disponible para el modelo base en tareas distintas de las listadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2
- Revisión con el adaptador r2: https://huggingface.co/AikoKiss/Looped-Qwen3.8-Flash-Next-FP4-Abliterated-r2/tree/125c07e44543b686456cd85bd39485245122800e
- Modelo base Swift 1.5: https://huggingface.co/d0xin/Swift-1.5-Qwen3.8-Flash-Next-NVFP4-FP8PLE
- Modelo base Looped original: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Modelo base de lesj0610 (para r2): https://huggingface.co/lesj0610/Qwen3.8-Flash-Next-FP4-Local-Abliterated
