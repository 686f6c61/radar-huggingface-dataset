# flintglass/PrismSQL-9B-v2-GGUF

## Resumen

PrismSQL-9B-v2 es un modelo especializado en text-to-SQL desarrollado por Flintglass Labs, afinado a partir de una base de la familia Qwen 3.5. Su proposito es traducir preguntas en lenguaje natural a consultas SQL correctas y ejecutables, con enfasis en SQLite y en consultas de complejidad alta. El modelo base declara un rendimiento del 82,70 % global en una evaluacion live contra SQLite y un 76,25 % en consultas complejas (etiqueta "Complex Hard"), lo que representa una mejora de 7,40 puntos frente a su base.

Esta ficha corresponde a la distribucion GGUF del modelo, es decir, las cuantizaciones verificadas para llama.cpp, Ollama y LM Studio, generadas a partir de los pesos BF16 fusionados. El repositorio incluye cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0) con tamanos que van de aproximadamente 5,6 GB a 9,8 GB, lo que permite desplegar el modelo en GPUs de consumo.

El modelo cuenta con 8.953.803.264 parametros totales (aproximadamente 9B) y esta publicado bajo licencia Apache-2.0, lo que facilita su uso comercial. Su enfoque es marcadamente especializado: no es un modelo generalista, sino una herramienta de traduccion lenguaje natural a SQL orientada a entornos de bases de datos SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, segun los tags del autor); detalles de atencion no disponibles |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de llama-server con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones de los pesos BF16 fusionados del modelo base) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino especializado en text-to-SQL sobre una base de la familia Qwen 3.5, con 8.953.803.264 parametros. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones arquitectonicas propias mas alla de la herencia de la base Qwen 3.5.

Las cuantizaciones GGUF se generaron con la herramienta upstream de llama.cpp a partir de los pesos BF16 fusionados y, segun el autor, fueron verificadas en vivo mediante `llama-cli`. El autor menciona una evaluacion contra SQLite en vivo y un conjunto de evaluacion out-of-distribution denominado PrismSQL-Hard, aunque no se documenta la metodologia completa de entrenamiento ni de evaluacion.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural (text-to-SQL), con foco en SQLite.
- Resolucion de consultas de complejidad alta (categoria "Complex Hard" en la evaluacion del autor).
- Razonamiento sobre esquemas de bases de datos y traduccion de preguntas a sentencias ejecutables.
- Conversacion multi-turno (el tag `conversational` figura en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Despliegue via llama.cpp, Ollama y LM Studio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de consultas para bases de datos SQLite: el modelo traduce preguntas de usuarios a SQL ejecutable sobre un esquema dado, aprovechando su especializacion y su ventana de 16.384 tokens para incluir esquemas extensos en el contexto.
- Generacion de SQL en herramientas de analitica interna: integrado en un panel donde el usuario escribe en lenguaje natural y el modelo produce la consulta que luego se valida y ejecuta.
- Automatizacion de informes sobre SQLite: convertir peticiones recurrentes ("ventas por region del ultimo trimestre") en consultas parametrizadas que alimentan pipelines de reporting.
- Soporte a desarrolladores en entornos de pruebas: generar consultas de ejemplo y datos de prueba sobre esquemas SQLite durante el desarrollo de aplicaciones.
- Capa de traduccion en agentes de datos: usar el modelo como componente que convierte intenciones en SQL dentro de un flujo mayor de orquestacion, dado su enfoque especializado.
- Despliegue en local con hardware de consumo: al caber en 8 GB de VRAM en Q4_K_M, permite ejecutar un especialista text-to-SQL en estaciones de trabajo sin GPU de datacenter.
- Evaluacion de esquemas y consultas complejas: su rendimiento declarado en consultas "Complex Hard" lo hace adecuado para tareas de analitica con joins y agregaciones multiples.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y se refieren al modelo base PrismSQL-9B-v2:

| Benchmark | Resultado | Comparacion |
|---|---|---|
| Evaluacion live SQLite (global) | 82,70 % | No disponible frente a otros modelos |
| Complex Hard SQL | 76,25 % | +7,40 pts frente al modelo base |
| PrismSQL-Hard (OOD) | 77,68 % | +3,06 pts frente al modelo base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores proceden del autor y no se detalla la metodologia de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q4_K_M (~5,6 GB): 8 GB de GPU u 8-16 GB de RAM (recomendado por el autor).
  - Q5_K_M (~6,6 GB): 8-12 GB de GPU o 16 GB de RAM.
  - Q6_K (~7,6 GB): 12 GB de GPU o 16 GB de RAM.
  - Q8_0 (~9,8 GB): 16 GB de GPU o 16-24 GB de RAM (casi BF16).
- GPU recomendadas: no se enumeran modelos concretos; por VRAM, encajan GPUs de consumo de 8-16 GB (por ejemplo, gama RTX xx70/xx80 con 8-16 GB) y GPUs profesionales de mayor memoria.
- Cabe en GPU de consumo: si, en Q4_K_M desde 8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/...`), LM Studio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el propio modelo base y con alternativas genericas de la misma familia, pero sin cifras verificables:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| PrismSQL-9B-v2 (GGUF) | ~9B | 16.384 | Text-to-SQL especializado | Apache-2.0 | GGUF |
| PrismSQL-9B-v2 (base) | ~9B | No disponible | Text-to-SQL especializado | Apache-2.0 | BF16/safetensors |
| Modelos genericos Qwen 3.5 de tamano similar | No disponible | No disponible | Proposito general | No disponible | No disponible |

No se conocen modelos comparables con datos de benchmark publicados en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta orientado a text-to-SQL sobre SQLite; su rendimiento en otras tareas o dialectos SQL (PostgreSQL, MySQL) no esta documentado.
- Idioma: solo se declara soporte de ingles, lo que limita su uso con peticiones en castellano u otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: al generar SQL, existe riesgo de producir consultas sintacticamente validas pero semanticamente incorrectas; se recomienda validacion y ejecucion controlada en produccion.
- Datos de benchmark autoinformados: las cifras de rendimiento provienen del autor y no se detalla la metodologia, por lo que deben tomarse con cautela.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen 3.5 del que deriva.
- Contexto limitado a 16.384 tokens: esquemas de bases de datos muy grandes pueden no caber completos en el contexto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B-v2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/flintglass/PrismSQL-9B-v2
- llama.cpp (herramienta de conversion e inferencia): no se proporciona enlace en la informacion disponible
- Ollama: no se proporciona enlace en la informacion disponible
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada
