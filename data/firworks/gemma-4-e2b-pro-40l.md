# Firworks/gemma-4-E2B-pro-40L

## Resumen

`Firworks/gemma-4-E2B-pro-40L` es un ajuste fino (pro-tune) del modelo multimodal `google/gemma-4-E2B-it`, desarrollado por el usuario Firworks. Se trata de una expansión de bloques en la parte trasera del transformer que añade cinco capas nuevas (de 35 a 40) sin incrementar el coste de caché KV, gracias a la arquitectura YOCO de Gemma 4 E2B, donde las capas 15-34 no escriben caché KV y consultan las KVs compartidas de las capas 13 y 14. El resultado es un modelo con 5.766 millones de parámetros totales que mantiene una caché KV de 17,99 MB a 2.048 tokens de contexto, idéntica a la del modelo base de 35 capas.

El modelo está entrenado con una técnica denominada "Simultaneous Multi-Depth Loop Regularization" y una inicialización a cero específica para las Post-RMSNorm de Gemma 4, lo que permite un arranque estable del entrenamiento y una activación progresiva de las capas insertadas. El objetivo es mejorar las capacidades de razonamiento del modelo base sin aumentar el coste de inferencia en memoria, acercándose a los resultados del modelo oficial `google/gemma-4-E4B-it` en tareas como GPQA Diamond y GSM8K.

Es relevante porque demuestra que es posible mejorar el rendimiento en razonamiento de un modelo pequeño mediante expansión de capas en la cola de compartición de KV, manteniendo la compatibilidad total con `transformers` sin parches y conservando intactas las torres de visión y audio del modelo original. El checkpoint es 100% estándar de Hugging Face y carga nativamente en `Gemma4ForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con arquitectura YOCO (encoder-decoder split) de Gemma 4; expansión de bloques en la cola de compartición de KV |
| Parametros totales | 5.766.644.256 |
| Parametros activos | No aplica (modelo denso, no MoE); +324,8M de parámetros activos añadidos por las 5 capas nuevas |
| Longitud de contexto | No disponible (el modelo base Gemma 4 E2B soporta contexto largo; la evaluación se realizó a 2.048 tokens) |
| Tipos de cuantizacion | No disponible (pesos en bf16 según la evaluación; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma (licencia de Google para modelos Gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer multimodal con arquitectura YOCO en el que las capas 0-14 (564M parámetros, `mlp_inter=6144`) escriben la caché KV (capa 13 deslizante y capa 14 completa), mientras que las capas 15-34 (1.299M parámetros, MLPs de doble ancho con `mlp_inter=12288`) no contienen pesos `k_proj`/`v_proj` y consultan exclusivamente las KVs compartidas de las capas 13 y 14. Sobre esta base, el autor clona un superbloque de atención 4:1 (capas 25-29, cuatro deslizantes y una completa) y lo inserta después de la capa 29, desplazando la cola original (capas 30-34) a las posiciones 35-39. Esto añade +324,8M de parámetros de razonamiento de rango completo sin añadir ni un solo byte de caché KV.

El entrenamiento utiliza una inicialización a cero específica para Gemma 4: en lugar de inicializar a cero `o_proj` y `down_proj` (como en LLaMA-Pro), se mantienen intactos los pesos preentrenados clonados y se inicializan a cero las escalas Post-RMSNorm (`post_attention_layernorm.weight`, `post_feedforward_layernorm.weight`, `post_per_layer_input_norm.weight = 0`, `layer_scalar = 1.0`), con una tasa de aprendizaje 10× mayor (2e-3 frente a 2e-4) en esas escalas. Esto produce una identidad exacta en el paso 0 (`max_abs_logit_diff = 0.000000`) y un despertar progresivo y monótono de las capas (L34 > L33 > L32 > L31 > L30). Además, se aplica una regularización de bucle multi-profundidad simultánea con un `LoopProController` recurrente y una pérdida combinada `0.20·L(T=1) + 0.30·L(T=2) + 0.50·L(T=3)` sobre 40.000 ejemplos destilados de Gemma, durante 1.250 pasos en una A100-80GB. Todas las 35 capas originales, las torres de visión y audio y los embeddings permanecieron congelados durante el entrenamiento.

## Capacidades

- Generación de texto y razonamiento de un solo paso (single-pass) con modo thinking desactivado en la evaluación.
- Razonamiento matemático y de sentido común (GSM8K, ARC-Challenge).
- Razonamiento de nivel graduado y científico (GPQA Diamond, RQA-Gen).
- Capacidades multimodales de visión y audio heredadas intactas del modelo base Gemma 4 E2B (torres de visión y audio congeladas).
- Soporte de tool calling / function calling (verificado en el conjunto Golden Set: `tool_use 2/2`).
- Soporte de plantilla de chat (`chat_template 2/2`).
- Generación de JSON estructurado (`structured_json` verificado).
- Capacidades de traducción, identificación de entidades y de ubicaciones (verificadas en el Golden Set).
- Capacidades multilingües limitadas al inglés según la model card.
- Modo de razonamiento con cadena de pensamiento (CoT) evaluado en GPQA CoT.

## Casos de uso

- Razonamiento científico y de nivel graduado: el modelo mejora un +5,05 pp sobre el base en GPQA Diamond Direct y un +8,34 pp en GPQA CoT, por lo que es adecuado para asistentes de investigación que respondan preguntas de física, química o biología de nivel avanzado con contexto técnico.
- Tutoría STEM: con un +17,19 pp en RQA-Gen retenido (18,75% → 35,94%), puede emplearse en plataformas educativas para resolver problemas de ciencia e ingeniería con explicaciones paso a paso.
- Razonamiento matemático en producción: alcanza un 73,75% en GSM8K (frente al 68,75% del base y cerca del 75,00% del E4B), lo que lo hace útil para motores de resolución de problemas aritméticos en aplicaciones de finanzas o educación, con bajo coste de memoria.
- Asistentes conversacionales multimodales: al conservar intactas las torres de visión y audio, puede gestionar conversaciones multi-turno que incluyan imágenes o audio, con una caché KV de solo 17,99 MB a 2.048 tokens, lo que reduce la VRAM necesaria en despliegues con muchos usuarios concurrentes.
- Integración en pipelines con tool calling: el modelo supera las pruebas de `tool_use` y `structured_json`, por lo que puede conectarse a APIs externas y orquestar flujos de agentes en entornos de automatización.
- Despliegue en hardware de consumo: con 9,91 GB en bf16 para texto, cabe en una RTX 4090 (24 GB) y deja margen para las torres multimodales, lo que permite ejecutar razonamiento avanzado en estaciones de trabajo locales sin GPU de centro de datos.
- Clasificación y extracción de información: las capacidades verificadas de identificación de entidades y ubicaciones lo hacen adecuado para tareas de extracción estructurada de datos en documentos.

## Benchmarks y rendimiento

Evaluación con decodificación greedy (`temperature=0.0`), `gBench` v0.6.0 de Google, thinking desactivado, en una RTX 4090.

| Modelo | KV cache @ 2K ctx | VRAM texto (bf16) | MMLU-Pro STEM (504) | ARC-C (500) | RQA-Gen retenido (64) | GSM8K gBench (80) | GPQA Direct (198) | GPQA CoT (96) | Golden Set |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `google/gemma-4-E2B-it` (35L base) | 17,99 MB (15L) | 9,26 GB | 22,22% | 78,80% | 18,75% | 68,75% (5,0%) | 28,28% | 20,83% | 11/11 |
| Control LoRA SFT (200 pasos) | 17,99 MB (15L) | 9,26 GB | 23,02% | 77,20% | 34,38% | 68,75% (15,0%) | 29,29% | 27,08% | 11/11 |
| `pro-40L` estándar (1.250 pasos, single-pass) | 17,99 MB (15L) | 9,91 GB | 20,83% | 78,80% | 37,50% | 71,25% (8,75%) | 31,31% | 23,96% | 9/11 |
| **`Firworks/gemma-4-E2B-pro-40L` (T=1)** | **17,99 MB (15L)** | **9,91 GB** | **21,83%** | **79,00%** | **35,94%** | **73,75% (10,0%)** | **33,33%** | **29,17%** | **10/11** |
| Referencia: `google/gemma-4-E4B-it` (42L) | 51,96 MB (24L) | 13,90 GB | 42,46% | 90,40% | 23,44% | 75,00% (3,75%) | 31,82% | 31,25% | — |

Los valores entre paréntesis en GSM8K corresponden a `strict-match`; la columna principal es `flexible-extract`. El Golden Set de este modelo pasa `chat_template (2/2)`, `tool_use (2/2)`, `structured_json`, `safety`, `translation`, `entity_identification`, `location_identification` y `exact_knowledge`; falla `math_canonical`.

## Requisitos de hardware

- VRAM estimada para inferencia de texto en bf16: 9,91 GB (frente a 9,26 GB del base y 13,90 GB del E4B).
- VRAM adicional para las torres de visión y audio: no cuantificada en la información disponible, pero el repo completo ocupa 11,6 GB.
- GPU recomendadas: A100-80GB para entrenamiento (según la model card); para inferencia, cualquier GPU con al menos 12-16 GB de VRAM para texto en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB) y RTX 4080 (16 GB) para texto en bf16; en GPUs de 12 GB requeriría cuantización, no documentada.
- Opciones de despliegue: carga nativa en `transformers` sin parches mediante `Gemma4ForConditionalGeneration`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | KV cache @ 2K | VRAM texto (bf16) | GPQA Direct | GSM8K | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| `Firworks/gemma-4-E2B-pro-40L` | 5.766M | 40 | 17,99 MB | 9,91 GB | 33,33% | 73,75% | Gemma |
| `google/gemma-4-E2B-it` (base) | ~5.442M (estimado) | 35 | 17,99 MB | 9,26 GB | 28,28% | 68,75% | Gemma |
| `google/gemma-4-E4B-it` | no disponible | 42 | 51,96 MB | 13,90 GB | 31,82% | 75,00% | Gemma |

El modelo supera al E4B oficial en GPQA Diamond Direct (33,33% frente a 31,82%) con un 64,6% menos de caché KV y un 28,7% menos de VRAM de texto, aunque queda por debajo en MMLU-Pro STEM (21,83% frente a 42,46%) y ARC-C (79,00% frente a 90,40%). Frente al base E2B, mejora en todas las métricas de razonamiento evaluadas manteniendo idéntica huella de caché KV.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas de fidelidad factual más allá del Golden Set.
- El Golden Set falla en `math_canonical`, lo que indica debilidades en la canonicalización de respuestas matemáticas.
- No se han publicado datos sobre sesgos conocidos ni evaluaciones de seguridad más allá de la prueba `safety` del Golden Set.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse en los términos oficiales de Google; no es una licencia de código abierto permisiva.
- El modelo se entrenó con las 35 capas originales y las torres de visión/audio congeladas, por lo que las mejoras se limitan a las cinco capas insertadas y no corrigen posibles deficiencias del modelo base en otras áreas.
- No se documentan formatos de cuantización (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware con menos de 12 GB de VRAM.
- El contexto evaluado es de 2.048 tokens; no se especifica la longitud máxima de contexto soportada ni su comportamiento más allá de esa ventana.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no cuenta con validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de referencia: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de destilación: https://huggingface.co/Firworks/Nemotron-Science-v1-gemmafy
- Dataset de destilación: https://huggingface.co/Firworks/wildchat-1m-gemmafy
- Dataset de destilación: https://huggingface.co/Firworks/no_robots-gemmafy
- Dataset de destilación: https://huggingface.co/Firworks/sciq-gemmafy
