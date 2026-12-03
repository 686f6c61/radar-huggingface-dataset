# Firworks/Ergo-IQ2_S-GGUF

## Resumen

Ergo-IQ2_S-GGUF es una cuantización GGUF de tipo IQ2_S calibrada con importance matrix (imatrix) del modelo Amazon Ergo, un transformer de mezcla de expertos (MoE) desarrollado por Amazon FMR. El modelo base cuenta con 1,105 billones de parámetros totales y 55.000 millones de parámetros activos, distribuidos en 64 capas con 256 expertos enrutados más un experto compartido, y una ventana de contexto de 1 millón de tokens. Esta versión cuantizada la publica el usuario Firworks y está pensada para ejecutarse en llama.cpp sobre hosts con menos de 512 GB de RAM de sistema.

El interés de esta ficha radica en que permite ejecutar un modelo de escala billonaria en hardware de CPU convencional (o en configuraciones con poca VRAM), a costa de una cuantización muy agresiva de 2,5625 bits por peso en los expertos enrutados. La receta de precisión mixta mantiene en Q4_K, Q6_K o F32 las partes sensibles (cabecera de salida, embeddings, atención, expertos compartidos, routers y normas), de modo que el 98,3 % de los parámetros (unos 346,7 GB) queda en IQ2_S y el resto conserva mayor fidelidad.

El resultado ocupa aproximadamente 361 GB repartidos en 9 shards GGUF, con una perplejidad verificada de 3,2706 ± 0,27149 sobre `calibration_datav3.txt` con caché KV en FP16. Es relevante ahora porque demuestra que un MoE de 1,1 billones de parámetros puede servirse en un solo host de CPU con llama.cpp, aunque con un throughput muy limitado (2,07 tokens/s en generación según la referencia del autor).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida sliding-window (3:1, SWA de 512 tokens + 16 capas globales) |
| Parámetros totales | 1.105.550.933.760 (1,1 billones) |
| Parámetros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | IQ2_S (imatrix) en expertos enrutados; Q6_K (imatrix) en cabecera de salida; Q4_K (imatrix) en atención, expertos compartidos y capa densa 0; Q4_K en embeddings; F32 en routers, biases, normas y escalas residuales |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | GGUF (9 shards, 1.149 tensores) |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y 1 experto compartido, con 55B parámetros activos de un total de 1,1 billones. Emplea una atención híbrida de ventana deslizante en proporción 3:1: la mayoría de capas usan SWA de 512 tokens y 16 capas son globales, lo que reduce drásticamente el coste de la caché KV (unos 4,3 GiB en FP16 para 65.536 tokens de contexto). El RoPE utiliza un `freq_base` de 1.000.000,0, coherente con el theta de la SWA.

Esta ficha corresponde a la cuantización, no al entrenamiento del modelo base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos no están disponibles en la información proporcionada. Lo que sí se documenta es el proceso de cuantización: la imatrix se generó con una pasada forward completa de las 64 capas sobre `Amazon-FMR/Ergo-mxfp8` con 65.536 tokens (128 × 512) de `calibration_datav3.txt`, con una perplejidad de calibración de origen de 5,0981. Se cuantizó desde el checkpoint mxfp8 para evitar la doble cuantización MXFP4 → IQ2_S, y los pesos no enrutados se mantuvieron nativamente en BF16/F32. La verificación se realizó en `llama.cpp` master con el PR #33485 fusionado, sin necesidad de `--override-kv`.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat Jinja nativa (`--jinja`).
- Razonamiento multi-paso y cadena de pensamiento (chain-of-thought), verificado en la model card con generación coherente.
- Generación de código, con verificación de código Python exacto según el autor.
- Etiquetas think para modos de razonamiento, según la plantilla nativa del modelo base.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: el modelo base está orientado a coding y conversación, pero no se detallan en la model card.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Inferencia de un modelo de 1,1 billones de parámetros en un único host de CPU: con menos de 512 GB de RAM de sistema y llama.cpp, se puede servir el modelo sin GPUs de gran memoria, útil para experimentación e investigación en entornos con hardware limitado.
- Evaluación de cuantizaciones extremas: sirve como referencia para estudiar el impacto de IQ2_S con imatrix en un MoE de gran escala, comparando perplejidad (3,2706) frente al checkpoint de origen (5,0981 en calibración).
- Generación de código en pipelines por lotes: el modelo produce código Python verificado y puede integrarse en tareas de generación offline donde el throughput no sea crítico.
- Razonamiento con contexto largo: la ventana de 1M tokens y la caché KV reducida (4,3 GiB en FP16 a 65.536 tokens) permiten analizar documentos extensos o repositorios completos en una sola pasada.
- Prototipado de asistentes conversacionales en inglés: la plantilla Jinja y el soporte de llama-server permiten levantar un endpoint HTTP compatible con la API de OpenAI.
- Investigación sobre atención híbrida SWA: el modelo permite medir el comportamiento de la ventana deslizante 3:1 en tareas de recuperación de información a larga distancia.
- Despliegue en clústeres NUMA de doble socket: con `numactl --interleave=all` se reparten los 336 GiB de pesos entre controladores de memoria, un escenario realista para laboratorios con servidores Xeon antiguos.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| Perplejidad (FP16 KV, 2 chunks / 1.024 tokens) | 3,2706 ± 0,27149 | `llama-perplexity`, `calibration_datav3.txt`, `-c 512 -b 512 -fa on` |
| Perplejidad chunk 1 (FP16 KV) | 4,3186 | misma configuración |
| Perplejidad chunk 1 (KV q8_0) | 4,3449 ± 0,59503 | misma configuración |
| Perplejidad de calibración del origen | 5,0981 | `Amazon-FMR/Ergo-mxfp8` |
| Prefill `pp512` | 8,74 t/s | 2× Intel Xeon E5-2690 v3, DDR4, dual-NUMA, `-t 32 --poll 50 -fa on` |
| Generación `tg32` | 2,07 t/s | misma configuración |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente; el modelo está pensado para RAM de sistema. Los pesos ocupan unos 361 GB (336,41 GiB) en disco y en memoria.
- RAM de sistema recomendada: menos de 512 GB, con margen para el sistema operativo y la caché KV.
- GPU recomendadas: no disponibles; la verificación del autor es CPU-only. Para uso con GPU haría falta un conjunto de GPUs con al menos 361 GB de VRAM agregada, algo no documentado.
- ¿Cabe en GPU de consumo? No. Ni siquiera en una RTX 4090 (24 GB) ni en configuraciones multi-GPU convencionales.
- Opciones de despliegue: llama.cpp (requiere el PR #33485 fusionado en master), `llama-server`, `llama-cli`, `llama-perplexity`. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: 8,74 t/s de prefill y 2,07 t/s de generación en el hardware de referencia (2× Xeon E5-2690 v3). En hosts con más núcleos o memoria más rápida el rendimiento podría ser superior, pero no hay datos.
- Caché KV: unos 4,3 GiB en FP16 para 65.536 tokens gracias a la SWA 3:1.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-IQ2_S-GGUF (esta ficha) | 1,1 B / 55B | 1M | GGUF IQ2_S | Amazon Ergo Open Weight License | Hugging Face, llama.cpp |
| Amazon-FMR/Ergo-mxfp8 | 1,1 B / 55B | 1M | MXFP8 | Amazon Ergo Open Weight License | Hugging Face |
| Amazon-FMR/Ergo | 1,1 B / 55B | 1M | safetensors | Amazon Ergo Open Weight License | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- Cuantización muy agresiva: los expertos enrutados están en IQ2_S (2,5625 bpw), lo que introduce pérdida de calidad frente al checkpoint mxfp8; la perplejidad de 3,2706 no es directamente comparable con la de origen (5,0981 en un conjunto distinto).
- Solo inglés: el campo `language` declara únicamente `en`; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica de factualidad en la información disponible.
- Sesgos: no documentados en la model card; se desconoce la composición del dataset de entrenamiento.
- Licencia restrictiva: la Amazon Ergo Open Weight License no es una licencia de código abierto estándar; es necesario revisar los términos para uso comercial.
- Requiere una versión específica de llama.cpp (PR #33485 fusionado); versiones anteriores no cargarán el modelo.
- Throughput muy bajo en CPU (2,07 t/s), no apto para aplicaciones interactivas en tiempo real sin hardware de gama alta.
- La verificación se limita a razonamiento y generación de Python; no hay pruebas de tool calling ni de agentes.
- El repo ocupa 723,3 GB, aunque el conjunto de shards cargable es de unos 361 GB; hay que prever espacio en disco suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/Firworks/Ergo-IQ2_S-GGUF
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint de origen de la cuantización: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33485
