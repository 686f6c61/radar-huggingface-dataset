# hamlab-princeton/pastcasting-talkie-cpt

## Resumen

`hamlab-princeton/pastcasting-talkie-cpt` es una familia de checkpoints de preentrenamiento continuado (continual pretraining, CPT) sobre el modelo base `talkie-lm/talkie-1930-13b-base`, desarrollada por el laboratorio HAMLab de la Universidad de Princeton. El objetivo es especializar un modelo de lenguaje de 13.000 millones de parámetros en conocimiento histórico, avanzando cronológicamente por periodos de cinco o seis años desde 1931 hasta 1972, con una pasada completa sobre datos de cada nuevo periodo.

El repositorio archiva 16 checkpoints (mitad y pasada completa de cada uno de los ocho periodos) junto a las evaluaciones factuales completas de todos ellos sobre un banco fijo de 52.000 preguntas. El modelo se distribuye en FP32 con pesos sharded, y la licencia es Apache 2.0.

Su relevancia radica en que documenta de forma verificable el efecto del CPT cronológico sobre la precisión factual: en las preguntas de 1968–72, la precisión pasa del 55,10% en el modelo base al 74,74% tras la pasada completa sobre ese periodo. Es un recurso útil para investigar olvido catastrófico, retención de conocimiento y evaluación temporal en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `talkie-lm/talkie-1930-13b-base`; detalles no disponibles) |
| Parametros totales | 13.000 millones (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, FP32 sharded |

## Arquitectura y entrenamiento

El modelo parte de `talkie-lm/talkie-1930-13b-base`, un modelo de 13.000 millones de parámetros de arquitectura transformer. Sobre él se aplica un preentrenamiento continuado de parámetros completos en FP32, con una pasada cronológica por cada nuevo periodo: 1931–35, 1936–41, 1942–47, 1948–52, 1953–57, 1958–62, 1963–67 y 1968–72. Cada periodo continúa desde el checkpoint de pasada completa del periodo anterior, de modo que los periodos más antiguos ya han recibido una pasada completa cuando se entrena el siguiente.

Los datos de entrenamiento provienen del dataset `hamlab-princeton/pastcasting-factual-52k`, que contiene 1.000 preguntas por año entre 1921 y 1972 (250 sobre personas, 250 sobre lugares, 250 sobre organizaciones y 250 hechos numéricos), con cuatro opciones de respuesta de longitud de tokens emparejada. La evaluación se realiza con probabilidades de candidato en FP32 sobre los modelos crudos, sin SFT ni calibración. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del corpus ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con conocimiento factual histórico del periodo 1931–1972.
- Evaluación de conocimiento factual mediante preguntas de opción múltiple con probabilidades de candidato.
- Capacidad de razonamiento y respuesta factual sobre personas, lugares, organizaciones y datos numéricos históricos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte para agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Investigación sobre olvido catastrófico: el repositorio permite comparar la precisión factual en cada periodo antes y después del CPT, lo que sirve para medir cuánto conocimiento previo se retiene al entrenar sobre datos nuevos.
- Evaluación temporal de modelos de lenguaje: los 16 checkpoints y el banco de 52.000 preguntas permiten estudiar cómo evoluciona la precisión factual año a año entre 1921 y 1972.
- Línea base para experimentos de CPT: el modelo base `talkie-1930-13b-base` y los checkpoints intermedios ofrecen puntos de comparación reproducibles para nuevas técnicas de entrenamiento continuado.
- Análisis de retención de conocimiento entre periodos: la estructura secuencial de checkpoints permite medir la degradación de periodos anteriores tras cada nueva pasada.
- Generación de texto con sesgo histórico controlado: útil para estudiar cómo un modelo entrenado con datos de una época concreta reproduce el lenguaje y los hechos de ese periodo.
- Validación de protocolos de evaluación factual: el banco con longitudes de tokens emparejadas y evaluación en FP32 sirve como referencia metodológica para otros estudios de conocimiento factual.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la precisión factual en el banco de 52.000 preguntas para el periodo 1968–72:

| Modelo / checkpoint | Precisión factual (1968–72) |
|---|---|
| Base (talkie-1930-13b-base) | 55,10% |
| Antes del CPT de 1968–72 | 68,54% |
| Mitad de pasada (step 6.808) | 74,54% |
| Pasada completa (step 7.219) | 74,74% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 52 GB solo para pesos (13.000 millones de parámetros × 4 bytes), más overhead de activaciones y contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP32 completo.
- No cabe en GPU de consumo en FP32; requeriría cuantización (no publicada en el repositorio) para caber en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: no se documentan en la información disponible; al ser pesos safetensors en FP32, serían compatibles con frameworks estándar de inferencia, pero no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión factual (1968–72) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastcasting-talkie-cpt (pasada completa 1968–72) | 13.000 M | No disponible | 74,74% | Apache 2.0 | Hugging Face |
| talkie-1930-13b-base | 13.000 M | No disponible | 55,10% | No disponible | Hugging Face |
| pastcasting-talkie-cpt (antes del CPT 1968–72) | 13.000 M | No disponible | 68,54% | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se documenta soporte multilingüe.
- La evaluación factual se limita al banco de 52.000 preguntas con opción múltiple; no se certifica la retención de conocimiento entre checkpoints ni la adquisición de las fuentes de entrenamiento, según advierte el propio autor.
- Los resultados de precisión factual no garantizan igual dificultad para todos los modelos, según la model card.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mecanismos de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `talkie-lm/talkie-1930-13b-base` tiene licencia no disponible en la información, lo que conviene verificar antes de uso comercial.
- Los pesos se publican en FP32 sharded, lo que implica requisitos de almacenamiento y memoria elevados (tamaño del repo: 1.118 GB).
- No se documentan longitud de contexto, cuantizaciones ni opciones de despliegue, lo que limita la evaluación de su viabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt
- Dataset de evaluación: https://huggingface.co/datasets/hamlab-princeton/pastcasting-factual-52k
- Modelo base: https://huggingface.co/talkie-lm/talkie-1930-13b-base
- Estado de la release: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt/blob/main/release-status.json
- Resultados de evaluación: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt/blob/main/evaluation-results.json
- Gráfica de precisión por periodo: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt/resolve/main/accuracy-by-periods.png
- CSV por periodo: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt/resolve/main/accuracy-by-periods.csv
- CSV por año: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt/resolve/main/accuracy-by-yearly.csv
- Evidencia de evaluación completa: https://huggingface.co/hamlab-princeton/pastcasting-talkie-cpt/tree/main/cpt-v2/pastcasting-continuous-flat-v3-20261022/evaluation/factual-52k
