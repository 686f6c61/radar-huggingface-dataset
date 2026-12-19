# asifsyed67/qwen3-4b-text2sql

## Resumen

`asifsyed67/qwen3-4b-text2sql` es un ajuste fino (LoRA fusionado) del modelo Qwen/Qwen3-4B orientado a la generacion de consultas SQL a partir de un esquema de tabla y una pregunta en lenguaje natural (text-to-SQL). Lo publica el usuario asifsyed67 en Hugging Face bajo licencia Apache 2.0 y esta entrenado sobre el dataset `b-mc2/sql-create-context`, con 78.377 ejemplos durante una epoca.

El modelo parte de la arquitectura transformer de Qwen3-4B (4.000 millones de parametros, modelo denso) y se especializa en una tarea concreta: dado un `CREATE TABLE` y una pregunta en ingles, devolver unicamente la consulta SQL. Segun la model card, mejora el exact match del modelo base del 48,5% al 89,5% en 200 preguntas reservadas del mismo dataset.

Es relevante como ejemplo de especializacion ligera y barata (LoRA r=16 sobre todas las capas lineales) de un modelo abierto pequeno para una tarea de codigo estructurado, desplegable en hardware de consumo. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor advierte de que la evaluacion se hizo sobre una particion del mismo dataset de entrenamiento, por lo que las cifras pueden no generalizar a esquemas o dominios distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) con adaptador LoRA fusionado |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 8,1 GB |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | b-mc2/sql-create-context |
| Metodo de ajuste | LoRA (r=16, todas las capas lineales), fusionado en los pesos base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con 4.000 millones de parametros y soporte nativo de plantilla de chat con modo de razonamiento (etiquetas think). El ajuste se realizo con LoRA de rango 16 aplicado a todas las capas lineales, sobre 78.377 ejemplos del dataset `b-mc2/sql-create-context`, durante 1 epoca, con batch size 8 y learning rate 2e-4. Posteriormente el adaptador se fusiono en los pesos base, de modo que el repositorio contiene un modelo estandar cargable con `AutoModelForCausalLM`.

La model card indica que el prompt de sistema recomendado es "You write SQL. Given a table schema and a question, reply with only the SQL query." y que conviene invocar la generacion con `enable_thinking=False`, ya que de lo contrario la respuesta comienza con un bloque think vacio. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal; la informacion disponible no detalla la composicion exacta del dataset mas alla de su identificador.

## Capacidades

- Generacion de consultas SQL a partir de un esquema de tabla (`CREATE TABLE`) y una pregunta en ingles.
- Salida restringida a la consulta SQL cuando se usa el prompt de sistema indicado por el autor.
- Soporte de plantilla de chat conversacional (`apply_chat_template`) con roles system/user.
- Modo de razonamiento desactivable mediante `enable_thinking=False` (hereda las etiquetas think de Qwen3-4B).
- Capacidades generales de generacion de texto y codigo heredadas del modelo base Qwen3-4B.
- No se documenta soporte de tool calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistentes de analitica para bases de datos relacionales: el modelo traduce preguntas de negocio en ingles a SQL sobre un esquema dado, util en herramientas internas de BI donde el usuario no conoce el esquema.
- Generacion de consultas en pipelines de datos: integrado en un servicio que recibe el DDL de una tabla y una pregunta, devuelve la consulta para ejecutarla contra un motor SQL y validar el resultado.
- Educacion y formacion en SQL: el modelo puede servir como generador de consultas de referencia para comparar con las respuestas de estudiantes en ejercicios sobre esquemas sencillos.
- Prototipado rapido de interfaces de consulta en lenguaje natural: al ser un modelo de 4.000 millones de parametros, se puede desplegar en una GPU de consumo para demos de text-to-SQL sin depender de APIs externas.
- Generacion de consultas para esquemas sinteticos o de test: util en pruebas automatizadas donde se necesitan consultas SQL variadas sobre tablas generadas.
- Base para ajustes posteriores en dominios especificos: al estar bajo Apache 2.0 y en formato transformers, se puede reentrenar con LoRA sobre esquemas propios (por ejemplo, esquemas de un ERP o de un data warehouse interno) partiendo de este checkpoint.

## Benchmarks y rendimiento

La model card reporta exact match estricto sobre 200 preguntas reservadas de `b-mc2/sql-create-context`:

| Modelo | Exact match |
|---|---|
| Qwen/Qwen3-4B | 48,5% |
| asifsyed67/qwen3-4b-text2sql | 89,5% |

El autor advierte de que el exact match es estricto (una consulta correcta escrita de forma distinta a la referencia cuenta como incorrecta) y de que las preguntas de test son una particion aleatoria del mismo dataset, por lo que se parecen a los datos de entrenamiento. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,1 GB en safetensors, lo que corresponde a pesos en precision de 16 bits para 4.000 millones de parametros. En fp16 se necesitan aproximadamente 8-9 GB de VRAM mas el espacio para el contexto; en cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mayor throughput; RTX 4090 o RTX 3090 para inferencia en fp16 con comodidad.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (RTX 3070/4060 Ti 16 GB, RTX 4080, RTX 4090) y en tarjetas de 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (el repo esta marcado como `endpoints_compatible`), vLLM, llama.cpp u Ollama si se generan conversiones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asifsyed67/qwen3-4b-text2sql | 4.000 M | No disponible | Text-to-SQL (LoRA sobre Qwen3-4B) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B | 4.000 M | No disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros modelos text-to-SQL de ~4B | No disponible | No disponible | Text-to-SQL | No disponible | No disponible |

La comparativa directa con el modelo base muestra la mejora en exact match (48,5% a 89,5%) sobre el dataset de evaluacion. No se dispone de datos de otros modelos especializados en text-to-SQL de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion limitada: las cifras de exact match provienen de 200 preguntas de la misma distribucion que el entrenamiento (`b-mc2/sql-create-context`), por lo que el rendimiento en esquemas reales, dominios distintos o dialectos SQL diferentes puede ser notablemente inferior.
- Solo ingles: el modelo esta etiquetado unicamente para `en`; las preguntas en castellano u otros idiomas no estan soportadas de forma declarada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir columnas, tablas o funciones SQL inexistentes en el esquema proporcionado; se recomienda validar la consulta antes de ejecutarla.
- Modo de razonamiento: si no se pasa `enable_thinking=False`, la salida incluye un bloque think vacio que puede romper consumidores que esperan SQL puro.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B y el dataset `b-mc2/sql-create-context` tienen sus propias condiciones que conviene revisar antes de un despliegue en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion ni mantenimiento continuado.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a esquemas mal formados o preguntas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asifsyed67/qwen3-4b-text2sql
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset b-mc2/sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
