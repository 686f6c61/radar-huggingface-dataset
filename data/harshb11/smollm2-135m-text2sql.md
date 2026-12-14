# Harshb11/smollm2-135m-text2sql

## Resumen

smollm2-135m-text2sql es un ajuste fino supervisado (LoRA fusionado) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado por el usuario Harshb11 y publicado en Hugging Face. Su proposito concreto es la traduccion de lenguaje natural a SQL (text-to-SQL) sobre esquemas de una sola tabla, entrenado con el conjunto de datos Salesforce/wikisql. No se trata de un modelo de proposito general, sino de un experimento de especializacion de un modelo muy pequeno (134,5 millones de parametros) en una tarea estructurada y acotada.

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only de la familia SmolLM2 de Hugging Face, y anade un ajuste con LoRA sobre WikiSQL para aprender el formato de prompt y la sintaxis SQLite. Segun la model card, el ajuste eleva la exactitud (exact match) del 0,0 % al 32,0 % y la exactitud de ejecucion (execution accuracy) del 0,0 % al 42,0 % sobre un conjunto de prueba de 50 preguntas. Son cifras modestas, pero relevantes porque demuestran que incluso un modelo de 135 M puede adquirir una habilidad funcional de generacion de SQL con un coste de entrenamiento minimo.

Su relevancia actual es la de un ejemplo de bajo coste para tareas de conversion de lenguaje natural a consultas sobre tablas planas: util para prototipos, entornos con recursos muy limitados (CPU, movil, edge) o como base para experimentos de destilacion y ajuste. No obstante, sus limitaciones son importantes: WikiSQL solo cubre consultas de una tabla, sin JOIN, GROUP BY ni ORDER BY, y el modelo no ha sido evaluado en esquemas reales ni en dialectos SQL mas alla de SQLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), ajuste LoRA fusionado |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de SmolLM2-135M-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/llama.cpp, no documentada por el autor) |
| Idiomas soportados | no disponible (el autor no declara idiomas; el entrenamiento con WikiSQL es predominantemente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo Llama, con 134,5 millones de parametros, derivado de SmolLM2-135M-Instruct. Sobre esa base se aplico un ajuste fino con LoRA que posteriormente se fusiono en los pesos, de modo que el repositorio contiene un unico conjunto de pesos densos sin adaptadores separados. El entrenamiento se realizo sobre Salesforce/wikisql, un corpus de pares pregunta-consulta SQL sobre tablas unicas, con un formato de prompt fijo que incluye las columnas de la tabla, la pregunta y la instruccion "Write SQLite query:".

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de WikiSQL, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se detallan hiperparametros de LoRA (rango, alpha, capas objetivo) ni la duracion del entrenamiento. La innovacion tecnica es limitada: se trata de un ajuste supervisado convencional sobre un modelo pequeno, sin decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Generacion de consultas SQLite a partir de lenguaje natural sobre esquemas de una sola tabla, siguiendo el formato de prompt de la model card.
- Generacion de texto conversacional heredada de SmolLM2-135M-Instruct, aunque el ajuste la ha especializado hacia la tarea text-to-SQL.
- Soporte de tool calling / function calling: no disponible (no documentado por el autor).
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta entrenado para una unica respuesta SQL, no para planificacion.
- Capacidades multilingues: no documentadas; el entrenamiento con WikiSQL es mayoritariamente en ingles.
- Capacidad especial: ninguna adicional (sin modo thinking, sin vision, sin audio).

## Casos de uso

- Prototipado rapido de interfaces de consulta en lenguaje natural: el modelo puede convertir preguntas de usuario en consultas SQLite sobre una tabla concreta, lo que permite validar la experiencia de usuario antes de invertir en un modelo mayor.
- Despliegue en entornos con recursos muy limitados: con 135 M de parametros cabe en CPU, moviles o dispositivos edge, por lo que sirve para demos offline o asistentes embebidos de consulta de datos.
- Generacion de SQL en pipelines de bajo coste: al ser un modelo pequeno, el coste por inferencia es minimo, adecuado para tareas de preprocesado o generacion masiva de candidatos que luego se validan.
- Educacion y experimentacion: sirve como ejemplo didactico de ajuste LoRA y de evaluacion con exact match y execution accuracy sobre WikiSQL.
- Base para destilacion o ajuste adicional: su licencia apache-2.0 y su tamano permiten reutilizarlo como punto de partida para tareas text-to-SQL mas complejas o para otros dominios de tablas.
- Filtrado y generacion de datos sinteticos: puede generar consultas SQL candidatas sobre tablas planas para aumentar datasets de entrenamiento, siempre con validacion posterior por ejecucion.

## Benchmarks y rendimiento

| Test (50 preguntas) | Base | Fine-tuned |
|---|---|---|
| Exact match | 0,0 % | 32,0 % |
| Execution accuracy | 0,0 % | 42,0 % |

Los datos proceden de la model card del autor. No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y el tamano de la muestra de evaluacion (50 preguntas) es reducido, por lo que las cifras deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer.
- En cuantizacion de 8 bits o 4 bits, el modelo ocupa del orden de 130-70 MB, por lo que es viable en CPU y en dispositivos de baja memoria.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso GPUs integradas; tambien funciona en CPU sin problema.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama tras conversion a GGUF, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en GPU y de decenas a cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-text2sql | 134,5 M | no disponible | text-to-SQL (WikiSQL) | apache-2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135 M | no disponible | proposito general | apache-2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 7B ajustadas a Spider) | orden de miles de millones | variable | text-to-SQL multi-tabla | variable | Hugging Face |

La comparacion con alternativas de la misma categoria es limitada porque no se dispone de datos de benchmarks de otros modelos en la informacion proporcionada. Frente a su modelo base, la diferencia medible es el salto en exact match y execution accuracy sobre WikiSQL. Frente a modelos text-to-SQL de mayor tamano, se espera una capacidad muy inferior en esquemas complejos (JOIN, subconsultas, agregaciones), aunque no hay cifras comparativas publicadas en esta ficha.

## Limitaciones y advertencias

- Cobertura limitada: WikiSQL solo contiene consultas de una tabla, sin JOIN, GROUP BY ni ORDER BY; el modelo no aprendera estas construcciones.
- Evaluacion reducida: las metricas se basan en 50 preguntas, una muestra pequena que puede no reflejar el rendimiento real.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes, o sintaxis SQL invalida, especialmente fuera del formato de prompt entrenado.
- Dependencia del formato: el rendimiento cae si el prompt no sigue exactamente la plantilla "### Instruction: ... ### Response:".
- Idiomas: no se declaran idiomas soportados; el entrenamiento es mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Sesgos: no documentados por el autor; al derivar de SmolLM2 puede heredar sesgos del corpus original.
- Licencia: apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Produccion: no recomendado para entornos de produccion sin validacion por ejecucion de las consultas generadas y sin un mecanismo de fallback.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harshb11/smollm2-135m-text2sql
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset WikiSQL: https://huggingface.co/datasets/Salesforce/wikisql
