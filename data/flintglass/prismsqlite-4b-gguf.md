# flintglass/PrismSQLite-4B-GGUF

## Resumen

PrismSQLite-4B-GGUF es la distribucion en formato GGUF (cuantizacion Q4_K_M) de PrismSQLite-4B, un ajuste fino (PEFT LoRA) del modelo denso Qwen/Qwen3.5-4B de aproximadamente 4.200 millones de parametros, publicado por el usuario flintglass. El modelo esta especializado en tareas de sistemas de bases de datos SQLite 3.40+: generacion de consultas SQL, DDL, DML y scripts de triggers, con un enfoque declarado en la verificacion de ejecucion contra dos bases de datos (una visible y otra oculta adversarial).

Su relevancia radica en que, segun los datos publicados por el autor, un modelo de 4B denso alcanza un 58,00% de Pass@1 en la evaluacion hard_test (n=500), frente al 24,40% del modelo base Qwen/Qwen3.5-4B, con una reduccion del 45,7% en tokens de salida. El repositorio ocupa 2,7 GB y el archivo GGUF principal es de 2,55 GB, lo que permite ejecutarlo en GPU de consumo y en CPU mediante llama.cpp u Ollama.

La ficha se centra en la version GGUF, pensada para despliegue local; el adaptador LoRA original se distribuye en flintglass/PrismSQLite-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (ajuste fino PEFT LoRA de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en el ejemplo de llama-server del autor; no disponible en la model card como especificacion formal |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo PrismSQLite-4B-Q4_K_M.gguf, 2,55 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante adaptador PEFT LoRA sobre Qwen/Qwen3.5-4B, un transformer denso de unos 4.200 millones de parametros. El repositorio GGUF contiene unicamente la cuantizacion Q4_K_M de los pesos fusionados; el adaptador original se encuentra en flintglass/PrismSQLite-4B.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico flintglass/PrismSQLite-Hard-Corpus, generado segun el autor con el modelo Apache-2.0 google/gemma-4-26b-a4b-it. Cada consulta y cada script DDL/DML/trigger se ejecuto en vivo contra SQLite 3.40+ con PRAGMA foreign_keys = ON, cubriendo FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas STRICT, UPSERT ... RETURNING y triggers, tanto en una base de datos visible como en una base oculta adversarial. La seleccion del checkpoint se hizo estrictamente con el conjunto de validacion (best_epoch=1). No se informa del numero total de tokens de entrenamiento, de la composicion detallada del dataset ni del uso de RLHF o DPO; solo se indica el etiquetado como "execution-verified".

## Capacidades

- Generacion de consultas SQL para SQLite 3.40+, con enfasis en sintaxis avanzada: FTS5, JSON1, funciones de ventana, CTEs recursivas, tablas STRICT, UPSERT ... RETURNING y triggers.
- Generacion de DDL, DML y scripts de triggers evaluados por ejecucion contra bases de datos reales.
- Razonamiento multi-paso orientado a resolver esquemas y restricciones de bases de datos.
- Modo conversacional (etiqueta proporcionada por el Hub: conversational), compatible con endpoints.
- El prompt de chat puede incluir etiquetas think segun la model card del modelo base; no se especifica un modo de razonamiento propio.
- Capacidad multilingue: no disponible (los idiomas soportados no se detallan).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Generacion de consultas SQL en herramientas de desarrollo: el modelo recibe un esquema SQLite y una pregunta en lenguaje natural y devuelve SQL ejecutable con sintaxis avanzada (ventanas, CTE recursivas). El ajuste a SQLite 3.40+ y la reduccion del 45,7% en tokens de salida segun el autor reducen latencia frente al modelo base.
- Automatizacion de migraciones y DDL: generar scripts de creacion y modificacion de tablas con restricciones STRICT, claves foraneas y triggers a partir de descripciones del esquema, verificables directamente con el motor SQLite.
- Busqueda de texto completo y consultas JSON: construir consultas FTS5 y JSON1 para aplicaciones de busqueda local o de analitica embebida, tareas para las que el entrenamiento cubrio explicitamente esos modulos.
- Integracion en asistentes locales de gestion de bases de datos: ejecucion via llama.cpp u Ollama en un equipo de desarrollo, con 2,55 GB en Q4_K_M, para ayudar a redactar y depurar SQL sin enviar datos fuera del entorno local.
- Generacion de scripts de triggers y logica de auditoria: redactar triggers con UPSERT ... RETURNING y otras construcciones soportadas, un ambito que la evaluacion adversarial del autor ejercita directamente.
- Evaluacion y benchmarking en investigacion: utilizar el modelo como referencia pequena para estudiar la verificacion por ejecucion sobre SQLite y comparar frente al modelo base, dado que el autor publica resultados base y ajustado con el mismo protocolo.

## Benchmarks y rendimiento

Resultados publicados por el autor en hard_test (n=500, configuracion identica base vs. ajustado, SQLite en memoria, 3.40+):

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| flintglass/PrismSQLite-4B (4B denso) | 58,00% | 100,0% | 58,2% | 58,0% | 377,4 |
| Gemma-4-31B-IT | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |
| Qwen/Qwen3.5-4B (base identico) | 24,40% | 100,0% | 24,4% | 24,4% | 694,6 |

Deltas informados por el autor entre base y ajustado: +33,60 puntos en All-SQLite Pass@1, pass rate visible/hidden de 24,4%/24,4% a 58,2%/58,0% y reduccion del 45,7% en tokens de salida promedio (694,6 a 377,4). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M pesa 2,55 GB; con la reserva de contexto y el overhead del runtime, se puede ejecutar en aproximadamente 3-4 GB de VRAM o incluso en CPU con llama.cpp.
- GPU de consumo: cabe en tarjetas con 6-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4070; tambien en 4 GB ajustando el contexto (el ejemplo del autor usa -c 8192).
- GPU para servidores: compatible con A100, H100 o L40 para despliegues con batching y concurrencia, aunque el tamano reducido hace innecesaria esa clase de hardware.
- Despliegue: llama.cpp (llama-server -hf flintglass/PrismSQLite-4B-GGUF:Q4_K_M --port 8080 -c 8192) y Ollama (ollama run hf.co/flintglass/PrismSQLite-4B-GGUF:Q4_K_M); tambien es compatible con endpoints. vLLM y TGI no se mencionan en la informacion disponible para esta distribucion GGUF.
- Latencia y throughput: no disponibles. El unico dato relacionado es la reduccion del 45,7% en tokens de salida promedio (377,4 frente a 694,6), que repercute en la latencia de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 SQLite (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| flintglass/PrismSQLite-4B-GGUF | 4,2B denso | 8192 (ejemplo) | 58,00% | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen3.5-4B (base) | 4,2B denso | No disponible | 24,40% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 57,80% | No disponible | Hugging Face |
| GPT-OSS-120B | 120B | No disponible | 52,20% | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | 51,20% | No disponible | Hugging Face |

La comparativa se limita a los resultados publicados por el autor en su propio hard_test; no hay cifras independientes en la informacion disponible. En esa evaluacion, el 4B ajustado supera en Pass@1 a modelos mucho mayores como Gemma-4-31B-IT, GPT-OSS-120B, Qwen3.6-35B-A3B y DeepSeek-V3.2, quedando por detras de Qwen3.8-27B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: aunque el entrenamiento y la evaluacion verifican la ejecucion contra SQLite, un modelo de 4B puede producir SQL sintacticamente valido pero semanticamente incorrecto en esquemas no vistos; el 58% de Pass@1 y el 42% de fallos restantes implican una tasa de error significativa.
- Alcance restringido: la evaluacion se realizo con SQLite 3.40+ en memoria, sin archivos externos ni extensiones cargables; el rendimiento en dialectos distintos de SQLite o con extensiones nativas no esta validado.
- Corpus 100% sintetico: los datos de entrenamiento son generados por otro modelo y verificados por ejecucion; puede haber sesgos heredados del generador no documentados.
- Idioma: la model card no detalla los idiomas soportados; el comportamiento en castellano no esta documentado.
- Licencia: Apache-2.0, sin restricciones de uso comercial conocidas, pero debe conservarse la atribucion y el texto de licencia.
- Despliegue: el repositorio publica solo Q4_K_M; no hay otras cuantizaciones (Q5, Q8, etc.) en la informacion disponible.
- Estado del modelo: 0 descargas y 0 likes en el momento de la consulta (creado el 30 de diciembre de 2026); los resultados son autoinformados por el autor y no han sido reproducidos por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQLite-4B-GGUF
- Adaptador LoRA original: https://huggingface.co/flintglass/PrismSQLite-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo generador del corpus (mencionado en la model card): google/gemma-4-26b-a4b-it
