# flintglass/Inkling-2-Mini-PrismRegex

## Resumen

Inkling-2-Mini-PrismRegex es un ajuste fino por SFT (LoRA, r=32) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El modelo está especializado en una tarea muy concreta: generar expresiones regulares de Python 3.10 (módulo `re`) que sean correctas y seguras frente a ataques ReDoS (Regular Expression Denial of Service). El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismRegex-Hard-Corpus, compuesto por tareas verificadas por ejecución real de expresiones regulares en 14 dominios de ingeniería.

La relevancia del modelo radica en su enfoque vertical: parte de un modelo base sin ajustar que obtiene un 0% de acierto en la métrica principal (All-12 Safe Pass@1) y lo eleva hasta el 80,80% tras una época de entrenamiento, superando en esa métrica a modelos de referencia mucho más grandes como Gemma-4-31B-IT (73,00%), DeepSeek-V3.2 (68,40%) o GPT-OSS-120B (53,00%). Además, reduce el consumo medio de tokens por respuesta de 254 a 67, lo que abarata la inferencia.

El modelo se distribuye en BF16 con licencia Apache-2.0 (incluido el modelo base), lo que permite uso comercial sin restricciones adicionales. Existe además una versión cuantizada en GGUF publicada por el mismo autor. El idioma declarado es únicamente inglés. La información disponible no detalla el tamaño del modelo base ni su arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; ajuste LoRA r=32 sobre SFT) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repositorio separado (niveles no especificados) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en flintglass/Inkling-2-Mini-PrismRegex-GGUF |
| Tamano del repo | 54,9 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Dataset de entrenamiento | flintglass/PrismRegex-Hard-Corpus (100% sintético) |
| Metodo de ajuste | Tinker LoRA SFT, r=32 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, número de capas, mecanismo de atención o contexto máximo). Lo que sí está documentado es el procedimiento de ajuste: un SFT con LoRA de rango 32 ejecutado mediante Tinker sobre el modelo base, entrenado exclusivamente con el corpus PrismRegex-Hard-Corpus. Este corpus es 100% sintético y fue generado por un pipeline dual de modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) que actúa como oráculo de ejecución: cada expresión regular se valida ejecutándola realmente con `re.fullmatch` de Python 3.10. El corpus cubre 14 dominios de ingeniería y está diseñado para que las expresiones generadas sean seguras frente a ReDoS (tiempo de ejecución inferior a 50 ms en las pruebas).

La evaluación se realizó sobre el conjunto `hard_test` (500 tareas, 6.000 cadenas de prueba, 4 dominios no vistos durante el entrenamiento), con temperatura 0,0 y `max_tokens=256`. Cada tarea incluye 6 ejemplos visibles en el prompt y 6 cadenas de prueba ocultas de casos límite que nunca se muestran al modelo. El checkpoint se seleccionó estrictamente sobre `validation.jsonl` (300 tareas), eligiendo la mejor métrica de validación All-12 Safe Pass@1 del 87,00%. No se documentan detalles sobre RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de expresiones regulares de Python 3.10 (`re`) verificadas por ejecución real, con énfasis en seguridad ReDoS.
- Razonamiento sobre casos límite: el modelo debe generalizar a cadenas de prueba ocultas no presentes en el prompt.
- Generación de código Python en el dominio acotado de expresiones regulares.
- Modo de respuesta conciso: reduce el consumo medio de tokens de 254 a 67 frente al modelo base, lo que sugiere una salida más directa y menos verbosa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; las etiquetas de la model card incluyen "coding-agent" como etiqueta descriptiva, pero no se detallan capacidades agénticas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de validadores de entrada en producción: el modelo produce expresiones regulares de Python que se ejecutan con `re.fullmatch` y pasan una puerta de seguridad ReDoS de menos de 50 ms, lo que permite integrarlas en validación de formularios, APIs o parsers sin riesgo de denegación de servicio por backtracking catastrófico.
- Revisión de seguridad de expresiones regulares existentes: dado un conjunto de ejemplos positivos y negativos, el modelo puede proponer alternativas seguras y verificables, útil en auditorías de código donde se detectan patrones vulnerables a ReDoS.
- Automatización en pipelines de CI/CD: al ser un modelo pequeño y de salida concisa (67 tokens de media), puede invocarse como paso de generación o corrección de regex dentro de un pipeline de integración continua, con coste de inferencia bajo.
- Herramientas para desarrolladores (IDE, linters): integración como asistente que, a partir de ejemplos de cadenas que deben coincidir y no coincidir, devuelve una regex lista para pegar en código Python, con garantía de ejecución verificada.
- Extracción de datos estructurados de logs o texto: generación de patrones para parsear formatos concretos (fechas, identificadores, rutas) donde la corrección frente a casos límite ocultos es crítica.
- Evaluación y benchmarking de modelos de código: el corpus PrismRegex-Hard y la métrica All-12 Safe Pass@1 permiten comparar modelos en una tarea de código verificable por ejecución, útil para investigación en evaluación de LLMs.
- Docencia y formación en expresiones regulares: el modelo puede servir como generador de ejemplos de patrones seguros y de casos límite, con la ventaja de que las salidas están validadas por ejecución real.

## Benchmarks y rendimiento

Evaluación sobre PrismRegex-Hard (`hard_test`, n=500 tareas, 6.000 cadenas de prueba, 4 dominios no vistos), temperatura 0,0, `max_tokens=256`:

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex válidas | Tokens medios |
|---|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismRegex (Ep 1) | 80,80% | 88,40% | 97,40% | 67,0 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 95,60% | 254,0 |
| Gemma-4-31B-IT | 73,00% | 81,80% | 94,80% | 55,0 |
| DeepSeek-V3.2 | 68,40% | 75,80% | 92,60% | 55,3 |
| Qwen3.6-35B-A3B | 59,60% | 67,00% | 96,40% | 48,3 |
| Qwen3.8-27B | 57,20% | 61,20% | 93,40% | 46,6 |
| GPT-OSS-120B | 53,00% | 56,00% | 58,20% | 202,7 |

Nota del autor: los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus, mientras que el modelo presentado fue entrenado sobre el mismo. Los conjuntos de entrenamiento, validación y prueba usan dominios de ingeniería estrictamente disjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 54,9 GB, pero el autor advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: existe una versión GGUF publicada por el mismo autor (flintglass/Inkling-2-Mini-PrismRegex-GGUF), lo que sugiere compatibilidad con runtimes de inferencia GGUF como llama.cpp u Ollama; no se detallan otras opciones (vLLM, TGI) ni configuraciones probadas.
- Latencia y throughput: no disponibles. Como referencia indirecta, el modelo genera una media de 67 tokens por respuesta, frente a 254 del base, lo que reduce el coste por consulta.

## Comparativa con modelos similares

| Modelo | Enfoque | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---|---|
| flintglass/Inkling-2-Mini-PrismRegex | Ajuste fino especializado en regex ReDoS-safe | 80,80% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| thinkingmachines/Inkling-2-Mini | Modelo base generalista | 0,00% | no disponible en la información | Hugging Face |
| Gemma-4-31B-IT | Modelo generalista de gran tamaño | 73,00% | no disponible en la información | Hugging Face / Google |
| DeepSeek-V3.2 | Modelo generalista de gran tamaño | 68,40% | no disponible en la información | Hugging Face / API |
| GPT-OSS-120B | Modelo generalista de gran tamaño | 53,00% | no disponible en la información | Hugging Face / OpenAI |

La comparación se limita a la tarea PrismRegex-Hard; no hay datos de benchmarks generalistas (MMLU, HumanEval, GSM8K) para este modelo en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a expresiones regulares de Python 3.10; su rendimiento en tareas generales de código o texto no está documentado y podría degradarse respecto al modelo base.
- Riesgo de sobreajuste al dominio: el corpus es 100% sintético y generado por dos modelos concretos; aunque los conjuntos de prueba usan dominios disjuntos, la distribución sintética puede no cubrir todos los casos del mundo real.
- Evaluación con posible ventaja de entrenamiento: el modelo fue ajustado sobre el mismo corpus con el que se evalúa, mientras que los baselines se evaluaron zero-shot; los resultados no son directamente comparables en condiciones de igualdad.
- Idiomas: solo inglés declarado; no hay garantía de comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado; el modelo puede generar expresiones regulares sintácticamente válidas pero semánticamente incorrectas fuera de los casos cubiertos por los ejemplos del prompt.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los modelos usados para generar el corpus sintético.
- Advertencia del autor: el recuento de parámetros del repositorio no está verificado; no debe usarse para inferir tamaño, VRAM ni requisitos de despliegue.
- Despliegue en producción: no hay datos publicados de latencia, throughput ni estabilidad en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismRegex
- Versión GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismRegex-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
