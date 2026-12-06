# flintglass/Gemma-4-31B-PrismSQL-GGUF

## Resumen

Gemma-4-31B-PrismSQL es un modelo especializado en text-to-SQL desarrollado por el usuario flintglass, afinado a partir de la familia Gemma 4 de Google. Resuelve el problema de traducir preguntas en lenguaje natural a consultas SQL ejecutables sobre esquemas relacionales, con especial enfasis en SQLite y cargas analiticas. El autor lo presenta como el nuevo referente open source en su categoria, con un 94,00 % en el conjunto out-of-distribution PrismSQL-Hard y un 83,60 % en el SQLite-1000 original.

Esta ficha cubre la variante GGUF publicada para inferencia local con llama.cpp y Ollama, que incluye dos cuantizaciones verificadas: Q4_K_M (18 GB) y Q5_K_M (21 GB). El modelo base en safetensors tiene 30.697.345.596 parametros (aproximadamente 31B) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en que ofrece un rendimiento de estado del arte en text-to-SQL con un tamano que cabe en una unica GPU de 24 GB en cuantizacion Q4_K_M, lo que lo hace viable para despliegues on-premise en entornos de analitica donde la privacidad del esquema y los datos es un requisito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles especificos no disponibles) |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su pertenencia a la familia Gemma 4, un transformer decoder-only. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset de afinado ni si se aplicaron tecnicas de RLHF o DPO. El modelo base flintglass/Gemma-4-31B-PrismSQL es un fine-tuning especializado en generacion de SQL, y esta publicacion es unicamente su conversion a formato GGUF para inferencia con llama.cpp, verificada con llama-cli segun el autor.

La innovacion principal es el enfoque de especializacion: en lugar de un modelo generalista, se ha optimizado para producir exclusivamente SQL valido dado un esquema y una pregunta, con evaluacion en seis categorias analiticas (segun la model card, "6-for-6 Analytical Sweep"). No se documentan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de SQL a partir de lenguaje natural y un esquema DDL proporcionado.
- Especializacion en dialecto SQLite y consultas analiticas (agregaciones, joins, subconsultas).
- Generacion de texto y razonamiento general heredados del modelo base Gemma 4.
- Formato conversacional (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de analitica self-service: el modelo traduce preguntas de negocio en SQL sobre un esquema SQLite, permitiendo a usuarios no tecnicos consultar datos sin escribir codigo.
- Integracion en herramientas BI: generar consultas para dashboards a partir de preguntas en lenguaje natural, con el modelo ejecutandose localmente en una GPU de 24 GB en Q4_K_M.
- Automatizacion de informes periodicos: dado un esquema fijo de ventas o finanzas, producir consultas de agregacion para informes recurrentes con temperatura 0 para determinismo.
- Entornos con requisitos de privacidad: al ejecutarse on-premise via llama.cpp u Ollama, el esquema y los datos no salen de la infraestructura del cliente.
- Prototipado de pipelines de datos: generar consultas de exploracion sobre nuevos datasets para acelerar el analisis inicial.
- Educacion y formacion en SQL: mostrar la traduccion de una pregunta a SQL como material didactico, dado el alto acierto en benchmarks analiticos.
- Evaluacion de calidad de esquemas: usar el modelo para detectar preguntas que no son respondibles con un esquema dado (limitacion a validar, no documentada).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| PrismSQL-Hard (OOD) | 94,00 % |
| SQLite-1000 original | 83,60 % |
| Media macro de 2 suites | 88,80 % |

El autor afirma que estos resultados lo sitúan como el numero 1 open source en text-to-SQL en el momento de publicacion. No se proporcionan comparaciones numericas con otros modelos en la informacion disponible, por lo que no se pueden verificar posiciones relativas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB para Q4_K_M y 21 GB para Q5_K_M, mas overhead de contexto KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) para Q4_K_M; para Q5_K_M se recomienda 24 GB o mas con margen.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con Q4_K_M; en Apple Silicon con 32 GB de memoria unificada segun el autor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable. Como referencia cualitativa, la categoria de text-to-SQL open source incluye modelos especializados de 7B a 70B, pero sin resultados publicados en esta ficha no se pueden contrastar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Especializado en SQLite; la calidad en otros dialectos (PostgreSQL, MySQL, BigQuery) no esta documentada y podria degradarse.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes si el esquema no se proporciona de forma completa y explicita en el prompt.
- La longitud de contexto no esta publicada, lo que impide garantizar el manejo de esquemas muy grandes.
- Los benchmarks son autodeclarados por el autor; no se han verificado de forma independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar los terminos del modelo base Gemma 4 de Google, ya que las condiciones de la familia Gemma pueden imponer restricciones adicionales.
- En produccion, validar siempre el SQL generado antes de ejecutarlo contra bases de datos reales (riesgo de consultas destructivas o costosas).

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL
