# craze-sheep/Qwen2.5-Coder-7B-Spider-Continue-SFT

## Resumen

Qwen2.5-Coder-7B-Spider-Continue-SFT es un ajuste fino del modelo Qwen2.5-Coder-7B orientado especificamente a la tarea de text-to-SQL, es decir, la traduccion de preguntas en lenguaje natural a consultas SQL ejecutables dado un esquema de base de datos. Lo desarrolla el usuario independiente craze-sheep, partiendo de su propio checkpoint previo craze-sheep/Qwen2.5-Coder-7B-Spider-SFT, que a su vez deriva del modelo base Qwen2.5-Coder-7B de Alibaba. El modelo se publica bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles.

El modelo resuelve el problema de generar SQL correcto sobre esquemas relacionales, un caso de uso muy demandado en herramientas de analitica conversacional y asistentes de datos. Su relevancia practica esta en que alcanza un 0,791 de exactitud de ejecucion en el conjunto de desarrollo de Spider (1.034 preguntas), un resultado competitivo para un modelo de 7.000 millones de parametros especializado, aunque cae notablemente en BIRD (0,299 de exactitud de ejecucion).

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face. Muchos detalles tecnicos del entrenamiento (composicion exacta del dataset, hiperparametros completos, proceso de RLHF) no estan documentados y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B); no se detalla en la model card |
| Parametros totales | 7.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-Coder-7B soporta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en FP16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de transformers; no se especifica en la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-Coder-7B, un transformer decoder-only denso de aproximadamente 7.000 millones de parametros. Sobre ese checkpoint se aplico primero un ajuste fino supervisado (SFT) para text-to-SQL en Spider, dando lugar a craze-sheep/Qwen2.5-Coder-7B-Spider-SFT, y posteriormente una fase de "Continue-SFT" (continuacion del entrenamiento supervisado desde el checkpoint SFT) que produce este modelo.

El entrenamiento de la fase Continue-SFT utiliza un pool de 945 problemas de SQL de tipo algoritmico, con LoRA de rango 32 y alpha 64, en precision FP16 y un total de 325.877 tokens de entrenamiento. La decodificacion durante la evaluacion fue greedy. No se documentan en la model card el numero total de tokens del preentrenamiento original, la composicion del dataset mas alla del pool de 945 elementos, ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de consultas SQL ejecutables (SQLite) a partir de una pregunta en lenguaje natural y un esquema de base de datos con claves primarias y foraneas.
- Razonamiento sobre esquemas relacionales: interpretacion de tablas, columnas, tipos y relaciones para construir consultas coherentes.
- Generacion de codigo en general, heredada del modelo base Qwen2.5-Coder.
- Capacidad multilingue limitada: el modelo esta etiquetado solo para ingles, aunque el modelo base soporta mas idiomas; no se garantiza su rendimiento fuera del ingles.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla de la generacion de una consulta.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente de analitica conversacional: el modelo traduce preguntas de negocio en lenguaje natural a SQL sobre un esquema dado, permitiendo a usuarios no tecnicos consultar bases de datos relacionales sin escribir SQL. Su exactitud de ejecucion del 0,791 en Spider Dev lo hace adecuado para prototipos y herramientas internas.
- Generacion de SQL en pipelines de datos: integrado como paso previo a la ejecucion de consultas en herramientas de BI o ETL, donde el modelo produce la consulta y un motor SQLite la ejecuta y valida.
- Educacion y formacion en SQL: el modelo puede generar consultas de referencia a partir de enunciados, sirviendo como apoyo en plataformas de aprendizaje o para comparar la solucion del estudiante con una generada.
- Automatizacion de informes: dado un esquema de tablas de ventas, pedidos o usuarios, el modelo genera consultas de agregacion (recuentos, sumas, agrupaciones) que alimentan informes periodicos.
- Prototipado rapido de interfaces de consulta: equipos que construyen un chatbot de datos pueden usar este modelo de 7B como componente text-to-SQL en una primera version antes de invertir en modelos mayores.
- Investigacion en text-to-SQL: sirve como punto de comparacion o base para experimentos de ajuste fino adicional sobre Spider y BIRD, dado que su receta (LoRA r=32, alpha=64, Continue-SFT) esta parcialmente documentada.
- Generacion de consultas en entornos con recursos limitados: al ser un modelo de 7B, puede desplegarse en una unica GPU consumer, lo que facilita su uso en estaciones de trabajo o entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| Spider Dev (1.034 preguntas) | Exactitud de ejecucion | 0,791 |
| Spider Dev (1.034 preguntas) | Exact match | 0,723 |
| BIRD Dev (1.020 preguntas) | Exactitud de ejecucion | 0,2990 |
| BIRD Holdout (514 preguntas) | Exactitud de ejecucion | 0,1440 |

La evaluacion de BIRD utiliza un ejecutor SQLite con timeout de subproceso de 30 segundos por consulta. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 14-16 GB para los pesos del modelo de 7B mas overhead; en cuantizacion de 8 bits, en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en produccion con FP16 y concurrencia; RTX 4090 (24 GB) para FP16 en una sola GPU; RTX 3090 o similares de 24 GB tambien suficientes en FP16.
- Cabe en GPU consumer: si, en tarjetas de 24 GB en FP16 y en tarjetas de 8-12 GB con cuantizacion 8 o 4 bits.
- Opciones de despliegue: transformers (ejemplo oficial de la model card), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no se proporcionan conversiones oficiales).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev (EX) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Spider-Continue-SFT | ~7B | no disponible | 0,791 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B (base) | ~7B | 32.768 tokens (segun modelo base) | no disponible para text-to-SQL especifico | Apache 2.0 | Hugging Face |
| craze-sheep/Qwen2.5-Coder-7B-Spider-SFT (checkpoint previo) | ~7B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos especializados en text-to-SQL (por ejemplo, variantes de CodeLlama o modelos dedicados a Spider/BIRD) para una comparacion cuantitativa fiable. Los datos de la fila del modelo base y del checkpoint previo son de referencia y no incluyen metricas de Spider en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento muy inferior en BIRD (0,299 en Dev y 0,144 en Holdout) frente a Spider, lo que sugiere dificultades con esquemas y preguntas mas complejas o con bases de datos mas grandes y ruidosas.
- Entrenado y etiquetado solo para ingles; el rendimiento en otros idiomas no esta garantizado.
- El entrenamiento se realizo sobre un pool reducido de 945 problemas de SQL, lo que puede limitar la generalizacion a dominios y dialectos SQL distintos de SQLite.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser un ajuste fino de un modelo base, puede heredar sesgos del preentrenamiento.
- Riesgo de alucinacion: el modelo puede generar SQL sintacticamente valido pero semanticamente incorrecto o referenciar columnas y tablas inexistentes; se recomienda validar y ejecutar las consultas antes de usarlas en produccion.
- La model card no especifica la longitud de contexto efectiva del ajuste; prompts con esquemas muy largos podrian superar la ventana soportada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; conviene tratarlo como un experimento y no como un componente de produccion sin evaluacion propia.
- No se documentan procesos de RLHF ni de alineacion especificos para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/craze-sheep/Qwen2.5-Coder-7B-Spider-Continue-SFT
- Checkpoint base del ajuste: https://huggingface.co/craze-sheep/Qwen2.5-Coder-7B-Spider-SFT
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales asociados a este modelo.
