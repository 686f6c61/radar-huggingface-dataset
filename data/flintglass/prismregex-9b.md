# flintglass/PrismRegex-9B

## Resumen

PrismRegex-9B es un ajuste fino (LoRA SFT, r=64) del modelo Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs. Está entrenado exclusivamente sobre un corpus sintético propio, PrismRegex-Hard-Corpus, compuesto por expresiones regulares de Python 3.10 verificadas por ejecución y seguras frente a ReDoS (denegación de servicio por retroceso excesivo), repartidas en 14 dominios de entrenamiento. El modelo tiene 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) y se distribuye en formato safetensors BF16 bajo licencia Apache-2.0.

El problema que resuelve es concreto: la generación de expresiones regulares correctas, exactas y seguras frente a ataques ReDoS, una tarea en la que los modelos generalistas fallan con frecuencia. El ajuste se evaluó con un protocolo de ejecución real de `re.fullmatch` sobre cadenas de prueba ocultas y un umbral de seguridad ReDoS de menos de 50 ms. Frente al modelo base sin ajustar, el ajuste mejora la métrica principal All-12 Safe Pass@1 de 39,80% a 57,80% (+18,00 puntos), manteniendo una tasa de expresiones válidas del 95,60% y reduciendo la longitud media de salida a 48,4 tokens.

Es relevante ahora porque demuestra que un ajuste fino pequeño y especializado, con datos sintéticos verificados por ejecución, puede superar al modelo base en una tarea técnica acotada y acercarse a modelos de decenas de veces más parámetros, con una licencia permisiva y un coste de inferencia muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B, tipo `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en safetensors; versiones GGUF publicadas en flintglass/PrismRegex-9B-GGUF (cuantizaciones concretas no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |
| Tamano del repositorio | 17,9 GB |
| Tipo de ajuste | LoRA SFT, rango r=64 |
| Modelo base | Qwen/Qwen3.5-9B |
| Dataset de entrenamiento | flintglass/PrismRegex-Hard-Corpus (100% sintetico) |
| Fecha de creacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA SFT con rango r=64 sobre el modelo base Qwen/Qwen3.5-9B, de arquitectura transformer y pipeline de generación de texto. No se han publicado detalles sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset más allá de la descripción del corpus.

El corpus de entrenamiento, PrismRegex-Hard-Corpus, es 100% sintético y fue generado mediante un pipeline de oráculo de ejecución de expresiones regulares con dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), bajo licencia Apache-2.0. Cubre 14 dominios de ingeniería de entrenamiento y todos los splits son estrictamente disjuntos en dominios. Las expresiones regulares del corpus están verificadas por ejecución en Python 3.10 y son seguras frente a ReDoS. No se menciona el uso de RLHF o DPO en la información disponible.

La innovación técnica destacable es el propio protocolo de evaluación: ejecución real de `re.fullmatch` contra seis ejemplos visibles y seis cadenas de prueba ocultas (nunca mostradas en el prompt), con una puerta de seguridad ReDoS de menos de 50 ms. El checkpoint seleccionado fue la época 3, elegida estrictamente sobre validación (300 tareas, mejor All-12 Safe Pass@1 de 48,00%).

## Capacidades

- Generación de expresiones regulares de Python 3.10 verificadas por ejecución.
- Generación de expresiones regulares seguras frente a ReDoS (retroceso catastrófico).
- Razonamiento técnico y de programación orientado a la tarea de regex.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la etiqueta `coding-agent` aparece en los tags, pero no se detallan capacidades de agente.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: las etiquetas `regex`, `regular-expressions`, `redos-safe` y `python` describen el dominio de especialización; no se mencionan modo de razonamiento (etiquetas think), visión ni audio.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).

## Casos de uso

- Validación de formularios y entradas en producción: el modelo genera patrones que cumplen la semántica exacta de la tarea (verificado con `re.fullmatch` sobre cadenas ocultas) y evita patrones con retroceso catastrófico, lo que reduce el riesgo de ReDoS en servicios web expuestos a entrada de usuario.
- Asistente de desarrollo integrado en el IDE: dado un conjunto de ejemplos visibles, el modelo produce una expresión regular en unos 48 tokens de media, lo que permite respuestas rápidas y de bajo coste en complementos de editor o extensiones de VS Code.
- Migración y saneamiento de reglas de validación: en proyectos con cientos de patrones heredados, el modelo puede reescribir expresiones regulares vulnerables a ReDoS manteniendo el comportamiento sobre los casos de prueba existentes.
- Generación de parsers de logs y extracción de campos: el ajuste sobre 14 dominios de ingeniería le permite crear patrones de extracción para formatos de log, con verificación frente a ejemplos ocultos antes de desplegar.
- Automatización de pruebas de seguridad: el modelo puede usarse como generador de candidatos en pipelines de fuzzing o de auditoría de expresiones regulares, filtrando por la puerta de 50 ms de ReDoS.
- Agente de código en tareas acotadas: con la etiqueta `coding-agent` y una ventana de salida corta, puede integrarse como sub-agente especializado en un flujo mayor que delegue la generación de regex en este modelo y el resto de la lógica en un modelo generalista.
- Educación y documentación técnica: explicación y generación de patrones para tutoriales, con la ventaja de que las salidas son verificables por ejecución.

## Benchmarks y rendimiento

Evaluación sobre PrismRegex-Hard (`hard_test`, n = 500 tareas / 6.000 cadenas de prueba, 4 dominios no vistos). Todos los modelos evaluados con `temperature=0.0`, `max_tokens=256`, ejecución real de `re.fullmatch` contra 6 ejemplos visibles y 6 cadenas ocultas, y puerta de seguridad ReDoS de menos de 50 ms.

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex válidas | Tokens medios |
|---|---:|---:|---:|---:|
| flintglass/PrismRegex-9B (entrenado, época 3) | 57,80% | 70,20% | 95,60% | 48,4 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 39,80% | 48,00% | 86,00% | 53,9 |
| Gemma-4-31B-IT | 73,00% | 81,80% | 94,80% | 55,0 |
| DeepSeek-V3.2 | 68,40% | 75,80% | 92,60% | 55,3 |
| Qwen3.6-35B-A3B | 59,60% | 67,00% | 96,40% | 48,3 |
| Qwen3.8-27B | 57,20% | 61,20% | 93,40% | 46,6 |
| GPT-OSS-120B | 53,00% | 56,00% | 58,20% | 202,7 |

Nota del autor: los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus. El checkpoint se seleccionó sobre validación (300 tareas, mejor All-12 Safe Pass@1 de 48,00%).

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 18 GB de pesos (8,95 B × 2 bytes) más el overhead de contexto y KV cache; en cuantización GGUF de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB. Las cuantizaciones concretas no se detallan en la información disponible.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantizaciones de 8 bits; GPUs de 12-16 GB para cuantizaciones de 4-5 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16 o cuantizaciones; en GPUs de 8-12 GB mediante GGUF de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama mediante la versión GGUF; vLLM y TGI para safetensors en servidor; transformers como referencia.
- Latencia y throughput estimados: no disponibles. Como referencia indirecta, el modelo genera una media de 48,4 tokens por respuesta en la tarea de evaluación, lo que implica salidas cortas y baja latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismRegex-9B | 8,95 B | no disponible | 57,80% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | aproximadamente 9 B | no disponible | 39,80% | Apache-2.0 (según modelo base) | Hugging Face |
| Qwen3.8-27B | 27 B | no disponible | 57,20% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35 B totales (MoE, A3B activos) | no disponible | 59,60% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 68,40% | no disponible | OpenRouter |
| Gemma-4-31B-IT | 31 B | no disponible | 73,00% | no disponible | OpenRouter |

La comparativa muestra que PrismRegex-9B, con un tamaño de un tercio o menos que los modelos de 27-35 B, iguala o supera a Qwen3.8-27B y Qwen3.6-35B-A3B en la tarea específica, y queda por debajo de DeepSeek-V3.2 y Gemma-4-31B-IT. No hay datos de contexto ni de licencia para los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a expresiones regulares de Python 3.10; el rendimiento en tareas generales de código o conversación puede degradarse respecto al modelo base.
- Idioma: solo inglés; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Corpus 100% sintético: el entrenamiento y la evaluación proceden de la misma distribución sintética generada por dos modelos (gemma-4-26b-a4b-it y gpt-oss-120b), lo que puede introducir sesgos del generador y limitar la generalización a dominios reales no representados.
- Riesgo de alucinación: como todo modelo generativo, puede producir expresiones regulares sintácticamente válidas pero semánticamente incorrectas; la evaluación con cadenas ocultas mitiga pero no elimina este riesgo.
- Seguridad ReDoS: la puerta de 50 ms se aplica en evaluación, no en tiempo de generación; en producción conviene validar las salidas con ejecución real antes de desplegar.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen/Qwen3.5-9B.
- Contexto: no se ha publicado la longitud de contexto; no se puede asumir una ventana larga para prompts con muchos ejemplos.
- Datos de hardware y latencia no publicados: las estimaciones de VRAM son cálculos a partir del número de parámetros, no mediciones del autor.
- Descargas y adopción bajas (10 descargas, 0 likes en el momento de la consulta): el modelo es reciente y no cuenta aún con validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismRegex-9B
- Versión GGUF: https://huggingface.co/flintglass/PrismRegex-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelos citados en la evaluación: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/deepseek/deepseek-v3.2, https://huggingface.co/qwen/qwen3.6-35b-a3b, https://huggingface.co/qwen/qwen3.8-27b, https://huggingface.co/openai/gpt-oss-120b
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
