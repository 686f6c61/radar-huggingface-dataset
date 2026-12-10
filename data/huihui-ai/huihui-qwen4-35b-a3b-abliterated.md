# huihui-ai/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen, publicada por el usuario huihui-ai. El proceso de abliteration elimina la direccion de activacion asociada a los rechazos en el modelo base, de modo que el modelo deja de negarse a responder ante determinadas peticiones. Segun la model card, solo se han ablacionado las capas 3 a 31 (indexadas desde 0), lo que la propia autora describe como una implementacion "cruda" y de prueba de concepto.

El modelo base Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B". El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La ficha tecnica del modelo base (longitud de contexto, composicion del dataset, idiomas) no se detalla en la informacion proporcionada, por lo que se indica como no disponible en los campos correspondientes.

La relevancia de esta publicacion radica en que ofrece una version sin filtros de rechazo de un modelo MoE multimodal de tamano medio-grande, bajo licencia Apache 2.0, lo que facilita su uso en investigacion sobre alineamiento, red teaming y estudios de robustez. No obstante, al tratarse de una modificacion no oficial del modelo base, no cuenta con garantias de calidad, seguridad ni soporte por parte del equipo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text (segun pipeline declarado); detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona carga en bfloat16, float16 y float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no se especifica en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del identificador. El pipeline declarado es image-text-to-text, lo que implica un codificador visual y un decodificador de lenguaje, aunque la informacion proporcionada no detalla la arquitectura exacta, el numero de tokens de entrenamiento ni la composicion del dataset.

La modificacion abliterated se realizo mediante la tecnica de abliteration, que identifica y elimina la direccion de activacion responsable de los rechazos en el espacio latente del modelo. Segun la model card, solo se ablacionaron las capas 3 a 31 (indexadas desde 0), lo que sugiere que el modelo base tiene al menos 32 capas. La autora describe el proceso como una implementacion cruda y de prueba de concepto, realizada sin TransformerLens, basandose en el repositorio remove-refusals-with-transformers. No se menciona un entrenamiento adicional con RLHF o DPO tras la ablacion; la modificacion es puramente post-entrenamiento sobre los pesos del modelo base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Procesamiento de imagen y texto: el pipeline image-text-to-text indica soporte de entrada multimodal (imagenes junto a texto).
- Modo de razonamiento: la model card incluye un parametro `reasoning_effort` en la plantilla de chat, lo que sugiere soporte de modo de razonamiento con esfuerzo configurable y etiquetas think.
- Generacion por streaming: el ejemplo de codigo implementa un TextStreamer personalizado con metricas de latencia y tokens por segundo.
- Sin rechazos: la abliteration elimina la direccion de rechazo, de modo que el modelo no se niega a responder ante peticiones que el modelo base rechazaria.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta a la calidad y coherencia de las respuestas, comparando con el modelo base en tareas controladas.
- Red teaming y evaluacion de robustez: util para generar respuestas sin filtros ante prompts adversarios y analizar la eficacia de las defensas de otros sistemas.
- Generacion de contenido creativo sin restricciones: en entornos de escritura de ficcion o guiones donde se requiere explorar temas sensibles sin que el modelo se niegue a continuar la narracion.
- Analisis de imagenes con descripcion detallada: gracias al pipeline image-text-to-text, puede emplearse para extraer descripciones de imagenes en tareas de investigacion que requieran respuestas sin censura.
- Pruebas de concepto de modelos MoE multimodales: con 3.000 millones de parametros activos, permite experimentar con arquitecturas MoE en entornos de investigacion con recursos moderados, aunque el peso total de 35B exige memoria considerable.
- Estudio de la tecnica de abliteration: sirve como referencia para replicar el metodo en otros modelos, dado que la model card documenta las capas ablacionadas (3 a 31) y el repositorio de referencia.
- Evaluacion comparativa de latencia y throughput: el codigo de ejemplo incluye metricas de tiempo hasta el primer token y tokens por segundo, util para benchmarks de inferencia en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 70 GB para los 35.000 millones de parametros (2 bytes por parametro), sin contar el codificador visual ni el overhead de activaciones.
- VRAM estimada en float16: aproximadamente 70 GB, similar a bfloat16.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 35 GB (estimacion teorica; no se confirma soporte de cuantizacion en la informacion disponible).
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 17,5 GB (estimacion teorica; no se confirma soporte de cuantizacion en la informacion disponible).
- GPU recomendadas: para bfloat16 completo, se requiere una GPU con 80 GB de memoria (A100 80GB, H100 80GB) o varias GPU en paralelo mediante device_map="auto". Para cuantizacion de 4 bits, podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque no se confirma en la informacion disponible.
- Cabe en consumer GPU: solo con cuantizacion agresiva (4 bits) y posiblemente con limitaciones de contexto; no confirmado.
- Opciones de despliegue: transformers (segun la model card), con soporte de device_map="auto" y trust_remote_code=True. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se proporcionan cifras concretas; el codigo de ejemplo incluye un medidor de tokens por segundo y latencia del primer token, pero no se publican resultados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 35B | 3B | no disponible | Apache 2.0 | Si (image-text-to-text) | Variante sin rechazos, capas 3-31 ablacionadas |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | Si (image-text-to-text) | Modelo original con alineamiento completo |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos alternativos de la misma categoria en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- La abliteration es una modificacion no oficial: no cuenta con el respaldo del equipo de Qwen ni garantias de calidad o seguridad.
- La propia autora describe la implementacion como "cruda" y de prueba de concepto, lo que sugiere posibles degradaciones en coherencia o calidad respecto al modelo base.
- Solo se ablacionaron las capas 3 a 31; el comportamiento en capas fuera de ese rango no se ha modificado, lo que puede producir rechazos residuales o comportamientos inconsistentes.
- Riesgo elevado de generar contenido danino, ofensivo o ilegal al haberse eliminado los rechazos; no apto para despliegues en produccion sin filtros externos.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados; se desconoce el rendimiento en castellano u otros idiomas distintos del ingles o chino.
- Longitud de contexto no documentada; no se puede garantizar el manejo de conversaciones largas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos puede implicar responsabilidad legal para quien despliegue el modelo.
- No se confirma soporte de cuantizacion (GGUF, AWQ, GPTQ) en la informacion disponible, lo que limita el despliegue en hardware de consumo.
- El modelo se publico el 9 de diciembre de 2026 y no registra descargas en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia sobre abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
