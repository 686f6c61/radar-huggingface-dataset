# flintglass/Gemma-4-31B-PrismSQL-GGUF

## Resumen

Gemma-4-31B-PrismSQL es un modelo de lenguaje especializado en generación de SQL (text-to-SQL) construido sobre la familia Gemma 4 de Google y ajustado por el desarrollador independiente flintglass. El modelo resuelve el problema de traducir preguntas en lenguaje natural a consultas SQL ejecutables, con un enfoque declarado en dialectos analíticos como SQLite. La versión aquí descrita es la cuantización GGUF publicada por el mismo autor para su ejecución local mediante llama.cpp y Ollama.

El modelo base cuenta con 30.697.345.596 parámetros (aproximadamente 30,7 mil millones), lo que lo sitúa en la gama de modelos densos de gran tamaño. El autor reporta resultados destacados en su propio conjunto de evaluación PrismSQL-Hard (94,00% OOD) y en SQLite-1000 (83,60%), con una media macro de 88,80% sobre dos suites. Estas cifras proceden de la model card del autor y no han sido verificadas de forma independiente en la información disponible.

La relevancia actual del modelo radica en su orientación a un caso de uso muy concreto (generación de SQL para analítica) con licencia Apache 2.0, lo que facilita su adopción comercial. La publicación de cuantizaciones GGUF verificadas con llama-cli permite desplegarlo en hardware de consumo, algo poco habitual en modelos de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4); detalles especificos no disponibles |
| Parametros totales | 30.697.345.596 (aprox. 30,7 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (18 GB) y Q5_K_M (21 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Gemma 4, que emplea transformers densos. El modelo es un ajuste fino (fine-tuning) del modelo base flintglass/Gemma-4-31B-PrismSQL, que a su vez parte de la familia Gemma 4 de Google. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal declarada es la especializacion en text-to-SQL con enfasis en SQLite y consultas analiticas, evaluada mediante suites propias (PrismSQL-Hard y SQLite-1000). Las cuantizaciones GGUF han sido verificadas con llama-cli segun el autor, lo que aporta cierta garantia de funcionalidad en el ecosistema llama.cpp. No se dispone de informacion sobre innovaciones arquitectonicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de SQL a partir de lenguaje natural, con enfasis en el dialecto SQLite y consultas analiticas.
- Generacion de texto general heredada del modelo base Gemma 4.
- Razonamiento orientado a la traduccion de preguntas a consultas ejecutables.
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Endpoints compatibles (tag endpoints_compatible) para integracion en servicios.
- Capacidad conversacional (tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de analitica de datos: el modelo traduce preguntas de negocio en lenguaje natural ("top 3 regiones por ventas totales") a consultas SQLite ejecutables, adecuado por su especializacion declarada y sus resultados en SQLite-1000.
- Integracion en herramientas BI: permite a usuarios no tecnicos generar consultas sobre bases SQLite sin conocer SQL, gracias a la salida restringida a SQL puro indicada en el quickstart.
- Automatizacion de informes: generar consultas analiticas recurrentes (agregaciones, agrupaciones, filtros) sobre esquemas conocidos, con temperatura 0 para salidas deterministas.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (18 GB) cabe en GPU de 24 GB o Apple Silicon de 32 GB, lo que permite usarlo en entornos con requisitos de privacidad de datos sin enviar esquemas a la nube.
- Prototipado de pipelines text-to-SQL: sirve como componente de referencia para evaluar y comparar estrategias de generacion de SQL antes de pasar a produccion.
- Educacion y formacion: ayuda a estudiantes a comprender como se traduce una pregunta analitica a una consulta SQL concreta sobre un esquema dado.
- Pruebas de integracion en CI/CD: dado su formato GGUF y compatibilidad con llama.cpp, puede incorporarse en pruebas automatizadas que validen la generacion de SQL frente a esquemas de ejemplo.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente:

| Benchmark | Resultado |
|---|---|
| PrismSQL-Hard (OOD) | 94,00% |
| SQLite-1000 (original) | 83,60% |
| Media macro (2 suites) | 88,80% |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB para Q4_K_M y 21 GB para Q5_K_M, mas overhead de contexto y KV cache.
- GPU recomendadas: el autor indica que Q4_K_M funciona en GPU de 24 GB (por ejemplo, RTX 4090, A10G, L4 de 24 GB) y en Apple Silicon de 32 GB.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con la cuantizacion Q4_K_M; Q5_K_M requiere margen adicional.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de text-to-SQL (parametros, contexto, rendimiento y licencia) que permitan una comparacion rigurosa. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles, puede presentar sesgos linguisticos y culturales de ese corpus.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto o referenciar tablas y columnas inexistentes; se recomienda validar las consultas antes de ejecutarlas.
- Limitaciones de idioma: los metadatos solo declaran ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar su uso con esquemas de base de datos grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la familia Gemma 4 subyacente por si imponen terminos adicionales.
- Caveat para produccion: los benchmarks son autoinformados por el autor y no verificados de forma independiente; la especializacion esta centrada en SQLite, por lo que otros dialectos (PostgreSQL, MySQL, etc.) pueden rendir peor.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision respecto al modelo en safetensors; validar el impacto en la exactitud del SQL generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL
