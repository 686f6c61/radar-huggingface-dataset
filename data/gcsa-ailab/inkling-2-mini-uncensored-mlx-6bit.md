# GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit

## Resumen

Inkling-2-Mini-Uncensored-MLX-6bit es una version cuantizada a 6 bits en formato MLX del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines y redistribuido por GCSA-AiLab. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision y lenguaje, orientado a tareas de image-text-to-text, conversacion y razonamiento multimodal.

La variante "Uncensored" aplica una modificacion de comportamiento de rechazo (refusal behavior) sobre el modelo base, probablemente mediante tecnicas de abliteration (la etiqueta "abliterix" aparece en los metadatos). Esta cuantizacion concreta esta pensada para ejecutarse en hardware Apple Silicon mediante el runtime MLX y la libreria mlx-vlm, con un peso total en disco de aproximadamente 16,471 GiB repartido en 4 archivos de pesos.

Es relevante para desarrolladores que necesitan ejecutar un modelo multimodal MoE de forma local en Macs con Apple Silicon, con menor huella de memoria que la version original en precision completa, aunque con las contrapartidas de seguridad y calidad asociadas a la eliminacion de mecanismos de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, familia Inkling 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (etiqueta del repo), con expertos en NVFP4 (capas 0-19) y MXFP8 (capas 20-23) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 4 archivos, ~16,471 GiB en disco |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, una arquitectura MoE multimodal de la familia Inkling 2, disenada para procesar entradas de imagen y texto y generar texto. La model card de esta variante no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta release es la cuantizacion mixta: las capas de texto no expertas se cuantizan a 6 bits, mientras que los expertos mantienen NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23. Ademas, se ha aplicado una modificacion del comportamiento de rechazo (etiqueta "abliterix"), lo que segun la propia model card "puede debilitar las salvaguardas". El runtime requiere una version de MLX-VLM compatible con Inkling 2.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Comprension de imagenes y generacion de texto a partir de imagen (pipeline image-text-to-text).
- Razonamiento multimodal (el modelo base pertenece a la familia Inkling 2, asociada a capacidades de razonamiento; no se detallan modos especificos en esta ficha).
- Soporte de etiquetas think segun la nomenclatura de la familia base (no confirmado en la informacion de esta variante).
- Comportamiento de rechazo modificado (uncensored), lo que amplia el rango de respuestas generadas.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de imagenes en local en Apple Silicon: el modelo puede recibir una imagen y texto y generar descripciones o respuestas, ejecutandose integramente en un Mac con MLX sin depender de la nube, gracias al formato MLX y a la cuantizacion a 6 bits.
- Asistentes conversacionales privados: al ejecutarse localmente con mlx-vlm, permite mantener conversaciones multi-turno sin enviar datos a terceros, adecuado para entornos con requisitos de privacidad.
- Prototipado de pipelines multimodales en investigacion: util para experimentar con un MoE multimodal cuantizado en un portatil o Mac Studio antes de escalar a despliegues mayores.
- Evaluacion de comportamiento sin rechazo: investigadores que estudian los efectos de la abliteration pueden comparar esta variante con el modelo base en tareas controladas.
- Generacion de descripciones y etiquetado de imagenes en lotes pequenos: el modelo puede procesar imagenes para generar metadatos textuales en flujos de trabajo locales.
- Educacion y experimentacion con modelos MoE: permite estudiar el comportamiento de un MoE multimodal cuantizado con precision mixta (NVFP4/MXFP8 en expertos) en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa ~16,471 GiB en disco; la memoria en tiempo de ejecucion es adicional y no se especifica. Como referencia orientativa, un modelo de ese tamano en disco requiere al menos esa cantidad de memoria unificada mas overhead del runtime.
- GPU recomendadas: hardware Apple Silicon con MLX (la libreria declarada es mlx y mlx-vlm); no se indican modelos concretos de chip.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el propio repo advierte que el tamano en disco excluye la memoria de runtime y que una descarga correcta no garantiza que el backend pueda ejecutarlo).
- Opciones de despliegue: MLX / mlx-vlm con un runtime compatible con Inkling 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX-6bit | no disponible | no disponible | MLX safetensors 6-bit | Apache-2.0 | Variante uncensored cuantizada para Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Modelo base original de Thinking Machines |
| GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX | no disponible | no disponible | MLX | Apache-2.0 | Variante uncensored sin cuantizar a 6 bits (referenciada en la model card) |

No se dispone de datos suficientes para comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo puede debilitar las salvaguardas de seguridad; la model card advierte explicitamente de revisar la calidad y seguridad de las salidas para cada tarea.
- No debe usarse como filtro de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero aplica a modelos generativos multimodales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion, y respetarse la Acceptable Use Policy de Thinking Machines y las leyes aplicables.
- El runtime MLX-VLM tiene sus propios terminos.
- La cuantizacion a 6 bits y la mezcla NVFP4/MXFP8 pueden degradar la calidad respecto al modelo base; no se publican metricas de esa degradacion.
- El tamano en disco (~16,471 GiB) excluye la memoria de runtime; el despliegue real necesita mas memoria.
- Una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- Idiomas y longitud de contexto no disponibles; no se puede asumir cobertura multilingue ni ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante MLX sin cuantizar (referenciada): https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX
- Guia original: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX/blob/3b148ca463fb7f33943f88db07b17bee9c3c29c1/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored-MLX/tree/3b148ca463fb7f33943f88db07b17bee9c3c29c1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
