# killian1024/Qwen4-35B-A3B-Koder-v5-HighPrec-GGUF

## Resumen

Koder v1 HighPrecision GGUF es una cuantización en formato GGUF de un fine-tune de Qwen4-35B-A3B orientado a generación y edición de código en local. Lo publica el usuario killian1024 bajo la marca Kibi Weights, y parte del modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE con 35.037.607.040 parámetros totales según los metadatos del Hub.

El modelo se distribuye en dos builds de alta precisión, Q6_K (29,40 GB) y Q8_0 (37,65 GB), y requiere una tabla de embeddings por capas en BF16 (40,96 GB) compartida entre builds, publicada por separado por ISTA-DASLab. El post-entrenamiento se centra en reducir la longitud de las secuencias de razonamiento en tareas de programación, de modo que el modelo genera menos tokens de salida que el base manteniendo una tasa de acierto similar.

Es relevante porque ejemplifica el ecosistema de derivados comunitarios de modelos MoE grandes: fine-tunes con datos verificados por ejecución, cuantizaciones GGUF para llama.cpp y evaluaciones reproducibles con protocolo público, todo bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer; detalles de capas y expertos no disponibles |
| Parámetros totales | 35.037.607.040 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de inferencia usa -c 8192) |
| Tipos de cuantización | Q6_K y Q8_0 (builds publicados); el benchmark se realizó sobre el build GSQ-RCO IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35.037.607.040 parámetros totales. Kibi Weights modificó 220 proyecciones y fusionó las actualizaciones; los routers, los expertos enrutados, la tabla de embeddings y la cabeza de draft permanecieron congelados. El build compacto GSQ-RCO conserva los pesos de expertos enrutados de ISTA-DASLab y omite la tabla de embeddings, que se carga aparte en BF16 mediante la opción `--ple` de llama-server.

El entrenamiento final combina dos rondas de fine-tuning on-policy sobre soluciones que pasaron comprobaciones de ejecución (65% del merge) con una etapa previa de código y edición (35%). En algunos problemas de concurso la selección se basó únicamente en casos de ejemplo públicos, y el efecto de esta limitación sobre el rendimiento en tests ocultos no está medido. El objetivo del post-entrenamiento es acortar las secuencias de razonamiento en tareas de programación.

## Capacidades

- Generación de texto y código en el pipeline text-generation.
- Edición de código y generación de parches, con instrucción explícita de revisar parches y ejecutar tests en un espacio aislado.
- Razonamiento con esfuerzo configurable (la evaluación usa high reasoning effort) y etiquetas think en la salida.
- Conversación multi-turno (tag conversational) con plantilla Jinja (`--jinja`).
- Compatible con endpoints (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Asistente de código en local: con Q6_K (29,40 GB) más la tabla BF16 se puede ejecutar en una workstation con GPU de 96 GB o con offloading parcial de la tabla a CPU (`-ot "per_layer_token_embd=CPU"`), generando y editando código sin enviar datos a la nube.
- Generación de parches en pipelines de revisión: el modelo produce parches que se revisan y se validan con tests en un workspace aislado antes de fusionarlos, aprovechando su entrenamiento sobre soluciones que pasaron comprobaciones de ejecución.
- Resolución de tareas de programación con menos tokens de salida: en el conjunto de 407 tareas generó un 33,2% menos de tokens que el base (536.989 frente a 803.614), lo que reduce coste y latencia en entornos con límite de salida.
- Autocompletado y edición en IDE mediante llama-server: el servidor expone una API local con `--jinja` y un slot (`-np 1`), adecuado para integraciones de editor con contexto de 8192 tokens.
- Evaluación comparativa de fine-tunes de código: el repositorio publica CSV de resultados y protocolo de evaluación, útil para reproducir comparativas entre Koder, Swift y el base Qwen4.
- Despliegue en servidores con GPU Blackwell: el protocolo de evaluación se ejecutó en una RTX PRO 6000 Blackwell con llama-server, configuración representativa para estaciones de trabajo de inferencia local.

## Benchmarks y rendimiento

Resultados del build GSQ-RCO IQ3_XXS (no de los builds Q6_K/Q8_0 publicados en este repo). Cada build se ejecutó una vez por prompt en 417 tareas; cada comparación excluye tareas sin respuesta de algún build participante. Grader v2.1 con tests ocultos de LiveCodeBench.

| Suite | Koder | Swift | Base |
|---|---:|---:|---:|
| HumanEval+ | 147/164 | 148/164 | 145/164 |
| BigCodeBench-Hard | 39/148 | 37/148 | 36/148 |
| Aider Polyglot | 23/59 | 23/59 | 25/59 |
| LiveCodeBench | 17/34 | 22/34 | 25/34 |
| **Aprobadas** | **226/405** | **230/405** | **231/405** |
| Tokens de salida | 514.187 | 522.981 | 780.613 |

En la comparación por pares con el base (407 tareas), Koder generó un 33,2% menos de tokens (536.989 frente a 803.614) y aprobó 226 tareas frente a 232; la diferencia de tasa de aprobado fue de −1,47 puntos porcentuales (intervalo bootstrap del 95%: −5,41 a +2,21). Frente a Swift, generó un 1,7% menos de tokens y aprobó cuatro tareas menos; la mayor diferencia fue en LiveCodeBench, donde Swift aprobó cinco problemas más.

Configuración de ejecución: RTX PRO 6000 Blackwell, llama-server 4fd7910, PLE en BF16, caché KV Q8_0, high reasoning effort, límite de salida de 16.384 tokens, temperatura 0,6, top-p 0,95, top-k 20, semilla 42. Los recuentos incluyen razonamiento y no miden latencia.

## Requisitos de hardware

- Almacenamiento en disco: Q6_K 29,40 GB; Q8_0 37,65 GB; con la tabla BF16 de 40,96 GB, 70,36 GB y 78,61 GB respectivamente.
- La memoria en tiempo de ejecución varía con la longitud de contexto, la precisión de la caché y el offloading.
- GPU de referencia en la evaluación: RTX PRO 6000 Blackwell.
- Con `-ot "per_layer_token_embd=CPU"` la tabla de embeddings puede residir en CPU, lo que reduce la VRAM necesaria a costa de latencia.
- Cabe en GPU de consumo: no disponible (no se documenta en la información proporcionada).
- Despliegue: llama-server de llama.cpp con soporte `--ple` y `--jinja`; vLLM, Ollama o TGI no están documentados para este build.
- Latencia y throughput: no disponibles; el autor indica que los recuentos no miden latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento (405 tareas) | Notas |
|---|---|---|---|---|---|
| Koder v1 (GSQ-RCO IQ3_XXS) | 35.037.607.040 | no disponible | Apache 2.0 | 226/405, 514.187 tokens | Fine-tune con menos tokens de salida |
| Swift-Qwen4-35B-A3B-GSQ-RCO | no disponible | no disponible | no disponible | 230/405, 522.981 tokens | Alternativa comparable del mismo base |
| Qwen4-35B-A3B (base) | 35.037.607.040 | no disponible | Apache 2.0 | 231/405, 780.613 tokens | Modelo base sin fine-tune |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al build GSQ-RCO IQ3_XXS, no a los builds Q6_K y Q8_0 que contiene este repositorio; el rendimiento de estos últimos no está medido.
- Cada build se ejecutó una sola vez por prompt y se registraron ocho timeouts por build; la comparación excluye tareas sin respuesta de algún participante.
- Posible exposición previa a tareas individuales de los benchmarks; los tests ocultos de LiveCodeBench se incorporaron en el grader v2.1.
- En algunos problemas de concurso la selección de datos se basó solo en casos de ejemplo públicos, con efecto desconocido sobre tests ocultos.
- Koder aprueba menos tareas que el base (226 frente a 232 en la comparación por pares) y menos que Swift en LiveCodeBench (17 frente a 22).
- Los GGUFs omiten la tabla de embeddings y requieren descargar aparte la tabla BF16 de 40,96 GB de ISTA-DASLab; sin ella no funcionan.
- Requiere un llama-server compatible con Qwen4 y soporte `--ple`; versiones sin esta opción no son válidas.
- El autor recomienda revisar los parches generados y ejecutar tests en un espacio aislado.
- Idiomas soportados, sesgos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero es un derivado independiente del modelo de Qwen y conserva pesos de expertos de ISTA-DASLab.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/killian1024/Qwen4-35B-A3B-Koder-v5-HighPrec-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Otros builds: https://huggingface.co/KibiWeights/Qwen4-35B-A3B-Koder-v5-GGUF
- Tabla de embeddings BF16 (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Informe técnico: https://kibiweights.com/koder.html
- Protocolo de evaluación: https://kibiweights.com/koder.html#breakdown
- CSV de comparación de tres modelos: https://kibiweights.com/comparison.csv
- CSV de comparación por pares: https://kibiweights.com/results.csv
- Modelo Swift comparable: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Archivos del repositorio: https://huggingface.co/killian1024/Qwen4-35B-A3B-Koder-v5-HighPrec-GGUF/tree/main
