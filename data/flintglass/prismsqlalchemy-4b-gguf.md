# flintglass/PrismSQLAlchemy-4B-GGUF

## Resumen

PrismSQLAlchemy-4B-GGUF es la version cuantizada en formato GGUF del modelo flintglass/PrismSQLAlchemy-4B, un modelo de generacion de texto de aproximadamente 4.200 millones de parametros especializado en generacion de codigo Python con SQLAlchemy para desarrollo de backends. Lo publica el usuario flintglass bajo licencia Apache-2.0 y esta pensado para su uso con llama.cpp y Ollama, con una unica cuantizacion Q4_K_M de 2,55 GB.

El modelo se presenta como un ajuste fino del modelo base PrismSQLAlchemy-4B entrenado sobre el corpus flintglass/PrismSQLAlchemy-Hard-Corpus, con el objetivo de resolver tareas de generacion de codigo SQLAlchemy (modelos, consultas, migraciones y logica de backend). Segun la model card, alcanza un 78,80 % de Pass@1 en el benchmark "Both-DB SA2" (una mejora de 76,60 puntos respecto al modelo base) y un 97,60 % en "SA2 Clean".

Su relevancia radica en ofrecer una alternativa ligera y de licencia permisiva (Apache-2.0) para asistencia de codigo especializada en SQLAlchemy, desplegable en hardware de consumo mediante cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de texto tipo transformer, no confirmado en la informacion) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en el repositorio flintglass/PrismSQLAlchemy-4B |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, uso de atencion lineal o decodificacion especulativa) en la informacion proporcionada. El modelo tiene aproximadamente 4,2 mil millones de parametros y se distribuye como cuantizacion GGUF Q4_K_M de 2,55 GB.

El modelo base PrismSQLAlchemy-4B fue entrenado o ajustado sobre el dataset flintglass/PrismSQLAlchemy-Hard-Corpus, orientado a tareas de generacion de codigo SQLAlchemy. La model card reporta mejoras sustanciales frente al modelo base en el benchmark "Both-DB SA2" (78,80 % de Pass@1 frente a una mejora de 76,60 puntos), lo que sugiere un ajuste fino intensivo en el dominio. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y codigo Python especializado en SQLAlchemy (modelos ORM, consultas, relaciones, migraciones).
- Generacion de codigo para desarrollo de backends, segun los tags del repositorio (sqlalchemy, python, backend).
- Conversacion multi-turno (tag "conversational").
- Compatible con endpoints de inferencia (tag "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion.

## Casos de uso

- Asistencia en generacion de modelos ORM: el modelo puede generar clases SQLAlchemy (declarative models, relaciones, tipos de columna) a partir de descripciones en lenguaje natural, aprovechando su ajuste especifico sobre el corpus de SQLAlchemy.
- Generacion de consultas y migraciones: util para producir consultas SQLAlchemy complejas y scripts de migracion en proyectos Python, tarea en la que el modelo reporta un 78,80 % de Pass@1 en el benchmark Both-DB SA2.
- Autocompletado de codigo en IDE: al ser un modelo de 4,2 B cuantizado a Q4_K_M (2,55 GB), puede ejecutarse en local con llama.cpp u Ollama para asistencia de codigo en el editor sin depender de la nube.
- Integracion en pipelines de backend: el modelo puede generar y revisar fragmentos de codigo de acceso a datos en servicios Python, reduciendo el tiempo de escritura de capas de persistencia.
- Prototipado rapido de APIs con base de datos: generacion de esquemas y consultas SQLAlchemy para prototipos de aplicaciones web en Python.
- Formacion y documentacion tecnica: generacion de ejemplos de codigo SQLAlchemy para documentacion o tutoriales, dado su enfoque en el dominio.
- Evaluacion de modelos especializados: como referencia reproducible (licencia Apache-2.0 y corpus publico) para comparar tecnicas de ajuste fino en generacion de codigo de dominio especifico.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Both-DB SA2 Pass@1 | 78,80 % | Mejora de +76,60 puntos respecto al modelo base |
| SA2 Clean | 97,60 % | Segun la model card |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB para la cuantizacion Q4_K_M, mas overhead de contexto y runtime (del orden de 3-4 GB en la practica).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, etc.
- Cabe en consumer GPU: si, con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/flintglass/PrismSQLAlchemy-4B-GGUF:Q4_K_M`), y servidores compatibles con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrismSQLAlchemy-4B-GGUF | ~4,2 B | no disponible | Apache-2.0 | GGUF (Q4_K_M) | Especializado en SQLAlchemy |
| PrismSQLAlchemy-4B (base) | ~4,2 B | no disponible | Apache-2.0 | no disponible | Modelo base sin cuantizar |
| Otros modelos de codigo de ~4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: como modelo de generacion de codigo, puede producir APIs o metodos inexistentes de SQLAlchemy; conviene validar el codigo generado.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial con atribucion y avisos correspondientes.
- Caveats para produccion: solo se publica una cuantizacion (Q4_K_M), lo que puede introducir perdida de precision frente al modelo base; el modelo esta especializado en SQLAlchemy y su rendimiento fuera de ese dominio no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQLAlchemy-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQLAlchemy-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
