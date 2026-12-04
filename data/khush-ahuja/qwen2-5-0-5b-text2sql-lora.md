# khush-ahuja/qwen2.5-0.5b-text2sql-lora

## Resumen

qwen2.5-0.5b-text2sql-lora es un adaptador LoRA de PEFT desarrollado por khush-ahuja que convierte preguntas en lenguaje natural en consultas SQLite, tomando como entrada el esquema de la tabla en forma de sentencia `CREATE TABLE`. Se construye sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba, y anade solo 8,8 millones de parametros entrenables (1,75 % del total).

El modelo resuelve el problema de la traduccion text-to-SQL en entornos con recursos limitados: segun la model card, el adaptador alcanza un 84,9 % de exactitud de ejecucion frente al 50,7 % del modelo base sin ajustar y al 57,3 % de Qwen2.5-3B-Instruct sin ajustar, un modelo seis veces mayor. El entrenamiento completo se realizo en una unica GPU T4 en 18,7 minutos, lo que lo hace reproducible y barato de desplegar.

Es relevante ahora porque demuestra que un ajuste fino selectivo con LoRA sobre un modelo pequeno puede superar en una tarea concreta a alternativas mucho mayores sin ajustar, con un coste de inferencia minimo. La licencia Apache 2.0 y el formato estandar de PEFT facilitan su integracion en pipelines existentes. El contexto y la longitud de secuencia no se especifican en la informacion disponible; se heredan del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso (Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (modelo base) + 8,8 millones entrenables en el adaptador |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del modelo base via PEFT) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP del modelo base Qwen2.5-0.5B-Instruct, que permanece congelado. Se entreno durante 1 epoca con tasa de aprendizaje 0,0002 y schedule coseno, con pesos maestros en fp32, autocast fp16 y gradient checkpointing en una unica GPU T4. La perdida se calcula solo sobre la respuesta SQL, enmascarando los tokens del prompt. El entrenamiento duro 18,7 minutos y termino con una perdida de entrenamiento final de 0,072.

Los datos provienen del dataset b-mc2/sql-create-context, con 20.000 ejemplos de entrenamiento. El split train/test se realizo hasheando pregunta y esquema, de modo que ningun ejemplo aparece en ambos conjuntos. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; la evaluacion emplea decodificacion greedy.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en lenguaje natural y un esquema `CREATE TABLE`.
- Formato de prompt especifico: mensaje de sistema que instruye a devolver una unica consulta SQL y mensaje de usuario con el esquema y la pregunta.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- Soporte de tool calling y function calling: no disponible de forma especifica en el adaptador (el modelo base lo soporta, pero el ajuste no lo preserva necesariamente).
- Razonamiento multi-paso y agentes: no evaluado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles en el ajuste.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de SQL en asistentes de analitica interna: el adaptador traduce preguntas de negocio a consultas SQLite sobre esquemas de una sola tabla, con un 98,8 % de SQL valido segun la model card, lo que reduce errores de sintaxis en la primera iteracion.
- Prototipado rapido de interfaces de consulta en lenguaje natural: al ocupar el modelo base 0,5B y el adaptador 8,8M de parametros, se puede desplegar en una T4 o incluso en CPU para demos y validacion con usuarios.
- Enriquecimiento de pipelines de BI con validacion previa: las consultas generadas pueden ejecutarse en bases SQLite sembradas de prueba antes de enviarse a produccion, aprovechando la alta tasa de SQL valido.
- Educacion y formacion en SQL: el modelo puede mostrar la consulta equivalente a una pregunta dada, con la advertencia de que el ajuste esta orientado a convenciones del dataset WikiSQL.
- Automatizacion de tests de regresion de esquemas: generar consultas candidatas para un esquema dado y comprobar su ejecucion contra bases de datos de prueba con distintas semillas, tal como hace la evaluacion del autor.
- Filtrado y clasificacion de preguntas en pipelines de datos: usar el modelo como primer paso para decidir si una pregunta es respondible con el esquema disponible, antes de invocar un modelo mayor.
- Despliegue en entornos con restricciones de VRAM: al requerir el modelo base unos pocos GB en fp16, encaja en GPUs de consumo para inferencia por lotes pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 preguntas retenidas (489 puntuadas; 11 omitidas porque su SQL de referencia no se ejecuta), mismo prompt y decodificacion greedy para todos los modelos:

| Modelo | Parametros entrenados | Exactitud de ejecucion | Exact match | SQL valido |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (sin ajuste) | 0 | 50,7 % | 44,6 % | 94,3 % |
| Qwen2.5-3B-Instruct (sin ajuste, 6x mayor) | 0 | 57,3 % | 57,7 % | 97,1 % |
| Este adaptador | 8,8M (1,75 %) | 84,9 % | 74,0 % | 98,8 % |

La exactitud de ejecucion compara los resultados de la consulta predicha y la de referencia en tres bases SQLite con semillas distintas, y solo cuenta como correcta si coinciden en las tres. El autor advierte que parte de la mejora se debe a que el modelo aprende convenciones del dataset, como copiar literalmente valores de la pregunta, lo que transfiere menos a bases con convenciones distintas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B ocupa aproximadamente 1 GB en fp16; con el adaptador y el tokenizador, el uso total ronda 1-2 GB en GPU. En cuantizacion de 4 bits podria bajar por debajo de 1 GB, aunque la informacion disponible no especifica cuantizaciones probadas.
- GPU recomendadas: T4 (usada en el entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100 para lotes grandes. Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de ejecucion (text-to-SQL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B + 8,8M | no disponible | 84,9 % | apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct sin ajuste | 0,5B | no disponible | 50,7 % | apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct sin ajuste | 3B | no disponible | 57,3 % | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores text-to-SQL comparables en la informacion proporcionada. La comparativa se limita a los modelos evaluados por el autor bajo el mismo protocolo.

## Limitaciones y advertencias

- Entrenado solo con preguntas de una unica tabla y esquemas cortos; no evaluado en joins multi-tabla ni en esquemas largos.
- Solo cubre el dialecto SQLite; no se ha evaluado en otros dialectos como PostgreSQL, MySQL o T-SQL.
- Parte de la mejora refleja convenciones del dataset WikiSQL/sql-create-context, por lo que la transferencia a bases con convenciones distintas puede ser menor.
- El autor advierte explicitamente que no debe apuntarse a una base de datos de produccion sin revision humana del SQL generado.
- Riesgo de alucinacion: puede generar columnas o valores inexistentes en el esquema, aunque la tasa de SQL valido reportada es del 98,8 %.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen2.5-0.5B-Instruct.
- Limitacion de idioma: el ajuste esta orientado al ingles; el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset de entrenamiento.
- El adaptador requiere el formato de prompt exacto del entrenamiento (mensaje de sistema y usuario con esquema y pregunta); otros formatos pueden degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/khush-ahuja/qwen2.5-0.5b-text2sql-lora
- Repositorio GitHub (codigo, entrenamiento y evaluacion): https://github.com/khush-ahuja/Text2SQL-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
