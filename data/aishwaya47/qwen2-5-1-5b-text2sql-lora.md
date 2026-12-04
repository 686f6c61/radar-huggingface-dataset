# Aishwaya47/qwen2.5-1.5b-text2sql-lora

## Resumen

`qwen2.5-1.5b-text2sql-lora` es un adaptador LoRA publicado por el usuario Aishwaya47 sobre el modelo base Qwen2.5-1.5B-Instruct de Alibaba. Su función es convertir un esquema de base de datos expresado como sentencia `CREATE TABLE` junto con una pregunta en lenguaje natural en una única consulta SQLite válida. El adaptador se entrena con QLoRA sobre el dataset `b-mc2/sql-create-context` (CC-BY-4.0, derivado de WikiSQL y Spider), lo que lo sitúa en la categoría de modelos especializados en text-to-SQL de pequeno tamano.

El interés del modelo reside en su reducido coste: 1.500 millones de parametros, un entrenamiento de aproximadamente 28,7 minutos y un adaptador que puede cargarse sobre el modelo base en cualquier GPU de consumo. Segun la model card, el adaptador eleva el exact match normalizado del 18,0 % al 77,0 % y la exactitud de ejecucion del 89,8 % al 94,4 % sobre un conjunto de test de 200 ejemplos, lo que lo hace util para prototipos de asistentes de consulta sobre bases de datos SQLite.

No obstante, conviene tratarlo como un experimento acotado: se evalua en un unico dialecto (SQLite), con esquemas simples o moderados, sobre un split aleatorio en el que parte de los esquemas de test aparecen tambien en entrenamiento. La licencia Apache 2.0 del adaptador y del modelo base facilita su uso comercial, aunque las cifras deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un numero reducido de parametros entrenables, no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el entrenamiento se realizo con QLoRA (cuantizacion de 4 bits durante el ajuste) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros con atencion causal estandar. El ajuste se realizo con QLoRA, es decir, el modelo base se cuantiza a 4 bits durante el entrenamiento y solo se actualizan las matrices de bajo rango insertadas por LoRA, lo que reduce drasticamente los requisitos de memoria. El entrenamiento completo duro aproximadamente 28,7 minutos, lo que indica un conjunto de datos y una configuracion modestos.

Los datos de entrenamiento provienen de `b-mc2/sql-create-context`, un dataset que empareja esquemas `CREATE TABLE` con preguntas y consultas SQL de referencia, derivado de WikiSQL y Spider. El formato de inferencia espera un mensaje de sistema que fija el rol de asistente text-to-SQL y un mensaje de usuario con el esquema y la pregunta; el modelo debe responder con una unica consulta SQLite y nada mas. No se documentan fases de RLHF ni DPO especificas para el adaptador; el alineamiento conversacional procede del modelo base. Tampoco se detalla la composicion exacta del split ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema `CREATE TABLE` y una pregunta en lenguaje natural.
- Comprension de esquemas con tablas, columnas y tipos declarados en la sentencia de creacion.
- Generacion de SQL con agregaciones, filtros, ordenaciones y agrupaciones propias de consultas simples y moderadas.
- Modo conversacional heredado del modelo base, con plantilla de chat (`apply_chat_template`).
- Salida restringida a una unica consulta SQL cuando se usa el mensaje de sistema recomendado.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistente de consulta sobre bases de datos SQLite: el adaptador recibe el esquema de la base y la pregunta del usuario y devuelve una consulta ejecutable, lo que permite construir interfaces de lenguaje natural sobre aplicaciones locales o de escritorio que usan SQLite.
- Generacion de SQL en herramientas de analitica interna: integrado en un panel donde el analista pega el DDL de una tabla y formula preguntas, el modelo produce la consulta que luego se valida y ejecuta en un entorno controlado.
- Prototipado rapido de funcionalidades text-to-SQL: al requerir solo 1.500 millones de parametros y un adaptador pequeno, permite validar la viabilidad de una funcion de consulta en lenguaje natural antes de invertir en modelos mayores.
- Educacion y formacion en SQL: el modelo puede servir como generador de ejemplos de consultas a partir de esquemas didacticos, util en materiales de ensenanza o en entornos de practica.
- Preprocesado en pipelines de datos: generar consultas candidatas que despues se revisan o se ejecutan contra copias de prueba, reduciendo el trabajo manual en tareas repetitivas de extraccion.
- Chatbots de soporte para bases de datos de clientes: con el esquema de la base de conocimiento, el modelo traduce preguntas frecuentes en consultas de recuperacion, siempre con validacion posterior de la consulta generada.
- Integracion en entornos de bajo recursos: al caber en GPUs de consumo y poder cuantizarse, es adecuado para desplegar un servicio de text-to-SQL en una estacion de trabajo o en un servidor modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test reservado de 200 ejemplos:

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Exact match (SQL normalizado) | 18,0 % | 77,0 % |
| Tasa de SQL valido | 97,5 % | 99,0 % |
| Exactitud de ejecucion | 89,8 % | 94,4 % |
| Exactitud de ejecucion (resultados gold no vacios) | 82,0 % | 91,8 % |

La exactitud de ejecucion se calcula ejecutando la consulta gold y la predicha sobre una base SQLite en memoria construida a partir del esquema y rellenada con filas sinteticas, ya que el dataset no incluye datos de tablas; se trata por tanto de una aproximacion. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el modelo base de 1.500 millones de parametros ocupa aproximadamente 3 GB de pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits puede situarse por debajo de 1,5 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamano, aunque aceleran el throughput en despliegues concurrentes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas graficas modernas con 6 GB o mas de VRAM; con cuantizacion de 4 bits cabe en GPUs de 4 GB.
- Opciones de despliegue: `transformers` con `peft` (como muestra la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo duro 28,7 minutos, lo que sugiere un coste de inferencia bajo, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-1.5b-text2sql-lora | 1.500 M (base) + adaptador LoRA | no disponible | Text-to-SQL SQLite especializado | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-1.5B-Instruct | 1.500 M | no disponible en la informacion proporcionada | Modelo generalista conversacional | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de CodeLlama o Qwen2.5-Coder) | 7.000 M o mas | no disponible | Text-to-SQL generico o generacion de codigo | segun variante | Hugging Face |

La comparativa con alternativas especializadas en text-to-SQL de la misma categoria no esta disponible en la informacion proporcionada; los datos de la model card solo comparan el adaptador con su propio modelo base.

## Limitaciones y advertencias

- Entrenado unicamente para consultas simples o moderadas en dialecto SQLite; no evaluado en otros dialectos (PostgreSQL, MySQL, T-SQL) ni en esquemas muy grandes.
- Una sola ejecucion de entrenamiento con semilla fija y evaluacion sobre un conjunto de test pequeno (200 ejemplos), lo que limita la robustez estadistica de las cifras.
- Parte de los esquemas de test aparecen tambien en los datos de entrenamiento (split aleatorio), por lo que las metricas pueden ser optimistas para esquemas no vistos.
- La exactitud de ejecucion se aproxima con filas sinteticas, no con datos reales, lo que puede sobreestimar el rendimiento en produccion.
- Riesgo de alucinacion: el modelo puede generar columnas o tablas inexistentes en el esquema o sintaxis SQL invalida en casos fuera de distribucion; se recomienda validar y ejecutar las consultas en un entorno aislado.
- Idioma limitado al ingles; no se documenta soporte de castellano ni de otros idiomas.
- Sin datos publicados sobre sesgos; al derivar del modelo base, puede heredar sesgos presentes en los datos de preentrenamiento de Qwen2.5.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento es CC-BY-4.0 y conviene verificar las obligaciones de atribucion si se redistribuye el modelo.
- No se documentan capacidades de tool calling ni de agente; el uso recomendado es la generacion de una unica consulta por turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aishwaya47/qwen2.5-1.5b-text2sql-lora
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
