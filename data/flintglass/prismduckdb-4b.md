# flintglass/PrismDuckDB-4B

## Resumen

PrismDuckDB-4B es un adaptador LoRA PEFT desarrollado por flintglass especializado en SQL analitico para DuckDB, orientado a consultas OLAP complejas. Se obtiene por ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B (4B parametros) sobre el corpus sintetico flintglass/PrismDuckDB-Hard-Corpus, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de prueba retenida.

La propuesta resulta relevante porque demuestra que un adaptador ligero de 0,2 GB puede elevar la tasa de acierto Pass@1 en consultas DuckDB verificadas con bases de datos adversariales ocultas del 9,60 % al 34,80 %, superando en la practica a modelos mucho mayores (GPT-OSS-120B, DeepSeek-V3.2, Qwen3.8-27B) dentro del dominio especifico de SQL analitico.

El entrenamiento utiliza LoRA sobre el modelo base, con seleccion de checkpoint restringida a validacion (best_epoch=2). El proyecto incluye ademas una version GGUF Q4_K_M de 2,55 GB para su despliegue con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer denso Qwen/Qwen3.5-4B (arquitectura interna del base no detallada) |
| Parametros totales | Aproximadamente 4B en el modelo base; tamano del adaptador no disponible (repo 0,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version independiente); adaptador PEFT en safetensors |
| Idiomas soportados | No disponibles en la informacion |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT safetensors (adapter_model.safetensors); GGUF Q4_K_M en el repo hermano |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT/LoRA sobre el modelo Qwen/Qwen3.5-4B, sin cambios en la arquitectura base del transformer. El ajuste se realiza sobre el corpus flintglass/PrismDuckDB-Hard-Corpus, generado de manera sintetica con google/gemma-4-26b-a4b-it y verificado ejecutando cada consulta en DuckDB real contra bases de datos semilla visibles y bases de datos adversariales ocultas (valores NULL, empates exactos, joins sin coincidencia, timestamps frontera y claves duplicadas).

La seleccion de checkpoint se ha hecho estrictamente por validacion (best_epoch=2), sin emplear el conjunto hard_test. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de SQL analitico moderno compatible con DuckDB (agregaciones, joins, ventanas, CTEs, funciones DuckDB).
- Razonamiento de consultas complejas con verificacion de resultados sobre bases de datos.
- Inferencia dentro de un modelo base Qwen3.5-4B con capacidades generales de generacion de texto y codigo heredadas del base.
- Soporte de tool calling y agentes: no documentado de forma explicita en la model card.
- Capacidades multilingues: no documentadas especificamente; depende del base Qwen3.5-4B.
- Capacidades especiales: reduccion media de tokens de salida del 20,1 % frente al base (462,7 vs 579,3 tokens promedio) en las tareas evaluadas.

## Casos de uso

- Asistencia SQL sobre DuckDB en entornos analiticos locales: traducir preguntas de negocio a consultas DuckDB, ejecutarlas sobre ficheros y bases en memoria, y validar resultados dentro del propio motor, aprovechando que el adaptador se entreno con verificacion ejecutada.
- Copilotos en notebooks de ciencia de datos: generacion de consultas OLAP sobre dataframes exportados a DuckDB, con sintaxis moderna y menor verborrea (menor consumo de tokens de salida).
- Automatizacion de informes periodicos: produccion de consultas de agregacion y ventanas para pipelines ETL/ELT donde el motor de analisis es DuckDB, sin necesidad de un LLM grande en dominio.
- Integracion en IDEs o editores de datos: autocompletado y reescritura de consultas SQL complejas, incluyendo joins externos y manejo de NULL, con un coste de inferencia reducido al estar sobre un modelo de 4B.
- Formacion y ensenanza de SQL analitico: ejemplo de consultas correctas y ejecutables (76,2 % de ejecucion limpia) sobre esquemas sinteticos, util para generar materiales de ensenanza revisables.
- Despliegue en hardware modesto con Ollama o llama.cpp mediante el GGUF Q4_K_M: tareas de generacion SQL offline en portatiles o estaciones de trabajo sin GPU dedicada.
- Prototipado de agentes de analitica: el adaptador puede utilizarse como componente de un pipeline con function calling alrededor de DuckDB para responder preguntas de negocio paso a paso.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre hard_test (n=500, evaluacion identica para base y modelo ajustado):

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 37,40 % | 78,4 % | 54,2 % | 37,4 % | 586,5 |
| PrismDuckDB-4B (4B) | 34,80 % | 76,2 % | 46,8 % | 34,8 % | 462,7 |
| GPT-OSS-120B | 33,80 % | 69,8 % | 48,4 % | 33,8 % | 1.855,2 |
| DeepSeek-V3.2 | 33,20 % | 72,2 % | 45,6 % | 33,2 % | 502,5 |
| Qwen3.8-27B | 32,20 % | 75,2 % | 49,8 % | 32,2 % | 573,6 |
| Qwen3.6-35B-A3B | 28,20 % | 64,2 % | 40,2 % | 28,2 % | 696,6 |
| Qwen3.5-4B (base identico) | 9,60 % | 36,6 % | 15,6 % | 9,6 % | 579,3 |

Mejoras del adaptador frente al base: +25,20 puntos en Pass@1 (9,60 % a 34,80 %), tasa de ejecucion limpia de 36,6 % a 76,2 % y reduccion de tokens de salida del 20,1 % (579,3 a 462,7).

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra publicada. Como referencia, un modelo base de 4B en bf16 consume aproximadamente 8-9 GB de VRAM; en cuantizacion Q4_K_M (GGUF de 2,55 GB en disco) se estima en torno a 3-4 GB de VRAM o RAM al cargar.
- GPU recomendadas: no especificadas por el autor; el modelo cabe en cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060 8 GB o superior) en cuantizacion, y tambien en A100, H100, L4 o L40S para despliegue en servidor.
- Cabe en GPU consumer: si, en configuraciones con 6-8 GB de VRAM o mas al usar el GGUF Q4_K_M; en bf16 requiere una GPU con 10-12 GB o mas.
- Opciones de despliegue: PEFT + transformers (cargando el adaptador sobre Qwen3.5-4B), llama.cpp y Ollama (via flintglass/PrismDuckDB-4B-GGUF). vLLM y TGI: no documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Pass@1 DuckDB | Exec Rate | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismDuckDB-4B | 4B base + adaptador | 34,80 % | 76,2 % | Apache-2.0 | Hugging Face (adaptador PEFT y GGUF) |
| Gemma-4-31B-IT | 31B | 37,40 % | 78,4 % | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | 33,20 % | 72,2 % | no disponible en la informacion | Hugging Face |
| Qwen3.8-27B | 27B | 32,20 % | 75,2 % | no disponible en la informacion | Hugging Face |
| Qwen3.5-4B (base identico) | 4B | 9,60 % | 36,6 % | Apache-2.0 | Hugging Face |

Frente a los modelos comparados, PrismDuckDB-4B se situa en segundo lugar en Pass@1 en el dominio SQL de DuckDB y con el menor consumo medio de tokens de salida (462,7) entre los modelos de mayor tamano, dado que los otros son modelos generalistas de 27B o mas.

## Limitaciones y advertencias

- El benchmark se centra en esquemas analiticos en memoria; el I/O externo (S3, Parquet) y las extensiones de DuckDB quedan fuera de la distribucion evaluada, por lo que el rendimiento en esos escenarios no esta garantizado.
- El corpus de entrenamiento es sintetico, generado con otro modelo (google/gemma-4-26b-a4b-it) y verificado en DuckDB; puede existir un sesgo hacia los patrones de esquema y de pregunta presentes en ese corpus.
- Riesgo de alucinacion: aunque se reduce frente al base, aproximadamente dos tercios de las consultas en hard_test no pasan Pass@1; en produccion requiere revision y ejecucion en el motor de base de datos.
- No hay datos publicados sobre sesgos sociales, idiomas distintos del ingles o rendimiento fuera del dominio SQL; el modelo esta pensado exclusivamente para tareas de SQL analitico DuckDB.
- Restricciones de licencia: el adaptador se publica bajo Apache-2.0, pero el uso comercial debe revisarse tambien frente a la licencia del modelo base Qwen/Qwen3.5-4B.
- El repositorio principal contiene solo el adaptador (0,2 GB); para inferencia independiente es necesario cargar el modelo base de 4B o usar la variante GGUF.
- No se documentan tasas de fallo en contextos muy largos, ya que el contexto del modelo no aparece especificado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismDuckDB-4B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismDuckDB-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Modelos comparados citados en la model card: https://huggingface.co/google/gemma-4-31b-it , https://huggingface.co/openai/gpt-oss-120b , https://huggingface.co/deepseek/deepseek-v3.2 , https://huggingface.co/qwen/qwen3.5-27b , https://huggingface.co/qwen/qwen3.6-35b-a3b
- Paper o blog del autor: no disponible
