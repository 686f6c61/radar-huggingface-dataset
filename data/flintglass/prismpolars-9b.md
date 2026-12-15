# flintglass/PrismPolars-9B

## Resumen

PrismPolars-9B es un ajuste fino mediante LoRA SFT (rango 64) del modelo base Qwen/Qwen3.5-9B, desarrollado por flintglass y especializado en generación de código Python con la librería Polars 1.x para tareas de análisis de datos y data engineering. El modelo se entrenó exclusivamente sobre el corpus sintético flintglass/PrismPolars-Hard-Corpus, compuesto por código analítico verificado por ejecución sobre pares de DataFrames en 14 dominios de entrenamiento.

Con 8.953.803.264 parámetros (aproximadamente 9B) en precisión BF16, el modelo se distribuye bajo licencia Apache-2.0 y está orientado a un caso de uso muy concreto: escribir transformaciones Polars correctas que funcionen tanto sobre los DataFrames de muestra como sobre casos límite ocultos (nulos, empates, grupos vacíos, denominadores cero, fechas frontera). Su relevancia radica en que, según la evaluación publicada por el autor, mejora al modelo base en más de 54 puntos porcentuales en ejecución correcta sobre ambos DataFrames en el conjunto de test, superando también a modelos frontera mucho más grandes en esa tarea específica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en flintglass/PrismPolars-9B-GGUF (niveles no especificados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA con rango 64 sobre Qwen/Qwen3.5-9B, un transformer de aproximadamente 9B parámetros. No se documentan en la información disponible detalles sobre la arquitectura interna del modelo base (número de capas, cabezas de atención, tipo de atención o innovaciones como decodificación especulativa).

El entrenamiento se realizó exclusivamente sobre flintglass/PrismPolars-Hard-Corpus, un corpus 100% sintético generado por un pipeline oráculo de ejecución dual de Polars 1.x que emplea google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. El corpus cubre 14 dominios analíticos de entrenamiento, con splits disjuntos por dominio y tareas verificadas por ejecución real sobre pares de DataFrames. El checkpoint seleccionado corresponde a la época 3, elegido estrictamente sobre validation.jsonl (300 tareas, mejor Both-DF Pass@1 de validación del 62,00%). No se indica si hubo RLHF, DPO u otras etapas de alineación posteriores al SFT.

## Capacidades

- Generación de código Python con la librería Polars 1.x para transformaciones analíticas sobre DataFrames.
- Razonamiento sobre operaciones de data engineering: agregaciones, joins, manejo de nulos, empates, grupos vacíos, denominadores cero y fechas frontera.
- Generación de código verificado por ejecución: el modelo está optimizado para producir código que se ejecuta correctamente tanto sobre DataFrames de muestra como sobre DataFrames ocultos con casos límite.
- Generación de texto conversacional (pipeline text-generation).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de pipelines de transformación Polars en producción: el modelo escribe código Polars 1.x que se puede integrar en notebooks o scripts de ETL, con una tasa de código válido del 90,00% en la evaluación publicada, lo que reduce la iteración manual de depuración.
- Limpieza y normalización de datos con casos límite: su entrenamiento específico en nulos, empates, grupos vacíos y denominadores cero lo hace adecuado para generar código defensivo en procesos de limpieza donde los datos reales contienen anomalías frecuentes.
- Asistencia en análisis exploratorio de datos: el modelo puede generar agregaciones, resúmenes y métricas sobre DataFrames de muestra, aprovechando su capacidad de razonar sobre la estructura de dos DataFrames simultáneos.
- Automatización de informes analíticos reproducibles: dado que el código generado se valida por ejecución, puede usarse para producir scripts de análisis que se ejecutan en pipelines de CI/CD antes de publicarse.
- Migración de lógica analítica a Polars: equipos que migran código desde pandas u otras librerías pueden usar el modelo para traducir operaciones a la API de Polars 1.x, con menor riesgo de errores en casos límite.
- Generación de tests y fixtures de DataFrames: el modelo puede ayudar a construir pares de DataFrames (muestra y casos límite) para validar transformaciones analíticas, dado que fue entrenado con ese patrón de ejecución dual.
- Educación y formación en Polars: como asistente de código especializado en Polars 1.x, puede explicar y generar ejemplos de operaciones analíticas para desarrolladores que aprenden la librería.

## Benchmarks y rendimiento

Evaluación sobre PrismPolars-Hard (hard_test, n = 500 tareas / 1.000 fixtures de Polars, 4 dominios no vistos), con temperature=0.0, max_tokens=512 y ejecución real aislada de Polars 1.x sobre DataFrames de muestra y DataFrames ocultos con casos límite.

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Hidden DF Exact | Valid Code | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismPolars-9B (Ep 3) | 64,80% | 70,20% | 67,00% | 90,00% | 265,6 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 10,60% | 13,00% | 11,00% | 21,20% | 288,1 |
| Gemma-4-31B-IT | 43,20% | 50,60% | 45,20% | 62,00% | 302,1 |
| DeepSeek-V3.2 | 40,40% | 51,60% | 43,40% | 69,20% | 241,9 |
| Qwen3.8-27B | 29,40% | 36,40% | 30,20% | 48,00% | 313,3 |
| Qwen3.6-35B-A3B | 14,80% | 18,00% | 15,20% | 21,20% | 459,7 |
| GPT-OSS-120B | 7,40% | 10,00% | 8,20% | 14,00% | 380,0 |

Nota del autor: todos los splits usan dominios analíticos estrictamente disjuntos sintetizados por el mismo pipeline oráculo Apache-2.0 de ejecución Polars 1.x (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b). Los baselines frontera de OpenRouter se evaluaron zero-shot sin fine-tune sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8,95B parámetros × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto moderado.
- En cuantización GGUF (disponible en flintglass/PrismPolars-9B-GGUF): los niveles Q4/Q5 permitirían inferencia en GPUs consumer de 8-12 GB, aunque los niveles concretos no están especificados en la información disponible.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 12-16 GB con cuantización GGUF.
- Cabe en consumer GPU: sí, en RTX 4090 en BF16 (con margen ajustado) y en GPUs de 8-12 GB con cuantización GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para GGUF; transformers para BF16. No se documentan configuraciones específicas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Both-DF Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismPolars-9B | ~9B | No disponible | 64,80% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | 10,60% | No disponible en la información | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 43,20% | No disponible en la información | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 40,40% | No disponible en la información | OpenRouter |
| Qwen3.8-27B | 27B | No disponible | 29,40% | No disponible en la información | OpenRouter |
| GPT-OSS-120B | 120B | No disponible | 7,40% | No disponible en la información | OpenRouter |

La comparativa se limita a la tarea específica de generación de código Polars evaluada en PrismPolars-Hard; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado exclusivamente para código Polars 1.x en inglés; su rendimiento en tareas generales de razonamiento, código fuera de Polars u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- Idioma: solo se declara inglés; no hay evidencia de capacidades multilingües.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como todo modelo de generación de código, puede producir APIs inexistentes o lógica incorrecta; la evaluación del 90,00% de código válido implica un 10% de código no válido en el conjunto de test.
- Distribución sintética: el corpus de entrenamiento es 100% sintético y generado por un pipeline oráculo; el rendimiento sobre datos reales de producción con distribuciones distintas no está validado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse antes de uso comercial.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar despliegues que requieran ventanas largas.
- Caveat para producción: el checkpoint se seleccionó sobre un conjunto de validación sintético; se recomienda validar sobre datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPolars-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPolars-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPolars-Hard-Corpus
- Corpus PrismSQL: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus PrismSQL-DuckDB: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Corpus PrismPandas: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
