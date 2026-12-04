# flintglass/PrismSQL-8B-GGUF

## Resumen

PrismSQL-8B es un modelo especializado en text-to-SQL desarrollado por flintglass, construido sobre Qwen3-8B (licencia Apache-2.0) y afinado especificamente para generar consultas SQLite validas a partir de esquemas y preguntas en lenguaje natural. El repositorio que nos ocupa contiene las cuantizaciones GGUF verificadas para su uso con llama.cpp y Ollama, lo que permite desplegar el modelo en hardware de consumo. El modelo base cuenta con 8.190.735.360 parametros y se distribuye bajo licencia Apache-2.0.

La relevancia de esta publicacion radica en su especializacion: el autor lo presenta como el modelo numero uno en su ranking interno Live-SQLite Text-to-SQL, con un 82,40% de ejecucion global (Overall Exec), un 74,07% en SQL complejo y un 65,67% en la metrica macro. Frente a modelos generalistas, un afinado especifico para SQLite reduce la tasa de consultas sintacticamente invalidas o semanticamente incorrectas en pipelines de generacion automatica de SQL.

El paquete GGUF incluye cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0) que cubren desde GPUs de 6-8 GB hasta estaciones de trabajo, manteniendo el formato de chat con etiquetas im_start/im_end y soporte de etiquetas think heredado de la familia Qwen3. El modelo esta orientado exclusivamente al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~5,0 GB), Q5_K_M (~5,8 GB), Q6_K (~6,7 GB), Q8_0 (~8,7 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); safetensors en el modelo base |
| Tamano del repositorio | 26,3 GB |
| Modelo base | flintglass/PrismSQL-8B (sobre Qwen/Qwen3-8B) |
| Descargas | 29 |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.200 millones de parametros. Sobre esa base, flintglass ha realizado un afinado especifico para la tarea text-to-SQL en SQLite, orientado a que el modelo emita una unica consulta SQL valida dado un esquema DDL y una pregunta en lenguaje natural. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion se remite al repositorio del modelo base.

El formato de prompt documentado emplea las etiquetas de chat de Qwen (im_start/im_end) con un mensaje de sistema que instruye al modelo a actuar como motor text-to-SQL y a devolver solo una consulta SQLite. El ejemplo de quickstart usa temperatura 0 y modo single-turn, lo que sugiere que el modelo esta pensado para generacion determinista de una sola respuesta. Se conservan las etiquetas think de Qwen3, aunque en el ejemplo aparecen vacias, lo que indica que el modo de razonamiento no es necesario para la tarea. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de consultas SQLite a partir de esquemas DDL y preguntas en lenguaje natural.
- Manejo de SQL complejo (joins, agregaciones, subconsultas), segun la metrica Complex SQL reportada por el autor.
- Generacion determinista en modo single-turn con temperatura 0, adecuada para pipelines automatizados.
- Formato de chat compatible con llama.cpp y Ollama mediante las etiquetas im_start/im_end.
- Soporte de etiquetas think heredado de Qwen3 (modo de razonamiento opcional).
- Capacidades multilingues limitadas al ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite: el modelo traduce preguntas de negocio en lenguaje natural a SQL ejecutable contra un esquema dado, con salida determinista que reduce la variabilidad en produccion.
- Generacion automatica de informes: integrado en un pipeline que recibe el DDL de una base SQLite y una pregunta analitica, devuelve la consulta y el sistema la ejecuta para producir el informe.
- Herramienta de BI embebida: al caber en GPUs de consumo con Q4_K_M (~5,0 GB), permite desplegar un motor text-to-SQL local en aplicaciones de escritorio o entornos sin conectividad.
- Prototipado de interfaces de consulta: util para validar rapidamente un esquema y generar consultas de ejemplo durante el desarrollo de una aplicacion.
- Automatizacion de tareas de exploracion de datos: el modelo puede generar consultas de agregacion y filtrado sobre tablas SQLite para tareas de analisis recurrentes.
- Educacion y formacion en SQL: sirve como generador de referencia de consultas correctas sobre esquemas didacticos, con la salvedad de que debe validarse la salida.
- Integracion en asistentes de codigo: como componente especializado que recibe contexto de esquema y devuelve SQL, dentro de un flujo mayor gestionado por otro modelo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del ranking interno del autor (Live-SQLite Text-to-SQL). No se aportan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Resultado |
|---|---|
| Overall Exec | 82,40% |
| Complex SQL | 74,07% (+5,22 pts) |
| Macro | 65,67% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,0 GB con Q4_K_M, ~5,8 GB con Q5_K_M, ~6,7 GB con Q6_K y ~8,7 GB con Q8_0 (mas overhead de contexto).
- GPU recomendadas: el autor indica 6-8 GB de GPU para Q4_K_M, 8 GB de GPU para Q5_K_M y estacion de trabajo/servidor para Q8_0. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con Q4_K_M en GPUs de 6-8 GB y en Apple Silicon de 8 GB; Q5_K_M en portatiles de 16 GB.
- Opciones de despliegue: llama.cpp (llama-cli con descarga directa desde Hugging Face) y Ollama; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de la misma categoria (text-to-SQL especializado sobre modelos de ~8B).

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| PrismSQL-8B (GGUF) | 8,19B | no disponible | Apache-2.0 | GGUF | Text-to-SQL SQLite |
| Qwen3-8B (base) | ~8,2B | no disponible | Apache-2.0 | safetensors, GGUF | Generalista |
| Alternativas text-to-SQL de ~7-8B | no disponible | no disponible | no disponible | no disponible | Text-to-SQL |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en SQLite: las consultas generadas pueden no ser portables a otros dialectos SQL (PostgreSQL, MySQL, etc.) sin adaptacion.
- Solo ingles: el modelo no esta entrenado para preguntas en castellano ni otros idiomas.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes si el esquema no se proporciona de forma completa y explicita.
- Los benchmarks son del ranking interno del autor (Live-SQLite); no se aportan resultados de benchmarks independientes ni estandar.
- Volumen de adopcion muy bajo (29 descargas, 0 likes) y publicacion reciente: menor validacion por parte de la comunidad.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion para esquemas muy grandes.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene validar la procedencia del dataset de afinado, no detallada en la model card.
- En produccion, la salida debe validarse y ejecutarse en un entorno controlado (permisos de solo lectura, limites de tiempo) para evitar consultas costosas o destructivas.
- El modo determinista (temperatura 0, single-turn) es el documentado; otros modos de uso no estan verificados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-8B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-8B
- Modelo origen (Qwen3-8B): https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
