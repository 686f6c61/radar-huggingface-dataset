# kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF

## Resumen

Particle Muse Glimmer 1.5 30B GGUF es una cuantización en formato GGUF del modelo base Meta Muse Glimmer 1.5 30B, publicada por el usuario kineticforge bajo el repositorio `kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF`. El modelo base procede de `meta-models/Muse-Glimmer-1.5-30B` y la conversión se ha realizado directamente desde el BF16 fijado de ggml-org con llama.cpp build b12977, sin ajuste fino posterior. El repositorio acumula 1.257 descargas y un tamaño de 26,2 GB, con pesos totales de 27.854.794.240 parámetros según los metadatos del Hub.

El objetivo de esta publicación es ofrecer una versión ejecutable en local con llama.cpp que reduzca los requisitos de VRAM frente al formato original. El autor distribuye variantes Q3_K_S (12,51 GB) y Q3_K_M (13,68 GB), y publica mediciones de memoria y velocidad en una RTX 5090. La ficha se centra en la build Q3_K_M, que mantiene 156 matrices a cuatro o cinco bits frente a los tres bits de la build más pequeña.

La relevancia actual reside en que permite ejecutar un modelo de aproximadamente 28.000 millones de parámetros en una GPU de consumo de gama alta con cuantización de 3 bits, a costa de una pérdida de precisión que el autor no ha cuantificado con evaluaciones de calidad. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el modelo base incluye una política de uso de Meta que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en las pruebas del autor; el servidor de ejemplo arranca con 8.192 y se puede ampliar con `-c` |
| Tipos de cuantizacion | Q3_K_S (12,51 GB), Q3_K_M (13,68 GB); la build Q3_K_M contiene 261 tensores Q3_K, 151 Q4_K, 5 Q5_K, 1 Q6_K y 313 tensores F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con política de uso de Meta asociada al modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. Los metadatos indican que se trata de un modelo de generación de texto conversacional con 27.854.794.240 parámetros y que la build soporta etiquetas think y un parámetro `reasoning_effort` en la plantilla de chat, lo que sugiere un modo de razonamiento configurable. No se especifica si emplea transformer denso, mezcla de expertos u otra variante.

El proceso de cuantización lo realizó Kinetic Forge directamente sobre la conversión BF16 fijada por ggml-org, usando llama.cpp b12977 y sin ajuste fino. La build Q3_K_M conserva 156 matrices a cuatro o cinco bits que la build Q3_K_S almacena a tres bits, lo que en teoría reduce la degradación de calidad, aunque el autor declara explícitamente que no ha establecido diferencias de calidad entre ambas builds. El vision projector y el asistente DFlash se distribuyen por separado y no han sido probados con esta build.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de plantilla Jinja (`--jinja`) y parámetros de plantilla como `reasoning_effort`.
- Modo de razonamiento configurable mediante etiquetas think y el parámetro `reasoning_effort` (el ejemplo usa `high`).
- Capacidad de visión: el modelo base dispone de vision projector, pero es un componente separado no incluido ni probado en esta build.
- Capacidad de asistente DFlash: disponible como componente separado en el modelo base, no probado con esta cuantización.
- Soporte de tool calling: no confirmado en la documentación; las pruebas del autor se realizaron sin herramientas.
- Capacidades multilingües: no disponible.
- Capacidades de código y matemáticas: no documentadas; las comprobaciones del autor incluyen pruebas de probabilidad, Python y JSON, pero no evaluaciones de rendimiento.

## Casos de uso

- Inferencia local en GPU de consumo: la build Q3_K_M ocupa 15,05 GiB de VRAM pico en una RTX 5090 con asignación de 65.536 tokens y cachés KV en FP16, lo que permite ejecutar un modelo de casi 28.000 millones de parámetros en hardware de gama alta sin servidor dedicado.
- Servidor de chat local con API compatible con OpenAI: el comando de ejemplo de llama-server expone `http://localhost:8080/v1`, de modo que clientes que hablan el protocolo OpenAI pueden conectarse sin cambios.
- Razonamiento con presupuesto de cómputo ajustable: el parámetro `reasoning_effort` permite subir o bajar el esfuerzo de razonamiento según la tarea, útil en flujos donde se prioriza latencia frente a profundidad.
- Procesamiento de documentos largos: con 65.536 tokens de asignación de contexto en las pruebas del autor, el modelo puede manejar prompts extensos, aunque el contexto se comparte entre prompt, razonamiento y respuesta.
- Integración en pipelines de generación de código o JSON: el autor verificó comprobaciones de Python y JSON en las tres builds, lo que indica que el formato de salida estructurada funciona tras la cuantización, aunque no se han publicado métricas de calidad.
- Despliegue en entornos con restricciones de licencia permisiva: al ser Apache 2.0, encaja en productos comerciales que requieren licencias abiertas, siempre que se respete la política de uso de Meta del modelo base.
- Evaluación comparativa de cuantizaciones: el repositorio incluye los prompts y comprobaciones usados en las pruebas, lo que permite reproducir la comparación entre Q3_K_S, Q3_K_M y la build INT4 de Meta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor incluye únicamente mediciones de memoria y velocidad en una RTX 5090 con asignación de 65.536 tokens, prompts cortos, `reasoning_effort` alto, cachés KV en FP16, flash attention, un slot, sin herramientas ni drafting y límite de salida de 10.000 tokens incluyendo razonamiento:

| Build | Fichero | VRAM pico GPU | Decode tok/s | Tokens generados | Tiempo para tres peticiones |
|---|---:|---:|---:|---:|---:|
| Q3_K_S | 12,51 GB | 13,96 GiB | 96,6 | 3.017 | 31,5 s |
| Q3_K_M | 13,68 GB | 15,05 GiB | 89,6 | 2.685 | 30,3 s |
| Meta INT4 | 15,69 GB | 16,75 GiB | 80,4 | 2.800 | 35,1 s |

El autor advierte que se trata de una ejecución corta para detectar problemas de exportación y que es insuficiente para clasificar precisión o predecir velocidad cotidiana. Las tres builds superaron las mismas comprobaciones de probabilidad, Python y JSON.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,05 GiB de pico en GPU con la build Q3_K_M según la medición del autor en RTX 5090, incluyendo el escritorio y otros procesos en segundo plano; la build Q3_K_S usa 13,96 GiB.
- GPU recomendadas: RTX 5090 es la única GPU con mediciones publicadas. Por el tamaño de los pesos (13,68 GB en Q3_K_M), se requiere una GPU con al menos 16 GB de VRAM para la build Q3_K_M y 14 GB para Q3_K_S, aunque no hay pruebas publicadas en otras tarjetas.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM según la medición del autor; no hay datos para tarjetas de 12 GB o menos.
- Opciones de despliegue: llama.cpp build b12977 o posterior con soporte Muse Glimmer, mediante `llama-server` con `-ngl 999 -fa on -np 1 -c 8192 --jinja`; el repositorio también referencia la build INT4 de Meta como alternativa.
- Latencia y throughput estimados: 89,6 tok/s de decode con Q3_K_M en RTX 5090 y 96,6 tok/s con Q3_K_S, con las condiciones de prueba descritas arriba. El tiempo de tres peticiones fue de 30,3 s para Q3_K_M y 31,5 s para Q3_K_S, incluyendo procesamiento de prompt y generación pero excluyendo la carga del modelo.
- Parámetros de muestreo recomendados por el autor: temperatura 1,0, top-p 0,95, top-k 64 y min-p 0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Particle Muse Glimmer 1.5 30B Q3_K_M | 27.854.794.240 | 65.536 tokens en pruebas | 89,6 tok/s decode en RTX 5090; sin benchmarks de calidad | Apache 2.0 | GGUF en Hugging Face |
| Particle Muse Glimmer 1.5 30B Q3_K_S | 27.854.794.240 | 65.536 tokens en pruebas | 96,6 tok/s decode en RTX 5090; sin benchmarks de calidad | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B Meta INT4 | no disponible | no disponible | 80,4 tok/s decode en RTX 5090; sin benchmarks de calidad | no disponible en la información | GGUF en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits en la mayoría de matrices puede degradar la calidad frente al BF16 original; el autor no ha establecido diferencias de calidad entre Q3_K_S y Q3_K_M, por lo que la elección entre ambas no está respaldada por evaluaciones.
- Las mediciones de rendimiento provienen de una única ejecución corta en una RTX 5090, con prompts cortos y tres peticiones; el propio autor indica que son insuficientes para predecir velocidad cotidiana o precisión.
- El contexto se comparte entre prompt, razonamiento y respuesta, de modo que el modo de razonamiento alto reduce el espacio disponible para la respuesta.
- La build no incluye el vision projector ni el asistente DFlash, que se distribuyen por separado y no han sido probados con esta cuantización.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos.
- No hay datos sobre tool calling ni sobre rendimiento en código o matemáticas más allá de comprobaciones básicas de Python y JSON.
- La licencia Apache 2.0 se acompaña de una política de uso de Meta asociada al modelo base; conviene revisarla antes de uso comercial.
- El repositorio tiene 0 likes y 1.257 descargas, y fue creado en diciembre de 2026 según los metadatos; se trata de una publicación reciente con poca validación comunitaria.
- El comando de ejemplo usa `-hf` apuntando a un repositorio distinto (`Q3_K_M-13.68GB-GGUF`) del repositorio principal; para usar el fichero descargado directamente hay que sustituir `-hf` y `-hff` por `-m` con la ruta local.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-GGUF
- Build Q3_K_M: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_M-13.68GB-GGUF
- Build Q3_K_S: https://huggingface.co/kineticforge/Particle-Muse-Glimmer-1.5-30B-Q3_K_S-12.51GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversión BF16 de ggml-org: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF/tree/4d7120d7c9272fb8b6a99856c30d1a551dcbc2aa
- Build INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Guía de configuración de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Prompts y comprobaciones: Q3_K_M-checks.json (en el repositorio)
- Sumas SHA-256: SHA256SUMS (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Política de uso: USAGE_POLICY.md (en el repositorio)
