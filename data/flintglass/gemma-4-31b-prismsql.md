# flintglass/Gemma-4-31B-PrismSQL

## Resumen

Flintglass Gemma-4-31B-PrismSQL es un ajuste fino especializado en text-to-SQL del modelo multimodal google/gemma-4-31b-it, desarrollado por el usuario flintglass. Su proposito es convertir enunciados en lenguaje natural, junto con un esquema de base de datos SQLite, en consultas SQL ejecutables, con enfasis en SQL analitico complejo: joins multiples, operaciones de conjuntos, funciones de ventana, CTEs y subconsultas correlacionadas. Con 31.273.086.512 parametros, se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se presenta como el nuevo referente de su familia, superando a los anteriores miembros del stack Flintglass (Gemma-4-26B-A4B-PrismSQL, PrismSQL-27B-v2 y PrismSQL-35B-A3B-v2) en los benchmarks internos del autor. Sobre el modelo base mejora 4,40 puntos en el conjunto SQLite-1000 original y 2,93 puntos en el conjunto fuera de distribucion PrismSQL-Hard, medido con ejecucion real contra SQLite en memoria y comparacion exacta de conjuntos de resultados.

La relevancia actual radica en que combina un modelo base multimodal de 31B con un entrenamiento ligero (LoRA SFT de una epoca) sobre un corpus verificado contra SQLite, logrando ganancias medibles en categorias analiticas dificiles sin degradar los codificadores de vision y audio del modelo original. Existe ademas una version cuantizada en GGUF (Q4_K_M de 18 GB y Q5_K_M de 21 GB) para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de google/gemma-4-31b-it); ajuste fino con LoRA SFT |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M (18 GB) y Q5_K_M (21 GB) en el repo GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it, un transformer multimodal (procesa texto e imagen, con pipeline image-text-to-text y codificadores de vision y audio). Sobre esa base se aplico un ajuste fino supervisado de una sola epoca en BF16 mediante LoRA con rango 32, alpha 64 y tasa de aprendizaje 6e-5, aplicado a las proyecciones densas y de atencion de texto. Los codificadores de vision y audio se preservaron intactos. Los adaptadores se fusionaron posteriormente en safetensors BF16 limpios.

Los datos de entrenamiento proceden en su totalidad del corpus Apache-2.0 flintglass/PrismSQL-Hard-Corpus mas un split de entrenamiento verificado contra SQLite en vivo, con 15.686 ejemplos y cero solapamiento con las 1.717 consultas de test reservadas. La evaluacion se realizo con decodificacion greedy (do_sample=False) y thinking desactivado (enable_thinking=False), comparando la equivalencia exacta de conjuntos de resultados contra SQLite en memoria (DDL, filas semilla y comparacion de multiconjunto ordenado). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural, con salida restringida a la consulta.
- SQL analitico complejo: joins multiples (96,88% en el benchmark interno), operaciones de conjuntos UNION/INTERSECT/EXCEPT (95,59%), funciones de ventana OVER/PARTITION BY/RANK (94,26%), CTEs encadenadas (94,17%), subconsultas correlacionadas (93,80%) y agregacion compleja con HAVING (88,98%).
- Capacidades multimodales heredadas del modelo base (procesamiento image-text-to-text), aunque el ajuste se centra en texto.
- Modo thinking configurable mediante plantilla de chat (enable_thinking), desactivado por defecto en la evaluacion.
- Conversacion multi-turno mediante plantilla de chat con roles system/user.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente.
- Multilingue: solo ingles declarado.

## Casos de uso

- Analitica de negocio autoservicio: un analista escribe en lenguaje natural una pregunta sobre ventas por region y el modelo devuelve la consulta SQL con funciones de ventana y ranking, adecuado por su 94,26% en window functions.
- Generacion de informes financieros con CTEs encadenadas: el modelo compone consultas multi-paso para agregaciones jerarquicas, respaldado por su 94,17% en CTEs multi-paso.
- Integracion en herramientas BI y notebooks: el modelo se conecta a un esquema SQLite y produce SQL listo para ejecutar, reduciendo el tiempo de redaccion manual de consultas.
- Construccion de pipelines de datos y ETL: genera consultas con UNION/INTERSECT/EXCEPT para consolidar fuentes, con 95,59% en operaciones de conjuntos.
- Asistente para desarrolladores en entornos de pruebas: dado un DDL de staging, produce consultas de validacion y comparacion de resultados sobre SQLite en memoria.
- Educacion y formacion en SQL: explica implicitamente la resolucion de joins multiples y subconsultas correlacionadas generando la consulta correcta para que el alumno la compare.
- Prototipado rapido de APIs de consulta: al ser Apache-2.0 y desplegable en GGUF, permite montar un servicio interno de text-to-SQL sin coste de licencia.

## Benchmarks y rendimiento

Resultados verificados con ejecucion real contra SQLite en memoria (1.717 consultas, decodificacion greedy, thinking desactivado):

| Benchmark | Tareas | gemma-4-31b-it (base) | Gemma-4-31B-PrismSQL | Delta |
|---|---:|---:|---:|---:|
| SQLite-1000 original | 1.000 | 79,20% | 83,60% | +4,40 pts |
| OOD PrismSQL-Hard | 717 | 91,07% | 94,00% | +2,93 pts |
| Media macro de 2 suites | 1.717 | 85,14% | 88,80% | +3,66 pts |

Desglose por categoria en PrismSQL-Hard:

| Categoria SQL analitica | Base | PrismSQL | Delta |
|---|---:|---:|---:|
| Joins multiples | 94,37% | 96,88% | +2,51 pts |
| Operaciones de conjuntos | 88,24% | 95,59% | +7,35 pts |
| Funciones de ventana | 88,52% | 94,26% | +5,74 pts |
| CTEs multi-paso | 92,50% | 94,17% | +1,67 pts |
| Subconsultas correlacionadas | 93,02% | 93,80% | +0,78 pts |
| Agregacion compleja y HAVING | 87,29% | 88,98% | +1,69 pts |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB de pesos, por lo que se necesitan del orden de 64-70 GB de VRAM para inferencia comoda; el repo completo ocupa 62,6 GB.
- Cuantizacion GGUF: Q4_K_M de 18 GB y Q5_K_M de 21 GB, verificadas con llama-cli.
- GPU recomendadas: A100 80 GB o H100 para BF16; en consumer, una RTX 4090 de 24 GB puede alojar las versiones Q4_K_M y Q5_K_M en GGUF.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / llama-cli para GGUF, y potencialmente vLLM, Ollama o TGI (no confirmados explicitamente en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | PrismSQL-Hard | Media macro 2 suites | Licencia |
|---|---:|---:|---:|---|
| Gemma-4-31B-PrismSQL | 31,27B | 94,00% | 88,80% | Apache-2.0 |
| Gemma-4-26B-A4B-PrismSQL | no disponible | 91,77% | 87,08% | no disponible |
| PrismSQL-27B-v2 | no disponible | 90,38% | 86,19% | no disponible |
| PrismSQL-35B-A3B-v2 | no disponible | 88,28% | 85,09% | no disponible |

Los tres modelos comparables pertenecen al mismo stack Flintglass; no se dispone de datos de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente a SQLite: el prompt de sistema y los datos de entrenamiento asumen dialecto SQLite, por lo que la transferencia a otros motores (PostgreSQL, MySQL) no esta verificada.
- Solo ingles declarado; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: puede generar SQL sintacticamente valido pero semantica o logicamente incorrecto; se recomienda validacion y ejecucion controlada contra el esquema real.
- La categoria de agregacion compleja y HAVING es la mas debil del desglose (88,98%), con menor margen de mejora.
- Sesgos del modelo base gemma-4-31b-it no evaluados ni documentados en la ficha.
- El ajuste se aplico solo a proyecciones de texto; las capacidades multimodales no fueron reentrenadas ni evaluadas tras el fine-tuning.
- Licencia Apache-2.0 sin restricciones comerciales, pero conviene revisar los terminos del modelo base google/gemma-4-31b-it por si aplican condiciones adicionales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Variante PrismGuard: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Variante PrismVerify: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
- Variante PrismExtract: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract
- Gemma-4-26B-A4B-PrismSQL: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL
- PrismSQL-27B-v2: https://huggingface.co/flintglass/PrismSQL-27B-v2
- PrismSQL-35B-A3B-v2: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
