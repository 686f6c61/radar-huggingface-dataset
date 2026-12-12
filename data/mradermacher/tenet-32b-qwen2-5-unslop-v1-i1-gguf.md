# mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF es la distribucion en formato GGUF, con cuantizacion de tipo imatrix (i1), del modelo Tenet-32B-Qwen2.5-Unslop-v1, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo denso de aproximadamente 32.760 millones de parametros construido sobre la base de Qwen2.5, orientado a tareas agenticas, uso de herramientas (tool use), generacion de codigo y conversacion, segun las etiquetas declaradas por el autor. Esta version concreta existe para facilitar la inferencia local en hardware de consumo mediante llama.cpp y derivados.

El modelo incorpora en su nombre la etiqueta "Unslop", asociada en la model card a un dataset propio de evaluacion y contraste (Tenet-Unslop-Arena-Bench) y a un proceso de ajuste con GRPO (Group Relative Policy Optimization) sobre datos de tipo agentico y SQL. El repositorio declara compatibilidad con vLLM, fp8 y OpenRouter, y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el repositorio original en safetensors no esta acompanado de una model card detallada en la informacion disponible, de modo que gran parte de las especificaciones tecnicas (longitud de contexto, composicion del dataset, resultados de benchmarks) no pueden confirmarse y se marcan como no disponibles. Lo que si es verificable es el numero exacto de parametros, la licencia, los idiomas declarados y el catalogo completo de cuantizaciones ofrecidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5; detalles no disponibles) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; incluye fichero imatrix |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer densa heredada de la familia Qwen2.5, con 32.763.876.352 parametros totales segun los pesos en safetensors del repositorio original. La informacion disponible no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si se introdujeron modificaciones estructurales respecto a Qwen2.5. No se especifica la longitud de contexto nativa ni si se aplico extension de contexto.

En cuanto al entrenamiento, la model card cita tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, y la etiqueta "grpo" sugiere un ajuste con aprendizaje por refuerzo mediante Group Relative Policy Optimization, probablemente orientado a tareas de agente y generacion de SQL sobre incidentes. No se indica el volumen de tokens de preentrenamiento, la composicion del corpus, ni si hubo fases de SFT, DPO o RLHF adicionales. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal. Cualquier afirmacion sobre estos puntos excederia lo verificable en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento orientado a tareas agenticas (etiqueta "agentic") y ejecucion de flujos de varios pasos.
- Uso de herramientas y function calling (etiquetas "tool-use" y "agentic").
- Generacion de codigo (etiqueta "coding").
- Generacion y razonamiento sobre SQL en escenarios de incidentes, a partir del dataset Tenet-Incident-SQL-RLVR.
- Soporte multilingue declarado para ingles, chino y ruso.
- Compatibilidad con vLLM, fp8 y OpenRouter segun las etiquetas del repositorio.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de automatizacion de incidencias con SQL: el modelo puede recibir un informe de incidente, formular consultas SQL de diagnostico y proponer acciones correctivas, apoyandose en el dataset Tenet-Incident-SQL-RLVR con el que fue ajustado.
- Asistente de operaciones con tool calling: integrado en un orquestador de agentes, puede invocar APIs internas (consulta de estado, reinicio de servicios, apertura de tickets) mediante function calling y encadenar varios pasos hasta resolver la tarea.
- Generacion de codigo en pipelines de CI/CD: puede revisar diffs, sugerir parches y generar pruebas unitarias, con la ventaja de poder desplegarse en local con llama.cpp para no enviar codigo propietario a servicios externos.
- Atencion al cliente multilingue: al cubrir ingles, chino y ruso, resulta adecuado para mesas de ayuda que atienden a usuarios en esos idiomas, aunque la ausencia de espanol en la lista declarada limita su uso directo en mercados hispanohablantes.
- Despliegue en entornos con requisitos de soberania del dato: al ser Apache 2.0 y poder ejecutarse en GGUF sobre hardware propio, encaja en organizaciones que no pueden usar APIs en la nube por motivos regulatorios.
- Prototipado rapido en estaciones de trabajo: las cuantizaciones i1-Q4_K_M (20,0 GB) e i1-IQ4_XS (17,8 GB) permiten probar el modelo en una unica GPU de consumo de 24 GB, agilizando la evaluacion antes de decidir un despliegue mayor.
- Evaluacion comparativa interna: el fichero imatrix incluido permite generar cuantizaciones propias adaptadas a un dominio concreto, util para equipos que quieran optimizar calidad por bit en su carga de trabajo especifica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Las cuantizaciones mas pequenas (i1-IQ1_S, 7,4 GB) caben en GPUs de 8-12 GB con contexto reducido; las intermedias (i1-IQ3_M, 14,9 GB; i1-IQ4_XS, 17,8 GB) requieren 16-24 GB; las de mayor calidad (i1-Q5_K_M, 23,4 GB; i1-Q6_K, 27,0 GB) requieren 24-32 GB.
- GPU recomendadas: para produccion con contexto largo, A100 40/80 GB o H100; para inferencia local, RTX 4090 (24 GB) con i1-Q4_K_M o i1-IQ4_XS, y RTX 3090 (24 GB) en las mismas condiciones.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones de 2-3 bits, en GPUs de 12-16 GB como RTX 4070 Ti Super o RTX 4080, asumiendo perdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF para las cuantizaciones; vLLM para el modelo base en safetensors o en fp8, segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF | 32,76 B | no disponible | Apache 2.0 | GGUF (i1) | Foco agentico, SQL y tool use; idiomas en, zh, ru |
| Qwen2.5-32B-Instruct | 32,5 B (aprox.) | 128 K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base de referencia; contexto y benchmarks ampliamente documentados |
| Qwen3-30B-A3B | 30,5 B totales, 3,3 B activos (MoE) | no disponible en la informacion | Apache 2.0 | safetensors, GGUF | Alternativa MoE con menor coste de inferencia por token; aparece en el catalogo de mradermacher |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30,5 B totales (MoE) | no disponible | Apache 2.0 | GGUF | Variante sin censura del anterior, tambien cuantizada por mradermacher |

La comparacion con Qwen2.5-32B-Instruct se basa en la relacion declarada del modelo base con la familia Qwen2.5; no se dispone de datos de rendimiento del modelo Tenet para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay resultados verificables de MMLU, HumanEval, GSM8K ni de evaluaciones agenticas, por lo que el rendimiento real es desconocido.
- Model card original incompleta en la informacion disponible: se desconoce la longitud de contexto, la composicion exacta del dataset y el proceso de alineacion, lo que dificulta estimar su comportamiento en produccion.
- Idiomas limitados a ingles, chino y ruso: no se declara soporte de espanol, por lo que la calidad en castellano no esta garantizada.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en consultas SQL o llamadas a herramientas con parametros inventados; se recomienda validacion determinista de las acciones del agente.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad; al derivar de Qwen2.5 y de un ajuste con GRPO sobre datos propios, los sesgos heredados no estan caracterizados.
- Cuantizaciones de muy baja precision: las variantes i1-IQ1_S (7,4 GB) e i1-IQ1_M (8,0 GB) degradan notablemente la calidad segun las propias notas del cuantizador; no son recomendables para produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones de los datasets de ajuste, que no se detallan.
- Fecha de creacion del repositorio en 2026 y ausencia de likes y de pipeline declarado: indicios de un modelo poco validado por la comunidad, por lo que se aconseja una evaluacion propia antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-32B-Qwen2.5-Unslop-v1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-32B-Qwen2.5-Unslop-v1-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI de referencia: https://doi.org/10.5281/zenodo.24845085
- Perfil del cuantizador en GitHub: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
