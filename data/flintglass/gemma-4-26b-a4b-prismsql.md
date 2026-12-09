# flintglass/Gemma-4-26B-A4B-PrismSQL

## Resumen

Flintglass Gemma-4-26B-A4B-PrismSQL es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-26b-a4b-it, orientado exclusivamente a la generacion de SQL ejecutable sobre SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural. Lo desarrolla el usuario independiente flintglass y se distribuye con licencia Apache-2.0, lo que permite uso comercial sin restricciones. El modelo base es un transformer con arquitectura Mixture-of-Experts (MoE) de 26.000 millones de parametros totales y unos 4.000 millones activos por token.

El problema que aborda es el text-to-SQL de alta precision en entornos analiticos: consultas con multiples joins, subconsultas correlacionadas, operaciones de conjuntos, CTEs encadenadas, funciones de ventana y agregaciones complejas con HAVING. Segun la model card, el ajuste eleva la precision sobre el conjunto OOD PrismSQL-Hard del 88,70% al 91,77% y sobre el benchmark original SQLite-1000 del 79,30% al 82,40%, con una tasa de SQL crudo ejecutable del 100% en ambos conjuntos (frente al 43,3% y 0,0% del modelo base).

La relevancia actual reside en que consigue estos resultados con solo 4.000 millones de parametros activos, lo que reduce el coste de inferencia y permite despliegues en hardware mas modesto que los modelos densos comparables, manteniendo una latencia un 33% inferior a la del modelo base segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, base Gemma 4 |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B (segun model card; no se especifica el numero exacto de expertos ni el ratio de activacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M (16 GB) y Q5_K_M (18 GB) en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio derivado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B IT: un transformer multimodal con capas MoE, donde solo una fraccion de los expertos se activa por token (aproximadamente 4B de los 25,8B totales). El ajuste se realizo mediante LoRA SFT en BF16 durante una epoca, con rango r=32, alpha=64 y tasa de aprendizaje 8e-5, aplicado unicamente sobre las proyecciones de atencion y densas de texto. Los enrutadores MoE, los expertos y los codificadores multimodales se preservaron intactos, y el adaptador se fusiono posteriormente en safetensors BF16 limpios.

El corpus de entrenamiento es 100% Apache-2.0: flintglass/PrismSQL-Hard-Corpus mas una particion de entrenamiento SQLite verificada en ejecucion en vivo, con 15.686 ejemplos y sin solapamiento con las 1.717 consultas de test reservadas. No se menciona RLHF ni DPO; el entrenamiento es exclusivamente SFT supervisado sobre pares esquema-pregunta-SQL validados contra SQLite en memoria.

## Capacidades

- Generacion de SQL ejecutable para SQLite a partir de esquema DDL y pregunta en lenguaje natural.
- Cobertura de seis categorias analiticas: multiples joins, subconsultas correlacionadas, operaciones de conjuntos (UNION/INTERSECT/EXCEPT), CTEs multi-paso, funciones de ventana (OVER/PARTITION BY/RANK) y agregaciones complejas con HAVING.
- Cumplimiento estricto de formato: salida solo de SQL, sin explicaciones, con tasa de SQL crudo ejecutable del 100% en los conjuntos evaluados.
- Modo sin razonamiento explicito: la generacion recomendada usa enable_thinking=False; la model card no detalla un modo thinking activable.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque no se documenta su uso para text-to-SQL.
- Soporte de plantilla de chat conversacional via apply_chat_template.
- Idioma: unicamente ingles.

## Casos de uso

- Asistentes de analitica de autoservicio: el modelo traduce preguntas de negocio en ingles a consultas SQLite ejecutables contra el esquema de un data mart, con salida limpia que puede enviarse directamente al motor sin postprocesado.
- Generacion de informes automatizados: integrado en un pipeline que recibe DDL y preguntas parametrizadas, produce consultas con funciones de ventana y CTEs para calcular rankings, variaciones temporales y agregados por region.
- Herramientas de BI embebidas: al producir SQL crudo ejecutable en el 100% de los casos evaluados, reduce la necesidad de un validador o corrector posterior en la cadena de generacion.
- Migracion y refactorizacion de consultas: dado un esquema y una descripcion funcional, el modelo redacta consultas equivalentes con subconsultas correlacionadas u operaciones de conjuntos segun el requisito.
- Educacion y formacion en SQL: genera consultas de referencia para ejercicios sobre esquemas didacticos, cubriendo patrones avanzados como HAVING y window functions.
- Evaluacion de esquemas y cobertura de tests: sirve como generador de consultas de referencia para construir suites de pruebas de regresion SQL sobre bases SQLite.
- Despliegue local con cuantizacion: las versiones GGUF Q4_K_M (16 GB) y Q5_K_M (18 GB) permiten ejecutar el modelo en estaciones de trabajo sin GPU de centro de datos para tareas de generacion de SQL offline.

## Benchmarks y rendimiento

Resultados verificados por el autor con decodificacion greedy (do_sample=False, enable_thinking=False) y comparacion de conjuntos de resultados contra SQLite en memoria:

| Benchmark | Tareas | Base gemma-4-26b-a4b-it | PrismSQL | Delta | SQL crudo ejecutable (base -> ajustado) | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Original SQLite-1000 | 1.000 | 79,30% | 82,40% | +3,10 pts | 43,3% -> 100,0% | 37,4 -> 29,5 (-21%) |
| OOD PrismSQL-Hard | 717 | 88,70% | 91,77% | +3,07 pts | 0,0% -> 100,0% | 169,3 -> 150,9 (-11%) |
| Media macro 2 suites | 1.717 | 84,00% | 87,08% | +3,08 pts | — | -33% de latencia |

Desglose por categoria en PrismSQL-Hard:

| Categoria analitica | Base | PrismSQL | Delta |
|---|---:|---:|---:|
| Multiples joins | 94,37% | 96,88% | +2,51 pts |
| Subconsultas correlacionadas | 90,70% | 93,02% | +2,32 pts |
| Operaciones de conjuntos | 88,24% | 91,18% | +2,94 pts |
| CTEs multi-paso | 88,33% | 90,83% | +2,50 pts |
| Funciones de ventana | 82,79% | 88,52% | +5,73 pts |
| Agregacion compleja y HAVING | 85,59% | 88,14% | +2,55 pts |

La model card cita como referencias de leaderboard en PrismSQL-Hard: GPT-OSS-120B (92,61%), Qwen3.8-27B (91,91%), Gemma-4-31B-IT (91,49%), Qwen3.6-35B-A3B (90,38%) y DeepSeek-V3.2 (89,68%). El autor advierte que el conjunto de test PrismSQL-Hard comparte el mismo generador sintetico que el split de entrenamiento (esquemas y consultas disjuntos, pero no OOD humano independiente).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52 GB para los pesos completos (25,8B parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion GGUF: 16 GB (Q4_K_M) y 18 GB (Q5_K_M) segun la model card.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 pueden alojar las versiones GGUF Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo con cuantizacion GGUF; en BF16 requiere GPU de centro de datos o multiples GPU.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / llama-cli para GGUF, y previsiblemente vLLM o TGI (no confirmado en la informacion disponible).
- Rendimiento: el autor reporta una reduccion del 33% en latencia total (wall-clock) respecto al modelo base, con reduccion de tokens generados del 21% en SQLite-1000 y del 11% en PrismSQL-Hard. No se publican cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PrismSQL-Hard | Media macro | Licencia |
|---|---|---:|---:|---:|---|
| Gemma-4-26B-A4B-PrismSQL | 25,8B (4B activos) | no disponible | 91,77% | 87,08% | Apache-2.0 |
| flintglass/PrismSQL-27B-v2 (denso) | ~27B | no disponible | 90,38% | 86,19% | no disponible |
| flintglass/PrismSQL-35B-A3B-v2 (MoE) | ~35B (3B activos) | no disponible | 88,28% | 85,09% | no disponible |
| Gemma-4-31B-IT (referencia leaderboard) | ~31B | no disponible | 91,49% | no disponible | no disponible |
| Qwen3.8-27B (referencia leaderboard) | ~27B | no disponible | 91,91% | no disponible | no disponible |

Los datos de los modelos de referencia provienen del leaderboard citado en la model card; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; no se garantiza calidad en otros idiomas.
- Especializado exclusivamente en SQLite: no se ha validado su comportamiento en PostgreSQL, MySQL, BigQuery ni otros dialectos.
- El conjunto de test PrismSQL-Hard procede del mismo generador sintetico que el entrenamiento (esquemas y consultas disjuntos), por lo que la metrica no equivale a una evaluacion OOD humana independiente; el autor lo advierte explicitamente.
- Riesgo de alucinacion en esquemas desconocidos: puede referenciar tablas o columnas inexistentes si el DDL no es claro o esta incompleto.
- El ajuste se limita a capas de atencion y densas de texto; las capacidades multimodales no se han reentrenado ni evaluado para esta tarea.
- La tasa del 100% de SQL crudo ejecutable se mide sobre los conjuntos evaluados; no implica correccion semantica universal en produccion.
- Licencia Apache-2.0 sin restricciones comerciales, pero el modelo base Gemma 4 puede tener terminos adicionales que conviene revisar antes de un despliegue comercial.
- No se documenta la longitud de contexto soportada; para esquemas muy extensos el comportamiento es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Variante densa: https://huggingface.co/flintglass/PrismSQL-27B-v2
- Variante MoE 35B: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- Suite Flintglass: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract, https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGuard, https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify
- Dataset complementario: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
