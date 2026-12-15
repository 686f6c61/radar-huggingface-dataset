# flintglass/Gemma-4-E4B-PrismPolars-GGUF

## Resumen

Gemma-4-E4B-PrismPolars-GGUF es la version cuantizada en formato GGUF del modelo flintglass/Gemma-4-E4B-PrismPolars, un ajuste fino de la familia Gemma-4 orientado a generacion de codigo Python y tareas de ingenieria de datos con la libreria Polars. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta pensado para ejecutarse localmente con llama.cpp u Ollama.

El modelo parte de un checkpoint base de aproximadamente 7.463 millones de parametros (segun los metadatos del Hub) y ha sido entrenado sobre el corpus flintglass/PrismPolars-Hard-Corpus, lo que segun la model card eleva el rendimiento en generacion de codigo Polars a un 61,80 % de Pass@1 en el benchmark Both-DF, con un 89,60 % de codigo valido, frente al modelo base. Su relevancia actual radica en que ofrece una alternativa ligera, con licencia permisiva y ejecutable en hardware de consumo, para asistentes de codigo especializados en pipelines de datos.

La ficha se centra en la variante GGUF, que incluye cuantizaciones Q4_K_M, Q5_K_M y Q8_0, con tamanos de 4,94 GB, 5,33 GB y 7,43 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma-4; arquitectura exacta no detallada en la informacion proporcionada) |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (formato GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en formato no especificado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que pertenece a la familia Gemma-4. El ajuste fino se realizo sobre el corpus flintglass/PrismPolars-Hard-Corpus, un conjunto de datos orientado a tareas dificiles de ingenieria de datos con Polars. La model card indica una mejora de +48,00 puntos en Both-DF Exec Pass@1 respecto al modelo base, lo que sugiere un entrenamiento supervisado intensivo en generacion de codigo Python/Polars.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las cuantizaciones GGUF se generaron con llama.cpp y estan optimizadas para inferencia local.

## Capacidades

- Generacion de texto y codigo, con especializacion en Python y la libreria Polars para ingenieria de datos.
- Generacion de pipelines de transformacion de datos (DataFrame, expresiones lazy, group_by, joins, etc.).
- Razonamiento de codigo multi-paso orientado a resolver tareas de manipulacion de datos.
- Conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo Polars en el IDE: el modelo puede generar expresiones y pipelines de Polars a partir de descripciones en lenguaje natural, aprovechando su ajuste fino sobre el corpus PrismPolars-Hard-Corpus para tareas de manipulacion de datos complejas.
- Generacion de scripts ETL en Python: util para producir codigo de extraccion, transformacion y carga usando Polars, con un 89,60 % de codigo valido segun la model card, lo que reduce la necesidad de correcciones manuales.
- Automatizacion de notebooks de analisis: el modelo puede completar celdas de analisis exploratorio de datos, agregaciones y joins sobre DataFrames, integrable en flujos de trabajo de ciencia de datos.
- Revision y refactorizacion de codigo Polars: puede sugerir mejoras en expresiones existentes (por ejemplo, migrar de pandas a Polars o usar modo lazy), gracias a su entrenamiento especifico en la libreria.
- Despliegue local en estaciones de trabajo: al estar en GGUF con cuantizaciones desde 4,94 GB, puede ejecutarse con Ollama o llama.cpp en portatiles o equipos sin GPU dedicada para asistencia de codigo offline.
- Integracion en pipelines de CI/CD para generacion de tests: el modelo puede producir tests unitarios de funciones de transformacion de datos, aunque no se documenta soporte de tool calling.
- Chat conversacional tecnico en ingles: su tag conversational permite usarlo como asistente de preguntas y respuestas sobre Polars y Python en entornos de desarrollo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparativa |
|---|---|---|
| Both-DF Exec Pass@1 (PrismPolars-Hard-Corpus) | 61,80 % | +48,00 puntos frente al modelo base |
| Valid Code (PrismPolars-Hard-Corpus) | 89,60 % | no disponible frente al base |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para Q4_K_M, 5,5 GB para Q5_K_M y 7,5 GB para Q8_0, segun los tamanos de fichero publicados.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) para Q4_K_M y Q5_K_M; Q8_0 requiere alrededor de 8 GB.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas de VRAM para las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: `ollama run hf.co/flintglass/Gemma-4-E4B-PrismPolars-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base flintglass/Gemma-4-E4B-PrismPolars es el punto de comparacion directo: la variante GGUF mantiene el rendimiento del checkpoint (61,80 % Both-DF Exec Pass@1) en un formato optimizado para inferencia local.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPolars-GGUF | 7,46 B | no disponible | 61,80 % Both-DF Pass@1 | Apache-2.0 | GGUF |
| Gemma-4-E4B-PrismPolars (base) | no disponible | no disponible | 13,80 % Both-DF Pass@1 (inferido de +48 pts) | Apache-2.0 | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y etiquetado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Especializacion estrecha: el ajuste fino se centra en Polars y Python; el rendimiento en otras tareas de codigo o dominios puede no reflejar las cifras del benchmark.
- Riesgo de alucinacion: como todo modelo de generacion de codigo, puede producir APIs inexistentes o expresiones de Polars incorrectas; el 89,60 % de codigo valido implica que aproximadamente 1 de cada 10 generaciones no es valido.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: no se documenta soporte de tool calling ni de agentes; la longitud de contexto no esta especificada, lo que dificulta planificar casos de uso con entradas largas.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.
- El modelo base es un ajuste fino de terceros (flintglass) sobre Gemma-4; la calidad final depende tanto del checkpoint base como del corpus de ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPolars-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPolars
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
