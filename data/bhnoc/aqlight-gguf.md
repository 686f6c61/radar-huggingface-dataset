# bhnoc/AQLight-GGUF

## Resumen

AQLight es un modelo de lenguaje especializado en text-to-SQL desarrollado por el usuario bhnoc, orientado especificamente a la generacion de consultas SQL para motores analiticos como Trino, Presto y AWS Athena. La version aqui documentada, AQLight-GGUF, es una cuantizacion en formato GGUF con cuantizacion q4_k_m del modelo base bhnoc/AQLight, pensada para su despliegue local mediante llama.cpp u Ollama. El modelo cuenta con aproximadamente 7.615 millones de parametros (7,6B) y esta disenado para ejecutarse en entornos de produccion con requisitos de hardware modestos.

El modelo resuelve un problema muy concreto: traducir preguntas en lenguaje natural a consultas SQL correctas sobre esquemas de datos analiticos, un caso de uso frecuente en plataformas de datos y equipos de business intelligence. Su enfoque esta en el dialecto SQL de Trino/Presto/Athena, lo que lo diferencia de modelos genericos de text-to-SQL que suelen centrarse en PostgreSQL o MySQL. La model card insiste en que el prompt de esquema es obligatorio, lo que indica que el modelo depende fuertemente del contexto de esquema para generar consultas validas.

La relevancia actual del modelo radica en su empaquetado GGUF listo para produccion (el autor afirma que es el archivo exacto servido en produccion, con hash SHA256 verificado) y su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. No obstante, se trata de un modelo con muy poca traccion publica (0 descargas, 0 likes en el momento de la consulta) y cuya documentacion es escasa fuera de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base bhnoc/AQLight; presumiblemente transformer, sin confirmar) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor oficial; la model card recomienda `-c` de 12k o mas y menciona 16384 y 32768 con `--parallel` |
| Tipos de cuantizacion | q4_k_m (GGUF); el repositorio incluye el archivo q4_k_m de 4,4 GB |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base bhnoc/AQLight en la informacion proporcionada. El dato de parametros totales (7.615.616.512) procede de los safetensors del modelo base y es consistente con un transformer denso de aproximadamente 7,6B parametros, pero no se confirma la familia arquitectonica ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco se detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que el modelo esta especializado en text-to-SQL para Trino/Presto/Athena y que requiere un prompt de esquema obligatorio, lo que sugiere un entrenamiento orientado a instrucciones con contexto de esquema. El resto de datos de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de consultas SQL para el dialecto de Trino, Presto y AWS Athena a partir de preguntas en lenguaje natural.
- Text-to-SQL condicionado por esquema: el modelo espera recibir el esquema de las tablas en el mensaje de sistema para generar consultas correctas.
- Conversacion multi-turno (tag `conversational`), aunque el caso principal es la generacion de una consulta a partir de una pregunta.
- Generacion de texto general segun el pipeline `text-generation`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (`language: [en]`).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente de consultas para analistas de datos: el modelo traduce preguntas como "Top 10 source IPs by total bytes sent today" a SQL valido para Trino o Athena, integrado en una interfaz de chat interna para equipos de BI que no dominan SQL.
- Generacion de consultas en pipelines de observabilidad y seguridad: dado un esquema de logs o de trafico de red, el modelo produce consultas de agregacion (top IPs, volumen por hora) que se ejecutan contra Athena sin intervencion manual.
- Aceleracion de la exploracion de data lakes: los ingenieros de datos pueden describir en lenguaje natural lo que quieren consultar sobre tablas de Glue/Athena y obtener SQL listo para revisar, reduciendo el tiempo de iteracion.
- Prototipado de dashboards: generacion automatica de consultas subyacentes a visualizaciones en herramientas de BI, usando el esquema como contexto fijo en el prompt de sistema.
- Formacion y onboarding de nuevos analistas: el modelo sirve como ejemplo interactivo de como se escriben consultas en el dialecto Presto/Trino, mostrando la sintaxis correcta para funciones de agregacion y filtros.
- Automatizacion de informes periodicos: dado un conjunto de preguntas recurrentes y un esquema estable, el modelo genera las consultas de los informes diarios o semanales que luego se ejecutan de forma programada.
- Despliegue local y air-gapped: al ser un GGUF de 4,4 GB con licencia Apache 2.0, puede ejecutarse en una maquina sin GPU dedicada o con GPU de consumo dentro de redes aisladas, algo relevante para entornos con datos sensibles que no pueden enviarse a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo q4_k_m ocupa 4,4 GB; con contexto de 16k tokens se recomienda reservar al menos 6-8 GB de VRAM para pesos y cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias para este tamano, pero funcionarian con `-ngl 99`.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`), Ollama (via Modelfile incluido en el repositorio), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card recomienda `temperature` 0 y un contexto de al menos 12k tokens porque el prompt de sistema ocupa aproximadamente 8,2k tokens, lo que incrementa el coste de prefill en cada peticion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables suficientes en la informacion proporcionada para establecer una comparativa rigurosa con modelos de text-to-SQL de tamano similar (por ejemplo, variantes especializadas de CodeLlama o modelos SQL-tuned de 7B). La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| AQLight-GGUF (q4_k_m) | 7,6B | no disponible (recomendado >=12k) | Apache 2.0 | GGUF | Text-to-SQL Trino/Presto/Athena |
| Alternativas de text-to-SQL de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El prompt de esquema es obligatorio: sin el esquema completo en el mensaje de sistema, el modelo no genera consultas fiables. La model card lo marca explicitamente como requisito.
- El prompt de sistema ocupa aproximadamente 8,2k tokens, lo que consume una parte importante de la ventana de contexto en cada peticion y encarece el prefill.
- Idioma limitado al ingles: las preguntas en castellano u otros idiomas no estan soportadas oficialmente.
- Especializacion estrecha: el modelo esta entrenado para el dialecto Trino/Presto/Athena; su uso con otros motores (PostgreSQL, MySQL, BigQuery) puede producir SQL invalido.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar tablas, columnas o funciones que no existen en el esquema; es imprescindible validar las consultas generadas antes de ejecutarlas en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no exime de la responsabilidad sobre las consultas generadas.
- Traccion y mantenimiento: el repositorio tiene 0 descargas y 0 likes, y la documentacion publica es minima; no hay evidencia de comunidad ni de actualizaciones futuras.
- Fecha de creacion del repositorio: 2026-12-09, lo que debe tenerse en cuenta para evaluar la vigencia del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bhnoc/AQLight-GGUF
- Modelo base: https://huggingface.co/bhnoc/AQLight
- Paper, blog o demo: no disponible en la informacion proporcionada.
