# andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ

## Resumen

Qwen4-35B-A3B-EXL3-4.08bpw-HQ es una cuantización EXL3 (ExLlamaV3) de alta calidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario andrevp. El objetivo es empaquetar un modelo MoE con torre de visión, atención híbrida y un contexto nativo de 1.048.576 tokens en un único GPU de 24 GB, manteniendo una calidad de cuantización medida y verificada. Emplea el cuantizador ExLlamaV3 1.5.1 con codebook `mul1` y modo `--hq`, logrando un bitrate efectivo de 4,08 bpw en el tronco.

La arquitectura del modelo base es `Qwen4MoeForConditionalGeneration`: 40 capas de tronco con atención híbrida (3 GatedDeltaNet + 1 QSA por bloque), hyper-conexiones de 4 flujos, 256 expertos enrutados con top-8 activo más un experto compartido, una capa PLE (n-gram embedding) con `row_dim=128` y una cabeza MTP especulativa híbrida de 1 capa. Aunque la nomenclatura del modelo base indica 35B, los pesos safetensors reales suman 10.235.526.784 parámetros (aproximadamente 10,2 mil millones), coherentes con un MoE de parámetros activos reducidos.

La relevancia de esta ficha radica en que demuestra un caso práctico de despliegue de un MoE multimodal de contexto millón en hardware de consumo (probado en una RX 7900 XTX de 24 GB), con streaming de la tabla PLE desde NVMe o RAM y streaming del KV cache para sostener contextos largos. Es una referencia útil para quienes necesitan evaluar si un modelo de esta categoría cabe en su infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: transformer MoE híbrido con atención GatedDeltaNet + QSA, hyper-conexiones de 4 flujos, capa PLE y cabeza MTP especulativa |
| Parametros totales | 10.235.526.784 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | top-8 de 256 expertos enrutados + 1 experto compartido (no se especifica el total activo exacto) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | EXL3 (ExLlamaV3 1.5.1, codebook `mul1`, `--out_scales always`, `--hq`); tronco 4,08 bpw, atención/GDN/QSA/expertos compartidos a 6 bpw, expertos MoE enrutados a 4 bpw, `lm_head` a 6 bpw, torre de visión a 5 bpw, tabla PLE K=4 trellis |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 cuantizado, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base combina atención lineal (GatedDeltaNet) con atención QSA en un patrón de 3:1 por bloque, sobre 40 capas de tronco. Incorpora hyper-conexiones de 4 flujos, una capa PLE (n-gram embedding) con `row_dim=128` y una cabeza MTP (multi-token prediction) de 1 capa que actúa como drafter especulativo. La torre de visión tiene 27 bloques ViT más un merger, lo que habilita el pipeline image-text-to-text. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

La cuantización es el elemento técnico distintivo de esta publicación. Se aplicó ExLlamaV3 1.5.1 con calibración de 250 filas × 2048 columnas, manteniendo atención, atención lineal y expertos compartidos a 6 bpw mientras los 256 expertos enrutados se reducen a 4 bpw. La tabla PLE se cuantiza con trellis K=4 en 128 shards (160.003.584 filas × 128), ocupando 9,84 GiB. La fidelidad medida es de RFN promedio 0,014233 y SQNR promedio 48,07 dB en las 40 capas del tronco, con RFN de 0,06549 en la tabla PLE verificada bit-exacta en lectura de 16.384 filas.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matemáticas: el autor reporta salida coherente de Python y matemáticas en la prueba de humo.
- Generación de código: la model card incluye ejemplos de prompts para funciones Python.
- Visión: pipeline image-text-to-text con torre ViT de 27 capas cuantizada a 5 bpw.
- Decodificación especulativa mediante cabeza MTP híbrida de 1 capa (`num_draft_tokens=2` en el ejemplo).
- Contexto largo: ventana nativa de 1.048.576 tokens, con streaming de KV cache para sostenerla en 24 GB.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la arquitectura MTP y el contexto largo son compatibles, pero no se documenta.

## Casos de uso

- Despliegue en GPU de consumo de 24 GB: el paquete está ajustado para cargar el tronco, `lm_head`, MTP y visión en aproximadamente 19,9 GiB de VRAM, lo que permite ejecutar un MoE multimodal de contexto millón en una RTX 4090, RX 7900 XTX o similar sin dividir el modelo entre GPUs.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto nativo y streaming de KV cache (`EXL3_KV_STREAM=1`), se puede ingerir un corpus extenso (por ejemplo, varios libros o un repositorio completo) en una sola pasada sin truncar.
- Análisis de imágenes con texto: la torre de visión a 5 bpw permite tareas de image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o respuesta a preguntas sobre imágenes.
- Servicio de chat con batching: el ejemplo de la model card configura `max_batch_size=8` y `max_history=4`, adecuado para atender varias conversaciones concurrentes en una sola GPU con caché KV Q8.
- Generación de código asistida: el modelo acepta prompts de funciones Python y se puede integrar en un servidor local de autocompletado o revisión de código, con la cabeza MTP acelerando la decodificación.
- Investigación sobre cuantización: los datos de RFN y SQNR por capa permiten estudiar el impacto de distintos bitrates en un MoE híbrido, útil para quienes investigan técnicas de compresión.
- Prototipado de agentes con contexto largo: la ventana de un millón de tokens y el streaming de KV permiten mantener historiales de agente extensos sin reiniciar el estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de cuantización y una prueba de humo de velocidad:

| Metrica | Valor |
|---|---|
| RFN promedio (40 capas del tronco) | 0,014233 (rango 0,005275 – 0,035911) |
| SQNR promedio (40 capas del tronco) | 48,07 dB (rango 41,32 – 72,05 dB) |
| RFN tabla PLE K=4 | 0,06549 |
| Velocidad de decodificación (batch=1, greedy, RX 7900 XTX) | 50,59 tok/s en primera ejecución en frío |
| VRAM asignada (carga estándar) | 19,90 GiB |
| VRAM pico (max_history=4, max_batch_size=10) | 22,27 GiB (pico 22,42 GiB) |
| RAM del host con PLE residente | 12,5 – 12,8 GiB |

## Requisitos de hardware

- VRAM estimada: aproximadamente 19,9 GiB en carga estándar; hasta 22,3 GiB con `max_history=4` y `max_batch_size=10`. Requiere GPU de 24 GB como mínimo para el tronco completo en VRAM (`cpu_moe_split=0`).
- GPU probada: AMD RX 7900 XTX (24 GB) con la rama ROCm de ExLlamaV3. No se documentan pruebas en NVIDIA, aunque el requisito de VRAM es equivalente.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RX 7900 XTX (24 GB). Para mayor margen, A100 40/80 GB o H100.
- RAM del host: 12,5 – 12,8 GiB adicionales si se mantiene la tabla PLE residente (`EXL3_NGRAM_STREAM=0`); en caso contrario, se transmite desde NVMe (`EXL3_NGRAM_STREAM=1`).
- Almacenamiento: aproximadamente 31,1 GB de repo (19,2 GB de tronco + 9,9 GB de tabla PLE + 65 MB de metadatos).
- Opciones de despliegue: ExLlamaV3 con soporte de `Qwen4MoeForConditionalGeneration` y PLE dinámico `row_dim=128` (rama `feat/qwen4-35b-a3b` de phoenixhaxor/exllamav3-rocm-moe, o upstream cuando se integre). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 50,59 tok/s en decodificación batch=1 greedy en RX 7900 XTX (primera ejecución en frío); no se reportan cifras de throughput con batching.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B ni de cuantizaciones alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.08bpw-HQ (esta ficha) | 10,2 B (safetensors) | 1.048.576 | apache-2.0 | EXL3 safetensors |
| Qwen/Qwen4-35B-A3B (base) | no disponible (nombre comercial 35B-A3B) | 1.048.576 | apache-2.0 | safetensors BF16 |
| Otras cuantizaciones del mismo base | no disponible | 1.048.576 | apache-2.0 | no disponible |

## Limitaciones y advertencias

- Requiere una build de ExLlamaV3 con soporte específico para `Qwen4MoeForConditionalGeneration` y PLE dinámico `row_dim=128`; las versiones upstream sin ese soporte no cargarán el modelo.
- El despliegue en 24 GB exige streaming de KV cache (`EXL3_KV_STREAM=1`) para contextos largos; sin él, la ventana de 1M tokens no es viable en esa VRAM.
- La tabla PLE añade entre 9,9 GiB de disco y 12,5–12,8 GiB de RAM del host; ignorar este coste puede provocar fallos de carga o latencias por I/O.
- El modelo es una cuantización de 4 bpw en el tronco: aunque las métricas de fidelidad son buenas (SQNR medio 48 dB), existe degradación respecto al BF16 original, especialmente en tareas sensibles a precisión.
- No se documentan idiomas soportados ni evaluación multilingüe; no se debe asumir cobertura más allá de la del modelo base.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares; el rendimiento real en tareas downstream no está verificado en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se reportan evaluaciones de sesgo ni de seguridad.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de los artefactos de tokenizer promovidos desde `tokenizer-compat/`.
- Solo se ha probado en una RX 7900 XTX con ROCm; el comportamiento en NVIDIA no está documentado en esta publicación.
- El número de descargas y likes es 0 y la fecha de creación es 2026-12-04, por lo que se trata de una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ExLlamaV3 con soporte Qwen4 MoE (rama): https://github.com/phoenixhaxor/exllamav3-rocm-moe (rama `feat/qwen4-35b-a3b`)
