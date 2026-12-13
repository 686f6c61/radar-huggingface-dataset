# AbdullahAlhu/b-text2sql-qlora

## Resumen

b-text2sql-qlora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por AbdullahAlhu en el contexto de un proyecto de curso de PLN titulado "Intelligent Text-to-SQL Agent". Su función es convertir una pregunta en lenguaje natural, en inglés o en árabe, junto con un esquema SQLite expresado como sentencias `CREATE TABLE`, en una única consulta `SELECT` de SQLite. El adaptador está pensado para ejecutarse dentro de un agente que valida y ejecuta la consulta en modo de solo lectura.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1,54 mil millones de parámetros, y añade 18,5 millones de parámetros entrenables (un 1,18 % del total) mediante LoRA con rango 16 sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento se realizó con cuantización 4-bit NF4 y doble cuantización, con cómputo en bf16, sobre un total de 6.740 ejemplos bilingües.

Su relevancia es doble: por un lado, aborda el text-to-SQL bilingüe inglés-árabe, un nicho poco cubierto; por otro, demuestra que un ajuste fino ligero sobre un modelo de 1,5B puede multiplicar la precisión de ejecución estricta en un dominio concreto (del 29,0 % del modelo sin ajustar al 84,0 % con el adaptador v2). La licencia Apache 2.0 y el reducido coste de entrenamiento (22,7 minutos en una RTX 5070 Ti de 16 GB) lo hacen accesible para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 1,54 B (modelo base) + 18,5 M del adaptador LoRA (1,18 % entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usó max length 1.024) |
| Tipos de cuantizacion | Base cargada en 4-bit NF4 con doble cuantizacion; el adaptador se aplica sobre ella; pesos del adaptador en safetensors |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54B parámetros. El ajuste se realizó con QLoRA: el modelo base se carga cuantizado en 4-bit NF4 con doble cuantización y el cómputo durante el entrenamiento se hace en bf16. Los módulos LoRA tienen rango 16, alpha 32 y dropout 0,05, y se aplican sobre las proyecciones q/k/v/o/gate/up/down, lo que supone 18,5 millones de parámetros entrenables (1,18 % del total). La pérdida se calcula únicamente sobre la respuesta SQL, enmascarando los tokens del prompt.

El conjunto de datos consta de 6.740 ejemplos: 2.740 preguntas sintéticas bilingües multi-tabla sobre 7 esquemas no relacionados con RRHH, más 4.000 ejemplos muestreados de `b-mc2/sql-create-context`. El entrenamiento se programó a 2 épocas, 844 pasos, batch efectivo de 16, learning rate 2e-4 con decaimiento coseno, 20 pasos de warm-up y longitud máxima de 1.024 tokens. Se ejecutó en una única NVIDIA RTX 5070 Ti (16 GB) en 22,7 minutos. El checkpoint elegido fue el de la época 2, seleccionado sobre dos esquemas sintéticos retenidos (logística y cine); el conjunto de test HR Golden no se usó para la selección. No se mencionan fases de RLHF ni DPO; el ajuste es supervisado sobre pares pregunta-esquema a consulta SQL.

## Capacidades

- Generación de consultas SQLite `SELECT` a partir de una pregunta en lenguaje natural y un esquema dado en sentencias `CREATE TABLE`.
- Soporte bilingüe inglés-árabe en la formulación de la pregunta.
- Manejo de esquemas multi-tabla (hasta aproximadamente 10 tablas según las limitaciones declaradas).
- Formato de prompt específico de entrenamiento: mensaje de sistema, `Schema:` y `Question:`, con `apply_chat_template` de Qwen.
- Generación determinista en modo greedy o con búsqueda por haces (k=4) en la configuración de sistema completo.
- Integración como componente de un agente que valida y ejecuta la consulta en modo de solo lectura.
- No dispone de capacidades de visión, audio ni tool calling nativo más allá del propio pipeline text-to-SQL.
- No se documenta un modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Asistente de consulta sobre bases de datos SQLite internas: el adaptador traduce preguntas de usuarios en inglés o árabe a `SELECT` ejecutables sobre un esquema conocido, con validación y ejecución en solo lectura por parte del agente contenedor.
- Interfaz de autoservicio de datos para equipos no técnicos: usuarios de habla inglesa o árabe pueden formular preguntas sobre un esquema de RRHH y obtener resultados sin escribir SQL, aprovechando la precisión estricta del 84 % en el test HR Golden.
- Generación de consultas de referencia en herramientas de BI: el modelo puede producir SQL candidato que luego se revisa o se compara con el generado por analistas, reduciendo el tiempo de escritura manual.
- Componente de un agente de análisis de datos multi-paso: la consulta generada se valida sintácticamente, se ejecuta en modo de solo lectura y el resultado se devuelve al usuario, con la posibilidad de usar búsqueda por haces (k=4) y comprobación de ejecución para elevar la precisión estricta al 87 %.
- Evaluación y docencia en PLN: por su tamaño reducido y su coste de entrenamiento (22,7 minutos en una GPU de consumo), sirve como caso práctico reproducible de ajuste QLoRA para text-to-SQL bilingüe.
- Prototipado rápido de asistentes de consulta sobre esquemas pequeños o medianos (hasta ~10 tablas): permite desplegar un pipeline funcional en hardware de consumo sin necesidad de infraestructura dedicada.
- Traducción de preguntas en árabe a consultas sobre bases de datos con valores en inglés, cuando el modelo puede mapear términos como إدارة الهندسة a 'Engineering'.

## Benchmarks y rendimiento

Resultados de precisión de ejecución (Execution Accuracy, EX) sobre el test HR Golden del equipo (100 preguntas, 50 en inglés y 50 en árabe, retenidas del entrenamiento y del ajuste). La puntuación estricta exige las mismas columnas y filas que la respuesta de referencia; la tolerante a columnas acepta columnas completas de más o de menos.

| Configuracion | Strict EX | Column-tolerant EX | Executable | EN strict | AR strict | s / peticion |
|---|---:|---:|---:|---:|---:|---:|
| Modelo sin ajustar (Qwen2.5-1.5B-Instruct, greedy) | 29,0 % | 53,0 % | 85,0 % | 16/50 | 13/50 | 0,20 |
| Ajuste v1 (solo sql-create-context) | 12,0 % | 22,0 % | 58,0 % | 9/50 | 3/50 | 0,21 |
| Ajuste v2 (este adaptador, greedy) | 84,0 % | 91,0 % | 97,0 % | 42/50 | 42/50 | 0,28 |
| Sistema completo (v2 + guardrail + k=4 beams + comprobación de ejecución) | 87,0 % | 93,0 % | 97,0 % | 44/50 | 43/50 | 1,34 |
| Extra: modelo sin ajustar en el mismo sistema completo | 32,0 % | 75,0 % | 98,0 % | 18/50 | 14/50 | 0,75 |

El equipo advierte que estas cifras deben leerse como optimistas: vieron las categorías de error de una ejecución anterior del Golden antes de diseñar las plantillas sintéticas, aunque no usaron ninguna pregunta, valor o esquema del Golden. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se usa con el modelo base cargado en 4-bit NF4, lo que reduce el peso del modelo a aproximadamente 1 GB; con overhead de activaciones y contexto, cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX 5070 Ti de 16 GB. Para inferencia, una RTX 3060, RTX 4060, RTX 4090 o A100 son suficientes y sobredimensionadas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y equivalentes.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` + `bitsandbytes`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible, aunque al ser un adaptador PEFT sobre Qwen2.5 podría fusionarse con el base para su conversión.
- Latencia y throughput: 0,28 s por petición en modo greedy y 1,34 s por petición en el sistema completo con búsqueda por haces k=4 y comprobación de ejecución, según las mediciones del equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b-text2sql-qlora (este) | 1,54 B + 18,5 M adaptador | No disponible (entrenado a 1.024) | Text-to-SQL SQLite bilingüe EN/AR | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base, sin ajustar) | 1,54 B | No disponible en la información proporcionada | Modelo de propósito general | Apache 2.0 | Hugging Face |
| Ajuste v1 (solo sql-create-context) | 1,54 B + adaptador | No disponible | Text-to-SQL monolingüe sobre sql-create-context | No disponible | No disponible |

La comparación directa con otros adaptadores text-to-SQL de la misma categoría no está disponible en la información proporcionada. El modelo base sin ajustar sirve como referencia interna: 29,0 % de EX estricta frente al 84,0 % del adaptador v2.

## Limitaciones y advertencias

- Entrenado mayoritariamente con preguntas generadas por plantillas: el rendimiento decae con formulaciones inusuales, preguntas muy largas y esquemas con muchas más de ~10 tablas.
- Los valores en árabe solo se mapean a valores en inglés de la base de datos cuando el modelo puede traducirlos (por ejemplo, إدارة الهندسة a 'Engineering'); si no, la consulta puede fallar.
- La salida es exclusivamente SQLite; no se garantiza compatibilidad con otros dialectos SQL.
- Debe ejecutarse siempre en modo de solo lectura y revisar el SQL generado; nunca conectarlo a una base de datos de producción.
- Las métricas del test HR Golden deben considerarse optimistas, ya que el equipo vio categorías de error de una ejecución previa antes de diseñar las plantillas sintéticas.
- Riesgo de alucinación en nombres de columnas, tablas o valores no presentes en el esquema; el sistema completo mitiga parte de esto con guardrail y comprobación de ejecución.
- No se documentan sesgos específicos más allá de los heredados del modelo base y del dataset `b-mc2/sql-create-context`.
- El adaptador depende del formato de prompt exacto de entrenamiento (mensaje de sistema, `Schema:` / `Question:`); alterarlo degrada la calidad de la salida.
- Licencia Apache 2.0 para el adaptador; los datos de entrenamiento incluyen `b-mc2/sql-create-context` (CC BY 4.0, derivado de WikiSQL y Spider), lo que conviene tener en cuenta para atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbdullahAlhu/b-text2sql-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Repositorio del sistema completo (GitHub): no disponible en la información proporcionada, aunque la model card lo menciona como referencia del proyecto "Intelligent Text-to-SQL Agent".
- Informe con tablas de resultados (`report/results_tables.md`): no disponible como enlace directo en la información proporcionada.
