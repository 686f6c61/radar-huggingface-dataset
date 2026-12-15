# flintglass/PrismPandas-35B-A3B

## Resumen

PrismPandas-35B-A3B es un ajuste fino (SFT con LoRA de rango 32) del modelo MoE Qwen/Qwen3.6-35B-A3B, desarrollado por Flintglass Labs y publicado el 15 de diciembre de 2026. Su especialidad es la generación de código analítico en Python con pandas sobre tareas de ciencia de datos, verificado mediante ejecución real sobre pares de DataFrames (visibles y ocultos con casos límite). El entrenamiento se realizó exclusivamente sobre el corpus sintético PrismPandas-Hard-Corpus, que cubre 14 dominios analíticos generados por un pipeline oráculo de ejecución de pandas con dos modelos (Google Gemma-4-26B-A4B-IT y OpenAI GPT-OSS-120B).

El modelo hereda la arquitectura MoE de Qwen3.6-35B-A3B, con 34.660.610.688 parámetros totales en los pesos publicados, y se distribuye en formato safetensors BF16 (repositorio de 69,3 GB). Su relevancia radica en que mejora sustancialmente al modelo base en su nicho: pasa de un 31,80 % a un 61,80 % de Pass@1 en ejecución dual-DataFrame sobre el benchmark PrismPandas-Hard, con una reducción del 39,4 % en tokens generados. Es un caso claro de especialización vertical de un MoE grande mediante un corpus sintético de alta calidad y verificación ejecutable.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y el modelo está orientado exclusivamente al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen3.6-35B-A3B; tipo `qwen3_5_moe_text` |
| Parámetros totales | 34.660.610.688 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors) y versiones GGUF publicadas en repositorio aparte |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en `flintglass/PrismPandas-35B-A3B-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de tipo texto, identificado en los metadatos de Hugging Face con el tipo `qwen3_5_moe_text`. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante LoRA de rango 32 (r=32), ejecutado con el framework Tinker. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF o DPO; la model card solo indica que el ajuste se realizó exclusivamente sobre el corpus PrismPandas-Hard-Corpus.

El corpus de entrenamiento es 100 % sintético y cubre 14 dominios analíticos de código pandas verificado por ejecución sobre dos DataFrames. El pipeline oráculo que generó los datos emplea dos modelos Apache-2.0 (Google Gemma-4-26B-A4B-IT y OpenAI GPT-OSS-120B) y verifica la corrección del código ejecutándolo realmente contra DataFrames visibles y contra DataFrames ocultos con casos límite (NaN, empates, grupos vacíos, denominadores cero, fechas en el límite). El punto de control seleccionado fue la época 2, elegida estrictamente por el mejor Pass@1 en validación (72,00 % en el conjunto de 300 tareas). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código Python con pandas para tareas analíticas sobre DataFrames.
- Razonamiento analítico de varios pasos sobre operaciones de agregación, filtrado, agrupación y unión de DataFrames.
- Manejo de casos límite en datos tabulares: valores NaN, empates, grupos vacíos, denominadores cero y fechas en los límites.
- Producción de código ejecutable y verificado en el dominio de ciencia de datos (tasa de código válido del 81,80 % en el benchmark propio).
- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Capacidad de seguir instrucciones con salida de código compacta (287,1 tokens de media frente a 473,9 del modelo base).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de scripts de análisis exploratorio: el modelo produce código pandas ejecutable para limpiar, filtrar y resumir DataFrames, con manejo explícito de NaN y grupos vacíos, lo que reduce el número de iteraciones manuales en notebooks.
- Automatización de informes analíticos en pipelines de datos: puede integrarse como generador de transformaciones pandas a partir de descripciones en lenguaje natural, con una tasa de código válido del 81,80 % que permite filtrar por ejecución antes de aplicar cambios.
- Asistente de código en entornos de ciencia de datos: como modelo especializado en pandas, es adecuado para autocompletar y corregir operaciones de agregación, merges y pivotados en IDE o notebooks, con salidas más cortas que el modelo base.
- Generación de pruebas unitarias sobre DataFrames: a partir de un esquema de datos y una operación deseada, el modelo puede producir código de verificación que cubra casos límite (empates, fechas límite, denominadores cero).
- Migración de lógica analítica entre dominios: el entrenamiento en 14 dominios analíticos permite adaptar consultas de un dominio a otro manteniendo la semántica de pandas.
- Evaluación de pipelines de datos sintéticos: su entrenamiento con verificación por ejecución lo hace útil para generar código de referencia en conjuntos de datos de prueba con casos límite conocidos.
- Prototipado de consultas analíticas en inglés: dado que el modelo solo soporta inglés, es adecuado para equipos que formulan requisitos analíticos en ese idioma y necesitan código pandas reproducible.

## Benchmarks y rendimiento

La model card publica resultados sobre el benchmark PrismPandas-Hard (`hard_test`, n = 500 tareas, 1.000 fixtures de DataFrame, 4 dominios no vistos), evaluados con `temperature=0.0`, `max_tokens=512` y ejecución real aislada de pandas contra DataFrames visibles y ocultos.

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismPandas-35B-A3B (entrenado, época 2) | 61,80 % | 75,40 % | 81,80 % | 287,1 |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | 31,80 % | 36,40 % | 37,80 % | 473,9 |
| Gemma-4-31B-IT | 74,20 % | 82,40 % | 87,60 % | 325,4 |
| DeepSeek-V3.2 | 68,40 % | 78,00 % | 90,40 % | 261,7 |
| GPT-OSS-120B | 67,60 % | 76,80 % | 82,40 % | 323,1 |
| Qwen3.8-27B | 63,60 % | 71,00 % | 78,40 % | 377,0 |
| Qwen3.6-35B-A3B | 33,60 % | 37,80 % | 40,20 % | 470,1 |

El ajuste mejora al modelo base en 30,00 puntos de Pass@1 y reduce el número medio de tokens generados un 39,4 %. Los modelos frontera comparados (Gemma-4-31B-IT, DeepSeek-V3.2, GPT-OSS-120B, Qwen3.8-27B) se evaluaron zero-shot sin ajuste sobre este corpus. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 69,3 GB de pesos, por lo que se requiere al menos una GPU con 80 GB (A100 80GB, H100 80GB) o varias GPU en paralelo.
- Para cuantizaciones GGUF (repositorio `flintglass/PrismPandas-35B-A3B-GGUF`), no se detallan los tamaños exactos por nivel de cuantización en la información disponible; con cuantizaciones de 4 bits el modelo podría caber en una RTX 4090 (24 GB) o en una RTX 3090, aunque no se confirma en la documentación.
- Opciones de despliegue: al ser un MoE de 35B en safetensors, es compatible con vLLM y TGI para servido en GPU; las versiones GGUF permiten llama.cpp y Ollama en hardware con menos VRAM.
- Latencia y throughput estimados: no disponible.
- No se documentan requisitos de CPU, RAM del sistema ni configuraciones multi-GPU específicas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 Both-DF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPandas-35B-A3B | 34,66B (MoE) | no disponible | 61,80 % | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B (MoE) | no disponible | 31,80 % | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 74,20 % | no disponible en la información | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 68,40 % | no disponible en la información | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 67,60 % | no disponible en la información | Hugging Face |

La comparativa se limita al benchmark propio de la model card; no hay datos de contexto, parámetros activos ni licencias de los modelos frontera en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La distribución de entrenamiento es 100 % sintética y generada por un pipeline de dos modelos (Gemma-4-26B-A4B-IT y GPT-OSS-120B), lo que puede introducir sesgos y patrones propios de esos generadores.
- El benchmark de evaluación pertenece al mismo autor y comparte dominio con el corpus de entrenamiento (aunque los splits son disjuntos y hay 4 dominios no vistos), por lo que los resultados pueden no generalizar a datos reales de producción.
- Riesgo de alucinación en código pandas fuera de los 14 dominios analíticos cubiertos; la tasa de código válido del 81,80 % implica que aproximadamente una de cada cinco salidas no es ejecutable.
- No se documenta la longitud de contexto, lo que impide planificar tareas con DataFrames o prompts muy largos.
- No se documentan capacidades de tool calling ni de agentes; su uso en pipelines agénticos requeriría validación adicional.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base Qwen3.6-35B-A3B debe cumplir también su propia licencia (no detallada en la información disponible).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPandas-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPandas-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Corpus SQL relacionado: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus DuckDB relacionado: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
