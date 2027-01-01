# nekand/Qwen4-35B-A3B-Unbound-v2.0-EXL3-4.17bpw-Pure4E-hq2-h6-mtp4

## Resumen

Este repositorio contiene una cuantización EXL3 de 4,17 bits por peso (bpw) del modelo Qwen4-35B-A3B-Unbound v2.0, un modelo MoE multimodal de unos 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, derivado de Qwen4-35B-A3B. La ha publicado el usuario nekand el 1 de enero de 2027 con el objetivo de reducir el peso en memoria de un modelo de 40 capas y 256 expertos enrutados por capa hasta un tamaño de shards de 20,9 GB, de modo que pueda ejecutarse en GPUs de consumo.

La propuesta técnica destacada es la estrategia "Pure-4E": todos los expertos enrutados se mantienen en 4 bits, mientras que la precisión extra (8 bits) se reserva para atención, capas recurrentes y expertos compartidos, y la cabeza de salida (`lm_head`) queda en 6 bits. Incluye además una cabecera de predicción multi-token (MTP) cuantizada y una tabla de embeddings n-grama NG8 separada. El modelo base está bajo licencia Apache 2.0, lo que facilita su uso comercial y su adopción en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes GDN (atención híbrida), 40 capas y 256 expertos enrutados por capa; cabecera MTP; codificador de visión |
| Parametros totales | 35.000 millones en el modelo base (10.446.888.576 parámetros en los pesos cuantizados publicados) |
| Parametros activos | 3.000 millones por token (según la convención del nombre A3B del modelo base) |
| Longitud de contexto | Hasta 256K tokens según la configuración usada en las pruebas del autor |
| Tipos de cuantizacion | EXL3 4,17 bpw media ponderada; expertos enrutados a 4 bits; proyecciones GDN, atención y expertos compartidos a 8 bits; `lm_head` a 6 bits; MTP con proyecciones enrutadas a 4 bits, entrada a 6 bits y compartidas/atención a 8 bits; `embed_tokens` en BF16; codificador de visión a 6 bits; embeddings n-grama (PLE) en NG8 en archivo separado |
| Idiomas soportados | No disponible en la información proporcionada (las pruebas del autor incluyen una tarea de escritura en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3), con archivo NG8 adicional de embeddings n-grama |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4-35B-A3B con 40 capas y 256 expertos enrutados por capa, combinado con proyecciones recurrentes GDN (atención híbrida) y una cabecera MTP (multi-token prediction) que permite decodificación especulativa. La cuantización se realizó con ExLlamaV3 1.7.5 usando 250 secuencias de calibración de 2.048 tokens; los 40 decodificadores provienen de una conversión H8/MTP6, con la cabeza de salida H6 y el componente MTP4 fusionados de una segunda pasada que recalibró la última capa. La tabla NG8 se reutilizó sin recuantizar y coincide con la distribuida por giacomoferretti.

No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. Las mejoras técnicas documentadas en esta variante son la decodificación por MTP4, el soporte de visión incluido en los pesos y la estrategia de cuantización mixta Pure-4E que prioriza precisión en atención y expertos compartidos mientras comprime los expertos enrutados.

## Capacidades

- Generación de texto y razonamiento multi-paso; el autor sugiere `reasoning_effort: low` para razonamiento multi-paso (16/18 aciertos en lógica frente a 11/18 con `off`).
- Capacidad multimodal: pipeline `image-text-to-text`, con codificador de visión incluido (aunque el autor declara haberlo probado solo con texto).
- Tool calling y function calling, con soporte para llamadas estrictas en JSON (18/20 en llamadas estrictas y 9/9 en reglas JSON explícitas en la evaluación del autor).
- Seguimiento de instrucciones y formato exacto (10/16 en formato exacto y 7/8 en instrucciones domésticas).
- Capacidades multilingües: no disponible en la información proporcionada; las pruebas del autor incluyen tareas en ruso.
- Modo thinking: no disponible en la información proporcionada.
- Decodificación especulativa mediante MTP (4 expertos enrutados a 4 bits).
- Soporte de contexto largo, con pruebas hasta 128K tokens de entrada sobre una ventana de 256K.

## Casos de uso

- Atención al cliente multi-turno: el modelo puede gestionar conversaciones largas con prompts de hasta 128K tokens reales medidos (256K de ventana), y en pruebas con tres flujos simultáneos mantiene 19,5 tok/s por flujo, lo que lo hace apto para servicios de chat con contexto histórico extenso.
- Generación de código y orquestación de herramientas en pipelines CI/CD: soporta tool calling estricto en JSON (18/20 en la evaluación del autor) y no produjo falsas llamadas en 12/12 casos, requisito habitual para agentes de integración defectuosa.
- Razón lógica y resolución de problemas estructurados: con `reasoning_effort: low` resuelve 16 de 18 preguntas de lógica en pruebas comparativas; útil para asistentes de soporte técnico o análisis de reglas de negocio.
- Despliegue en hardware de consumo: con MTP activado y expertos en 24 capas en CPU, corre en una RTX 5070 Ti de 16 GB con 28-32 tok/s de decodificación (mediciones del autor), así que sirve para prototipos locales, asistentes personales o aplicaciones offline.
- Servidores con GPU integrada Radeon 890M (APU): el autor documenta 31,9 tok/s de decodificación con 49 tokens de entrada y 26,8 tok/s con 128K de entrada usando Vulkan y un caché Q4 KV de 19,2 GiB, escenario realista para estaciones de trabajo sin GPU dedicada.
- Procesamiento de documentos con imágenes: el pipeline es `image-text-to-text` y los pesos incluyen el codificador de visión, por lo que permite tareas de extracción de información multimodal, aunque el autor solo validó texto.
- Asistentes multilingües en producción: el modelo manejó tareas de escritura en ruso en las pruebas del autor; útil para equipos que necesitan despliegues bajo licencia Apache 2.0 sin restricciones comerciales.

## Benchmarks y rendimiento

Evaluación propia del autor sobre 109 tareas en ruso (no son benchmarks estándar como MMLU o HumanEval):

| Test | H6/MTP4 (este build) | H8/MTP6 | 6.08 bpw | v1.4 |
|---|---:|---:|---:|---:|
| Total | 90/109 | 88/109 | 87/109 | 82/109 |
| Lógica (off) | 11/18 | 11/18 | 11/18 | 9/18 |
| Lógica (low) | 16/18 | 15/18 | 16/18 | 13/18 |
| Formato exacto | 10/16 | 9/16 | 9/16 | 8/16 |
| Instrucciones domésticas | 7/8 | 7/8 | 7/8 | 8/8 |
| Llamadas a herramientas (estricto) | 18/20 | 18/20 | 17/20 | 16/20 |
| Sin llamadas falsas | 12/12 | 12/12 | 11/12 | 12/12 |
| Seguimiento de herramientas | 7/8 | 7/8 | 8/8 | 8/8 |
| Reglas JSON explícitas | 9/9 | 9/9 | 8/9 | 8/9 |
| Llamadas a herramientas (semántico) | 20/20 | 20/20 | 20/20 | 20/20 |

Rendimiento medido en Radeon 890M con Vulkan, decodificación voraz y MTP:

| Entrada | Prefill (tok/s) | Primer token (s) | Decode (tok/s) | Salida (tokens) |
|---:|---:|---:|---:|---:|
| 49 | 219 | 0,27 | 31,9 | 668 |
| 8K | 950 | 8,7 | 31,4 | 421 |
| 16K | 941 | 17,5 | 28,6 | 569 |
| 32K | 933 | 35,2 | 29,3 | 772 |
| 64K | 915 | 71,8 | 28,6 | 503 |
| 128K | 878 | 149,4 | 26,8 | 450 |

Con tres solicitudes simultáneas sobre un contexto compartido de 128K, la mediana fue de 19,5 tok/s por flujo. El propio autor advierte que las diferencias de dos o tres respuestas en 109 tareas no permiten establecer un ranking claro.

## Requisitos de hardware

- Los shards del modelo ocupan 20,9 GB y la tabla NG8 20,8 GB (descarga total 41,8 GB); ExLlamaV3 lee la tabla desde disco en streaming.
- El autor valida generación de texto en una RTX 5070 Ti de 16 GB con expertos en 24 capas en CPU y MTP activado, con `-mcl 24 -cs 4096 -mtp -ndt 2`.
- También probado en Radeon 890M con Vulkan, caché KV Q4 y 19,2 GiB de memoria residente del modelo, usando un archivo GGUF Q8_0 separado para embeddings n-grama.
- Opciones de despliegue documentadas: ExLlamaV3 1.7.5 (librería principal) y shifter-gfx11 para Vulkan en GPUs integradas. No se documentan vLLM, llama.cpp ni Ollama.
- Decodificación medida: 31,9 tok/s en entrada corta y 26,8 tok/s a 128K de entrada en Radeon 890M; prefill entre 878 y 950 tok/s a partir de 8K. Con tres flujos simultáneos, 19,5 tok/s por flujo.
- El tiempo al primer token incluye el prefill: 0,27 s con 49 tokens de entrada y 149,4 s con 128K.

## Comparativa con modelos similares

| Modelo | Formato | Precisión | Tamaño en disco | Licencia | Resultado en pruebas del autor |
|---|---|---|---|---|---|
| Este build (H6/MTP4) | EXL3 | 4,17 bpw | 20,9 GB shards + 20,8 GB NG8 | Apache 2.0 | 90/109 |
| H8/MTP6 Pure-4E | EXL3 | 4,17 bpw | No disponible | Apache 2.0 | 88/109 |
| 6.08 bpw (con cabecera 8 bits) | EXL3 | 6,08 bpw | No disponible | Apache 2.0 | 87/109 |
| Unbound v1.4 | EXL3 | 4,17 bpw | No disponible | Apache 2.0 | 82/109 |

El modelo base nokeepai/Qwen4-35B-A3B-Unbound v2.0 en BF16 es la referencia sin cuantizar. Los cuatro builds comparados tienen aproximadamente el mismo tamaño de parámetros totales y activos; la diferencia entre ellos es la precisión de cada componente y la versión de la conversión.

## Limitaciones y advertencias

- El autor solo probó generación de texto, aunque los pesos incluyen el codificador de visión y el pipeline declarado es `image-text-to-text`; el rendimiento multimodal no está validado en la información proporcionada.
- La evaluación se basa en 109 tareas en ruso y el propio autor indica que una diferencia de dos o tres respuestas no permite clasificar los builds; no hay benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.
- Los resultados de conversión pueden variar entre ejecuciones: el autor indica que una sola conversión puede producir checksums distintos.
- El cambio de límites de troceado del prompt puede alterar la respuesta (aviso explícito del autor).
- Se requieren 41,8 GB de descarga total y ExLlamaV3 para funcionar; la tabla NG8 es específica de ExLlamaV3 y, para Vulkan con shifter, el autor usó un GGUF Q8_0 separado.
- Idiomas soportados no está documentado en la ficha del repositorio; las pruebas cubren ruso y al menos una tarea en formato conversacional, sin cobertura sistemática de otros idiomas.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada; se recomienda evaluación propia antes de uso en producción.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base Qwen4-35B-A3B y de la tabla NG8 reutilizada de giacomoferretti antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nekand/Qwen4-35B-A3B-Unbound-v2.0-EXL3-4.17bpw-Pure4E-hq2-h6-mtp4
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Q
- Tabla NG8 original: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v2.0-EXL3-6.08bpw-hq2-h8-ng8
- shifter-gfx11 (Vulkan): https://github.com/noguerol/shifter-gfx11
- PR de soporte BF16/6-bit en shifter-gfx11: https://github.com/noguerol/shifter-gfx11/pull/1
- Checksums: ./SHA256SUMS.txt (en el repositorio)
