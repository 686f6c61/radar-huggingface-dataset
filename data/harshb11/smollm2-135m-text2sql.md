# Harshb11/smollm2-135m-text2sql

## Resumen

smollm2-135m-text2sql es un ajuste fino del modelo SmolLM2-135M-Instruct de HuggingFaceTB, orientado a la generacion de consultas SQLite a partir de una pregunta en ingles y una lista de columnas de tabla. El autor, Harshb11, ha aplicado LoRA sobre el modelo base y ha fusionado el adaptador en los pesos finales, de modo que el repositorio se distribuye como un modelo estandar de transformers listo para inferencia.

El modelo resuelve una tarea muy acotada de text-to-SQL sobre el conjunto de datos WikiSQL: dada una pregunta en lenguaje natural y los nombres de las columnas de una unica tabla, devuelve una consulta SQL. Su relevancia practica radica en que, con solo 135 millones de parametros y un repositorio de 0,5 GB, puede ejecutarse en hardware muy modesto, incluso en CPU o en GPU de consumo, lo que lo hace util como componente ligero en pipelines de generacion de consultas o como ejemplo reproducible de ajuste fino con LoRA.

La arquitectura subyacente es la de SmolLM2-135M-Instruct, un transformer decoder-only de la familia Llama, con una ventana de contexto que no se detalla en la informacion disponible. El entrenamiento se ha realizado sobre 2.000 ejemplos de WikiSQL durante una epoca, con LoRA de rango 16, en una GPU T4 de Google Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), basado en SmolLM2-135M-Instruct |
| Parametros totales | 135 millones (segun el nombre del modelo base; no verificado en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea float32) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros con atencion causal estandar. Sobre ese modelo base se ha aplicado un ajuste fino supervisado con LoRA, configurado con rango 16, alpha 32 y dropout 0,05. El adaptador resultante se ha fusionado en los pesos del modelo, por lo que el repositorio contiene un unico conjunto de pesos safetensors compatible con AutoModelForCausalLM.

El entrenamiento utilizo 2.000 ejemplos del conjunto de datos Salesforce/wikisql, durante una unica epoca, con tamano de lote 16 y tasa de aprendizaje 5e-4, ejecutado en una GPU T4 de Google Colab. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales. El prompt de entrenamiento sigue una plantilla de instruccion con las secciones "### Instruction:", las columnas de la tabla y la pregunta, y "### Response:" para la consulta generada. La tabla de la consulta generada se denomina siempre "table".

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en ingles y una lista de columnas de una tabla.
- Salida restringida a consultas de una sola tabla, sin JOIN, GROUP BY, ORDER BY ni subconsultas.
- Generacion de texto autoregresiva estandar mediante la API de transformers.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles, segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de consultas SQL en herramientas de analitica interna: el modelo recibe el nombre de las columnas de una tabla y una pregunta en ingles, y devuelve una consulta SQLite que puede ejecutarse sobre esa tabla. Es adecuado porque el formato de entrada coincide exactamente con el usado en el entrenamiento.
- Prototipado de interfaces de consulta en lenguaje natural: integrado en un asistente que traduce preguntas de usuarios no tecnicos a SQL sobre una tabla concreta, con revision humana de la consulta antes de ejecutarla.
- Componente de un pipeline de generacion de consultas con validacion posterior: la consulta generada se pasa por un parser SQL y por comprobaciones de solo lectura antes de ejecutarse, lo que mitiga los errores frecuentes del modelo.
- Educacion y demostraciones de ajuste fino con LoRA: el repositorio sirve como ejemplo reproducible de como adaptar un modelo de 135 millones de parametros a una tarea concreta con 2.000 ejemplos y una GPU T4.
- Generacion de consultas en entornos con recursos muy limitados: al tratarse de un modelo de 135 millones de parametros con pesos en safetensors de 0,5 GB, puede ejecutarse en CPU o en GPU de consumo para tareas de bajo volumen.
- Evaluacion comparativa de tecnicas de text-to-SQL: el modelo puede utilizarse como linea base ligera frente a modelos de mayor tamano en experimentos sobre WikiSQL, gracias a su bajo coste de inferencia.
- Filtrado o preprocesado de preguntas: el modelo puede generar una primera consulta candidata que luego se refina con un modelo mayor o con reglas heuristicas en un esquema de cascada.

## Benchmarks y rendimiento

Los resultados publicados en la model card se midieron sobre 50 preguntas del conjunto de test de WikiSQL. El propio autor advierte de que es una prueba temprana y que las cifras deben tratarse como aproximadas.

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0,0 % | 32,0 % |
| Execution accuracy | 0,0 % | 42,0 % |

La metrica de exact match compara el texto de la consulta con la referencia ignorando mayusculas y espacios extra. La execution accuracy comprueba si la consulta devuelve el mismo resultado que la referencia sobre la tabla. El modelo base se evaluo con el mismo formato de prompt, que no forma parte de su entrenamiento original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 135 millones de parametros en float32, los pesos ocupan aproximadamente 0,54 GB, a lo que hay que sumar la memoria de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el propio autor entreno en una T4 de Google Colab.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (GTX 1050 en adelante, RTX 20/30/40, etc.), y tambien en CPU.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (la etiqueta text-generation-inference aparece en el repositorio), y en principio llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smollm2-135m-text2sql | 135 M | No disponible | Text-to-SQL (WikiSQL) | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct (base) | 135 M | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 1-7 B) | 1-7 B | Variable | Text-to-SQL general | Variable | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a tamano, licencia y tarea. El modelo base SmolLM2-135M-Instruct no esta especializado en text-to-SQL y, segun la model card, obtiene un 0,0 % de exact match y de execution accuracy con el formato de prompt empleado.

## Limitaciones y advertencias

- Solo admite consultas sobre una unica tabla: no genera JOIN, GROUP BY, ORDER BY ni subconsultas.
- Las preguntas deben formularse en ingles.
- El modelo comete errores con frecuencia: la exact match es del 32 % y la execution accuracy del 42 % sobre una muestra de 50 preguntas.
- Riesgo de alucinacion: puede generar columnas, valores o clausulas inexistentes; se recomienda validar la consulta antes de ejecutarla.
- No debe ejecutarse con permisos de escritura sobre bases de datos reales; el autor recomienda comprobar el SQL antes de su uso.
- La tabla generada se denomina siempre "table", lo que obliga a adaptar el esquema o a renombrar la tabla en la consulta.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base SmolLM2-135M-Instruct tiene su propia licencia que debe respetarse.
- La model card muestra en el ejemplo de uso un identificador de repositorio distinto ("rohitbedse/smollm2-135m-text2sql") del ID del modelo ("Harshb11/smollm2-135m-text2sql"), lo que puede causar confusion al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harshb11/smollm2-135m-text2sql
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Harshb11/text2sql-demo
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Conjunto de datos WikiSQL: https://huggingface.co/datasets/Salesforce/wikisql
