# exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-6bit

## Resumen

Gemma-4-26B-A4B-IT-DFlash-MLX-6bit es una cuantización afín de 6 bits del drafter DFlash de z-lab para Gemma 4 26B-A4B IT, publicada por exa-quants en formato MLX y pensada para usarse con oMLX (versión 0.8.6 o superior). No es un modelo generativo autónomo: es un modelo auxiliar de decodificación especulativa que propone bloques de hasta 16 tokens que el modelo grande verifica en una sola pasada, de modo que la salida final es idéntica a la de ejecutar Gemma 4 26B-A4B IT sin aceleración.

El drafter original tiene 5 capas densas (4 de ventana deslizante y 1 de atención completa) con 430 millones de parámetros, lee las capas 1, 6, 11, 17, 22 y 27 del modelo objetivo y reutiliza sus embeddings, cabeza de salida y tokenizador. Esta versión reduce el checkpoint de 859 MB en BF16 a 349 MB mediante cuantización afín de 6 bits con grupo de 64, manteniendo los tensores de normalización en BF16 y un error relativo máximo del 2,6 % en los pesos cuantizados.

Su relevancia es práctica: permite acelerar la inferencia local de Gemma 4 26B-A4B IT en Apple Silicon sin alterar las respuestas. z-lab reporta longitudes de aceptación de 4,3 tokens (MT-Bench) a 8,6 tokens (MATH-500) por paso de verificación y aceleraciones de 1,8x a 3,6x con concurrencia 1, medidas en vLLM sobre NVIDIA B300 con modo thinking activado. La velocidad de esta cuantización concreta no ha sido medida por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (4 de ventana deslizante, 1 de atención completa) como drafter de difusión por bloques DFlash |
| Parametros totales | 430 millones (drafter original); tamaño del repo 0,3 GB |
| Parametros activos | No aplica (modelo denso; no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo objetivo Gemma 4 26B-A4B IT) |
| Tipos de cuantizacion | Afín 6 bits, grupo de 64; normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Gemma 4) |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusión por bloques para decodificación especulativa: propone simultáneamente bloques de 16 tokens candidatos, que el modelo objetivo Gemma 4 26B-A4B IT verifica en una única pasada de forward. Consta de 5 capas densas, de las cuales 4 usan atención de ventana deslizante y 1 atención completa, y consume las activaciones de las capas 1, 6, 11, 17, 22 y 27 del modelo objetivo. Comparte con este los embeddings de entrada, la cabeza de salida y el tokenizador, por lo que el checkpoint no incluye esos componentes.

La cuantización de esta release es afín de 6 bits con grupo de 64 aplicada a las 36 capas lineales (fc, atención q/k/v/o y MLP gate/up/down), con las normas mantenidas en BF16. Todos los tensores BF16 son idénticos byte a byte a los de z-lab y el error relativo máximo de los tensores cuantizados es del 2,6 %. El autor señala que la precisión del drafter solo afecta al número de propuestas aceptadas, nunca al contenido de la salida. No se dispone de detalles sobre el dataset de entrenamiento del drafter ni sobre si se emplearon técnicas de ajuste como RLHF o DPO.

## Capacidades

- Decodificación especulativa por bloques de 16 tokens para acelerar Gemma 4 26B-A4B IT en oMLX.
- Verificación en una sola pasada por parte del modelo objetivo, con salida idéntica a la del modelo sin drafter.
- Reutilización de embeddings, cabeza de salida y tokenizador del modelo objetivo.
- Compatibilidad con cualquier cuantización o fine-tune de Gemma 4 26B-A4B IT (aunque la tasa de aceptación puede bajar en fine-tunes como versiones abliterated o uncensored).
- Modo de razonamiento (thinking) soportado por el modelo objetivo; las cifras de z-lab se midieron con thinking activado.
- No soporta tool calling, agentes ni capacidades multimodales por sí mismo; esas capacidades dependen del modelo objetivo.
- Idiomas: no disponible de forma explícita; depende del modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: desplegar Gemma 4 26B-A4B IT en oMLX con este drafter activado para obtener respuestas idénticas con menor latencia, aprovechando la cuantización de 6 bits que reduce el checkpoint a 349 MB.
- Servicio de chat interactivo de baja concurrencia: en escenarios con concurrencia 1, donde z-lab mide aceleraciones de 1,8x a 3,6x, el drafter reduce el tiempo por token percibido por el usuario.
- Razonamiento matemático con thinking activado: en tareas tipo MATH-500, la longitud de aceptación alcanza 8,6 tokens por verificación, el mejor caso reportado, lo que hace al drafter especialmente útil en problemas de matemáticas.
- Generación de código asistida en local: al reutilizar el tokenizador y la cabeza del modelo objetivo, se integra sin cambios en flujos de autocompletado o generación de código que ya usen Gemma 4 26B-A4B IT.
- Evaluación de fine-tunes: emparejar el drafter con versiones abliterated o uncensored de Gemma 4 26B-A4B IT para acelerar pruebas comparativas, teniendo en cuenta que la aceptación puede ser inferior a las cifras de z-lab.
- Prototipado de pipelines de decodificación especulativa: servir como referencia reproducible de un drafter DFlash cuantizado en MLX para experimentar con métodos de especulación en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo en la información disponible. Los únicos datos de rendimiento proceden del drafter original de z-lab, medidos en vLLM sobre NVIDIA B300 con thinking activado:

| Metrica | Valor |
|---|---|
| Longitud de aceptación (MT-Bench) | 4,3 tokens por paso de verificación |
| Longitud de aceptación (MATH-500) | 8,6 tokens por paso de verificación |
| Aceleración a concurrencia 1 | 1,8x a 3,6x |
| Aceleración de esta cuantización MLX 6-bit | No medida |

## Requisitos de hardware

- VRAM adicional para el drafter: 349 MB en 6 bits (859 MB en BF16 original); debe sumarse a la memoria del modelo objetivo Gemma 4 26B-A4B IT.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M); las cifras de z-lab se obtuvieron en NVIDIA B300 con vLLM, pero esta release concreta no está pensada para ese entorno.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el modelo objetivo más 349 MB adicionales.
- Opciones de despliegue: oMLX 0.8.6 o superior (requisito del autor); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para esta cuantización MLX.
- Latencia y throughput: no medidos para esta release; las cifras de referencia son las de z-lab en vLLM sobre B300.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-IT-DFlash-MLX-6bit (este) | 430 M (drafter) | Afín 6 bits, grupo 64 | MLX safetensors | Apache 2.0 | 349 MB; requiere oMLX 0.8.6+ |
| Gemma-4-26B-A4B-IT-DFlash-MLX-8bit | 430 M (drafter) | 8 bits | MLX safetensors | Apache 2.0 | Mayor precisión, mayor tamaño |
| Gemma-4-26B-A4B-IT-DFlash-MLX-4bit | 430 M (drafter) | 4 bits | MLX safetensors | Apache 2.0 | Menor tamaño, posible menor aceptación |
| z-lab/gemma-4-26B-A4B-it-DFlash | 430 M (drafter) | BF16 | Safetensors | Apache 2.0 | Original, 859 MB, revisión 77d42027 |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona como drafter junto a Gemma 4 26B-A4B IT en oMLX 0.8.6 o superior.
- La velocidad de esta cuantización concreta no ha sido medida; las cifras de aceleración proceden del drafter original en otro entorno (vLLM sobre B300).
- En fine-tunes del modelo objetivo (abliterated, uncensored) la tasa de aceptación puede ser inferior a las cifras de z-lab.
- No se debe activar la cuantización del drafter en oMLX al cargar este checkpoint, ya que ya está cuantizado.
- No se puede usar simultáneamente con VLM MTP en oMLX, porque solo se ejecuta un método de especulación a la vez.
- La precisión del drafter solo afecta al número de propuestas aceptadas, no a la calidad de la salida; las limitaciones de contenido, sesgos y alucinación son las del modelo objetivo Gemma 4 26B-A4B IT.
- Idiomas soportados y longitud de contexto no están documentados en esta ficha; dependen del modelo objetivo.
- Licencia Apache 2.0 heredada de Gemma 4; conviene revisar los términos de la licencia de Gemma 4 para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-6bit
- Modelo base (drafter original): https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Modelo objetivo: https://huggingface.co/google/gemma-4-26B-A4B-it
- Versión 8 bits: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-8bit
- Versión 4 bits: https://huggingface.co/exa-quants/Gemma-4-26B-A4B-IT-DFlash-MLX-4bit
- oMLX: https://github.com/jundot/omlx
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
