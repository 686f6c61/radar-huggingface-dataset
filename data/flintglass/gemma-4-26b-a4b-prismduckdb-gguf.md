# flintglass/Gemma-4-26B-A4B-PrismDuckDB-GGUF

## Resumen

Gemma-4-26B-A4B-PrismDuckDB-GGUF es la version cuantizada en GGUF (Q4_K_M, 15,64 GB) del ajuste fino flintglass/Gemma-4-26B-A4B-PrismDuckDB, un especialista en SQL analitico para DuckDB desarrollado por flintglass a partir de google/gemma-4-26b-a4b-it. El modelo base es un transformer de mezcla de expertos (MoE) con 25.233.142.046 parametros totales y, segun la model card, 4B activos por token. El ajuste se realizo sobre el corpus sintetico flintglass/PrismDuckDB-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado), con cada consulta verificada en vivo contra DuckDB sobre bases semilla visibles y bases adversariales ocultas.

El objetivo es resolver un problema concreto de los pipelines de datos: generar consultas DuckDB correctas ante casos dificiles (NULLs, empates exactos, joins sin correspondencia, timestamps en fronteras y claves duplicadas). Segun los datos de la model card, el ajuste sube el Pass@1 en el test reservado del 38,80% al 48,20% (+9,40 puntos), mejora la tasa de ejecucion limpia del 68,0% al 84,8% y reduce el numero medio de tokens de salida de 1.022,9 a 539,4 (+47,3% menos). La version GGUF permite desplegarlo con llama.cpp y Ollama en hardware de consumo, lo que resulta relevante para equipos de analitica que quieren un asistente SQL local y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) heredada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | 4B (indicado en la model card como 4B active) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26b-a4b-it: un transformer con mezcla de expertos de 25.233.142.046 parametros totales y aproximadamente 4B activos por token, lo que permite una inferencia mas barata que la que corresponderia al total de parametros. Sobre el base se aplico un adaptador LoRA (publicado como flintglass/Gemma-4-26B-A4B-PrismDuckDB) entrenado exclusivamente con el dataset sintetico flintglass/PrismDuckDB-Hard-Corpus, que contiene 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado (hard_test). El corpus se genero con el propio google/gemma-4-26b-a4b-it y se verifico en vivo contra DuckDB. La seleccion de checkpoint fue estricta y solo con validacion (best_epoch=2).

La innovacion tecnica del ajuste es el protocolo de verificacion: cada consulta se ejecuta contra bases de datos semilla visibles y contra bases ocultas adversariales con NULLs, empates exactos, joins sin coincidencia, timestamps en frontera y claves duplicadas, y se compara el resultado exacto. Todo el pipeline, el corpus y los pesos derivados se distribuyen bajo Apache-2.0. No se documentan en la informacion disponible datos sobre RLHF, DPO, numero total de tokens de entrenamiento ni composicion detallada del dataset mas alla de las cifras citadas.

## Capacidades

- Generacion de SQL analitico para DuckDB, con enfasis en casos dificiles: NULLs, empates, joins sin correspondencia, timestamps en frontera y claves duplicadas.
- Razonamiento multi-paso aplicado a consultas: la mejora en pass@1 (38,80% a 48,20%) con menos tokens de salida sugiere un razonamiento mas directo que el base.
- Generacion de consultas mas concisas: reduccion del 47,3% en tokens de salida medios (1.022,9 a 539,4).
- Soporte conversacional (tag "conversational" en el repo de Hugging Face).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio o modo thinking: no documentados en la informacion proporcionada.

## Casos de uso

- Asistente de analitica local con DuckDB: el modelo puede recibir el esquema y la pregunta en lenguaje natural y devolver una consulta DuckDB ejecutable, gracias a su entrenamiento especifico con verificacion en vivo contra bases de datos reales. Se puede desplegar en el propio equipo del analista con Ollama, sin enviar datos a un proveedor externo.
- Generacion de consultas en pipelines de BI y reporting: dado que la tasa de ejecucion limpia es del 84,8%, es adecuado para pre-generar consultas en procesos batch que luego se validan contra DuckDB antes de ejecutarse, reduciendo el trabajo manual de escribir SQL para cada metrica.
- Revision y correccion de SQL existente: el modelo puede recibir una consulta que falle o devuelva resultados sospechosos y proponer una version corregida, porque su entrenamiento incluye casos adversariales con NULLs, ties y keys duplicadas que son fuente habitual de errores.
- Atencion a desarrolladores de datos: como asistente en el editor o en un chat interno para explicar por que una consulta DuckDB da un resultado inesperado (por ejemplo, un join que se expande por claves duplicadas), apoyandose en los tags de Ollama y llama.cpp para integrarlo en herramientas locales.
- Prototipado de cuadros de mando sobre ficheros Parquet o en memoria: el modelo puede generar consultas sobre esquemas analiticos autocontenidos en memoria, su distribucion evaluada. No obstante, la model card advierte que I/O externo a S3/Parquet y extensiones de DuckDB quedan fuera de la distribucion evaluada y deben validarse aparte.
- Docencia y formacion en SQL analitico: los ejemplos verificados del corpus son utiles para generar ejercicios con soluciones comprobadas; el modelo puede proponer variantes de una consulta que usen ASOF JOIN, QUALIFY o ventanas, y luego verificarse contra una base de prueba.
- Generacion masiva con coste contenido: al reducir un 47,3% los tokens de salida y usar 4B parametros activos sobre un GGUF de 15,64 GB en Q4_K_M, el coste por consulta generada es sustancialmente menor que el de un modelo denso de 26B, lo que lo hace adecuado para reescribir lotes grandes de consultas.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al adaptador flintglass/Gemma-4-26B-A4B-PrismDuckDB sobre el hard_test reservado (n=500). La version GGUF Q4_K_M es una cuantizacion de ese adaptador; la informacion disponible no detalla una evaluacion separada de la cuantizacion.

| Modelo | All-DuckDB Pass@1 | Exec rate | Visible pass | Hidden pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismDuckDB (26B MoE / 4B activos) | 48,20% | 84,8% | 63,4% | 48,2% | 539,4 |
| Base identico (google/gemma-4-26b-a4b-it) | 38,80% | 68,0% | 52,8% | 38,8% | 1.022,9 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 33,80% | 69,8% | 48,4% | 33,8% | 1.855,2 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |

Resumen de la comparativa del autor: el ajuste mejora el Pass@1 de 38,80% a 48,20% (+9,40 puntos), la tasa de ejecucion limpia de 68,0% a 84,8% y reduce los tokens medios de 1.022,9 a 539,4 (+47,3% de reduccion). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 15,64 GB, por lo que conviene disponer de al menos ~17-18 GB de VRAM para cargar pesos mas cache KV; con offload de capas a CPU se puede reducir el requisito de VRAM a costa de latencia.
- Compatible con GPU de consumo de 24 GB (por ejemplo RTX 4090 o RTX 3090) si se usa Q4_K_M completo en VRAM; en GPU de 16 GB es necesario descargar parte de las capas a CPU con llama.cpp.
- GPU profesionales recomendadas: A100/H100 para despliegues con concurrencia, aunque por los 4B parametros activos el modelo no necesita esas GPUs para uso individual.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) y Ollama, segun los ejemplos de la model card; el repo incluye el tag endpoints_compatible, por lo que es compatible con servidores de inferencia tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card solo indica un promedio de 539,4 tokens de salida por consulta en el test reservado, sin medidas de latencia ni tokens por segundo.
- Tamanos de repo y fichero: repo de 16,8 GB; unico GGUF Q4_K_M de 15,64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 All-DuckDB | Exec rate | Tokens medios | Licencia | Distribucion |
|---|---|---:|---:|---:|---|---|
| Gemma-4-26B-A4B-PrismDuckDB-GGUF (este) | 25,23B totales / 4B activos | 48,20% | 84,8% | 539,4 | Apache-2.0 | GGUF Q4_K_M, 15,64 GB |
| google/gemma-4-26b-a4b-it (base) | 25,23B totales / 4B activos | 38,80% | 68,0% | 1.022,9 | No disponible en la info | No disponible en la info |
| google/gemma-4-31b-it | No disponible en la info | 37,40% | 78,4% | 586,5 | No disponible en la info | No disponible en la info |
| openai/gpt-oss-120b | No disponible en la info | 33,80% | 69,8% | 1.855,2 | No disponible en la info | No disponible en la info |
| deepseek/deepseek-v3.2 | No disponible en la info | 33,20% | 72,2% | 502,5 | No disponible en la info | No disponible en la info |
| qwen/qwen3.5-27b | No disponible en la info | 32,20% | 75,2% | 573,6 | No disponible en la info | No disponible en la info |
| qwen/qwen3.6-35b-a3b | No disponible en la info | 28,20% | 64,2% | 696,6 | No disponible en la info | No disponible en la info |

Advertencia sobre esta comparativa: los datos provienen de la propia model card del autor y miden una tarea sintetica autocontenida; la ventaja frente a modelos mucho mayores como gpt-oss-120b se circunscribe a esa distribucion evaluada y no puede extrapolarse a capacidades generales. Los datos de parametros, contexto, rendimiento general y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion acotada: los benchmarks son sinteticos y autocontenidos en esquemas analiticos en memoria; el autor declara explicitamente que el I/O externo a S3/Parquet y las extensiones de DuckDB quedan fuera de la distribucion evaluada.
- Los resultados del GGUF Q4_K_M no se presentan por separado: los numeros publicados corresponden al adaptador flintglass/Gemma-4-26B-A4B-PrismDuckDB; la cuantizacion a 4 bits puede degradar ligeramente el Pass@1 y la tasa de ejecucion respecto al adaptador sin cuantizar.
- Tasa de ejecucion limpia del 84,8%: implica que aproximadamente 1 de cada 6 consultas generadas no se ejecuta limpia en el test reservado; conviene validar o ejecutar con tolerancia a fallos en produccion.
- Pass@1 del 48,20% en el test reservado: para consultas dificiles, cerca de la mitad de las generaciones no producen el resultado exacto; el modelo es mas util como asistente o como generador de primeros candidatos que como fuente unica de verdad.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar nombres de tablas, columnas o funciones de DuckDB. No hay documentacion explicita sobre mitigaciones.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles en la informacion proporcionada.
- Longitud de contexto: no disponible en la informacion proporcionada; para esquemas y consultas largas hay que validar empricamente el limite efectivo.
- Licencia: Apache-2.0, lo que permite uso comercial, modificacion y redistribucion. No obstante, los datos de entrenamiento son sinteticos, generados con el propio modelo base, y no se documenta evaluacion fuera de la tarea SQL de DuckDB.
- Adopcion y calidad del repo: 0 descargas y 0 likes en el momento de los metadatos; el autor indica "Wave 54", lo que sugiere una serie de experimentos y un modelo orientado a investigacion mas que a produccion estable. Conviene contrastar con el modelo base cuando la tarea no sea SQL.
- Artefactos de sintesis: la model card advierte del regimen de datos sinteticos y de que la verificacion se realizo en DuckDB en vivo; no se ha publicado una evaluacion independiente por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDuckDB-GGUF
- Adaptador LoRA origen: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismDuckDB
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Ejemplo de uso con Ollama: `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismDuckDB-GGUF:Q4_K_M`
- Ejemplo de uso con llama.cpp: `llama-cli -hf flintglass/Gemma-4-26B-A4B-PrismDuckDB-GGUF:Q4_K_M -p "..."`
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
