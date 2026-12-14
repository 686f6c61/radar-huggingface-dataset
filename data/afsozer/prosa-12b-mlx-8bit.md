# afsozer/Prosa-12B-MLX-8bit

## Resumen

Prosa-12B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Veciz-12B, un modelo de lenguaje especializado en reescritura y edicion de texto en turco. Lo publica el usuario afsozer en Hugging Face y deriva del modelo base afsozer/Veciz-12B, que a su vez parte de la familia Gemma 4 (la model card cita google/gemma-4-12B-it como modelo de referencia). Su proposito concreto es reescribir textos en turco eliminando cliches y adornos innecesarios, preservando cifras, fechas, abreviaturas y hechos, y manteniendo el formato original.

La relevancia de esta variante es practica: reduce el peso del modelo de unos 24 GB en BF16 a unos 12 GB, lo que permite ejecutarlo en equipos con Apple Silicon mediante mlx-lm y servidores compatibles con MLX, sin renunciar a la calidad de reescritura. La model card reporta que la version 8-bit MLX obtiene incluso mejores puntuaciones que el modelo BF16 en su banco interno de 72 tareas turcas, con una retencion de hechos del 98,1 % (307/313).

Se trata de un modelo unicamente de texto, orientado a generacion conversacional y edicion, con licencia Apache 2.0 y soporte exclusivo del idioma turco. No es un modelo generalista: su valor esta en tareas de reescritura y edicion controlada, no en razonamiento abierto ni en generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Gemma 4 (tag gemma4_unified); solo capas de texto |
| Parametros totales | no disponible (el identificador indica 12B; el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, group_size=64, solo capas de texto |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |
| Tamano del repositorio | 12,7 GB (modelo de 12 GB segun la model card) |
| Modelo base | afsozer/Veciz-12B (relacion: quantized) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo deriva de Gemma 4 (tag gemma4_unified) y que esta version es una cuantizacion de 8 bits en MLX con group_size=64 aplicada unicamente a las capas de texto. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni la longitud de contexto nativa. Tampoco se documentan en esta model card los datos de entrenamiento del modelo base Veciz-12B: numero de tokens, composicion del corpus, ni si hubo fases de RLHF, DPO o ajuste supervisado. La model card remite a la ficha del modelo BF16 original para los detalles de entrenamiento.

La innovacion tecnica destacable de esta variante es la cuantizacion MLX de 8 bits orientada a Apple Silicon, que reduce el peso a 12 GB manteniendo la calidad de reescritura. Segun los datos aportados, la cuantizacion no degrada el rendimiento en el banco interno e incluso mejora ligeramente algunas metricas respecto al modelo BF16. El modelo incorpora un modo de razonamiento controlable mediante chat_template_kwargs con enable_thinking, que la configuracion recomendada desactiva.

## Capacidades

- Reescritura de texto en turco: reformula parrafos eliminando cliches y adornos manteniendo el significado.
- Edicion y limpieza de estilo: reduce la puntuacion de cliches estilisticos de 8,08 (modelo base Gemma 4) a 2,42.
- Preservacion de hechos: retiene cifras, fechas, importes, abreviaturas y referencias (98,1 % en el banco interno, 307/313 items).
- Preservacion de texto limpio: no altera textos que ya estan bien redactados (control limpio de 0,00).
- Tareas de formato: completa las 12 tareas de formato del banco de evaluacion (12/12).
- Generacion de texto conversacional: soporta el formato de chat con roles system y user.
- Modo de razonamiento controlable mediante la etiqueta de plantilla enable_thinking (desactivado en la configuracion recomendada).
- No dispone de vision, audio, tool calling ni capacidades de agente segun la informacion disponible.

## Casos de uso

- Edicion de correos empresariales en turco: el modelo reescribe borradores eliminando formulas vacias y cliches, conservando fechas, importes y numeros de expediente, como muestra el ejemplo de la model card con un correo que cita un expediente, una reunion y un presupuesto concretos.
- Limpieza de textos legales y administrativos: reduce el estilo recargado de borradores juridicos manteniendo las referencias normativas y las cifras; la model card reporta una puntuacion de estilo de 2,73 en la categoria legal frente a 8,70 del modelo base.
- Normalizacion de contenido editorial: se puede integrar en un pipeline de publicacion para homogeneizar el tono de articulos y notas de prensa antes de su revision humana.
- Preprocesado de datos para otros sistemas: reescribir y limpiar textos de entrada antes de alimentar buscadores, sistemas de resumen o bases de conocimiento, preservando los hechos.
- Asistencia a la redaccion en local sobre Mac: al pesar 12 GB y ejecutarse con mlx-lm, permite desplegar un editor de estilo privado en un portatil o sobremesa con Apple Silicon sin enviar textos a la nube.
- Servicio local compatible con la API de OpenAI: la model card incluye un ejemplo de servidor local en el puerto 8000 con el endpoint /v1/chat/completions, lo que facilita integrarlo en herramientas existentes que hablan ese protocolo.
- Control de calidad de traducciones o textos generados: usar el modelo como revisor que reescribe y verifica la retencion de datos factuales en documentos traducidos al turco.

## Benchmarks y rendimiento

Resultados del banco interno de 72 tareas de reescritura en turco (60 tareas de reescritura y 12 de formato, con 313 items factuales), segun la model card:

| Modelo | Precision | Tamano | Puntuacion de cliches (menor es mejor) | General | Correo | Legal | Control limpio | Retencion de hechos | Formato |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| google/gemma-4-12B-it (base) | BF16 | ~24 GB | 8,08 | 19,02 | 0,41 | 8,70 | 0,00 | 99,4 % (311/313) | 12/12 |
| afsozer/Veciz-12B | BF16 | ~24 GB | 2,59 | 5,70 | 0,42 | 2,89 | 0,00 | 98,4 % (308/313) | 12/12 |
| afsozer/Veciz-12B-MLX-8bit | MLX 8-bit | 12 GB | 2,42 | 5,16 | 0,52 | 2,73 | 0,00 | 98,1 % (307/313) | 12/12 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 12 GB para los pesos en 8 bits MLX, mas el espacio adicional para el contexto y el estado de inferencia.
- Hardware objetivo: equipos Apple Silicon (serie M) con memoria unificada suficiente; la model card esta pensada para mlx-lm y servidores MLX compatibles.
- GPU NVIDIA: no es el objetivo de esta variante; para CUDA convendria usar el modelo BF16 o la version GGUF.
- Cabe en equipos consumer de Apple con 16 GB o mas de memoria unificada, aunque con 16 GB el margen para contexto sera limitado; 24 GB o mas es mas comodo.
- Opciones de despliegue: mlx-lm (CLI mlx_lm.generate) y servidores MLX con API compatible con OpenAI; para llama.cpp, Ollama o LM Studio la model card remite a la version GGUF afsozer/Veciz-12B-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de inferencia recomendados: temperature 0,50, top_p 0,90, presence_penalty 0,0, enable_thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prosa-12B-MLX-8bit | 12B (no verificado) | no disponible | MLX 8-bit, 12 GB | Apache 2.0 | Hugging Face (26 descargas) |
| afsozer/Veciz-12B | 12B (no verificado) | no disponible | BF16, ~24 GB | Apache 2.0 | Hugging Face |
| afsozer/Veciz-12B-GGUF | 12B (no verificado) | no disponible | GGUF | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | BF16, ~24 GB | no disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y a su base Gemma 4, porque la informacion disponible no incluye otros modelos de reescritura en turco con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta turco; no se ha validado su comportamiento en otros idiomas.
- Modelo especializado en reescritura y edicion: no esta pensado para razonamiento abierto, matematicas, codigo ni tareas de agente.
- No dispone de vision, audio ni tool calling segun la informacion disponible.
- Riesgo de alucinacion: aunque la retencion de hechos es alta (98,1 %), el 1,9 % restante implica que puede alterar u omitir datos factuales; conviene revisar cifras y referencias en entornos criticos.
- La puntuacion de cliches en la categoria de correo empeora ligeramente respecto al modelo BF16 (0,52 frente a 0,42), lo que sugiere una pequena perdida de calidad en ese dominio concreto por la cuantizacion.
- Los benchmarks proceden de un banco interno de 72 tareas del propio autor; no hay evaluacion independiente ni resultados en benchmarks estandar.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- El recuento de parametros no esta verificado; no debe inferirse el tamano ni la VRAM a partir del identificador del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 del que deriva, ya que pueden imponer terminos adicionales.
- El modelo tiene muy poca adopcion (26 descargas, 1 like) y fue creado en diciembre de 2026, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsozer/Prosa-12B-MLX-8bit
- Modelo base BF16: https://huggingface.co/afsozer/Veciz-12B
- Version GGUF (Ollama, llama.cpp, LM Studio): https://huggingface.co/afsozer/Veciz-12B-GGUF
- Modelo de referencia Gemma 4: https://huggingface.co/google/gemma-4-12B-it
