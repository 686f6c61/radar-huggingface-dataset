# ADITYAKNVS/qwen2.5-3b-text2sql-qlora

## Resumen

qwen2.5-3b-text2sql-qlora es un adaptador LoRA (entrenado con QLoRA en 4 bits NF4) sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por ADITYAKNVS. Su proposito es la generacion de consultas SQL a partir de un esquema de base de datos (sentencias `CREATE TABLE`) y una pregunta en lenguaje natural, devolviendo una unica consulta SQLite ejecutable sin texto adicional ni formato Markdown.

Se trata de un ajuste fino supervisado sobre 3000 ejemplos verificados de SQLite del dataset b-mc2/sql-create-context, con hiperparametros LoRA de rango 16, alpha 32 y dropout 0.05, aplicados a las proyecciones de atencion y MLP del transformer. El adaptador anade 29.933.568 parametros entrenables sobre los 1.728.606.208 del modelo base (un 1,73 % del total), lo que lo hace muy ligero de almacenar y desplegar.

Su relevancia practica radica en el salto medido en coincidencia exacta de SQL normalizado: del 4,0 % del modelo base al 79,5 % tras el ajuste, manteniendo una tasa de ejecucion en SQLite del 98,5 % y una tasa de salida SQL pura (sin prosa ni Markdown) del 100 %. Es un modelo de un solo idioma (ingles) y de dominio estrecho, pensado como componente de pipelines de analitica conversacional, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.728.606.208 (modelo base) + 29.933.568 (adaptador LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 con doble cuantizacion y computo en bfloat16; el adaptador se distribuye en safetensors y se aplica sobre el base en float16 o bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parametros. El ajuste emplea QLoRA: el modelo base se cuantiza a 4 bits NF4 con doble cuantizacion y el computo se realiza en bfloat16, mientras que solo los modulos LoRA se actualizan. Los modulos objetivo son las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con rango 16, alpha 32 y dropout 0.05.

El dataset de entrenamiento son 3000 ejemplos del conjunto b-mc2/sql-create-context, cada uno con un esquema `CREATE TABLE` y una pregunta en lenguaje natural, filtrados por verificacion de ejecucion en SQLite. El entrenamiento consumio un pico de 4,0 GB de VRAM y duro 16,07 minutos, lo que indica un ajuste muy contenido en recursos. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el formato de salida se controla mediante un mensaje de sistema que instruye al modelo a emitir solo una consulta SELECT valida.

## Capacidades

- Generacion de SQL schema-grounded: recibe un esquema `CREATE TABLE` y una pregunta y devuelve una consulta SELECT ejecutable en SQLite.
- Salida SQL pura: el 100 % de las respuestas evaluadas no incluyen Markdown ni prosa, lo que facilita el parseo automatico.
- Razonamiento sobre esquemas: identifica tablas, columnas y relaciones a partir del DDL proporcionado.
- Generacion de codigo SQL de dominio acotado (SELECT con agregaciones, filtros y joins presentes en el dataset de entrenamiento).
- Soporte multilingue: limitado al ingles; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no documentado para este adaptador.
- Modo thinking, vision o audio: no disponible.
- Capacidades de agente multi-paso: no documentadas; el adaptador esta especializado en una unica consulta por turno.

## Casos de uso

- Analitica conversacional sobre bases de datos SQLite: el usuario formula preguntas en ingles sobre un esquema conocido y el modelo devuelve la consulta lista para ejecutar, con una tasa de ejecucion del 98,5 % medida en 200 esquemas retenidos.
- Generacion de consultas en asistentes de BI: integrado como paso text-to-SQL dentro de un pipeline que valida y ejecuta la consulta contra la base de datos, reduciendo la friccion para usuarios no tecnicos.
- Automatizacion de informes ad hoc: dado un DDL de tablas de ventas, inventario o RR. HH., el modelo produce consultas de agregacion (medias, sumas, conteos) para generar metricas bajo demanda.
- Componente de un agente de datos: el adaptador actua como submodulo especializado que traduce la intencion del usuario a SQL, mientras un orquestador se encarga de la validacion y la ejecucion.
- Pruebas y docencia de SQL: genera consultas de referencia a partir de esquemas de ejemplo para comparar con la solucion del estudiante o para poblar bancos de ejercicios.
- Prototipado rapido de interfaces de consulta: al ocupar el adaptador apenas 0,1 GB y requerir pocos recursos, permite desplegar un prototipo de text-to-SQL en una maquina de desarrollo sin GPU de gran capacidad.
- Enriquecimiento de pipelines ETL asistidos: traducir especificaciones en lenguaje natural a consultas de extraccion sobre esquemas versionados, con revision humana antes de la ejecucion en produccion.

## Benchmarks y rendimiento

Evaluacion sobre 200 esquemas retenidos, ejecutados en SQLite en memoria, segun la model card:

| Metrica | Qwen2.5-3B-Instruct base | Adaptador QLoRA | Delta |
|---|---|---|---|
| SQL puro estricto (sin Markdown ni prosa) | 100,0 % | 100,0 % | +0,00 pp |
| Tasa de SQL ejecutable en SQLite | 97,5 % | 98,5 % | +1,00 pp |
| Coincidencia exacta de SQL normalizado | 4,0 % | 79,5 % | +75,50 pp |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el entrenamiento consumio 4,0 GB de pico; para inferencia con el base en float16 se estima un consumo moderado (no cuantificado en la informacion disponible). El adaptador en si ocupa unos 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en float16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores; con cuantizacion adicional del base cabria en GPUs de 6-8 GB.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card); vLLM, llama.cpp, Ollama o TGI requeririan fusionar el adaptador con el base o convertirlo a GGUF, no documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento duro 16,07 minutos, lo que sugiere un coste de ajuste muy bajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-3b-text2sql-qlora | 1,73B base + 29,9M adaptador | no disponible | Text-to-SQL schema-grounded (SQLite) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | no disponible | Modelo generalista de instrucciones | Apache 2.0 | Hugging Face |
| Alternativas text-to-SQL especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con otros adaptadores text-to-SQL no esta disponible en la informacion proporcionada. Frente a su modelo base, la mejora medida es de +75,50 pp en coincidencia exacta de SQL normalizado, a costa de especializar el modelo en un unico dominio y un unico idioma.

## Limitaciones y advertencias

- Dominio estrecho: entrenado solo con 3000 ejemplos de b-mc2/sql-create-context; puede fallar en dialectos distintos de SQLite (PostgreSQL, MySQL, T-SQL) y en esquemas muy complejos o con joins no vistos.
- Idioma: solo ingles; las preguntas en castellano u otros idiomas no estan soportadas de forma fiable.
- Riesgo de alucinacion: puede generar columnas o tablas inexistentes si el esquema es ambiguo; la tasa de ejecucion del 98,5 % implica que en torno al 1,5 % de las consultas no se ejecutan correctamente.
- Coincidencia exacta del 79,5 %: una quinta parte de las consultas no coincide con la referencia normalizada, aunque muchas pueden seguir siendo semanticamente validas; conviene validar con ejecucion real antes de usar en produccion.
- Requiere el modelo base: el adaptador no es autonomo; hay que cargar Qwen/Qwen2.5-3B-Instruct por separado.
- Sin datos de sesgo documentados: la model card no reporta evaluaciones de sesgo ni de robustez fuera del conjunto de evaluacion.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-3B-Instruct, que conviene revisar.
- Advertencia de produccion: el mensaje de sistema debe replicarse exactamente para obtener salida SQL pura; sin el, el modelo puede devolver prosa o Markdown.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ADITYAKNVS/qwen2.5-3b-text2sql-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Libreria PEFT: https://github.com/huggingface/peft
