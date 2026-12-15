# flintglass/Inkling-2-Mini-PrismPandas

## Resumen

Inkling-2-Mini-PrismPandas es un fine-tune de tipo LoRA SFT (r=32) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por flintglass. Está especializado en la generación de código analítico en Python con la librería pandas, entrenado exclusivamente sobre el corpus sintético flintglass/PrismPandas-Hard-Corpus, que contiene tareas verificadas mediante ejecución dual de DataFrames en 14 dominios de entrenamiento.

El modelo resuelve un problema concreto: la generación fiable de código pandas que funcione tanto sobre los DataFrames visibles de una tarea como sobre DataFrames ocultos con casos límite (valores NaN, empates, grupos vacíos, denominadores cero, fechas en el límite). El modelo base sin ajustar obtiene un 0,00% de Pass@1 en esta evaluación, mientras que la versión entrenada alcanza un 70,80% de Pass@1 con ejecución en ambos DataFrames, lo que demuestra que el ajuste aporta una capacidad que el modelo base no tiene.

Se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF disponibles en un repositorio separado. El modelo está orientado a inglés y a generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune LoRA r=32 sobre thinkingmachines/Inkling-2-Mini; el tag inkling2_loop sugiere una arquitectura de bucle, sin detalle confirmado) |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; no se infiere tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF (repositorio flintglass/Inkling-2-Mini-PrismPandas-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA con rango r=32 sobre thinkingmachines/Inkling-2-Mini, entrenado mediante SFT (supervised fine-tuning) con el framework Tinker. El conjunto de entrenamiento es flintglass/PrismPandas-Hard-Corpus, un corpus 100% sintético de código pandas verificado por ejecución dual de DataFrames, generado por un pipeline oracle con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y repartido en 14 dominios de entrenamiento.

La evaluación se realizó sobre PrismPandas-Hard (hard_test), con 500 tareas y 1.000 fixtures de DataFrame en 4 dominios no vistos, usando temperatura 0.0 y max_tokens 512. El checkpoint seleccionado fue la época 2, elegido estrictamente por el mejor Pass@1 en validación (72,33% en Both-DF Pass@1 sobre 300 tareas). La verificación compara el código generado contra DataFrames visibles y contra DataFrames ocultos con casos límite. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de código pandas para análisis de datos: agregaciones, filtros, agrupaciones, joins y transformaciones de DataFrame.
- Razonamiento analítico multi-paso sobre estructuras de datos tabulares.
- Manejo de casos límite en datos: valores NaN, empates, grupos vacíos, denominadores cero y fechas en el límite.
- Generación de texto conversacional en inglés.
- Producción de código Python ejecutable con una tasa de validez del 86,40% en la evaluación publicada.
- Capacidad de generalización a dominios no vistos (4 dominios fuera del conjunto de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Limpieza y transformación de DataFrames en pipelines de datos: el modelo genera código pandas que maneja NaN y casos límite, adecuado para tareas de ETL donde los datos reales contienen valores atípicos.
- Análisis exploratorio interactivo: dado un DataFrame y una pregunta en lenguaje natural, el modelo produce el código pandas para responderla, útil en cuadernos de análisis.
- Generación de informes analíticos reproducibles: el modelo escribe código que se ejecuta contra los datos y produce agregaciones verificables, con una tasa de validez del 86,40%.
- Asistente de código en entornos de ciencia de datos: integrado en un IDE o notebook, sugiere operaciones pandas para agrupaciones, joins y filtros.
- Automatización de validaciones de datos: genera comprobaciones pandas sobre denominadores cero, grupos vacíos o fechas límite, casos que el modelo ha sido entrenado para reconocer.
- Migración de lógica SQL a pandas: aunque entrenado solo en pandas, puede traducir consultas analíticas sencillas a operaciones de DataFrame (no verificado en los benchmarks).
- Procesamiento de datos en lote con contexto corto: el modelo produce soluciones más concisas que el modelo base (353,6 tokens de media frente a 512,0), lo que reduce coste en inferencia masiva.

## Benchmarks y rendimiento

Evaluación sobre PrismPandas-Hard (hard_test, n=500 tareas, 1.000 fixtures de DataFrame, 4 dominios no vistos; temperatura 0.0, max_tokens 512):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismPandas (Ep 2) | 70,80% | 80,60% | 86,40% | 353,6 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 0,00% | 512,0 |
| Gemma-4-31B-IT | 74,20% | 82,40% | 87,60% | 325,4 |
| DeepSeek-V3.2 | 68,40% | 78,00% | 90,40% | 261,7 |
| GPT-OSS-120B | 67,60% | 76,80% | 82,40% | 323,1 |
| Qwen3.8-27B | 63,60% | 71,00% | 78,40% | 377,0 |
| Qwen3.6-35B-A3B | 33,60% | 37,80% | 40,20% | 470,1 |

Nota del autor: los baselines de OpenRouter se evaluaron zero-shot sin fine-tune sobre este corpus. Todos los splits usan dominios analíticos disjuntos sintetizados por el mismo pipeline oracle Apache-2.0 (gemma-4-26b-a4b-it + gpt-oss-120b). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 54,9 GB en BF16, pero el recuento de parámetros está sin verificar y no se infiere tamaño ni VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: existen cuantizaciones GGUF en flintglass/Inkling-2-Mini-PrismPandas-GGUF, lo que permite despliegue con llama.cpp o herramientas compatibles con GGUF; no se detallan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Both-DF Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismPandas | 70,80% | 80,60% | 86,40% | 353,6 | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Gemma-4-31B-IT | 74,20% | 82,40% | 87,60% | 325,4 | No disponible en la información | OpenRouter |
| DeepSeek-V3.2 | 68,40% | 78,00% | 90,40% | 261,7 | No disponible en la información | OpenRouter |
| GPT-OSS-120B | 67,60% | 76,80% | 82,40% | 323,1 | No disponible en la información | OpenRouter |
| Qwen3.8-27B | 63,60% | 71,00% | 78,40% | 377,0 | No disponible en la información | OpenRouter |
| Qwen3.6-35B-A3B | 33,60% | 37,80% | 40,20% | 470,1 | No disponible en la información | OpenRouter |

La comparación se limita a la tarea PrismPandas-Hard; no hay datos de parámetros, contexto ni licencia de los baselines en la información proporcionada. El modelo se sitúa por encima de DeepSeek-V3.2, GPT-OSS-120B y Qwen3.8-27B en Pass@1, y por debajo de Gemma-4-31B-IT.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se documenta soporte multilingüe.
- Entrenado solo en pandas: no hay evidencia de rendimiento en SQL, DuckDB u otras librerías (el autor publica corpus separados para SQL y DuckDB, pero este modelo no se entrenó con ellos).
- Corpus 100% sintético generado por un pipeline oracle de dos modelos; puede heredar sesgos y patrones de esos generadores y no refleja necesariamente datos reales de producción.
- Evaluación zero-shot de los baselines sin fine-tune sobre este corpus, lo que limita la comparación directa con modelos ajustados.
- Riesgo de alucinación en código pandas: la tasa de validez del código es del 86,40%, por lo que aproximadamente uno de cada siete códigos generados no es válido.
- El modelo base sin ajustar obtiene 0,00% en la tarea, lo que indica que la capacidad depende completamente del fine-tune y no de una habilidad previa del modelo base.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- Tamaño del repo de 54,9 GB en BF16; el recuento de parámetros no está verificado, por lo que los requisitos de memoria no pueden estimarse con fiabilidad.
- Sin datos publicados de longitud de contexto, por lo que no se recomienda para tareas que requieran ventanas largas sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPandas
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPandas-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Corpus relacionado (SQL): https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus relacionado (DuckDB): https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
