# Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw es una cuantización EXL3 (`mul1`) de 2,5 bits por peso del modelo multimodal MoE `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8`, publicada por Mia-AiLab y generada con ExLlamaV3 (v1.7.1). El objetivo es reducir los pesos principales a unos 172 GiB (41 shards, media de 2,53 bpw) para poder ejecutar el modelo con contexto de hasta 1M tokens en dos GPU RTX PRO 6000 Blackwell (192 GB de VRAM en total).

El modelo conserva la arquitectura MoE con atención MLA, decodificación especulativa MTP (DSpark, 3 capas) y una torre de visión en BF16 sin cuantizar. La cuantización es selectiva: los expertos enrutados van a 2,5 bpw, mientras que la atención, los expertos compartidos, los indexers dispersos y el `lm_head` se mantienen a 5-6 bpw para preservar la fidelidad.

Su relevancia práctica es que permite servir un modelo de ~91.900 millones de parámetros con capacidades multimodales, de código, matemáticas y de agentes en hardware de estación de trabajo de gama alta, con una degradación medida frente a los pesos originales de 0,01488 nats de KL y un 96,37 % de acuerdo top-1 en una evaluación de 123 conversaciones retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, torre de visión y cabezal MTP (DSpark) |
| Parametros totales | 91.905.110.354 (~91,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según la model card del cuantizador) |
| Tipos de cuantizacion | EXL3 `mul1` uniforme: 2,5 bpw (expertos MoE enrutados), 5,0 bpw (atención MLA, expertos compartidos), 6,0 bpw (indexers y `lm_head`), 3,0 bpw (drafter MTP), BF16 sin cuantizar (torre de visión) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |
| Tamano del repositorio | 184,0 GB (41 shards de pesos principales, ~172 GiB en RAM/VRAM) |
| Modelo base | Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE de 91,9 B parámetros con atención MLA (Multi-head Latent Attention) en 40 capas, expertos enrutados y expertos compartidos, más un cabezal de predicción multi-token (DSpark MTP) de 3 capas para decodificación especulativa. Incluye una torre de visión de 32 bloques con aligner, lo que habilita la entrada de imagen junto con texto. La model card menciona tablas Engram externas (embeddings FP8 sin cuantizar de ~189 GiB en los shards 47 y 48) que deben referenciarse desde SSD mediante `mmap` (`EXL3_ENGRAM_DIR` / `engram_table_dir`), ya que no se copian dentro del repositorio cuantizado.

No hay información disponible en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original. La evaluación del cuantizador se realizó con 123 conversaciones retenidas de múltiples dominios (268.575 tokens totales, 128.774 tokens puntuados, `max_len=4096`, `stride=4`, sin solapamiento con la calibración), usando calibración coherente de 4K (`cal_v3.1`).

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generación de código, edición de código y programación agéntica.
- Razonamiento matemático.
- Llamada a herramientas: tool calling simple, tool calling en paralelo, multi-step tools y abstención de llamada a herramientas (tool abstention).
- Flujos agénticos con razonamiento multi-paso.
- Contexto largo de hasta 1M tokens (la evaluación de fidelidad cubre posiciones hasta 4096).
- Decodificación especulativa mediante drafter MTP integrado (DSpark, 3 capas a 3,0 bpw).

## Casos de uso

- Asistente de programación en IDE o CLI: el modelo mantiene un 97,53 % de acuerdo top-1 en generación de código y un 98,67 % en edición de código frente a los pesos originales, por lo que la cuantización a 2,5 bpw no degrada de forma apreciable tareas de código.
- Agentes autónomos con tool calling: el soporte de llamadas simples, paralelas y multi-paso (98,60 % y 94,18 % de acuerdo top-1 respectivamente) permite integrarlo en pipelines de agentes que orquestan APIs externas.
- Atención al cliente multilingüe (inglés y chino): con 1M de contexto puede mantener conversaciones largas con historial extenso y documentos de referencia adjuntos.
- Análisis de documentos con imágenes: la torre de visión en BF16 sin cuantizar permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Procesamiento de repositorios completos: el contexto de 1M tokens y la fidelidad mantenida en posiciones 2049-4096 (KL de 0,00988, 96,59 % top-1) lo hacen adecuado para revisión de código y preguntas sobre bases de código grandes.
- Razonamiento matemático asistido: con un 97,56 % de acuerdo top-1 en el dominio de matemáticas, es viable para tutores o verificadores de problemas.
- Despliegue en estación de trabajo de dos GPU: al caber en 2× RTX PRO 6000 Blackwell con 1M de contexto, permite uso local con datos sensibles sin depender de la nube.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Publica una evaluación de fidelidad de la cuantización frente a los pesos FP8 originales con evaluación teacher-forced de vocabulario completo (129.280 tokens):

| Metrica | EXL3 2,5 bpw (INT8 por defecto) | EXL3 2,5 bpw (kernels FP16) |
|---|---:|---:|
| KL global vs original (nats) | 0,01488 | 0,01472 |
| Acuerdo top-1 global | 96,37 % | 96,41 % |
| Perplejidad cuantizada (original: 2,3278) | 2,3199 (−0,34 %) | 2,3207 (−0,31 %) |
| KL en contexto largo (pos. 2049-4096) | 0,00988 (96,59 % top-1) | 0,00969 (96,62 % top-1) |
| Tamano de pesos principales | 172 GiB (41 shards, 2,53 bpw medio) | 172 GiB (41 shards, 2,53 bpw medio) |

Resultados por dominio (INT8 / FP16, KL y top-1):

| Dominio | Tokens puntuados | KL INT8 | KL FP16 | Top-1 INT8 | Top-1 FP16 |
|---|---:|---:|---:|---:|---:|
| Generación de código | 22.724 | 0,00510 | 0,00487 | 97,53 % | 97,52 % |
| Matemáticas | 25.883 | 0,00637 | 0,00608 | 97,56 % | 97,66 % |
| Tool calls en paralelo | 6.797 | 0,00916 | 0,00890 | 98,60 % | 98,60 % |
| Tool calls simples | 5.610 | 0,01028 | 0,01055 | 98,20 % | 98,25 % |
| Edición de código | 2.703 | 0,01875 | 0,01698 | 98,67 % | 98,63 % |
| Programación agéntica | 5.602 | 0,01971 | 0,01842 | 98,25 % | 98,22 % |
| Abstención de herramientas | 18.475 | 0,02096 | 0,02099 | 94,71 % | 94,82 % |
| Chat corto | 6.690 | 0,02133 | 0,02257 | 95,40 % | 95,29 % |
| Chat general | 10.943 | 0,02156 | 0,02087 | 95,15 % | 95,33 % |
| Herramientas multi-paso | 14.387 | 0,02254 | 0,02280 | 94,18 % | 94,22 % |
| Chat multi-turno | 8.960 | 0,02947 | 0,02934 | 94,42 % | 94,36 % |

Fidelidad por rango de posición: posiciones 1-512 con KL 0,02600 (95,37 % top-1), 513-2048 con KL 0,01576 (96,47 %), y 2049-4096 con KL 0,00988 (96,59 %).

## Requisitos de hardware

- VRAM estimada: ~172 GiB para los pesos principales en RAM/VRAM, más ~0,90 GiB de torre de visión en BF16, ~5,06 GiB del drafter MTP y las tablas Engram externas (~189 GiB en FP8) mapeadas desde SSD mediante `mmap`. El repo completo ocupa 184,0 GB.
- GPU objetivo declaradas: 2× RTX PRO 6000 Blackwell (192 GB de VRAM en total), con 1M de contexto.
- Alternativa de mayor precisión: la variante de 2,9 bpw (199 GiB) está pensada para 2× DGX Spark.
- No cabe en una GPU de consumo individual (RTX 4090, 24 GB) ni en configuraciones de 1-2 GPU de gama media; requiere estación de trabajo con dos GPU de 96 GB o similar.
- Opciones de despliegue: ExLlamaV3 (librería nativa, `exllamav3`), con kernels INT8 por defecto o FP16. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI en esta cuantización.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2,5 bpw (este) | 91,9 B | 1M | EXL3 2,5 bpw, 172 GiB | MIT | 0,01488 KL, 96,37 % top-1 vs original |
| DeepSeek-V4.1-Flash-1214-DERISKED EXL3 2,9 bpw | 91,9 B | 1M | EXL3 2,9 bpw, 199 GiB | MIT | 0,01042 KL, 97,12 % top-1; para 2× DGX Spark |
| DeepSeek-V4.1-Flash-1214-DERISKED FP8 (base) | 91,9 B | 1M | FP8 | no disponible | Pesos de referencia; incluye Engram FP8 |
| DeepSeek-V4.1-Flash-1214 (original) | 91,9 B | 1M | no cuantizado | no disponible | Modelo upstream de deepseek-ai |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado de castellano.
- La evaluación de fidelidad cubre hasta 4096 tokens de posición; el comportamiento real a 1M de contexto no está verificado en la model card.
- Requiere las tablas Engram externas (shards 47 y 48 del modelo base, ~189 GiB) en SSD; sin ellas el modelo no funciona correctamente.
- El despliegue está limitado a ExLlamaV3; no hay integración documentada con vLLM, TGI, llama.cpp u Ollama.
- La cuantización a 2,5 bpw introduce una degradación medible en chat multi-turno (KL 0,02947, 94,42 % top-1) y abstención de herramientas (94,71 % top-1), los dominios más afectados.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validar en producción.
- Sesgos conocidos: no disponible.
- Licencia MIT permite uso comercial, pero el modelo base y los pesos originales de DeepSeek deberían verificarse por separado antes de producción.
- El modelo base tiene la etiqueta "DERISKED", pero no se documenta en la información disponible qué riesgos se mitigaron ni cómo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
