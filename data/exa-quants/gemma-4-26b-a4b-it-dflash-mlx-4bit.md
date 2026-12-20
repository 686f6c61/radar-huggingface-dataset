# exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-4bit

## Resumen

Gemma-4-26B-A4B-IT-DFlash-MLX-4bit es una versión cuantizada en 4 bits del drafter DFlash de z-lab para el modelo Gemma 4 26B-A4B IT de Google, empaquetada en formato MLX para su uso con oMLX. No es un modelo de generación de texto autónomo, sino un modelo auxiliar de decodificación especulativa: propone bloques de 16 tokens que el modelo objetivo (Gemma 4 26B-A4B IT) verifica en una sola pasada, aceptando únicamente los que coinciden con su propia distribución. El resultado son exactamente las mismas respuestas que ejecutar Gemma 4 26B-A4B IT en solitario, pero con mayor velocidad.

El drafter original de z-lab tiene 5 capas densas (4 de ventana deslizante y 1 de atención completa) con 430 millones de parámetros, lee las capas 1, 6, 11, 17, 22 y 27 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. Esta variante de exa-quants aplica cuantización afín de 4 bits con grupo de 64 a las 36 capas lineales, reduciendo el peso de 859 MB en BF16 a 242 MB, con un error relativo máximo del 10,7 % en los pesos cuantizados y las normas en BF16 idénticas byte a byte al original.

La relevancia práctica reside en el ahorro de memoria y el despliegue en hardware Apple Silicon mediante MLX: permite acelerar la inferencia de Gemma 4 26B-A4B IT en equipos con memoria unificada, manteniendo la fidelidad de salida del modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de difusión por bloques (DFlash) sobre transformer denso: 5 capas (4 sliding-window, 1 atención completa) |
| Parametros totales | 430 M (drafter original) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo, no especificada) |
| Tipos de cuantizacion | 4-bit afín, group size 64 (también disponibles 6-bit y 8-bit en repos separados) |
| Idiomas soportados | No disponible (depende del modelo objetivo Gemma 4) |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | safetensors (MLX), 242 MB en 4-bit |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusión por bloques de 5 capas densas y 430 M de parámetros que propone bloques de 16 tokens de una sola vez. Cuatro de sus capas usan atención de ventana deslizante y una usa atención completa. Para condicionar sus predicciones, lee las activaciones de las capas 1, 6, 11, 17, 22 y 27 del modelo objetivo Gemma 4 26B-A4B IT, y comparte con él los embeddings, la cabeza de salida y el tokenizador. El modelo objetivo verifica cada bloque propuesto en una única pasada y conserva los tokens que coinciden con su propia distribución, garantizando que la salida final sea idéntica a la del modelo grande sin decodificación especulativa.

El entrenamiento del drafter original fue realizado por z-lab sobre Gemma 4 26B-A4B IT; no se dispone de datos sobre el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La cuantización de esta variante es puramente post-entrenamiento: cuantización afín de 4 bits con grupo de 64 aplicada a las 36 capas lineales (fc, atención q/k/v/o y MLP gate/up/down), con las normas mantenidas en BF16. Según la model card, la precisión del drafter solo afecta a cuántas propuestas acepta el modelo objetivo, nunca al contenido de la respuesta.

## Capacidades

- Decodificación especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en una pasada.
- Aceleración de inferencia sin alterar la salida: las respuestas son idénticas a las de Gemma 4 26B-A4B IT en solitario.
- Compatibilidad con cualquier cuantización o fine-tune de Gemma 4 26B-A4B IT (aunque la tasa de aceptación puede reducirse en fine-tunes como versiones abliterated o uncensored).
- Integración con oMLX 0.8.6 o superior mediante el modo DFlash (requiere desactivar VLM MTP y la cuantización en carga del drafter).
- No es un modelo de generación autónoma: no puede usarse sin el modelo objetivo.
- No dispone de tool calling, capacidades de agente, visión ni audio propias.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: desplegar Gemma 4 26B-A4B IT con oMLX y este drafter para reducir la latencia de generación en equipos con memoria unificada, aprovechando el formato MLX y el bajo peso del drafter (242 MB).
- Servicio de chat interactivo con requisitos de latencia estrictos: usar decodificación especulativa para disminuir el tiempo por token en conversaciones multi-turno, manteniendo la calidad exacta del modelo objetivo.
- Generación de código asistida en IDE local: acelerar las completaciones de Gemma 4 26B-A4B IT en estaciones de trabajo con GPU integrada de Apple, donde el modelo grande ya cabe pero la generación secuencial es lenta.
- Razonamiento matemático de cadena larga: en tareas tipo MATH-500, donde z-lab reporta una longitud de aceptación de 8,6 tokens por paso de verificación, el ahorro de pasos de decodificación es máximo.
- Evaluación comparativa de cuantizaciones: emplear las variantes 4-bit, 6-bit y 8-bit del drafter para medir el impacto de la precisión del drafter en la tasa de aceptación y la velocidad efectiva.
- Despliegue con fine-tunes del modelo objetivo: emparejar el drafter con versiones ajustadas de Gemma 4 26B-A4B IT (por ejemplo, abliterated) para acelerar su inferencia, asumiendo una posible reducción en la aceptación.
- Prototipado de pipelines de decodificación especulativa: usar este checkpoint como referencia reproducible en MLX para estudiar el compromiso entre tamaño del drafter, cuantización y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios para esta versión cuantizada en la información disponible. La model card indica explícitamente que la velocidad no fue medida para esta release. Los datos del drafter original de z-lab, medidos en vLLM sobre NVIDIA B300 con modo thinking activado, son:

| Metrica | Valor |
|---|---|
| Longitud de aceptación (MT-Bench) | 4,3 tokens por paso de verificación |
| Longitud de aceptación (MATH-500) | 8,6 tokens por paso de verificación |
| Aceleración (concurrencia 1) | 1,8x a 3,6x |
| Error relativo máximo de pesos cuantizados | 10,7 % |
| Tamaño del drafter 4-bit | 242 MB (BF16: 859 MB) |

## Requisitos de hardware

- VRAM del drafter: 242 MB en 4-bit; el modelo objetivo Gemma 4 26B-A4B IT requiere además su propia memoria según la cuantización elegida.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (memoria unificada); el original de z-lab se midió en NVIDIA B300 con vLLM, pero esta versión está orientada a oMLX.
- Cabe en GPU de consumo: sí, el drafter ocupa 242 MB; el requisito real lo marca el modelo objetivo.
- Opciones de despliegue: oMLX 0.8.6 o superior (modo DFlash, con VLM MTP desactivado y cuantización en carga del drafter desactivada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en formato MLX.
- Latencia y throughput: no medidos para esta release; la model card solo referencia las cifras del original en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-DFlash-MLX-4bit (este) | 430 M (drafter) | 4-bit afín, grupo 64 | MLX safetensors | Apache 2.0 | 242 MB; para oMLX |
| Gemma-4-26B-A4B-IT-DFlash-MLX-6bit | 430 M (drafter) | 6-bit | MLX safetensors | Apache 2.0 | Mayor fidelidad, mayor tamaño |
| Gemma-4-26B-A4B-IT-DFlash-MLX-8bit | 430 M (drafter) | 8-bit | MLX safetensors | Apache 2.0 | Mayor fidelidad, mayor tamaño |
| z-lab/gemma-4-26B-A4B-it-DFlash | 430 M (drafter) | BF16 | safetensors | Apache 2.0 | Original, 859 MB, medido en vLLM |

No se dispone de comparativas con otros drafters de decodificación especulativa (por ejemplo, EAGLE o Medusa) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Gemma 4 26B-A4B IT como modelo objetivo y no genera respuestas por sí solo.
- La tasa de aceptación puede caer al emparejarlo con fine-tunes del modelo objetivo (abliterated, uncensored), ya que el drafter se entrenó sobre la versión original.
- La velocidad de esta release cuantizada no ha sido medida; las cifras de 1,8x a 3,6x corresponden al original en vLLM sobre NVIDIA B300, no a MLX sobre Apple Silicon.
- El error relativo máximo de los pesos cuantizados es del 10,7 %, lo que puede reducir la aceptación frente a las variantes 6-bit y 8-bit.
- Requiere oMLX 0.8.6 o superior y una configuración específica (VLM MTP desactivado, cuantización en carga del drafter desactivada); no se documenta compatibilidad con otros runtimes.
- Los idiomas soportados no están especificados; dependen del modelo objetivo.
- La licencia Apache 2.0 se hereda de Gemma 4, pero el uso comercial del modelo objetivo está sujeto a la licencia de Gemma 4, que debe revisarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-4bit
- Variante 8-bit: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-8bit
- Variante 6-bit: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-6bit
- Modelo base (drafter original): https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Modelo objetivo: https://huggingface.co/google/gemma-4-26B-A4B-it
- oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
