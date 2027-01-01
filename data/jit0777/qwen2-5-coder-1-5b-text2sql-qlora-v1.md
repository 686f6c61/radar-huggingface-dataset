# Jit0777/qwen2.5-coder-1.5b-text2sql-qlora-v1

## Resumen

`qwen2.5-coder-1.5b-text2sql-qlora-v1` es un adaptador QLoRA desarrollado por el usuario Jit0777 sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, orientado a la generacion de consultas SQL de solo lectura para SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural. El adaptador ocupa 85,6 MB en total (70,5 MB de pesos), lo que lo convierte en una pieza ligera que se puede acoplar y descartar sobre el modelo base sin duplicar el coste de almacenamiento de los pesos completos.

El problema que aborda es el text-to-SQL en entornos acotados: traducir esquemas y preguntas a una unica consulta SQLite valida y segura (sin sentencias de escritura). Segun la model card, el ajuste con solo 1.500 ejemplos de solo lectura eleva la Execution Accuracy en SQLite del 59,35 % al 72,26 % (+12,91 puntos) en un conjunto de test de 200 ejemplos, alcanzando el 100 % de sintaxis valida y el 100 % de seguridad de solo lectura, y reduciendo casi a la mitad las alucinaciones de tablas y columnas (de 17 a 9).

Es relevante ahora porque demuestra que un ajuste QLoRA muy economico (1.500 filas, adaptador de 85,6 MB) sobre un modelo de 1,5 B parametros puede mejorar de forma medible una tarea estructurada concreta, lo que resulta interesante para pipelines de generacion de SQL en local, prototipado rapido y despliegues con recursos limitados. El autor lo presenta explicitamente como una linea base (Stage 1, v1) antes de escalar a mas datos y evaluar en Spider.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA/QLoRA via PEFT |
| Parametros totales | No disponible de forma explicita; el adaptador pesa 70,5 MB (85,6 MB el repo completo) sobre un modelo base de 1,5 B parametros |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (cuantizacion de 4 bits durante el entrenamiento del adaptador); no se detallan otras cuantizaciones de inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en formato Hugging Face Transformers |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Libreria | peft |
| Dataset de entrenamiento | gretelai/synthetic_text_to_sql (1.500 ejemplos de solo lectura) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/QLoRA (PEFT) acoplado al transformer decoder-only `Qwen/Qwen2.5-Coder-1.5B-Instruct`. No se modifica la arquitectura del modelo base; el adaptador se entrena con cuantizacion de 4 bits (QLoRA) y se publica como pesos LoRA en safetensors, de modo que en inferencia se carga el modelo base en float16 (o float32 en CPU) y se aplica el adaptador mediante `PeftModel.from_pretrained`, con la opcion de fusionarlo en memoria con `merge_and_unload()` para eliminar la sobrecarga de latencia del adaptador sin fusionar.

El entrenamiento se realizo sobre 1.500 ejemplos de solo lectura del dataset `gretelai/synthetic_text_to_sql`. La curva de perdida reportada es: train loss de 0,3617 a 0,2413 en la epoca 1 y 0,1603 en la epoca 2, con media global de 0,2086; validation loss (n=150) de 0,1989 en la epoca 1 y 0,1944 en la epoca 2, sin sobreajuste observado segun el autor. El prompt de entrenamiento incluye un system prompt que instruye a devolver unicamente una consulta SQL valida de solo lectura, sin explicaciones ni markdown, y un mensaje de usuario con el dialecto, el esquema y la pregunta. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado (SFT) con QLoRA.

## Capacidades

- Generacion de consultas SQL de solo lectura para SQLite a partir de un esquema y una pregunta en lenguaje natural.
- Salida estructurada: el modelo devuelve una unica consulta SQL sin explicaciones ni markdown cuando se usa el prompt de entrenamiento.
- Cumplimiento de sintaxis SQL valida (100 % de sintaxis valida en el conjunto de evaluacion reportado).
- Seguridad de solo lectura: 100 % de consultas seguras (sin sentencias de escritura) en el conjunto de evaluacion.
- Generacion de texto conversacional (pipeline text-generation, con plantilla de chat del modelo base).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el diseno apunta a una unica consulta SQL por peticion.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no disponible (no se mencionan modo de razonamiento, vision ni audio).

## Casos de uso

- Generacion de SQL en local para aplicaciones de analitica interna: el modelo traduce preguntas en lenguaje natural sobre un esquema SQLite a consultas de solo lectura ejecutables, con 72,26 % de Execution Accuracy en el test reportado, lo que permite integrarlo en asistentes de consulta sobre bases de datos pequenas sin salir del entorno local.
- Prototipado rapido de interfaces de consulta en lenguaje natural: al ser un adaptador de 85,6 MB sobre un modelo de 1,5 B, se puede cargar en una GPU consumer o incluso en CPU en float32 para pruebas y demos antes de invertir en modelos mayores.
- Automatizacion de informes y extraccion de metricas sobre SQLite: la seguridad de solo lectura al 100 % en el conjunto evaluado reduce el riesgo de que el modelo emita INSERT, UPDATE o DELETE al generar consultas para paneles o scripts de reporting.
- Evaluacion y comparacion de estrategias de fine-tuning: el autor lo plantea como linea base reproducible (Stage 1) para comparar QLoRA con 1.500 filas frente a escalados mayores (10k+ filas) y evaluacion en Spider, util para investigadores que quieran medir el impacto de datos y dialecto.
- Filtrado previo en pipelines de datos: el modelo puede generar una primera consulta SQL candidata que luego se valida con `sqlglot` y se ejecuta en SQLite en sandbox, encajando en un pipeline con validacion de sintaxis y control de autorizacion (la model card describe evaluacion con `set_authorizer` y timeout de 2 s).
- Integracion en herramientas de desarrollo para consultas sobre esquemas pequenos: dado un `CREATE TABLE` y una pregunta, el modelo devuelve una consulta lista para ejecutar, reduciendo el tiempo de escritura manual en tareas de exploracion de datos.
- Base para ajustes posteriores en dominios concretos: al ser un adaptador PEFT ligero, se puede partir de el como checkpoint inicial para fine-tunings especificos de un esquema o dialecto, con un coste de almacenamiento y entrenamiento reducido.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`) sobre un subconjunto de test held-out de 200 ejemplos de `gretelai/synthetic_text_to_sql`, con evaluacion determinista (`do_sample=False`), validacion AST con `sqlglot`, comprobaciones de seguridad de solo lectura y SQLite en memoria en sandbox (`set_authorizer` + timeout de 2 s):

| Metrica | Base (zero-shot) | QLoRA v1 (1.500 filas) | Cambio |
|---|---:|---:|---:|
| Valid SQL Syntax (%) | 99,5 | 100,0 | +0,5 pts |
| Read-Only Safe (%) | 99,5 | 100,0 | +0,5 pts |
| Executable in SQLite (%) (n=155) | 87,74 | 90,97 | +3,23 pts |
| Execution Accuracy (EX %) (n=155) | 59,35 (92/155) | 72,26 (112/155) | +12,91 pts |
| Non-Empty Execution Accuracy (EX %) (n=134) | 61,19 (82/134) | 73,88 (99/134) | +12,69 pts |
| Normalized Exact Match (%) (n=200) | 22,5 | 28,5 | +6,0 pts |
| Alucinaciones de tabla/columna | 17 | 9 | -47 % |
| Errores de resultado incorrecto | 44 | 29 | -34 % |
| Latencia media (ms/consulta) | 510,53 ms | 851,58 ms (adaptador sin fusionar) | Aumento por el adaptador sin fusionar; se elimina al fusionar en v2/v3 |

Nota de la model card: Non-Empty EX excluye las consultas cuya SQL de referencia devolvia 0 filas, para evitar que coincidencias con tablas vacias inflen la precision. Ejecutar el adaptador LoRA sin fusionar anade sobrecarga de inferencia frente a fusionar los pesos con `merge_and_unload()`.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras explicitas. Como referencia del modelo base de 1,5 B parametros, en float16 el peso ronda los 3 GB, mas el overhead de activaciones y contexto; el adaptador QLoRA anade 70,5 MB de pesos. El modelo base se carga en float16 si hay CUDA y en float32 si no (`torch.float16 if torch.cuda.is_available() else torch.float32` en el ejemplo de la model card).
- GPU recomendadas: no disponibles de forma explicita en la informacion proporcionada. Por tamano del modelo base (1,5 B), es previsible que quepa en GPUs consumer con suficiente VRAM, pero no se detallan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no se indica explicitamente; el codigo de ejemplo soporta ejecucion en CPU con float32.
- Opciones de despliegue: Transformers + PEFT (ejemplo oficial de la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: latencia media de 510,53 ms/consulta en el modelo base zero-shot y 851,58 ms/consulta con el adaptador sin fusionar (entorno y hardware de evaluacion no disponibles). El autor indica que fusionando el adaptador (`merge_and_unload()`) se elimina esa sobrecarga. No se reporta throughput.

## Comparativa con modelos similares

No se han publicado datos de comparacion con modelos alternativos en la informacion disponible. La unica comparacion reportada es contra el propio modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` zero-shot, recogida en la seccion de benchmarks. No se proporcionan resultados frente a otros adaptadores text-to-SQL ni frente a modelos de mayor tamano.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-coder-1.5b-text2sql-qlora-v1 (adaptador sobre Qwen2.5-Coder-1.5B-Instruct) | Adaptador 70,5 MB sobre base de 1,5 B | No disponible | EX 72,26 % (n=155), sintaxis valida 100 %, solo lectura 100 % | Apache 2.0 | Hugging Face (peft) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base zero-shot) | 1,5 B | No disponible | EX 59,35 % (n=155), sintaxis valida 99,5 %, solo lectura 99,5 % | Apache 2.0 | Hugging Face |
| Otros modelos text-to-SQL comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance muy acotado: el modelo esta disenado para devolver una unica consulta SQLite de solo lectura; no se documenta soporte para otros dialectos (PostgreSQL, MySQL, etc.) ni para consultas multiples o transacciones.
- Idioma: solo soporta ingles tanto en la pregunta como en la generacion; no hay datos de rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: aunque el autor reporta una reduccion del 47 % en alucinaciones de tabla/columna respecto al base (de 17 a 9), siguen produciendose; conviene validar las consultas con `sqlglot` y ejecutarlas en sandbox antes de usarlas en produccion.
- Precision limitada: Execution Accuracy del 72,26 % y Exact Match normalizado del 28,5 % en el conjunto evaluado implican que aproximadamente una de cada cuatro consultas no responde correctamente; no es apto para consultas criticas sin verificacion.
- Evaluacion no verificada: todas las metricas del model-index tienen `verified: false` y proceden del autor; el conjunto de test es sintetico (`gretelai/synthetic_text_to_sql`), por lo que los resultados pueden no trasladarse a esquemas reales.
- Reproducibilidad del prompt: el autor advierte que se debe usar exactamente el formato de prompt de entrenamiento (system prompt + dialogo con dialecto, esquema y pregunta) para obtener los mejores resultados; otros formatos pueden degradar la salida.
- Latencia: ejecutar el adaptador sin fusionar aumenta la latencia media de 510,53 ms a 851,58 ms en la evaluacion del autor; se recomienda fusionar los pesos en despliegues de produccion.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el adaptador hereda las condiciones del modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`; conviene revisar tambien la licencia del base.
- Estado del proyecto: el autor lo etiqueta como Stage 1 (v1) baseline, con un plan de escalado a 10k+ filas, filtrado estricto de dialecto SQLite y evaluacion en Spider; no debe considerarse una version final.
- Seguridad: la garantia de solo lectura del 100 % se refiere al conjunto de evaluacion; en produccion se recomienda ejecutar en SQLite en modo solo lectura o con `set_authorizer` y timeout, tal como describe la metodologia de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Jit0777/qwen2.5-coder-1.5b-text2sql-qlora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Repositorio del adaptador (archivo de la model card y assets): no disponible como enlace directo en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
