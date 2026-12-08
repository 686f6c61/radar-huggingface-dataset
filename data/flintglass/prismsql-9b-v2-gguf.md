# flintglass/PrismSQL-9B-v2-GGUF

## Resumen

PrismSQL-9B-v2 es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, optimizado para generar consultas SQLite a partir de lenguaje natural en entornos con bases de datos vivas. Con 8.953.803.264 parametros (aproximadamente 9B), se construye sobre una arquitectura de la familia Qwen 3.5 y se distribuye aqui en formato GGUF para inferencia local mediante llama.cpp, Ollama y LM Studio. El modelo resuelve el problema de traducir preguntas de usuario a SQL correcto y ejecutable, un cuello de botella habitual en pipelines de analitica conversacional y agentes de datos.

La relevancia de esta version radica en sus mejoras medibles frente al modelo base: un 82,70% de precision global y un 76,25% en consultas complejas (Hard), lo que supone +7,40 puntos respecto a la base. Ademas, alcanza un 77,68% (+3,06 puntos) en el conjunto fuera de distribucion PrismSQL-Hard, lo que indica una mejor generalizacion a esquemas y consultas no vistas durante el entrenamiento.

Esta publicacion concreta contiene exclusivamente cuantizaciones GGUF verificadas en vivo con llama-cli, pensadas para despliegue en hardware de consumo. El repositorio ocupa 29,1 GB e incluye cuatro variantes de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0) bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en herramientas de desarrollo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, segun tags del autor) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertidos desde pesos BF16 fusionados del modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura transformer decoder-only de la familia Qwen 3.5, con aproximadamente 9B parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es el proceso de publicacion de esta variante: todas las cuantizaciones GGUF se convirtieron desde los pesos BF16 fusionados del modelo base `flintglass/PrismSQL-9B-v2` usando la version upstream de llama.cpp, y cada una fue verificada en vivo mediante `llama-cli` antes de su publicacion.

La innovacion principal no reside en la arquitectura sino en la especializacion: el modelo esta afinado especificamente para text-to-SQL sobre SQLite, con evaluacion en un conjunto de consultas complejas (Hard) y en un conjunto fuera de distribucion (PrismSQL-Hard). Las mejoras reportadas frente al modelo base (+7,40 puntos en Hard y +3,06 en OOD) sugieren un ajuste fino orientado a generalizacion en esquemas y consultas no vistas.

## Capacidades

- Generacion de consultas SQLite a partir de lenguaje natural (text-to-SQL), incluyendo consultas complejas con joins, agregaciones y subconsultas.
- Razonamiento sobre esquemas de bases de datos SQLite en vivo.
- Generacion de texto conversacional (pipeline declarado como text-generation).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.

## Casos de uso

- Analitica conversacional sobre SQLite: un usuario formula preguntas en ingles sobre sus datos y el modelo genera la consulta SQL correspondiente, que se ejecuta contra la base de datos local. El contexto de 16.384 tokens permite incluir el esquema completo de tablas medianas en el prompt.
- Asistentes de datos embebidos en aplicaciones de escritorio: gracias a las cuantizaciones Q4_K_M (~5,6 GB) y Q5_K_M (~6,6 GB), el modelo puede ejecutarse en un portatil con 8-16 GB de RAM mediante Ollama o LM Studio, sin depender de la nube.
- Generacion de consultas en herramientas de BI internas: el modelo traduce preguntas de negocio a SQL listo para ejecutar en SQLite, reduciendo la dependencia de analistas para consultas ad hoc.
- Agentes de automatizacion de datos: integrado en un pipeline que recibe una pregunta, genera el SQL, lo ejecuta y devuelve el resultado, aprovechando el tag `endpoints_compatible` para desplegarlo como servicio HTTP con llama-server.
- Prototipado de interfaces de consulta para desarrolladores: equipos que construyen prototipos de aplicaciones con SQLite pueden usar el modelo para validar rapidamente la viabilidad de un asistente de consultas sin entrenar su propio modelo.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de descripciones en lenguaje natural, util para material didactico o para explicar como se traduce una pregunta a SQL.
- Evaluacion de esquemas y QA de bases de datos: generar consultas candidatas para comprobar la cobertura de indices o detectar consultas problematicas en un esquema SQLite.

## Benchmarks y rendimiento

| Benchmark | PrismSQL-9B-v2 | Modelo base | Diferencia |
|---|---:|---:|---:|
| Overall | 82,70% | no disponible | no disponible |
| Complex Hard SQL | 76,25% | no disponible | +7,40 pts |
| PrismSQL-Hard (OOD) | 77,68% | no disponible | +3,06 pts |

Los datos proceden de la model card del autor. No se han publicado en la informacion disponible los valores absolutos del modelo base ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que no se pueden presentar comparaciones adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q4_K_M (~5,6 GB): 8 GB de GPU u 8-16 GB de RAM (recomendada por el autor).
  - Q5_K_M (~6,6 GB): 8-12 GB de GPU o 16 GB de RAM.
  - Q6_K (~7,6 GB): 12 GB de GPU o 16 GB de RAM.
  - Q8_0 (~9,8 GB): 16 GB de GPU o 16-24 GB de RAM (proxima a BF16).
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en GPUs consumer con 8-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080) y en GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: si, en todas las cuantizaciones salvo Q8_0 en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/flintglass/PrismSQL-9B-v2-GGUF:Q4_K_M`) y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo del autor usa `-ngl 99` (todas las capas en GPU) y `-c 16384` de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. Como referencia de categoria, este modelo compite con especialistas text-to-SQL de tamano similar (entorno a 7-9B) y con modelos generalistas de la familia Qwen 3.5, pero no se han publicado resultados comparativos que permitan una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| PrismSQL-9B-v2 | ~9B | 16.384 | Apache-2.0 | GGUF |
| Alternativas text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; las preguntas en castellano u otros idiomas pueden degradar la calidad del SQL generado.
- Dominio restringido: esta especializado en SQLite; no se garantiza su correccion para otros dialectos SQL (PostgreSQL, MySQL, etc.).
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto o referenciar tablas y columnas inexistentes; se recomienda validar las consultas antes de ejecutarlas en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Contexto limitado a 16.384 tokens: esquemas de bases de datos muy grandes pueden no caber en el prompt.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y citar la autoría.
- Verificacion: las cuantizaciones fueron verificadas con llama-cli, pero no se documentan pruebas de robustez en produccion ni latencias medidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-9B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-9B-v2
- llama.cpp (upstream): no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
- LM Studio: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
