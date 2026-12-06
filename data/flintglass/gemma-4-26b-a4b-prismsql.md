# flintglass/Gemma-4-26B-A4B-PrismSQL

## Resumen

Flintglass Gemma-4-26B-A4B-PrismSQL es un ajuste fino especializado en generación de SQL para SQLite, construido sobre el modelo multimodal `google/gemma-4-26b-a4b-it` (arquitectura MoE de 26B parámetros totales con 4B activos). Lo desarrolla el usuario independiente flintglass y su propósito es convertir lenguaje natural y un esquema de base de datos en consultas SQL ejecutables, sin explicaciones ni texto adicional, con especial énfasis en SQL analítico complejo (joins múltiples, subconsultas correlacionadas, CTEs, funciones de ventana y operaciones de conjuntos).

El modelo resuelve un problema muy concreto de ingeniería de datos: los LLM generalistas generan SQL sintácticamente plausible pero a menudo no ejecutable o con errores semánticos en consultas analíticas. PrismSQL eleva la tasa de SQL crudo ejecutable del 0,0% al 100,0% en el benchmark OOD PrismSQL-Hard y mantiene una mejora de +3,1 puntos sobre la base en dos suites de evaluación (1.717 consultas verificadas contra SQLite en memoria).

Es relevante ahora porque demuestra que un ajuste LoRA de una sola época sobre un corpus pequeño y verificado (15.686 ejemplos) puede superar a modelos densos más grandes en una tarea verticalizada, manteniendo licencia Apache-2.0 sin restricciones comerciales y con cuantizaciones GGUF de 16-18 GB que caben en hardware de consumo. La ventana de contexto no está especificada en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, base Gemma 4 |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (16 GB), Q5_K_M (18 GB); BF16 completa en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos por token, con capacidad multimodal image-text-to-text heredada de la base. El ajuste se realizó mediante LoRA SFT de 1 época en BF16 con `r=32`, `alpha=64` y `lr=8e-5`, aplicado únicamente a las proyecciones de atención y densas de texto. Los routers MoE, los expertos y los codificadores multimodales se preservaron intactos, y el adaptador se fusionó posteriormente en safetensors BF16 limpios.

Los datos de entrenamiento provienen al 100% del corpus Apache-2.0 `flintglass/PrismSQL-Hard-Corpus` más un split de entrenamiento SQLite verificado en vivo, totalizando 15.686 ejemplos sin solapamiento con las 1.717 consultas de test reservadas. No se menciona RLHF ni DPO; el método es SFT supervisado puro. La innovación destacable es el pipeline de verificación por ejecución real contra SQLite en memoria (DDL + filas semilla + comparación exacta de multiconjunto/orden de resultados), que garantiza que las etiquetas de entrenamiento son SQL ejecutable y semánticamente correcto.

## Capacidades

- Generación de SQL ejecutable para SQLite a partir de esquema y pregunta en lenguaje natural, con salida limpia sin explicaciones.
- SQL analítico avanzado: joins múltiples, subconsultas correlacionadas, operaciones de conjuntos (UNION/INTERSECT/EXCEPT), CTEs multi-paso, funciones de ventana (OVER/PARTITION BY/RANK) y agregación compleja con HAVING.
- Cumplimiento del 100,0% de SQL crudo ejecutable en el benchmark PrismSQL-Hard.
- Capacidad multimodal image-text-to-text heredada de la base (no reentrenada en este ajuste).
- Soporte de plantilla de chat con control de modo pensamiento mediante `enable_thinking=False` para forzar salida directa.
- Generación determinista recomendada con `do_sample=False` (decodificación greedy) para máxima estabilidad.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso tipo agente en la información disponible.
- Multilingüe limitado: el modelo está declarado solo para inglés.

## Casos de uso

- Generación de consultas analíticas en producción: dado un esquema SQLite y una pregunta de negocio ("top 2 clientes por gasto y región en 2026 con ranking"), el modelo devuelve SQL ejecutable con funciones de ventana y CTEs, apto para integrarse en un pipeline que ejecute la consulta directamente sin post-procesado.
- Asistentes de BI conversacional: el modelo traduce preguntas de usuarios no técnicos a SQL sobre un esquema dado, con salida limpia que un backend puede ejecutar y devolver como tabla o gráfico.
- Automatización de informes periódicos: generación de consultas de agregación compleja con HAVING y operaciones de conjuntos para construir métricas recurrentes sobre bases SQLite embebidas.
- Herramienta de desarrollo para ingenieros de datos: autocompletado y generación de consultas difíciles (subconsultas correlacionadas, window functions) dentro del IDE o de un CLI, reduciendo el tiempo de escritura de SQL analítico.
- Migración y refactorización de consultas: uso como generador de referencia para reescribir consultas lentas en versiones más eficientes, validando la equivalencia de resultados contra la base real.
- Test harness de calidad de datos: generación masiva de consultas de validación sobre esquemas concretos para comprobar integridad y consistencia en entornos de CI.
- Despliegue local en estaciones de trabajo: con la cuantización Q4_K_M (16 GB) el modelo cabe en una GPU de consumo de 24 GB, permitiendo uso offline y sin enviar esquemas de bases de datos a servicios externos.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (`do_sample=False`, `enable_thinking=False`) contra SQLite en memoria, 1.717 consultas:

| Benchmark | Tareas | Base gemma-4-26b-a4b-it | PrismSQL | Delta | SQL crudo % (Base -> Entrenado) | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| SQLite-1000 original | 1.000 | 79,30% | 82,40% | +3,10 pts | 43,3% -> 100,0% | 37,4 -> 29,5 (-21%) |
| OOD PrismSQL-Hard | 717 | 88,70% | 91,77% | +3,07 pts | 0,0% -> 100,0% | 169,3 -> 150,9 (-11%) |
| Media macro 2 suites | 1.717 | 84,00% | 87,08% | +3,08 pts | — | -33% de tiempo real |

Desglose por categoría en PrismSQL-Hard:

| Categoría SQL analítica | Base | PrismSQL | Delta |
|---|---:|---:|---:|
| Joins múltiples | 94,37% | 96,88% | +2,51 pts |
| Subconsultas correlacionadas | 90,70% | 93,02% | +2,32 pts |
| Operaciones de conjuntos | 88,24% | 91,18% | +2,94 pts |
| CTEs multi-paso | 88,33% | 90,83% | +2,50 pts |
| Funciones de ventana | 82,79% | 88,52% | +5,73 pts |
| Agregación compleja y HAVING | 85,59% | 88,14% | +2,55 pts |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 52 GB para los pesos completos (repo de 51,6 GB), más overhead de activaciones; requiere GPU de 80 GB o multi-GPU.
- Cuantización Q4_K_M: 16 GB de pesos, verificada en `llama-cli`; cabe en GPUs de consumo de 24 GB (RTX 3090/4090) con margen para contexto.
- Cuantización Q5_K_M: 18 GB de pesos, también viable en RTX 4090/3090 de 24 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090, RTX 3090 o RTX 5090 para las cuantizaciones GGUF.
- Despliegue: `transformers` con `AutoModelForImageTextToText` para BF16; `llama.cpp`/`llama-cli` para GGUF. No se documenta soporte específico de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no se publican cifras absolutas; la model card reporta una mejora del 33% en tiempo real frente a la base y una reducción del 21% en tokens generados en SQLite-1000.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Media macro 2 suites | PrismSQL-Hard | Licencia |
|---|---|---:|---|---:|---:|---|
| Gemma-4-26B-A4B-PrismSQL | 25,8B (MoE) | ~4B | no disponible | 87,08% | 91,77% | Apache-2.0 |
| flintglass/PrismSQL-27B-v2 | 27B (denso) | 27B | no disponible | 86,19% | 90,38% | no disponible |
| flintglass/PrismSQL-35B-A3B-v2 | 35B (MoE) | ~3B | no disponible | 85,09% | 88,28% | no disponible |
| google/gemma-4-26b-a4b-it (base) | 25,8B (MoE) | ~4B | no disponible | 84,00% | 88,70% | Apache-2.0 |

## Limitaciones y advertencias

- El modelo está entrenado y declarado exclusivamente para inglés; el rendimiento en otros idiomas no está evaluado.
- Especialización estrecha: rinde en SQL para SQLite; el dialecto SQL de otros motores (PostgreSQL, MySQL, BigQuery) no está garantizado.
- Riesgo de alucinación de columnas o tablas no presentes en el esquema; conviene validar la ejecución contra la base real antes de usar el SQL en producción.
- La evaluación es de resultado exacto contra SQLite en memoria; no mide latencia de ejecución de las consultas generadas ni rendimiento en bases de gran volumen.
- El ajuste LoRA solo toca proyecciones de texto; las capacidades multimodales heredadas no se han reentrenado ni evaluado en esta variante.
- Aunque la licencia Apache-2.0 permite uso comercial sin restricciones, el modelo base Gemma 4 puede arrastrar condiciones adicionales de uso responsable; conviene revisar los términos de Google para el modelo original.
- Creado en diciembre de 2026 con 0 descargas y 0 likes: sin validación independiente de la comunidad.
- No se documentan sesgos específicos ni evaluación de robustez frente a esquemas ambiguos o preguntas mal formuladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Variante densa comparable: https://huggingface.co/flintglass/PrismSQL-27B-v2
- Variante MoE comparable: https://huggingface.co/flintglass/PrismSQL-35B-A3B-v2
- Suite PrismExtract: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
- Suite PrismGuard: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGuard
- Suite PrismVerify: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify
