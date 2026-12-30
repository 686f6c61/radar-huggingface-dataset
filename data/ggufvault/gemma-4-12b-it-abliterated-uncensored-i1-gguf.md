# ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF

## Resumen

`gemma-4-12B-it-abliterated-uncensored-i1-GGUF` es una cuantización en formato GGUF del modelo `OpenYourMind/gemma-4-12B-it-abliterated-uncensored`, a su vez una variante "abliterated" (con las direcciones de rechazo suprimidas por edición de pesos) del `google/gemma-4-12B-it`. La publica el usuario `ggufvault` el 24 de diciembre de 2026 y suma 3.606 descargas en sus primeros días.

El interés práctico de esta ficha es que empaqueta los 11,96 mil millones de parámetros del modelo base en cuantizaciones de tipo `IQ4_NL` e `IQ4_XS` generadas con cuantización ponderada por matriz de importancia (imatrix), de modo que el modelo puede ejecutarse en `llama.cpp`, Ollama, LM Studio, Jan u Open WebUI sobre hardware de consumo. El modelo subyacente es multimodal (visión y audio) y se distribuye bajo la licencia `gemma`, con la nota añadida de que la edición abliterated puede alterar tanto los rechazos de seguridad como la calidad general en tareas sensibles.

El repo pesa 21,3 GB e incluye el fichero de calibración `imatrix.dat` junto a la plantilla de chat en formato turn de Gemma 4 (compatible con `--jinja`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`) |
| Parametros totales | 11.907.350.576 (11,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los benchmarks del modelo base incluyen MRCR v2 con 128k tokens, lo que sugiere contexto nativo de 128k |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` en este repo; versiones `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` en el repo hermano |
| Idiomas soportados | no disponible en los metadatos del Hub |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantización de llama.cpp) |

Datos adicionales del repo: tamaño total de 21,3 GB, método de cuantización imatrix con tensor-locked `kaggle_27b_q8`, corpus de calibración `bartowski_v6`, plantilla de chat de 17.466 caracteres, valores por defecto de muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`, tokens EOS `<turn|>` y `<eos>`.

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un transformer multimodal unificado bajo la clase `Gemma4UnifiedForConditionalGeneration`, con 11,96 B de parámetros. La variante publicada por `OpenYourMind` aplica el procedimiento "abliterated": se identifican las direcciones de activación asociadas al comportamiento de rechazo y se proyectan fuera de la matriz de pesos, de modo que el modelo deja de negarse a responder peticiones que el modelo instruct original filtrado rechazaría. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO adicionales sobre el base.

Sobre esa variante, `ggufvault` aplica cuantización por matriz de importancia (imatrix) con ponderación por tensor (`kaggle_27b_q8`). El corpus de calibración, denominado `bartowski_v6`, combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, tool calling, cadenas de razonamiento matemático y código. Este tipo de calibración busca reducir la pérdida de precisión en las capas más sensibles al bajar a 4 bits, especialmente en tareas de código y matemáticas.

## Capacidades

- Generación de texto conversacional con plantilla multi-turno en formato turn de Gemma 4.
- Razonamiento matemático y de tipo cadena de pensamiento (la model card etiqueta `unified` y los benchmarks incluyen AIME 2026).
- Generación de código, con resultados del base en LiveCodeBench v6 y Codeforces ELO.
- Capacidades multimodales: los tags del repo incluyen `vision` y `audio`, y los benchmarks del base cubren MMMU Pro, MATH-Vision, OmniDocBench y reconocimiento/traducción de voz (CoVoST, FLEURS).
- Tool calling y function calling: la plantilla Jinja incluye formateo de parámetros de función (`format_parameters`) y los benchmarks del base reportan Tau2.
- Compatibilidad con agentes vía `endpoints_compatible` y modo `--jinja` de llama.cpp.
- Contexto largo: los benchmarks del base evalúan MRCR v2 con recuperación de agujas a 128k.
- Modo "thinking" del linaje Gemma: la comparativa del base incluye la columna "Gemma 3 27B (no think)". La model card no detalla el manejo de las etiquetas think en esta cuantización.

## Casos de uso

- Asistente local de conversación multi-turno: con 11,96 B en 4 bits, el modelo puede correr en una RTX 4090 o similar y sostener diálogos con historial largo, usando el formato de turno de Gemma 4 y autocompletado vía llama.cpp u Ollama.
- Análisis de documentos con visión local: el base reporta MMMU Pro de 69,1 %, lo que lo hace útil para extracción de información de tablas, recibos o capturas en flujos privados de archivo.
- Transcripción y traducción de audio en local: los benchmarks CoVoST (38,5) y FLEURS (0,069) del base indican soporte de tarea de voz a texto, útil en pipelines de reuniones sin subida a la nube.
- Generación de código con asistente local: LiveCodeBench v6 de 72,0 % y Codeforces ELO de 1659 en el base permiten integrarlo como autocompletado y revisión en editores con tool calling.
- Razonamiento matemático y tutoría paso a paso: AIME 2026 de 77,5 % y GPQA Diamond de 78,8 % en el base permiten usarlo para resolución guiada de problemas y explicaciones con cadena de pensamiento.
- Redacción sin restricciones editoriales: al ser una variante abliterated, encaja en tareas de escritura creativa, guiones o contenido donde el modelo instruct filtrado bloquearía; requiere revisión humana por la ausencia de guardarraíles.
- Recuperación sobre contexto largo: los resultados MRCR v2 a 128k del base (43,4 %) son adecuados para búsqueda sobre corpus de decenas de miles de tokens en un asistente de documentación local.

## Benchmarks y rendimiento

Resultados heredados del modelo base `google/gemma-4-12B-it` (pre-cuantización), según los datos copiados en la model card:

| Benchmark | Gemma 4 12B Unified |
|---|---|
| MMLU Pro | 77,2 % |
| AIME 2026 sin herramientas | 77,5 % |
| LiveCodeBench v6 | 72,0 % |
| Codeforces ELO | 1659 |
| GPQA Diamond | 78,8 % |
| Tau2 (media de 3) | 69,0 % |
| HLE sin herramientas | 5,2 % |
| BigBench Extra Hard | 53,0 % |
| MMMLU | 83,4 % |
| MMMU Pro (visión) | 69,1 % |
| OmniDocBench 1.5 (dist. edición, menor es mejor) | 0,164 |
| MATH-Vision | 79,7 % |
| MedXPertQA MM | 48,7 % |
| CoVoST (audio) | 38,5 |
| FLEURS (audio, menor es mejor) | 0,069 |
| MRCR v2 8 agujas 128k | 43,4 % |

No se han publicado resultados de benchmarks en la información disponible para la versión abliterated ni para las cuantizaciones `IQ4_NL`/`IQ4_XS`; los valores anteriores son el techo teórico previo a cuantizar.

## Requisitos de hardware

- VRAM estimada a `IQ4_NL` o `IQ4_XS`: del orden de 7–8 GB para los pesos de 11,96 B (la escala de 4 bits de los IQ de llama.cpp), más overhead de contexto KV (crece con la longitud de contexto; a 128k puede exceder varias veces los pesos en un modelo multimodal).
- En GPU de consumo cabe en RTX 3090/4090 (24 GB) con contexto moderado, y con contexto corto en tarjetas de 12–16 GB; no cabe en 8 GB.
- En profesional: A100 40/80 GB, H100 o L40S con holgura para contexto largo y procesamiento multimodal; el base reporta contexto de 128k lo que exige memoria KV elevada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card lista estos cuatro como runtimes objetivo para los ficheros GGUF.
- Para procesamiento multimodal (visión, audio) en llama.cpp se requiere una build con soporte multimodal; la model card no detalla comandos específicos ni mmproj en el repositorio.
- Throughput y latencia orientativos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Licencia | Fuente |
|---|---|---|---|---|
| Gemma 4 12B Unified (base) | 11,96 B | bf16/pesos completos | gemma | google/gemma-4-12B-it |
| Gemma 4 12B Unified abliterated | 11,96 B | pesos completos | gemma | OpenYourMind/gemma-4-12B-it-abliterated-uncensored |
| Este repo (i1-GGUF) | 11,96 B | IQ4_NL / IQ4_XS | gemma | ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF |
| Repo hermano GGUF estándar | 11,96 B | Q8_0, Q6_K, Q5_K_M, Q4_K_M | gemma | ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF |

Los modelos equivalentes de la misma familia incluidos en la tabla comparativa del base (Gemma 4 E4B, E2B, 26B A4B, 31B y Gemma 3 27B) no son directamente comparables en cuantización porque su tamaño es distinto.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de Gemma 4 12B it; la edición abliterated no elimina sesgos sociales o ideológicos.
- Riesgo de alucinación: el base obtiene 5,2 % en HLE sin herramientas y 69,0 % en Tau2, lo que evidencia tasas de error relevantes en tareas de razonamiento complejo y agentes; requiere verificación humana en producción.
- Alineación de seguridad eliminada: al suprimir las direcciones de rechazo, el modelo puede producir contenido dañino, ilegal o inexacto que el instructor original filtraría; no debe desplegarse en entornos de atención pública sin capas de moderación externas.
- Degradación por cuantización: los `IQ4_*` introducen pérdidas no cuantificadas en la card; se recomienda comparar contra `Q5_K_M`/`Q6_K` del repo hermano si la calidad es crítica.
- Contexto largo: los resultados MRCR a 128k (43,4 %) son del base y muestran popularidad degradada en recuperación; el KRV de un modelo multimodal con contexto de 128k puede superar los requisitos de memoria práctica.
- Licencia `gemma`: sujeta a los términos de licencia de Gemma y su política de uso prohibido; el uso comercial requiere revisar dicha política antes de producción.
- Idiomas: la model card no declara la lista de idiomas soportados; los resultados multilingües del base (MMMLU 83,4 %) sugieren buen rendimiento en el conjunto estándar, pero no es garantía de cobertura en todas las lenguas.
- Modelo multimodal: la model card no documenta los requisitos de carga de la proyección visual/audio (`mmproj`) ni la compatibilidad efectiva de las cabezas multimodales tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF
- Modelo base abliterated: https://huggingface.co/OpenYourMind/gemma-4-12B-it-abliterated-uncensored
- Modelo upstream: https://huggingface.co/google/gemma-4-12B-it
- Repo hermano con K-Quants estándar: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibración: https://huggingface.co/ggufvault/gemma-4-12B-it-abliterated-uncensored-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: `teknium/OpenHermes-2.5`, `openai/gsm8k`, `iamtarun/python_code_instructions_18k_alpaca`
