# flintglass/PrismDuckDB-27B-GGUF

## Resumen

PrismDuckDB-27B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismDuckDB-27B, un ajuste fino especializado en SQL analitico para DuckDB desarrollado por flintglass sobre el modelo base Qwen/Qwen3.8-27B. El modelo resuelve un problema concreto: la generacion de consultas analiticas complejas (window functions, ASOF JOIN, QUALIFY, agregaciones) que funcionen de forma verificada en DuckDB, incluyendo bases de datos adversarias con NULLs, empates exactos, joins sin correspondencia y timestamps en bordes.

El ajuste se ha realizado con un LoRA PEFT sobre un corpus sintetico propio (flintglass/PrismDuckDB-Hard-Corpus: 3.200 muestras de entrenamiento, 300 de validacion y 500 de test oculto) donde cada consulta se ejecuta y valida en DuckDB real contra bases visibles y bases ocultas. El resultado reportado por el autor es un aumento del Pass@1 en el test dificil de 28,40% a 45,80% (+17,40 puntos) respecto al modelo base, con una tasa de ejecucion limpia del 88,6%.

Es relevante porque demuestra un patron reproducible (dataset verificable con ejecucion en motor real + LoRA + cuantizacion GGUF) para especializar modelos densos de 27B en tareas de data engineering, con licencia Apache-2.0 en toda la cadena y despliegue directo en llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.8-27B); no disponible la configuracion interna exacta |
| Parametros totales | 26.895.998.464 (~26,9B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repo) |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, 15,59 GB); el adaptador LoRA origen esta en el repo flintglass/PrismDuckDB-27B |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen/Qwen3.8-27B, un transformer denso de ~26,9B parametros. Sobre esa base se aplico un adaptador PEFT LoRA (repo flintglass/PrismDuckDB-27B) entrenado exclusivamente con el dataset flintglass/PrismDuckDB-Hard-Corpus: 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test oculto (hard_test). El corpus se sintetizo con google/gemma-4-26b-a4b-it y cada consulta se verifico en ejecucion contra DuckDB, tanto en bases semilla visibles como en bases ocultas adversariales que incluyen NULLs, empates exactos, joins sin correspondencia, timestamps en limites y claves duplicadas.

La seleccion de checkpoint se hizo estrictamente con validacion (best_epoch=1). No se reporta numero de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF/DPO. La innovacion destacable es de proceso, no de arquitectura: verificacion live en DuckDB durante la curacion del dataset y evaluacion separada de bases visibles y ocultas, lo que reduce el sobreajuste a esquemas memorizados. La cuantizacion Q4_K_M reduce el peso de ~54 GB en BF16 a 15,59 GB.

## Capacidades

- Generacion de SQL analitico para DuckDB: window functions, QUALIFY, ASOF JOIN, CTEs y agregaciones.
- Razonamiento sobre esquemas y datos: la evaluacion mide Pass@1 con resultado exacto contra bases de datos reales.
- Ejecucion limpia de consultas: tasa de ejecucion del 88,6% en el hard_test reportado.
- Reduccion de verbosidad: 426,9 tokens de salida de media frente a 524,1 del modelo base (-18,5%).
- Conversacional (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp y Ollama.
- Especializacion declarada en data-engineering y analytics.
- Tool calling, function calling, modo thinking, vision, audio y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de consultas analiticas en DuckDB para cuadros de mando: el modelo produce SQL con window functions y QUALIFY verificado en DuckDB, lo que reduce iteraciones manuales de depuracion en pipelines de BI.
- Asistente integrado en notebooks y entornos de data engineering: con despliegue local en Ollama o llama.cpp, permite autocompletar y corregir consultas sobre esquemas in-memory sin enviar datos a terceros.
- Migracion de SQL entre motores: el sesgo hacia DuckDB y el entrenamiento con casos adversariales (NULLs, empates, duplicados) lo hacen util para reescribir consultas de PostgreSQL o Snowflake a dialecto DuckDB y detectar semantica diferencial.
- Generacion de tests de regresion para consultas: a partir de una consulta dada, el modelo puede proponer variantes y casos limite (joins sin correspondencia, timestamps en bordes) siguiendo el mismo patron de datos del corpus de entrenamiento.
- Soporte en herramientas de analitica embebida: DuckDB se usa en aplicaciones de escritorio y notebooks; un modelo GGUF de 15,59 GB es desplegable en estaciones de trabajo con GPU consumer para asistencia offline.
- Limpieza y transformacion de datos tabulares: el modelo maneja NULLs y duplicados en el entrenamiento, por lo que es adecuado para generar consultas de deduplicacion y normalizacion sobre tablas Parquet locales.
- Formacion y evaluacion interna de equipos de datos: sirve como referencia para montar pipelines de evaluacion con verificacion live en motor, replicando la metodologia del corpus.

## Benchmarks y rendimiento

Resultados reportados por el autor en hard_test (n=500, comparacion identica de base y ajustado):

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismDuckDB-27B (27B denso) | 45,80% | 88,6% | 62,6% | 45,8% | 426,9 |
| Gemma-4-31B-IT | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| GPT-OSS-120B | 33,80% | 69,8% | 48,4% | 33,8% | 1855,2 |
| DeepSeek-V3.2 | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Qwen/Qwen3.8-27B (base identico) | 28,40% | 68,0% | 42,8% | 28,4% | 524,1 |
| Qwen3.6-35B-A3B | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Todos los numeros anteriores son autodeclarados por el autor y corresponden a su propio benchmark cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-17 GB en Q4_K_M (peso de 15,59 GB mas overhead de contexto y KV cache); con contexto largo la cifra crece de forma proporcional.
- GPU recomendadas: RTX 4090 (24 GB) para uso comodo en Q4_K_M; A100 40/80 GB o H100 para servir con mayor contexto y concurrencia; RTX 3090 (24 GB) tambien es viable.
- GPU consumer: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090, RTX 4090 Laptop no verificado). En tarjetas de 16 GB es ajustado y depende de la longitud de contexto y del offload parcial a CPU.
- Despliegue: llama.cpp (llama-cli / llama-server), Ollama (ollama run hf.co/flintglass/PrismDuckDB-27B-GGUF:Q4_K_M) y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados para este repo.
- Latencia y throughput: no disponibles; no se reportan mediciones de tokens/s ni de latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-DuckDB Pass@1 (autor) | Exec Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismDuckDB-27B-GGUF | ~26,9B denso | No disponible | 45,80% | 88,6% | Apache-2.0 | Hub, GGUF Q4_K_M |
| Qwen/Qwen3.8-27B (base) | ~27B denso | No disponible | 28,40% | 68,0% | No disponible en la ficha | Hub |
| Gemma-4-31B-IT | 31B | No disponible | 37,40% | 78,4% | No disponible en la ficha | Hub |
| GPT-OSS-120B | 120B | No disponible | 33,80% | 69,8% | No disponible en la ficha | Hub |
| DeepSeek-V3.2 | No disponible | No disponible | 33,20% | 72,2% | No disponible en la ficha | Hub |
| Qwen3.6-35B-A3B | 35B totales / A3B activos (MoE) | No disponible | 28,20% | 64,2% | No disponible en la ficha | Hub |

Las cifras de modelos competidores provienen del benchmark del propio autor, no de evaluaciones independientes. La comparativa es valida solo dentro de ese conjunto de pruebas de SQL analitico en DuckDB.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados y el benchmark lo define el propio autor: no hay evaluacion independiente que confirme el 45,80% de Pass@1.
- La evaluacion usa esquemas analiticos en memoria; I/O externo a S3/Parquet y extensiones de DuckDB quedan fuera de la distribucion evaluada, por lo que el rendimiento en esos escenarios no esta caracterizado.
- Especializacion estrecha: el ajuste LoRA solo aporta datos de SQL analitico DuckDB; no hay evidencia de que capacidades generales (redaccion, matematicas, codigo fuera de SQL) se mantengan intactas frente al modelo base.
- Riesgo de alucinacion de esquemas y columnas: no se reportan tasas de error en casos fuera del dominio (por ejemplo, sintaxis MySQL o BigQuery).
- Idioma: la model card no declara idiomas soportados; el entrenamiento se presenta en ingles, por lo que el comportamiento multilingue no esta verificado.
- Licencia Apache-2.0 heredada, pero el modelo base y el dataset sintetico tienen sus propios terminos (no detallados aqui para el base); conviene revisar la ficha de Qwen/Qwen3.8-27B antes de uso comercial.
- Distribucion sintetica: el corpus de entrenamiento se genero con google/gemma-4-26b-a4b-it, por lo que puede arrastrar sesgos y errores de ese generador.
- Repo con 0 descargas y 0 likes, creado y actualizado el mismo dia: no hay validacion de la comunidad ni evidencia de uso en produccion.
- Solo Q4_K_M disponible: usuarios que requieran BF16, Q8_0 o FP8 tendran que convertir o buscar el adaptador LoRA origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismDuckDB-27B-GGUF
- Adaptador LoRA origen: https://huggingface.co/flintglass/PrismDuckDB-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
