# asifsyed67/qwen3-0.6b-text2sql

## Resumen

`asifsyed67/qwen3-0.6b-text2sql` es un ajuste fino (fine-tuning) mediante LoRA del modelo Qwen/Qwen3-0.6B, orientado a la generacion de consultas SQL a partir de un esquema de tabla y una pregunta en lenguaje natural. Lo desarrolla el usuario asifsyed67 y se publica en Hugging Face bajo licencia Apache 2.0. El problema que resuelve es la traduccion text-to-SQL en entornos donde se requiere un modelo pequeno, desplegable en hardware modesto, con una tasa de acierto muy superior a la del modelo base en esta tarea concreta.

El ajuste se realizo sobre el dataset b-mc2/sql-create-context, con 10.000 ejemplos y una unica epoca. Tras el entrenamiento, los adaptadores LoRA se fusionaron en los pesos base, de modo que el repositorio contiene un modelo estandar de transformers listo para inferencia. El autor reporta un exact match del 83,5% frente al 37,5% del Qwen3-0.6B original sobre 200 preguntas reservadas del mismo dataset.

Su relevancia actual radica en que demuestra que un modelo de menos de mil millones de parametros puede especializarse de forma muy eficaz en una tarea acotada con un coste de entrenamiento bajo, ofreciendo una alternativa ligera a modelos de mayor tamano para generacion de SQL en pipelines internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajustado con LoRA y fusionado en los pesos base |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3-0.6B; el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. Sobre el se aplico un ajuste fino con LoRA de rango 16 en todas las capas lineales, entrenando durante 1 epoca sobre 10.000 ejemplos del dataset b-mc2/sql-create-context, con tamano de lote 8 y tasa de aprendizaje 2e-4. Posteriormente, los adaptadores LoRA se fusionaron en los pesos base, por lo que el repositorio resultante es un checkpoint estandar de transformers sin necesidad de cargar adaptadores por separado.

La tarea de entrenamiento consiste en, dado un esquema de tabla en SQL (sentencia CREATE TABLE) y una pregunta en ingles, producir unicamente la consulta SQL correspondiente. El prompt de sistema recomendado por el autor indica al modelo que responda solo con la consulta SQL. No se menciona el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Generacion de consultas SQL a partir de esquemas de tabla y preguntas en lenguaje natural.
- Conversacional: soporta el formato de chat de Qwen3 mediante `apply_chat_template`.
- Ajuste especifico para text-to-SQL, con un exact match reportado del 83,5% en la evaluacion del autor.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso mas alla de lo heredado del modelo base.
- El autor recomienda desactivar el modo de pensamiento (`enable_thinking=False`) para evitar que la respuesta comience con un bloque think vacio.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo recibe el esquema de una o varias tablas y la pregunta del usuario en ingles y devuelve la consulta SQL, integrándose en un backend que la ejecuta y formatea el resultado.
- Generacion de SQL en herramientas de analitica self-service: permite que usuarios no tecnicos formulen preguntas en lenguaje natural sobre un almacen de datos y obtengan la consulta equivalente, reduciendo la dependencia del equipo de datos.
- Automatizacion de tareas de ETL y reporting: el modelo puede generar consultas recurrentes a partir de plantillas de esquema fijas, lo que resulta adecuado por su bajo coste de inferencia y su capacidad de ejecutarse en CPU o GPU modesta.
- Prototipado rapido de interfaces text-to-SQL: al ser un modelo de menos de mil millones de parametros, se puede desplegar en entornos de desarrollo y pruebas sin infraestructura GPU dedicada.
- Validacion y correccion de consultas: el modelo puede usarse como generador de candidatos SQL en pipelines de revision, comparando su salida con consultas de referencia o con reglas de negocio.
- Educacion y formacion en SQL: sirve como ejemplo practico de ajuste fino con LoRA sobre un modelo pequeno, y como herramienta para que estudiantes comparen su consulta con la generada por el modelo.
- Clasificacion y enrutamiento de preguntas: en un sistema mayor, el modelo puede generar la consulta SQL y, a partir de ella, decidir que tabla o vista consultar en un entorno multi-esquema.

## Benchmarks y rendimiento

El autor reporta una evaluacion de exact match estricto sobre 200 preguntas reservadas de b-mc2/sql-create-context:

| Modelo | Exact match |
|---|---|
| Qwen/Qwen3-0.6B | 37,5% |
| asifsyed67/qwen3-0.6b-text2sql | 83,5% |

El exact match es estricto: una consulta correcta pero escrita de forma distinta a la referencia cuenta como incorrecta. Las preguntas de test son una particion aleatoria reservada del mismo dataset, por lo que se parecen a los datos de entrenamiento. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-0.6B y el tamano del repositorio (1,2 GB) sugieren que cabe en GPUs consumer de gama media y en CPU con cuantizacion.
- GPU recomendadas: no especificadas por el autor; por tamano, es adecuado para RTX 3060/4060 o superiores, y tambien para A100/H100 en despliegues por lotes.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4-8 GB de VRAM en funcion de la cuantizacion.
- Opciones de despliegue: transformers (uso documentado por el autor), text-generation-inference y endpoints compatibles; no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asifsyed67/qwen3-0.6b-text2sql | No disponible (base Qwen3-0.6B) | No disponible | 83,5% exact match (200 preguntas) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | No disponible (familia 0.6B) | No disponible | 37,5% exact match (misma evaluacion) | Apache 2.0 | Hugging Face |
| Alternativas text-to-SQL de mayor tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de la comparacion directa con el modelo base proporcionada por el autor. No se han encontrado en la informacion disponible otros modelos comparables de la misma categoria con datos de rendimiento verificables.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado sobre un unico dataset (b-mc2/sql-create-context); su generalizacion a esquemas, dialectos SQL o dominios distintos no esta verificada.
- El exact match del 83,5% se calcula sobre preguntas reservadas del mismo dataset, por lo que puede sobreestimar el rendimiento en datos reales fuera de distribucion.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: al ser un modelo pequeno y especializado, puede generar columnas o tablas inexistentes si el esquema no esta claro o si la pregunta es ambigua.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El autor recomienda desactivar el modo de pensamiento (`enable_thinking=False`); en caso contrario, la salida puede incluir un bloque think vacio que debe filtrarse.
- No se documentan tecnicas de seguridad, filtrado de contenido ni validacion de las consultas generadas; en produccion conviene ejecutar las consultas en un entorno controlado y con permisos limitados.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/asifsyed67/qwen3-0.6b-text2sql
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
