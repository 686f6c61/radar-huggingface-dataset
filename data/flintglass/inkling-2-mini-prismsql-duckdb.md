# flintglass/Inkling-2-Mini-PrismSQL-DuckDB

## Resumen

Inkling-2-Mini-PrismSQL-DuckDB es un ajuste fino mediante LoRA SFT (rango 32) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El modelo está especializado en generación de SQL analítico (OLAP) para DuckDB, orientado a tareas de text-to-SQL sobre consultas complejas con ventanas, agregaciones y casos límite. Se entrenó exclusivamente sobre el corpus sintético flintglass/PrismSQL-DuckDB-Hard-Corpus, que cubre 14 dominios analíticos con verificación de ejecución dual-snapshot en DuckDB.

La relevancia del modelo radica en su especialización vertical: frente al modelo base sin ajustar (0,00 % de Pass@1 en ejecución dual), el ajuste eleva la tasa de éxito al 59,80 %, con una reducción del 53,1 % en tokens generados (239,9 frente a 511,6). El modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio separado. El idioma soportado es únicamente inglés.

El modelo está etiquetado con la arquitectura inkling2_loop, aunque no se proporcionan detalles sobre el número de parámetros totales ni la longitud de contexto en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | inkling2_loop (según etiquetas del repositorio) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal); GGUF (repo separado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y se ajusta mediante LoRA SFT con rango 32 (Tinker LoRA SFT, r=32). La arquitectura base se etiqueta como inkling2_loop, sin que la información disponible detalle si se trata de un transformer denso, MoE o una arquitectura híbrida. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset más allá de que el corpus PrismSQL-DuckDB-Hard-Corpus es 100 % sintético y cubre 14 dominios analíticos.

El corpus de entrenamiento se generó con un pipeline de oráculo de ejecución dual-modelo en DuckDB (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, ambos Apache-2.0), con verificación de ejecución sobre dos snapshots: uno visible de muestra y otro oculto con casos límite (NULLs, empates, denominadores cero, particiones vacías y fechas frontera). El checkpoint seleccionado fue el de la época 2, elegido estrictamente sobre validation.jsonl (300 tareas, mejor Pass@1 dual-DB del 63,00 %). No se menciona RLHF ni DPO.

## Capacidades

- Generación de SQL analítico (OLAP) para DuckDB, incluyendo consultas con funciones de ventana, agregaciones y lógica de partición.
- Text-to-SQL con verificación de ejecución sobre snapshots de base de datos con casos límite.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento multi-paso implícito en la construcción de consultas SQL complejas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de consultas analíticas en DuckDB: el modelo traduce preguntas de negocio en inglés a SQL OLAP ejecutable, con una tasa de SQL válido del 88,60 % y una tasa de éxito en ejecución dual-DB del 59,80 %, adecuado para pipelines de análisis exploratorio donde se requiere reducir la intervención manual.
- Integración en asistentes de business intelligence: el modelo puede recibir esquemas y preguntas en lenguaje natural para producir consultas sobre tablas de hechos y dimensiones, aprovechando su entrenamiento en 14 dominios analíticos distintos.
- Generación de SQL con manejo de casos límite: el entrenamiento con snapshots ocultos que incluyen NULLs, empates, denominadores cero y particiones vacías lo hace útil en entornos donde los datos reales presentan estas condiciones.
- Automatización de informes periódicos: el modelo puede generar consultas parametrizadas para reportes recurrentes sobre DuckDB, con una media de 239,9 tokens por respuesta, lo que reduce el coste de inferencia frente al modelo base.
- Evaluación y benchmarking de text-to-SQL: el modelo sirve como referencia especializada para comparar pipelines de generación de SQL analítico en tareas DuckDB con verificación de ejecución.
- Prototipado de capas semánticas: el modelo puede asistir en la construcción de vistas y consultas de agregación sobre modelos dimensionales, dado su enfoque en OLAP y su entrenamiento con verificación de ejecución.
- Fine-tuning posterior: al estar bajo Apache-2.0 y distribuirse en BF16 con safetensors, puede servir como punto de partida para ajustes adicionales en dominios analíticos específicos.

## Benchmarks y rendimiento

Evaluación sobre PrismSQL-DuckDB-Hard (hard_test, n = 500 tareas / 1.000 snapshots DuckDB, 4 dominios no vistos), con temperature=0.0 y max_tokens=512, ejecución aislada real en DuckDB contra snapshot visible y snapshot oculto con casos límite.

| Modelo | Both-DB Exec Pass@1 ↑ | Sample DB Exact ↑ | Valid SQL Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismSQL-DuckDB (Ep 2) | 59,80 % | 73,20 % | 88,60 % | 239,9 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00 % | 0,00 % | 0,00 % | 511,6 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 64,60 % | 74,20 % | 86,20 % | 223,2 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 56,00 % | 65,60 % | 84,20 % | 237,4 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 53,40 % | 60,80 % | 71,20 % | 326,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 52,20 % | 63,00 % | 82,00 % | 238,9 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 46,80 % | 54,60 % | 77,80 % | 257,9 |

Los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus. El modelo base sin ajustar obtiene 0,00 % en todas las métricas de ejecución, lo que indica que la tarea requiere el ajuste específico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 54,9 GB, pero la información disponible no permite inferir el número de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: existe una versión GGUF publicada en flintglass/Inkling-2-Mini-PrismSQL-DuckDB-GGUF, lo que permite despliegue con llama.cpp u Ollama. No se documentan despliegues con vLLM ni TGI.
- Latencia y throughput: no disponibles. La media de tokens generados por respuesta es de 239,9 en la evaluación, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Both-DB Exec Pass@1 | Valid SQL Rate | Avg Tokens | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismSQL-DuckDB | 59,80 % | 88,60 % | 239,9 | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Gemma-4-31B-IT | 64,60 % | 86,20 % | 223,2 | no disponible en la información | no disponible en la información |
| Qwen3.8-27B | 56,00 % | 84,20 % | 237,4 | no disponible en la información | no disponible en la información |
| GPT-OSS-120B | 53,40 % | 71,20 % | 326,3 | no disponible en la información | no disponible en la información |
| DeepSeek-V3.2 | 52,20 % | 82,00 % | 238,9 | no disponible en la información | no disponible en la información |

Gemma-4-31B-IT supera al modelo en Pass@1 dual-DB (64,60 % frente a 59,80 %) y en Sample DB Exact (74,20 % frente a 73,20 %), con menor consumo de tokens (223,2 frente a 239,9). El modelo supera a Qwen3.8-27B, GPT-OSS-120B, DeepSeek-V3.2 y Qwen3.6-35B-A3B en Pass@1 dual-DB y en tasa de SQL válido (88,60 %, la más alta de la tabla). La ventaja principal del modelo es su licencia Apache-2.0 explícita y su especialización verificada en DuckDB, aunque los baselines se evaluaron zero-shot sin ajuste fino.

## Limitaciones y advertencias

- El corpus de entrenamiento es 100 % sintético y generado por un pipeline de oráculo dual-modelo; el rendimiento en datos reales de producción puede diferir.
- El idioma soportado es únicamente inglés; no hay soporte multilingüe documentado.
- La evaluación se realizó con temperature=0.0 y max_tokens=512; el comportamiento con otras configuraciones de decodificación no está documentado.
- No se dispone de información sobre sesgos, alucinación fuera del dominio SQL ni comportamiento en tareas generales de generación de texto.
- El modelo base sin ajustar obtiene 0,00 % en la tarea, lo que sugiere una especialización estrecha y poca transferencia fuera del dominio DuckDB/OLAP.
- No se documentan parámetros totales, longitud de contexto ni requisitos de hardware, lo que dificulta planificar el despliegue.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base thinkingmachines/Inkling-2-Mini debe verificarse por separado para confirmar compatibilidad de licencias en producción.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-DuckDB
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismSQL-DuckDB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
