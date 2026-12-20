# jjmm/Qwen3.8-27B-Coder390-EfficientThink-abliterated

## Resumen

`jjmm/Qwen3.8-27B-Coder390-EfficientThink-abliterated` es una variante "abliterated" (sin rechazos) del modelo `nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2`, a su vez derivado del modelo de huihui-ai `Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated`. El autor de la ficha, `jjmm`, publica el modelo en Hugging Face con licencia Apache-2.0 y pipeline `image-text-to-text`, lo que indica que acepta entradas de imagen y texto, aunque la model card no detalla el componente de visión.

El modelo se etiqueta como `qwen3_5` (familia Qwen 3.5), con nomenclatura "27B" en el nombre, pero el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (55,6 GB). La "abliteration" consiste en eliminar direcciones de rechazo en las capas 2 a 52 mediante una técnica de proyección sobre los pesos, sin usar TransformerLens, según la model card original de huihui-ai.

Su relevancia es limitada: se trata de un modelo derivado de terceros, con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica propia. Es útil únicamente como referencia para experimentación con técnicas de abliteration y para entornos donde se requiera un modelo sin filtros de rechazo, asumiendo los riesgos asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen (tag `qwen3_5`); detalles no disponibles |
| Parametros totales | No disponible (el nombre indica "27B", sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente bfloat16/float16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 55,6 GB |
| Modelo base | nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de las etiquetas del repositorio (`qwen3_5`, `transformers`, `image-text-to-text`). El nombre del modelo base sugiere un proceso de entrenamiento por fases: SFT, RLOO (reinforcement learning con leave-one-out), MTP (multi-token prediction) y algo denominado "DFlash2", pero la model card no documenta estos detalles ni el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable es la abliteration: según la model card de huihui-ai, se han ablacionado únicamente las capas 2 a 52 mediante una implementación "cruda, proof-of-concept" para eliminar rechazos sin usar TransformerLens (referencia al repositorio `remove-refusals-with-transformers` de Sumandora). El modelo también incluye un modo "EfficientThink" (etiquetas think) que separa tokens de razonamiento del texto final, según se observa en el código de ejemplo de la model card.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (`image-text-to-text`), aunque el componente de visión no está documentado.
- Modo de razonamiento con etiquetas think ("EfficientThink"), con separación entre tokens de pensamiento y respuesta final.
- Capacidades de código, presumiblemente por el sufijo "Coder390" del nombre del modelo base, sin verificación documental.
- Sin filtros de rechazo (abliterated/uncensored): el modelo no aplica negativas por contenido sensible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre abliteration: el modelo sirve como caso de estudio para evaluar el efecto de ablacionar capas 2 a 52 sobre la tasa de rechazos y la calidad general, comparando con el modelo base sin abliterar.
- Generación de código en entornos controlados: si se confirma la capacidad de código sugerida por el nombre "Coder390", podría usarse para autocompletado y generación de scripts en pipelines internos donde no se requieran filtros de contenido.
- Análisis de imágenes con texto: el pipeline `image-text-to-text` permite experimentar con descripción de imágenes y preguntas visuales, aunque la calidad no está documentada.
- Razonamiento multi-paso con modo think: el modo EfficientThink permite separar el razonamiento de la respuesta, útil para depurar cadenas de pensamiento en tareas de matemáticas o lógica.
- Evaluación comparativa de modelos derivados: útil para medir cómo las técnicas de abliteration y los finetunes encadenados (SFT, RLOO, MTP) afectan al rendimiento frente al modelo original de Qwen.
- Prototipado de asistentes conversacionales sin restricciones de contenido: en entornos de investigación donde se necesita estudiar respuestas sin rechazos, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Como referencia orientativa, un modelo de ~27B parámetros en bfloat16 requiere aproximadamente 54 GB de VRAM solo para pesos, más overhead de contexto; en cuantización de 4 bits rondaría los 14-16 GB. Estas cifras son estimaciones basadas en el nombre del modelo, no en datos verificados.
- GPU recomendadas: no disponible en la documentación. Por tamaño, un modelo de ~27B en precisión completa requeriría A100 80GB o H100; en cuantización 4 bits podría caber en RTX 4090 (24 GB) o RTX 3090.
- Cabe en consumer GPU: probablemente en RTX 4090/3090 solo con cuantización agresiva (4 bits), sin confirmación del autor.
- Opciones de despliegue: `transformers` (documentado en la model card con `AutoModelForCausalLM`, `device_map="auto"`, `trust_remote_code=True`). vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponible. La model card incluye un `CustomTextStreamer` que mide latencia del primer token y tokens por segundo, pero no publica resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jjmm/Qwen3.8-27B-Coder390-EfficientThink-abliterated | No verificado (~27B por nombre) | No disponible | Apache-2.0 | Derivado abliterated, 0 descargas |
| huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated | No verificado | No disponible | Apache-2.0 | Modelo original de la abliteration |
| nerkyor/Qwen3.8-27B-Coder390-EfficientThink-...-SFT-RLOO-MTP-DFlash2 | No verificado | No disponible | No disponible | Modelo base antes de abliteration |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para producción sin filtros adicionales.
- La técnica de abliteration se describe como "cruda, proof-of-concept" y solo aplica a las capas 2 a 52, por lo que puede degradar la coherencia y la calidad general del modelo.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no hay evidencia de fiabilidad.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide planificar su uso en aplicaciones multilingües o de contexto largo.
- Recuento de parámetros sin verificar: no debe inferirse el tamaño real ni los requisitos de VRAM a partir del nombre "27B" ni del tamaño del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los finetunes encadenados pueden tener condiciones adicionales no documentadas en esta ficha.
- 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso en producción.
- La model card no documenta el componente de visión pese al pipeline `image-text-to-text`.

## Enlaces

- Hugging Face: https://huggingface.co/jjmm/Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Modelo original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Repositorio de la técnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
