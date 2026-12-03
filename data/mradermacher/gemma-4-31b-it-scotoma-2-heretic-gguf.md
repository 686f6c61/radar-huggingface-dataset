# mradermacher/gemma-4-31B-it-scotoma-2-heretic-GGUF

## Resumen

`mradermacher/gemma-4-31B-it-scotoma-2-heretic-GGUF` es una distribucion de pesos en formato GGUF del modelo `sh0ck0r/gemma-4-31B-it-scotoma-2-heretic`, un derivado de Gemma 4 de 31B parametros afinado para eliminar los mecanismos de rechazo y censura (tecnicas etiquetadas como *heretic*, *abliterated* y *decensored*). El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de cuantizaciones GGUF de modelos de terceros, y el artefacto esta pensado para su uso con llama.cpp y runtimes compatibles.

El modelo base parte de una arquitectura transformer densa de aproximadamente 30.697 millones de parametros (30,7B), con capacidad multimodal segun los ficheros `mmproj` incluidos en el repositorio. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia propia de Gemma 4 de Google, lo que introduce una ambiguedad relevante para uso comercial.

Su relevancia practica es doble: por un lado ofrece una version "sin filtros" de un modelo de 31B en cuantizaciones que van de 12 GB (Q2_K) a 32,7 GB (Q8_0), lo que permite ejecutarlo en hardware de consumo; por otro, al tratarse de una cuantizacion estatica (no imatrix), el autor recomienda consultar la variante i1 para quienes busquen mejor relacion calidad/tamano. El repositorio acumula 6.489 descargas y un unico *like*, lo que sugiere interes de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4); multimodal con ficheros mmproj |
| Parametros totales | 30.697.345.596 (30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun la model card); resto no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante de 31B, un transformer denso con atencion multi-cabeza y, presumiblemente, las innovaciones propias de la familia Gemma 4, aunque la informacion proporcionada no detalla mecanismos especificos como atencion lineal o decodificacion especulativa. El repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que confirma que el modelo base conserva capacidad multimodal de entrada, probablemente vision, aunque no se detalla la naturaleza exacta de dicha modalidad.

El entrenamiento original de Gemma 4 no se documenta en la informacion disponible. Lo que si se sabe es que el modelo base `sh0ck0r/gemma-4-31B-it-scotoma-2-heretic` ha sido sometido a un proceso de *abliteration* o *decensoring* (etiquetas "heretic", "uncensored", "abliterated", "reproducible"), una tecnica que modifica los pesos para suprimir la direccion de activacion asociada al rechazo de peticiones. No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens utilizados, ni si hubo fases de RLHF o DPO adicionales. La cuantizacion realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), sin matriz de importancia, y el autor remite a la variante i1 para cuantizaciones ponderadas.

## Capacidades

- Generacion de texto conversacional multi-turno, con el modo instructivo (`-it`) heredado de Gemma 4.
- Razonamiento y respuesta a instrucciones complejas, aunque sin garantias de calidad tras el proceso de abliteration.
- Capacidad multimodal de entrada (vision) segun la presencia de ficheros `mmproj`; el alcance exacto no esta documentado.
- Generacion de codigo y matematicas como capacidad heredada del modelo base, no verificada en esta distribucion.
- Soporte de *tool calling* / *function calling*: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles (`en`); el resto de idiomas no esta confirmado.
- Modo "sin censura": el objetivo declarado del afinado es eliminar los rechazos de seguridad, lo que constituye una capacidad (o caveat) central.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como el proceso de abliteration afecta a la distribucion de respuestas y a la tasa de rechazo, comparandolo con el Gemma 4 original en tareas controladas.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o narrativa adulta donde los filtros del modelo base resultan limitantes, ejecutando la cuantizacion Q6_K o Q8_0 en una GPU de 24 GB.
- Despliegue local en estaciones de trabajo: con Q4_K_M (18,8 GB) cabe en una RTX 4090 o en un Mac con 32 GB de memoria unificada, permitiendo inferencia offline sin dependencia de APIs.
- Prototipado de asistentes conversacionales de dominio especifico: el contexto conversacional y el modo instructivo permiten construir chatbots internos, siempre que se anada una capa de moderacion externa dado el caracter "uncensored" del modelo.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes de cuantizacion del mismo modelo, lo que facilita medir el impacto de la cuantizacion en perplejidad y calidad de respuesta (el autor enlaza graficas de referencia de ikawrakow y Artefact2).
- Procesamiento multimodal de documentos: usando los ficheros `mmproj`, se puede alimentar el modelo con imagenes junto a texto para tareas de descripcion o extraccion, aunque la calidad exacta no esta documentada.
- Fine-tuning posterior sobre el modelo base en safetensors: quien necesite entrenar puede partir del modelo original `sh0ck0r/gemma-4-31B-it-scotoma-2-heretic` y luego cuantizar a GGUF con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): 12,0 GB (Q2_K), 13,9 GB (Q3_K_S), 15,4 GB (Q3_K_M), 16,7 GB (Q3_K_L), 17,0 GB (IQ4_XS), 17,9 GB (Q4_K_S), 18,8 GB (Q4_K_M), 21,4 GB (Q5_K_S), 21,9 GB (Q5_K_M), 25,3 GB (Q6_K), 32,7 GB (Q8_0). Añadir 0,9-1,3 GB si se usa el proyector multimodal.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40/80 GB o H100 para Q6_K y Q8_0 con contexto largo; RTX 3090 (24 GB) tambien admite Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido; en GPUs de 12 GB no cabe sin offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio esta etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-scotoma-2-heretic-GGUF (este) | 30,7B | no disponible | apache-2.0 (ambiguo con licencia Gemma 4) | GGUF | Version abliterated/uncensored, cuantizaciones estaticas |
| Gemma 4 31B IT (original) | ~31B | no disponible | licencia Gemma 4 | safetensors, GGUF | Modelo oficial con filtros de seguridad; referencia de calidad |
| Variante i1 del mismo modelo (mradermacher) | 30,7B | no disponible | apache-2.0 | GGUF (imatrix) | Cuantizaciones ponderadas, mejor calidad por bit segun el autor |
| Otros modelos abliterated de ~30B | variable | no disponible | variable | GGUF | Categoria comparable, sin datos concretos en la informacion disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, ilegal o sexualmente explicito sin filtro, lo que exige moderacion externa en cualquier despliegue de produccion.
- Riesgo elevado de alucinacion y de degradacion de calidad respecto al Gemma 4 original, ya que la modificacion de pesos para suprimir el rechazo suele afectar a la coherencia y a la utilidad general.
- Ambiguedad de licencia: la model card declara Apache 2.0 pero enlaza a la licencia de Gemma 4 de Google, que impone restricciones de uso (incluida la prohibicion de ciertos usos). Verificar la licencia aplicable antes de un uso comercial.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Longitud de contexto no documentada; no asumir ventanas largas sin probar.
- Cuantizaciones estaticas: el autor advierte que las variantes IQ y las ponderadas (i1) suelen ofrecer mejor calidad por bit; Q2_K y Q3_K_M estan marcadas como de menor calidad.
- El repositorio tiene un unico *like* y procede de un publicador de cuantizaciones, no del autor original del modelo; no hay validacion independiente de la calidad del afinado.
- El modelo base es de noviembre de 2026 segun los metadatos, por lo que la informacion sobre su entrenamiento es escasa y no verificable en esta ficha.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-scotoma-2-heretic-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/gemma-4-31B-it-scotoma-2-heretic
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/gemma-4-31B-it-scotoma-2-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-scotoma-2-heretic-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
