# mradermacher/PrismSQL-35B-A3B-v2-GGUF

## Resumen

PrismSQL-35B-A3B-v2 es un modelo especializado en text-to-SQL desarrollado por flintglass, distribuido aqui en formato GGUF por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.505.251.456 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B), construido sobre la familia Qwen3. Su proposito es traducir lenguaje natural a consultas SQL, con enfasis en SQLite, y ha sido afinado mediante tecnicas de aprendizaje por refuerzo con verificacion (RLVR) y GRPO sobre un corpus propio denominado PrismSQL-Hard-Corpus.

La relevancia de este modelo radica en su especializacion: frente a modelos generalistas que generan SQL de forma aceptable pero inconsistente, PrismSQL incorpora un entrenamiento orientado a la correccion ejecutable de las consultas, lo que reduce errores sintacticos y semanticos en esquemas complejos. El hecho de que exista una version GGUF con cuantizaciones desde Q2_K hasta Q8_0 facilita su despliegue en entornos locales y en infraestructura modesta, algo poco habitual en modelos de 35.000 millones de parametros.

Esta ficha describe la version cuantizada publicada por mradermacher, que hereda las capacidades del modelo base flintglass/PrismSQL-35B-A3B-v2 y anade la compatibilidad con llama.cpp y otros runners que consumen GGUF. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3, transformer decoder-only |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 35.500 millones de parametros totales y alrededor de 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad representacional de un 35B. Esta construccion se apoya en la familia Qwen3, cuyos bloques de atencion y normalizacion se reutilizan como base.

El entrenamiento combina un ajuste supervisado inicial con tecnicas de aprendizaje por refuerzo verificable (RLVR) y optimizacion GRPO sobre el dataset flintglass/PrismSQL-Hard-Corpus, orientado a consultas SQL dificiles. La senal de recompensa se basa presumiblemente en la ejecucion correcta de las consultas generadas, lo que penaliza errores sintacticos y resultados incorrectos. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del corpus. La model card menciona la presencia de un proyector multimodal (mmproj), lo que sugiere capacidades de vision en el modelo base, aunque no se detalla su alcance.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural, con especial atencion a dialectos SQLite.
- Razonamiento multi-paso orientado a la descomposicion de preguntas complejas en subconsultas.
- Aprendizaje por refuerzo con verificacion ejecutable (RLVR) que prioriza la correccion funcional del SQL generado.
- Soporte de conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints y runners que consumen GGUF (llama.cpp, Ollama, entre otros).
- Capacidades multimodales potenciales derivadas del proyector mmproj incluido, aunque no documentadas en detalle.
- Modelo entrenado principalmente en ingles; no se declaran capacidades multilingues adicionales.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Generacion de consultas SQL en asistentes de analitica: el modelo traduce preguntas de negocio en castellano o ingles a SQL ejecutable sobre SQLite, lo que permite integrarlo en herramientas de BI conversacional donde el usuario no conoce el esquema.
- Automatizacion de informes sobre bases de datos SQLite: dado un esquema y una pregunta, el modelo produce la consulta y el pipeline la ejecuta, reduciendo el tiempo de elaboracion de informes recurrentes.
- Copiloto para desarrolladores de backend: integrado en el IDE o en un chat, sugiere consultas SQL para operaciones CRUD y agregaciones complejas, con la ventaja de que el modelo ha sido entrenado para producir SQL correcto en lugar de texto generico.
- Validacion y correccion de SQL existente: el modelo puede reescribir consultas erroneas o ineficientes a partir de su descripcion en lenguaje natural, util en tareas de mantenimiento de codigo legacy.
- Generacion de datos de prueba y consultas de ejemplo: en entornos de formacion o documentacion, el modelo produce consultas representativas sobre un esquema dado sin necesidad de escribir SQL manualmente.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_S y Q4_K_M (20-22 GB), puede ejecutarse en una unica GPU de consumo de 24 GB o en configuraciones con CPU y RAM abundante, algo inviable para un 35B denso.
- Ensenanza de SQL: el modelo puede explicar y generar consultas a partir de enunciados, sirviendo como apoyo en plataformas educativas, aunque requiere supervision por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de rendimiento (por ejemplo, ejecucion exacta en Spider o BIRD) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14 GB en Q2_K, 20-22 GB en Q4_K_S/Q4_K_M, 25-30 GB en Q5/Q6 y 38 GB en Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4; A100 40 GB o H100 para Q6/Q8 y contextos largos; multiples GPU para Q8 con contexto extendido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones Q4_K_S o Q4_K_M, y en GPUs de 16 GB con Q2_K o Q3_K_S a costa de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Al tener solo unos 3.000 millones de parametros activos, el throughput deberia ser notablemente superior al de un modelo denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PrismSQL-35B-A3B-v2 (este) | 35,5B totales / ~3B activos | no disponible | Text-to-SQL (SQLite) | Apache 2.0 | GGUF, safetensors |
| Qwen3-30B-A3B | 30B totales / ~3B activos | no disponible | Generico | Apache 2.0 | safetensors, GGUF |
| SQLCoder-7B / SQLCoder-15B | 7B / 15B densos | no disponible | Text-to-SQL | no disponible | safetensors, GGUF |
| CodeLlama-34B | 34B densos | no disponible | Codigo y SQL | Llama 2 | safetensors, GGUF |

La comparacion con SQLCoder y CodeLlama es orientativa: no se dispone de resultados de benchmarks que permitan establecer una jerarquia de rendimiento entre ellos y PrismSQL. La principal ventaja diferencial de PrismSQL frente a alternativas densas de tamano similar es su eficiencia de inferencia gracias a la arquitectura MoE, y frente a modelos genericos, su especializacion en SQL verificable.

## Limitaciones y advertencias

- El modelo esta entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Riesgo de alucinacion: puede generar columnas, tablas o funciones que no existen en el esquema proporcionado; se recomienda validar la ejecucion antes de usar el SQL en produccion.
- No se dispone de informacion sobre sesgos especificos, pero al derivar de Qwen3 puede heredar sesgos de los datos de preentrenamiento.
- La longitud de contexto no esta publicada, lo que impide planificar su uso con esquemas de base de datos muy extensos.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la precision del SQL generado; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base y del corpus de entrenamiento.
- No se documenta soporte de tool calling, por lo que la integracion con agentes que requieran function calling debe implementarse externamente.
- El modelo esta especializado en SQLite; su rendimiento en otros dialectos (PostgreSQL, MySQL, T-SQL) no esta verificado.

## Enlaces

- Repositorio Hugging Face (version GGUF): https://huggingface.co/mradermacher/PrismSQL-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#PrismSQL-35B-A3B-v2-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
