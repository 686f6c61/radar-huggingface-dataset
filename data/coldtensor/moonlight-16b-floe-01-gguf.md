# ColdTensor/Moonlight-16B-FLOE-01-GGUF

## Resumen

Moonlight-16B-FLOE-01 es una edición comprimida del modelo MoE `moonshotai/Moonlight-16B-A3B-Instruct` (16B totales, 3B activos), publicada por el usuario ColdTensor en Hugging Face. El objetivo es reducir el peso en disco desde 31,93 GB (F16) hasta 6,71 GB manteniendo una calidad cercana al original en tareas de razonamiento matemático y conversación, de modo que pueda ejecutarse en CPU y en GPUs de consumo. La compresión combina poda de expertos enrutados, cuantización mixta en formato GGUF, destilación desde el modelo original y entrenamiento consciente de cuantización (QAT).

El modelo resultante conserva la arquitectura MoE del original pero elimina el 25 % de los expertos enrutados (de 64 a 48 por capa MoE) y almacena los pesos restantes en precisiones mixtas (Q3_K, Q4_0, Q5_0 y embeddings de 8 bits). Según la model card, en un conjunto de 500 problemas GSM8K no vistos durante el desarrollo, FLOE-01 resuelve 427 frente a los 432 del original, una diferencia consistente con el azar (p=0,60). En una prueba de CPU con 16 hilos alcanza 33,67 tokens por segundo.

Es relevante para quienes necesitan ejecutar un modelo de razonamiento de gama media en hardware modesto sin renunciar a la mayor parte de la calidad del original. No obstante, el autor reconoce que el original supera a FLOE-01 en las tres pruebas de código de su comparación ciega, por lo que la edición está orientada a matemáticas y chat más que a generación de código en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), podada de 64 a 48 expertos enrutados por capa |
| Parametros totales | 12.360.544.992 (base 15,96B según llama.cpp) |
| Parametros activos | 3B (heredado del modelo base Moonlight-16B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: expertos enrutados gate/up en Q3_K, down en Q4_0 (20 capas) o Q5_0 (6 capas), embeddings en 8 bits |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero único `Moonlight-16B-FLOE-01.gguf`, 6.705.647.520 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Moonlight-16B-A3B-Instruct, un transformer con mezcla de expertos de 16B parámetros totales y 3B activos por token. La receta de compresión aplicada por ColdTensor combina cuatro técnicas: poda del 25 % de los expertos enrutados (de 64 a 48 por capa MoE), cuantización mixta en GGUF con distintos tipos según el tensor, destilación desde el modelo original y entrenamiento consciente de cuantización (QAT) sobre los pesos ya cuantizados. La calibración se realizó con el corpus de chat OASST, excluyendo deliberadamente GSM8K para evitar contaminación en la evaluación.

El proceso de QAT se ejecutó en una única RTX PRO 6000 Blackwell (96 GB) durante 102 minutos y 158 pasos. La model card documenta una progresión de experimentos (S4, S5.4, L1, v16, Loop 5) hasta llegar a la versión final FLOE-01. El autor indica que los scripts de evaluación aún no están publicados. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset de destilación.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno.
- Razonamiento matemático: resuelve problemas tipo GSM8K con una tasa de acierto del 85,4 % en el conjunto de validación de 500 problemas.
- Razonamiento paso a paso: la model card sugiere pedirle que explique cada paso de un problema.
- Instrucciones: puntuación de 134 sobre 300 en IFEval-300 (referencia: modelo podado Q8).
- Generación de código: 121 sobre 164 en HumanEval-164, aunque el autor señala que el original es mejor en esta tarea.
- Conocimiento general: 303 sobre 500 en MMLU-500.
- Inferencia en CPU y GPU mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistencia matemática en local: el modelo resuelve problemas de aritmética y álgebra paso a paso con una tasa de acierto cercana al original, lo que permite desplegarlo en portátiles o estaciones sin GPU dedicada para tutoría o verificación de cálculos.
- Chat privado en CPU: con 6,71 GB de peso y 33,67 tokens/s en 16 hilos, es adecuado para asistentes conversacionales que deben ejecutarse íntegramente en el dispositivo sin enviar datos a la nube.
- Prototipado de aplicaciones de razonamiento: sirve para validar pipelines de generación aumentada por recuperación o de cadena de pensamiento en entornos de desarrollo con recursos limitados antes de escalar al modelo completo.
- Evaluación de técnicas de compresión: investigadores pueden reproducir o comparar la receta de poda + QAT + destilación sobre el modelo base Moonlight, ya que la model card documenta cada experimento intermedio.
- Despliegue en entornos con restricciones de memoria: al caber en GPUs de consumo de 8-12 GB con cuantización mixta, permite integrar un modelo de razonamiento en aplicaciones de escritorio o edge.
- Generación de documentación técnica y resúmenes en inglés: el modelo mantiene capacidades de instrucción e IFEval razonables, útiles para tareas de transformación de texto en pipelines internos.
- Filtrado y clasificación de texto: con MMLU-500 en 303/500, puede emplearse como clasificador zero-shot o few-shot en inglés para moderación o etiquetado.

## Benchmarks y rendimiento

Datos publicados en la model card. GSM8K-500 es un conjunto de validación de 500 problemas no vistos; MMLU-500, IFEval-300 y HumanEval-164 son conjuntos reducidos. Chat-30 es una comparación ciega de 30 prompts juzgada por Claude.

| Modelo | Tamano | GSM8K-500 (de 500) | MMLU-500 (de 500) | IFEval-300 (de 300) | HumanEval-164 (de 164) |
|---|---:|---:|---:|---:|---:|
| Original F16 | 31,93 GB | 432 | no disponible | no disponible | no disponible |
| Q8_0 propio | 16,97 GB | 421 | 311 | 134 | 126 |
| Podado 25 % Q8 (referencia) | 13,15 GB | no disponible | 303 | 134 | 121 |
| Loop 5 | 6,71 GB | 401 | 295 | 125 | no disponible |
| v16 | 6,71 GB | 397 | 295 | 132 | 120 |
| **FLOE-01 (QAT)** | **6,71 GB** | **427** | no disponible | no disponible | no disponible |

En la comparación GSM8K-200 usada para seleccionar la receta, FLOE-01 obtuvo 169/200 con perplejidad 4,92, frente a 178/200 y PPL 4,76 del original F16. El autor indica que los valores p de ese conjunto son optimistas porque se usó seis veces para tomar decisiones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7-8 GB para cargar el fichero GGUF de 6,71 GB con overhead de contexto; en CPU requiere unos 7 GB de RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada para el QAT), A100, H100 para despliegues de mayor throughput; RTX 4090, RTX 3090, RTX 4070 Ti o superiores para inferencia local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Despliegue: llama.cpp (build b12128 usado en la evaluación), Ollama, y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI.
- Rendimiento medido: 33,67 tokens/s en CPU con 16 hilos. No se publican cifras de throughput en GPU.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-500 | Licencia | Formato |
|---|---|---|---|---|---|
| Moonlight-16B-FLOE-01 | 12,36B (3B activos) | no disponible | 427/500 | MIT | GGUF 6,71 GB |
| Moonlight-16B-A3B-Instruct (original) | 16B (3B activos) | no disponible | 432/500 | MIT | safetensors 31,93 GB |
| Moonlight Q8_0 (cuantizacion estandar) | 16B (3B activos) | no disponible | 421/500 | MIT | GGUF 16,97 GB |
| Moonlight podado 25 % Q8 | 13,15 GB | no disponible | no disponible | MIT | GGUF 13,15 GB |

La ventaja principal de FLOE-01 frente a una cuantizacion GGUF convencional del mismo modelo es el tamano: 6,71 GB frente a 16,97 GB del Q8_0, con una perdida de 6 aciertos sobre 500 en GSM8K. Frente al original en F16, la perdida es de 5 aciertos y el ahorro de espacio es de 25,22 GB.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se garantiza calidad en castellano u otros idiomas.
- El autor reconoce que el original supera a FLOE-01 en las tres pruebas de código de su comparación ciega; no se recomienda para generación de código en producción sin validación adicional.
- La poda del 25 % de expertos y la cuantización mixta pueden degradar capacidades no evaluadas (contexto largo, tool calling, tareas multilingües).
- La evaluación se apoya en conjuntos reducidos (GSM8K-200 reutilizado seis veces, MMLU-500, IFEval-300, HumanEval-164), con valores p parcialmente optimistas.
- No se documenta la longitud de contexto soportada; debe verificarse en llama.cpp antes de usarla en aplicaciones con ventanas largas.
- Los scripts de evaluación no están publicados, lo que dificulta la reproducibilidad independiente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas matemáticas el 14,6 % de fallos en GSM8K-500 debe tenerse en cuenta para aplicaciones críticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColdTensor/Moonlight-16B-FLOE-01-GGUF
- Descarga directa del GGUF: https://huggingface.co/ColdTensor/Moonlight-16B-FLOE-01-GGUF/resolve/main/Moonlight-16B-FLOE-01.gguf
- Modelo base: https://huggingface.co/moonshotai/Moonlight-16B-A3B-Instruct
- Modelo alternativo del mismo autor para código: https://huggingface.co/ColdTensor/Laguna-XS-2.1-Coldfit-13GB-GGUF
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
