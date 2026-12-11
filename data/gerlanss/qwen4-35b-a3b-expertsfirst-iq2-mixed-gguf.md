# gerlanss/Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF

## Resumen

Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF es una cuantizacion experimental en formato GGUF del checkpoint Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario gerlanss. El objetivo es permitir la inferencia local de un modelo de mezcla de expertos (MoE) de gran tamano en hardware de consumo, concretamente una RTX 3060 de 12 GB de VRAM junto con 32 GB de RAM de sistema. Para ello combina cuantizacion mixta de precision con un reempaquetado de los tensores por rol funcional, lo que el autor denomina "ExpertsFirst".

El modelo base declara 55.518.065.792 parametros totales (aproximadamente 55,5 mil millones) con 3 mil millones activos por token segun la nomenclatura A3B, e incluye capacidad de vision al estar etiquetado como image-text-to-text. El repositorio ocupa 24,2 GB y se distribuye en tres shards numerados mas un proyector de vision separado. La licencia es Apache 2.0, heredada del checkpoint original.

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar un MoE de 55B en una GPU consumer mediante offloading de expertos a memoria de sistema y un runtime especifico (RustingStrata). No obstante, se trata de una version v0.1 experimental, con cero likes y un ecosistema de herramientas poco extendido, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con proyector de vision |
| Parametros totales | 55.518.065.792 (aprox. 55,5B) |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 65.536 tokens de capacidad en el preset de referencia |
| Tipos de cuantizacion | Mixta: IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings), Q8_0 (proyector de vision), Q8 para cache KV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 shards + proyector de vision separado de 614 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE, segun se deduce de la nota del autor sobre la habilitacion de host share para "all 40 MoE layers". La cuantizacion de esta publicacion no entrena el modelo: parte del checkpoint original Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920) y aplica una matriz de importancia local (imatrix) para decidir la asignacion de bits por tensor. Los expertos enrutados se cuantizan a IQ2_XS en las proyecciones gate y up, y a IQ2_S en las down; la tabla de embeddings por capa, de 11,52 GB, se mantiene en IQ4_NL por su impacto en la calidad, y el proyector de vision va en Q8_0.

La innovacion principal es el empaquetado "ExpertsFirst": los tensores se reordenan por rol funcional de modo que los dos primeros shards (12,07 GB en total) contienen los 120 tensores de expertos enrutados (75 en el shard 1 y 45 en el shard 2), mientras que el resto de pesos y la tabla de embeddings quedan en el shard 3. Esto permite que el runtime cargue en VRAM la parte critica y derive el resto a RAM de sistema. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Procesamiento de imagen y texto combinados (image-text-to-text) mediante el proyector de vision incluido.
- Razonamiento con modo de razonamiento desactivable: el benchmark del autor se ejecuto con "reasoning disabled", lo que implica la existencia de un modo de razonamiento activable.
- Capacidad de mezcla de expertos con 3B de parametros activos, orientada a eficiencia computacional por token.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base Qwen suele ser multilingue, pero no se confirma en esta ficha.

## Casos de uso

- Inferencia local en estacion de trabajo con GPU consumer: el preset de referencia carga los dos primeros shards (12,07 GB) en una RTX 3060 de 12 GB y deriva el resto a 32 GB de RAM, lo que permite ejecutar un MoE de 55B en hardware de gama media sin servidores dedicados.
- Prototipado de asistentes conversacionales con contexto largo: los 65.536 tokens de capacidad del preset permiten mantener conversaciones extensas o procesar documentos largos en local, util para pruebas de concepto antes de migrar a infraestructura cloud.
- Procesamiento de documentos con imagen y texto: el proyector de vision Q8_0 de 614 MB habilita tareas de image-text-to-text como descripcion de capturas o extraccion de informacion de imagenes en un flujo puramente local.
- Evaluacion comparativa de cuantizaciones: investigadores pueden usar esta version IQ2 mixta como referencia para medir la perdida de calidad frente a cuantizaciones mayores del mismo modelo base, aprovechando la documentacion del benchmark incluida.
- Desarrollo y prueba de runtimes de inferencia: el empaquetado ExpertsFirst y el uso de RustingStrata sirven como banco de pruebas para tecnicas de offloading de expertos y gestion de memoria host/device en GPUs con VRAM limitada.
- Escenarios con requisitos de privacidad: al ejecutarse integramente en local, es adecuado para procesar datos sensibles que no pueden enviarse a APIs externas, siempre que se acepte el coste de latencia del offloading.

## Benchmarks y rendimiento

El autor publica un benchmark local ejecutado en Windows 11 Pro con Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, usando RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV en Q8, una peticion simultanea, 4 hilos y host share 2. Cada ejecucion uso un prompt de 32.744 tokens y genero 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Time to first token |
|---|---:|---:|---:|
| Fria | 1 | 50,33 | 34,58 s |
| Caliente | 3 | 59,36 (mediana) | 0,201 s (mediana) |

Las muestras de decodificacion en caliente fueron 63,81, 58,42 y 59,36 tokens/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,07 GB para los dos primeros shards en el preset de referencia; el shard 3 (tabla de embeddings de 11,52 GB) y el resto de pesos se derivan a RAM de sistema.
- RAM de sistema: 32 GB segun la configuracion probada por el autor.
- GPU recomendadas: RTX 3060 de 12 GB (configuracion validada). GPUs con mas VRAM permitirian mantener mas shards en dispositivo y reducir el offloading, aunque no se aportan mediciones.
- Cabe en GPU consumer: si, en una RTX 3060 de 12 GB con 32 GB de RAM, con las limitaciones de latencia indicadas.
- Opciones de despliegue: RustingStrata 1.6.1 o superior (runtime recomendado por el autor, con preset strata.toml y API compatible OpenAI en http://127.0.0.1:18786/v1). El uso con llama.cpp, Ollama, vLLM o TGI no esta documentado para este empaquetado concreto.
- Latencia y throughput: 50,33 tokens/s en frio y 59,36 tokens/s en caliente (mediana) con el preset probado; TTFT de 34,58 s en frio y 0,201 s con cache caliente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, esta publicacion se distingue de otras cuantizaciones GGUF del mismo Qwen4-35B-A3B por su empaquetado ExpertsFirst y su orientacion a un runtime especifico, mientras que las cuantizaciones convencionales suelen apuntar a llama.cpp. Cualquier comparacion de rendimiento con otros modelos de 30-60B o con otras cuantizaciones del mismo checkpoint requeriria mediciones que no se han publicado aqui.

## Limitaciones y advertencias

- Version experimental v0.1: el propio autor la califica como experimental, con cero likes y un ecosistema de herramientas limitado.
- Cuantizacion agresiva: IQ2_XS e IQ2_S en los expertos enrutados implican una perdida de calidad respecto al checkpoint original que no se ha cuantificado con benchmarks estandar.
- Dependencia de runtime: el preset y el benchmark dependen de RustingStrata, un runtime poco extendido; la compatibilidad con llama.cpp, Ollama o vLLM no esta documentada.
- Latencia de arranque en frio: TTFT de 34,58 s con prompt largo en la configuracion probada, poco adecuado para interacciones de baja latencia sin cache de prompt.
- Throughput limitado: alrededor de 50-60 tokens/s en decodificacion con una sola peticion; el preset usa una peticion simultanea, por lo que no se ha validado el rendimiento en concurrencia.
- Idioma: no se especifican los idiomas soportados; el comportamiento multilingue debe validarse empiricamente.
- Riesgo de alucinacion y sesgos: no hay informacion especifica; al ser una cuantizacion de baja precision, el riesgo de degradacion en tareas de razonamiento y matematicas puede aumentar respecto al modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribucion (NOTICE) y verificarse las condiciones del checkpoint original Qwen.
- Idiomas y sesgos del modelo base: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-ExpertsFirst-IQ2-Mixed-GGUF
- Checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del checkpoint base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR de correccion CUDA host-share: https://github.com/RustingStudio/RustingStrata/pull/227
- Apoyo al autor: https://ko-fi.com/otimitare
