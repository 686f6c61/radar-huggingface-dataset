# acode26/sqlpilot-model

## Resumen

SQLPilot-model es un ajuste fino supervisado (SFT) del modelo SmolLM2-135M-Instruct de Hugging Face, publicado por el usuario acode26. Su propósito concreto es la generación de consultas SQLite a partir de preguntas en lenguaje natural y un esquema de base de datos proporcionado, una tarea conocida como text-to-SQL. El checkpoint corresponde al modelo que alimenta la demo pública del proyecto SQLPilot y se distribuye con licencia Apache 2.0.

Se trata de un modelo muy pequeno: 134.515.008 parametros (aproximadamente 135 millones), lo que lo situa en la categoria de modelos que caben holgadamente en cualquier GPU de consumo e incluso pueden ejecutarse en CPU. El repositorio ocupa 0,5 GB en formato safetensors y deriva de SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2.

Su relevancia es acotada pero clara: demuestra que un modelo de 135M puede especializarse en una tarea estructurada y limitada como text-to-SQL mediante SFT, con un coste de inferencia minimo. No obstante, no hay informacion publicada sobre el dataset de entrenamiento, los resultados de evaluacion ni los idiomas soportados, y el modelo cuenta con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion a GGUF no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 135M de parametros que parte de SmolLM2-135M-Instruct. Sobre esa base se aplico un ajuste fino supervisado (SFT) orientado a text-to-SQL, y el adaptador resultante se fusiono en los pesos del modelo base, dando lugar a un checkpoint unico listo para inferencia. No se especifica en la informacion disponible si hubo una fase posterior de DPO ni si se aplicaron tecnicas adicionales de alineacion; el nombre del repositorio de referencia (sqlpilot-sft-dpo) sugiere que el proyecto contempla SFT y DPO, pero no se confirma que este checkpoint concreto incluya ambas fases.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el esquema de prompts utilizado ni las hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La arquitectura subyacente de SmolLM2 es un transformer estandar con atencion causal, sin mecanismos hibridos conocidos.

## Capacidades

- Generacion de consultas SQLite a partir de preguntas en lenguaje natural y un esquema de base de datos.
- Generacion de texto conversacional, heredada del modelo base instruct.
- Especializacion en una tarea estructurada y acotada (text-to-SQL), lo que reduce la variabilidad de las salidas frente a un modelo generalista.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado de asistentes text-to-SQL: el modelo traduce preguntas de negocio a consultas SQLite, lo que permite validar rapidamente la viabilidad de un asistente de consulta sobre bases de datos pequenas antes de invertir en modelos mayores.
- Educacion y demostraciones: por su tamano de 135M, puede ejecutarse en portatiles y usarse en talleres o cursos para ilustrar como un SFT especializa un modelo pequeno en una tarea concreta.
- Generacion de SQL en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, es adecuado para dispositivos edge o entornos sin acelerador dedicado donde no es viable un modelo de 7B o superior.
- Automatizacion de consultas internas sobre SQLite: equipos que mantienen bases de datos SQLite (por ejemplo, aplicaciones de escritorio o prototipos) pueden integrar el modelo para que usuarios no tecnicos formulen preguntas en lenguaje natural.
- Generacion de borradores de consultas para revision humana: el modelo produce una primera version de la consulta que un analista revisa y corrige, reduciendo el tiempo de escritura manual en tareas repetitivas.
- Pipeline de evaluacion de text-to-SQL: sirve como linea base de referencia (baseline) para comparar tecnicas de SFT, DPO o prompting en la tarea de generacion de SQL, dado su bajo coste de ejecucion.
- Integracion en herramientas de desarrollo: puede incorporarse como componente de autocompletado o sugerencia de SQL en editores o notebooks que trabajen con SQLite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,54 GB solo para pesos; en fp16, unos 0,27 GB. Con overhead de activaciones y KV cache, el consumo real es de pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GTX 1650 pueden ejecutar el modelo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: al ser un checkpoint safetensors de arquitectura Llama/SmolLM2, es compatible con transformers, vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (la conversion no esta confirmada en la informacion disponible).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 135M, la latencia esperada es muy baja en GPU y moderada en CPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQLPilot-model | 135M | no disponible | text-to-SQL (SFT) | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135M | no disponible | proposito general (instruct) | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible | proposito general (instruct) | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 7B) | 7B+ | variable | text-to-SQL | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no es posible porque no se han publicado benchmarks del SQLPilot-model. Frente a SmolLM2-135M-Instruct, la diferencia principal es la especializacion en SQL; frente a modelos text-to-SQL de 7B o superiores, la ventaja es el coste de inferencia y la desventaja esperable es la precision en esquemas complejos, si bien esto no se ha medido en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: no hay benchmarks, lo que impide conocer su precision real en text-to-SQL.
- Modelo de 135M: la capacidad de razonamiento y de manejar esquemas de base de datos grandes o consultas complejas es estructuralmente limitada.
- Sesgos conocidos: no documentados, pero al derivar de un modelo entrenado con datos web, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: alto en tareas de generacion de SQL, pudiendo inventar tablas, columnas o funciones que no existen en el esquema proporcionado.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados ni longitud de contexto; el uso en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Madurez del proyecto: cero descargas y cero likes, repositorio creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de mantenimiento.
- Ejecucion de SQL: la model card remite al repositorio del proyecto para el codigo de ejecucion en modo solo lectura; el modelo por si solo no garantiza consultas seguras, por lo que cualquier ejecucion en produccion debe validarse y limitarse a permisos de lectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acode26/sqlpilot-model
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio del proyecto SQLPilot: https://github.com/AbhayShagoti/sqlpilot-sft-dpo
