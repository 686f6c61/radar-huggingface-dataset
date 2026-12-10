# mradermacher/gemma-4-26B-A4B-it-heretic-NSFW-i1-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF del modelo `yukiworks/gemma-4-26B-A4B-it-heretic-NSFW`, una variante "heretic/abliterated" (sin censura) de un modelo de la familia Gemma 4 con arquitectura Mixture of Experts (MoE), según se deduce de la nomenclatura "26B-A4B" (26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token). El trabajo de cuantización lo realiza mradermacher, un autor habitual en el ecosistema de GGUF, que publica tanto cuantizaciones estáticas como ponderadas con imatrix (etiquetadas i1).

El modelo resuelve el problema de desplegar un MoE de gran tamaño en hardware modesto: gracias a las cuantizaciones de 1 a 6 bits, el rango de tamaños de fichero va desde 8,4 GB (i1-IQ1_S) hasta 22,7 GB (i1-Q6_K), lo que permite ejecutarlo en GPUs de consumo con suficiente VRAM o incluso en configuraciones con offload a CPU. La naturaleza "heretic" implica que se ha aplicado una técnica de eliminación de rechazos (abliteration) para reducir la censura del modelo base.

Es relevante ahora porque combina tres tendencias del ecosistema open source: arquitecturas MoE eficientes en cómputo, el fenómeno de los modelos "uncensored" derivados de pesos abiertos, y el formato GGUF con cuantización imatrix para inferencia local. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia de Gemma 4 de Google, lo que introduce una ambigüedad que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Gemma 4 (según nomenclatura 26B-A4B) |
| Parametros totales | 25.233.142.046 (dato real de safetensors del modelo base) |
| Parametros activos | aproximadamente 4.000 millones (según nomenclatura A4B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | inglés (según campo language de la model card); resto no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google en la model card) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer con mezcla de expertos (MoE), inferida a partir de la nomenclatura "26B-A4B" del nombre del modelo: 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El modelo base es `yukiworks/gemma-4-26B-A4B-it-heretic-NSFW`, un derivado de Gemma 4 (familia de Google) ajustado con instrucciones ("it") y posteriormente modificado con técnicas "heretic/abliterated" para eliminar comportamientos de rechazo y restricciones de contenido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. La model card del repositorio de cuantización no documenta el proceso de entrenamiento original, solo el proceso de cuantización: cuantizaciones ponderadas con imatrix (i1), generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, usando un fichero imatrix de 0,2 GB para guiar la asignación de bits por tensor.

## Capacidades
- Generación de texto conversacional en inglés, con modo instrucción ("it").
- Razonamiento y respuesta multi-turno (herencia del modelo base Gemma 4).
- Generación de código y matemáticas (capacidades típicas de la familia Gemma; no verificadas en la información disponible).
- Contenido sin censura: la modificación "heretic/abliterated" elimina los rechazos ante peticiones que el modelo original bloquearía.
- Capacidades NSFW declaradas explícitamente en los tags y en el nombre del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés; no disponible para otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alineación y censura: el modelo permite estudiar cómo las técnicas de abliteration afectan al comportamiento de rechazo y a la calidad general, comparando las respuestas con el modelo Gemma 4 original en el mismo hardware.
- Generación creativa de ficción para adultos: el modelo puede producir narrativa NSFW sin los rechazos del modelo base, adecuado para proyectos editoriales o de rol que requieran contenido explícito.
- Despliegue local en estación de trabajo: con la cuantización i1-Q4_K_M (16,9 GB) el modelo cabe en una GPU de 24 GB (RTX 3090/4090) y permite inferencia interactiva sin depender de la nube.
- Prototipado de chatbots sin filtros: útil para probar flujos conversacionales donde las restricciones del modelo base interfieren con la evaluación de la lógica de diálogo.
- Evaluación de cuantizaciones: el repositorio ofrece 24 variantes de cuantización, lo que permite medir la degradación de calidad entre IQ1_S y Q6_K en tareas concretas y elegir el punto óptimo tamaño/calidad.
- Servicio de inferencia en CPU con offload: las cuantizaciones de 8-14 GB (IQ1_S a IQ4_XS) permiten ejecutar el MoE en máquinas sin GPU dedicada usando llama.cpp, con throughput reducido pero funcional.
- Fine-tuning o destilación sobre dominio específico: al ser un MoE con 4B activos, el coste de inferencia durante la generación de datos sintéticos es menor que el de un denso de 26B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (según cuantización): IQ1_S ~8,4 GB; IQ2_M ~10,5 GB; IQ3_M ~12,5 GB; IQ4_XS ~14,0 GB; Q4_K_M ~16,9 GB; Q5_K_M ~19,2 GB; Q6_K ~22,7 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para Q6_K con contexto largo; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) para cuantizaciones IQ3/IQ4.
- Cabe en GPU de consumo: sí, desde IQ1_S en GPUs de 8-10 GB hasta Q6_K en GPUs de 24 GB; las cuantizaciones mayores pueden requerir offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un MoE con ~4B activos, el throughput debería ser sustancialmente mayor que un denso de 26B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-heretic-NSFW-i1-GGUF (este) | 25,2B totales / ~4B activos | no disponible | Apache 2.0 (con enlace a licencia Gemma 4) | GGUF i1 | Variante sin censura, 24 cuantizaciones |
| gemma-4-26B-A4B-it-heretic-NSFW (base) | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/gemma-4-26B-A4B-it-heretic-NSFW-GGUF | 25,2B totales / ~4B activos | no disponible | Apache 2.0 | GGUF estáticas | Mismo modelo con cuantizaciones estáticas (Q4_K_M, etc.) |
| Modelos densos de ~27B (p. ej. Gemma 2 27B) | ~27B densos | no disponible | licencia Gemma | safetensors/GGUF | Mayor coste de inferencia por token al no ser MoE |

## Limitaciones y advertencias
- El modelo está modificado con técnicas "heretic/abliterated": puede generar contenido NSFW, ofensivo o dañino sin filtros, lo que lo hace inadecuado para aplicaciones orientadas al público general.
- Riesgo elevado de alucinación y de respuestas incorrectas en temas sensibles, ya que la eliminación de rechazos puede degradar la calibración del modelo.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- Ambigüedad de licencia: los tags indican Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso comercial y de redistribución; conviene verificar cuál prevalece antes de un despliegue en producción.
- Las cuantizaciones de 1-2 bits (IQ1_S, IQ1_M, IQ2_XXS) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en conversaciones largas o en tareas de recuperación sobre documentos extensos.
- El repositorio ocupa 301 GB y contiene múltiples ficheros multi-parte; la descarga y el almacenamiento requieren planificación.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad sin pruebas.
- El modelo no debe usarse para generar contenido ilegal, ni para suplantar identidades, ni en contextos donde se requiera moderación automática.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-heretic-NSFW-i1-GGUF
- Modelo base: https://huggingface.co/yukiworks/gemma-4-26B-A4B-it-heretic-NSFW
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-heretic-NSFW-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-26B-A4B-it-heretic-NSFW-i1-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
