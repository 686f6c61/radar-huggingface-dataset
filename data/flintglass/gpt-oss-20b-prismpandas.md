# flintglass/GPT-OSS-20B-PrismPandas

## Resumen

`flintglass/GPT-OSS-20B-PrismPandas` es un ajuste fino (SFT con LoRA de rango 32) del modelo abierto `openai/gpt-oss-20b`, desarrollado por Flintglass Labs y publicado bajo licencia Apache-2.0. El objetivo del modelo es la generación de código analítico en Python con `pandas` sobre tareas de análisis de DataFrames, incluyendo casos límite como valores nulos, empates, grupos vacíos, denominadores cero y fechas en los límites de rango.

El ajuste se realizó exclusivamente sobre el corpus sintético `flintglass/PrismPandas-Hard-Corpus`, con tareas verificadas mediante ejecución real sobre dos DataFrames (visible y oculto con casos límite) en 14 dominios de entrenamiento. El autor reporta una mejora de +10,20 puntos en la métrica principal (Both-DF Exec Pass@1, del 60,00% al 70,20%) respecto al modelo base sin ajustar, con una reducción del 10,4% en tokens generados.

Es relevante porque demuestra que un ajuste fino pequeño y con datos sintéticos verificados por ejecución puede mejorar de forma medible la fiabilidad del código `pandas` generado por un modelo de 20B, acercándose a modelos mucho más grandes en una tarea concreta de ciencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de `openai/gpt-oss-20b`) |
| Parametros totales | no disponible (el autor indica que el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados en BF16); existe una versión GGUF separada en `flintglass/GPT-OSS-20B-PrismPandas-GGUF`, con cuantizaciones concretas no detalladas en la información disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 42,8 GB); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT con LoRA de rango 32 (`r=32`) sobre `openai/gpt-oss-20b`, realizado con Tinker. La información disponible no detalla la arquitectura interna del modelo base (transformer, MoE u otra), ni el número de tokens de entrenamiento, ni si se aplicó RLHF o DPO.

El entrenamiento se hizo exclusivamente sobre `flintglass/PrismPandas-Hard-Corpus`, un corpus 100% sintético de código analítico `pandas` verificado por ejecución dual de DataFrames, repartido en 14 dominios de entrenamiento y con splits estrictamente disjuntos (incluidos 4 dominios no vistos en evaluación). El corpus fue sintetizado mediante un pipeline oráculo de ejecución `pandas` con dos modelos (Gemma-4-26B-A4B-IT y GPT-OSS-120B). El checkpoint seleccionado es el de la época 2, elegido estrictamente por validación (`validation.jsonl`, 300 tareas, mejor Both-DF Pass@1 de validación del 76,67%).

## Capacidades

- Generación de código Python con `pandas` para análisis de DataFrames: agregaciones, agrupaciones, uniones, filtrados, series temporales y transformaciones.
- Manejo de casos límite en datos: valores nulos (NaN), empates, grupos vacíos, denominadores cero y fechas en los límites de rango.
- Generación de código ejecutable y verificado por ejecución (la evaluación mide tasa de código válido y ejecución correcta sobre DataFrame visible y DataFrame oculto).
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada (se heredarían, en su caso, del modelo base, pero no se documentan aquí).
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Análisis exploratorio de datos automatizado: el modelo genera código `pandas` que se ejecuta sobre un DataFrame del usuario para producir agregaciones y resúmenes; su entrenamiento con verificación por ejecución reduce el riesgo de código que falla en datos reales con nulos o grupos vacíos.
- Generación de pipelines de limpieza de datos: puede producir transformaciones reproducibles (relleno de nulos, deduplicación, normalización de fechas) que se integran en scripts de ETL.
- Asistente de notebooks para ciencia de datos: integrado en un entorno tipo Jupyter, sugiere celdas de código `pandas` a partir de una descripción en lenguaje natural de la pregunta analítica.
- Evaluación de agentes de análisis de datos: sirve como componente generador de código en un agente que planifica, ejecuta y valida consultas sobre DataFrames, aprovechando su tasa de código válido del 88,80% reportada.
- Automatización de informes métricos: genera código para calcular KPIs (ratios, tasas, comparativas por grupo) con manejo explícito de denominadores cero y empates, casos que el corpus de entrenamiento cubre.
- Benchmarking interno de modelos de código analítico: el modelo y su corpus asociado permiten reproducir la evaluación `PrismPandas-Hard` (500 tareas, 1.000 fixtures de DataFrame) como referencia para comparar otros modelos en tareas de `pandas`.
- Extracción y transformación de series temporales: genera código para agregaciones por fecha, ventanas y límites de rango, un dominio cubierto por los casos límite del corpus.

## Benchmarks y rendimiento

Evaluación en `PrismPandas-Hard` (`hard_test`, n = 500 tareas / 1.000 fixtures de DataFrame, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=512` y ejecución real de `pandas` aislada sobre DataFrame visible y DataFrame oculto con casos límite:

| Modelo | Both-DF Exec Pass@1 ↑ | Sample DF Exact ↑ | Valid Code Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| `flintglass/GPT-OSS-20B-PrismPandas` (entrenado, época 2) | 70,20% (+10,20 pts) | 82,40% | 88,80% | 247,0 (-10,4%) |
| `openai/gpt-oss-20b` (base sin ajustar) | 60,00% | 70,60% | 77,20% | 275,7 |
| `Gemma-4-31B-IT` (`google/gemma-4-31b-it`) | 74,20% | 82,40% | 87,60% | 325,4 |
| `DeepSeek-V3.2` (`deepseek/deepseek-v3.2`) | 68,40% | 78,00% | 90,40% | 261,7 |
| `GPT-OSS-120B` (`openai/gpt-oss-120b`) | 67,60% | 76,80% | 82,40% | 323,1 |
| `Qwen3.8-27B` (`qwen/qwen3.8-27b`) | 63,60% | 71,00% | 78,40% | 377,0 |
| `Qwen3.6-35B-A3B` (`qwen/qwen3.6-35b-a3b`) | 33,60% | 37,80% | 40,20% | 470,1 |

Nota del autor: todos los splits usan dominios analíticos estrictamente disjuntos sintetizados por el mismo pipeline oráculo Apache-2.0 (`google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`); los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste en este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explícitamente de que el recuento de parámetros no está verificado y de que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él. El repo en safetensors ocupa 42,8 GB (BF16), dato que puede orientar sobre el almacenamiento, pero no se ofrece una estimación de VRAM validada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; existe una versión GGUF (`flintglass/GPT-OSS-20B-PrismPandas-GGUF`) pensada para despliegues con cuantización, aunque no se detallan los niveles ni los requisitos.
- Opciones de despliegue: formato safetensors para frameworks de inferencia estándar (vLLM, TGI, etc., no confirmados en la información); GGUF para llama.cpp u Ollama, no confirmados explícitamente.
- Latencia y throughput: no disponibles. Como referencia de coste de generación, la evaluación reporta una media de 247,0 tokens por respuesta frente a 275,7 del base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Both-DF Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/GPT-OSS-20B-PrismPandas` | no disponible (base `gpt-oss-20b`) | no disponible | 70,20% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `openai/gpt-oss-20b` | no disponible | no disponible | 60,00% | no disponible en la información | Hugging Face |
| `openai/gpt-oss-120b` | no disponible | no disponible | 67,60% | no disponible en la información | Hugging Face |
| `google/gemma-4-31b-it` | no disponible | no disponible | 74,20% | no disponible en la información | Hugging Face |
| `deepseek/deepseek-v3.2` | no disponible | no disponible | 68,40% | no disponible en la información | OpenRouter |
| `qwen/qwen3.8-27b` | no disponible | no disponible | 63,60% | no disponible en la información | OpenRouter |
| `qwen/qwen3.6-35b-a3b` | no disponible | no disponible | 33,60% | no disponible en la información | OpenRouter |

La comparativa se limita a la métrica de la evaluación del autor; no se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo genera código; aunque se mide una tasa de código válido del 88,80%, un 11,20% de las respuestas no es código válido en la evaluación, y el 70,20% de ejecución correcta implica que cerca del 30% de las tareas no pasa la verificación en ambos DataFrames.
- Limitación de idioma: solo inglés (`en`); las instrucciones en castellano no están cubiertas por el entrenamiento declarado.
- Limitación de dominio: el ajuste está especializado en código `pandas` sobre DataFrames; su rendimiento fuera de ese dominio no está documentado y podría degradarse respecto al modelo base.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Caveat de producción: el autor advierte de que el recuento de parámetros no está verificado y de que no se infiera tamaño de pesos ni VRAM a partir de él; el repo de 42,8 GB no debe usarse como proxy validado de requisitos de memoria.
- Caveat de evaluación: los datos de entrenamiento y evaluación son 100% sintéticos y generados por un pipeline oráculo; el rendimiento en DataFrames reales de producción puede diferir del reportado.
- Caveat de comparativa: los baselines frontier se evaluaron zero-shot sin ajuste en este corpus, por lo que la comparación favorece al modelo ajustado en esta tarea concreta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPandas
- Versión GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPandas-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Corpus relacionado (SQL): https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Corpus relacionado (DuckDB): https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
