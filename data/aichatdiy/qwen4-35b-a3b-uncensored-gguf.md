# aichatdiy/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-uncensored, una variante "sin censura" (uncensored) derivada de la familia Qwen4 y publicada por el usuario aichatdiy. El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (el sufijo "A3B"), aunque el dato real de safetensors del repositorio base indica 56.376.690.560 parametros totales, una discrepancia que conviene tener en cuenta. La model card menciona una edicion con "ablacion direccional" atribuida a un autor llamado Shrike.

El modelo base es aichatdiy/Qwen4-35B-A3B-uncensored y esta distribucion se centra en cuantizaciones GGUF para inferencia local con llama.cpp, LM Studio y herramientas compatibles. Incluye ademas cabezas de decodificacion especulativa (MTP) y un proyector de vision (mmproj), lo que indica soporte multimodal de entrada de imagen. El repositorio acumula mas de 10.000 descargas, lo que refleja interes practico en la comunidad de inferencia local.

La relevancia de esta ficha radica en que ofrece una via para ejecutar un modelo grande de tipo MoE en hardware de consumo mediante cuantizacion agresiva y decodificacion especulativa, con licencia Apache 2.0. No obstante, la informacion publica es escasa: no hay benchmarks, no se detalla la composicion del dataset de entrenamiento ni el proceso de alineacion, y el caracter "uncensored" implica riesgos adicionales de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura del nombre; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B segun el sufijo "A3B"; no confirmado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS; cabezas draft en Q8_0 y Q4_0 |
| Idiomas soportados | No disponibles (la model card incluye seccion en chino, lo que sugiere soporte multilingue, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere el nombre: un modelo de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token. El dato de safetensors del repositorio base (56.376.690.560 parametros) contradice el "35B" del nombre, por lo que la cifra exacta de parametros totales debe tratarse con cautela. La model card describe el modelo base como una "edicion de ablacion direccional" atribuida a Shrike, una tecnica de modificacion de pesos orientada a eliminar comportamientos de rechazo o censura, aunque no se aportan detalles tecnicos sobre el procedimiento.

En cuanto al entrenamiento, no se especifica el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La distribucion GGUF incorpora cabezas de decodificacion especulativa de tipo MTP (multi-token prediction) y un proyector de vision (mmproj) de aproximadamente 1 GB, lo que apunta a un modelo base multimodal con capacidad de generacion especulativa. La model card recomienda usar profundidad 2 en la decodificacion especulativa (`--spec-draft-n-max 2`) como punto optimo, citando benchmarks de Unsloth.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Entrada de imagen: el repositorio incluye un proyector de vision (mmproj), necesario para entrada multimodal.
- Decodificacion especulativa mediante cabezas MTP, con ganancia estimada de aproximadamente 1,3x en velocidad.
- Cuantizacion GGUF para despliegue en CPU y GPU con llama.cpp, LM Studio y herramientas compatibles.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos, lo que amplia el rango de respuestas pero incrementa riesgos.
- Soporte de tool calling, agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no confirmadas; la presencia de una seccion en chino en la model card es indicativa pero no concluyente.

## Casos de uso

- Inferencia local en equipos de consumo: con cuantizaciones IQ4_XS (31,2 GB) o Q4_K_M (36,1 GB) el modelo puede ejecutarse en configuraciones de 8-24 GB de VRAM combinadas con 32 GB de RAM, segun la tabla de la model card, con velocidades de 15-70 tok/s segun el hardware.
- Despliegue en servidores con GPU de 32 GB o mas: la cuantizacion Q6_K (51,3 GB) y Q8_0 (60,0 GB) permiten ejecutar el modelo con alta fidelidad y velocidades de 50-80 tok/s en configuraciones de 32 GB de VRAM y 64 GB de RAM.
- Procesamiento de imagenes con el proyector mmproj: util para tareas de descripcion de imagenes o analisis visual combinado con texto, siempre que se cargue el proyector junto con el modelo.
- Aceleracion de pipelines de generacion: la decodificacion especulativa con cabezas MTP permite reducir latencia en produccion con una ganancia estimada de 1,3x, configurando profundidad 2.
- Experimentacion con modelos sin censura: para investigadores que estudian comportamientos de rechazo, alineacion y modificaciones de pesos (ablacion direccional), el modelo sirve como objeto de estudio controlado frente a la version original.
- Ejecucion en CPU con mucha RAM: para entornos sin GPU, la model card indica 8-15 tok/s con IQ4_XS o Q4_K_M en configuraciones de 64 GB o mas de RAM.
- Contexto largo con KV-cache cuantizada: la recomendacion de usar KV-cache q8_0 duplica la capacidad de contexto efectiva, util para conversaciones multi-turno o documentos extensos, aunque la longitud maxima de contexto no se especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta estimaciones de velocidad (tok/s) por configuracion de hardware y la ganancia de la decodificacion especulativa, sin datos de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS 31,2 GB, Q4_K_M 36,1 GB, Q5_K_M 41,0 GB, Q6_K 51,3 GB, Q8_0 60,0 GB (tamanos de fichero; la VRAM necesaria depende de si se descargan capas a CPU).
- Configuraciones recomendadas por la model card: 8 GB VRAM + 32 GB RAM (IQ4_XS, 15-25 tok/s), 12 GB + 32 GB (IQ4_XS, 20-35 tok/s), 16 GB + 32 GB (Q4_K_M, 30-50 tok/s), 24 GB + 32 GB (Q5_K_M, 45-70 tok/s), 32 GB+ VRAM + 64 GB RAM (Q6_K, 50-80 tok/s).
- Solo CPU con 64 GB o mas de RAM: IQ4_XS o Q4_K_M a 8-15 tok/s.
- GPU recomendadas: no se especifican modelos concretos; las configuraciones de 24-32 GB de VRAM encajan con tarjetas de gama alta de consumo y profesionales. No se confirma compatibilidad con A100/H100 mas alla de que el tamano lo permite.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB con descarga parcial a RAM; en 8-12 GB solo con IQ4_XS y descarga a RAM.
- Opciones de despliegue: llama.cpp (con flags `-ctk q8_0 -ctv q8_0` para KV-cache), LM Studio (KV Cache Quantization), y herramientas compatibles con GGUF. Compatibilidad con vLLM o TGI no confirmada.
- Latencia y throughput: estimaciones de 8-80 tok/s segun hardware, segun la tabla del autor; la decodificacion especulativa anade aproximadamente 1,3x.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el propio modelo base (aichatdiy/Qwen4-35B-A3B-uncensored) y la variante engram (Qwen4-35B-A3B-uncensored-engram-GGUF, recomendada por el autor sobre las variantes base) son las alternativas mas directas, pero no se aportan datos de rendimiento para comparar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 56,4B (safetensors) / 35B nominal | No disponible | Apache 2.0 | GGUF | Variantes Q8_0 a IQ4_XS |
| Qwen4-35B-A3B-uncensored-engram-GGUF | Igual | No disponible | Apache 2.0 | GGUF | Tabla ngram en q8_0; recomendada por el autor |
| Qwen4-35B-A3B-uncensored (base) | 56,4B (safetensors) | No disponible | Apache 2.0 | Safetensors | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion direccional reduce los rechazos, lo que puede producir contenido inapropiado, ofensivo o inseguro; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en modelos modificados mediante ablacion de pesos el riesgo puede aumentar.
- Discrepancia de parametros: el nombre indica 35B pero los safetensors del modelo base registran 56,4B; verificar antes de dimensionar infraestructura.
- Contexto e idiomas no documentados: no se especifica la longitud maxima de contexto ni la lista de idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero el caracter uncensored y la falta de documentacion sobre el dataset de entrenamiento trasladan al desplegador la responsabilidad legal y etica del contenido generado.
- Sin benchmarks: no hay datos de calidad que permitan comparar con alternativas; las cifras de velocidad son estimaciones del autor.
- La model card esta parcialmente en chino e ingles; no hay documentacion en castellano.
- El repositorio tiene 0 likes y un pipeline no definido, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Variante engram (recomendada por el autor): https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-engram-GGUF
