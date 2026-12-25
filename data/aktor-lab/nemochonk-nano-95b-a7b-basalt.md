# aktor-lab/NemoChonk-Nano-95B-A7B-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Basalt es un empaquetado optimizado del modelo base Mistral NemoChonk-Nano-95B-A7B (arquitectura MoE con 95B parámetros totales y 7B activos por token), publicado por aktor-lab. El pack `NemoChonk-Nano-95B-A7B-Preview.basalt` (61,92 GB) replica bit-exact el modelo original de Mistral con pérdida cero de re-cuantización, verificado con un KL de 1,525e-07 a vocabulario completo (262.144 vías), y añade overlays EXL3 calibrados con Hessian real que reducen el tráfico de pesos activos por token de 5,44 GB/tok a 3,16-3,59 GB/tok (reducción del 34,0% al 41,9%).

El modelo incorpora el encoder de visión Pixtral (276 tensores, 3,11 GiB en BF16) dentro del propio pack, lo que permite inferencia multimodal directa en el motor Basalt sin descargas adicionales y con 0 MiB de VRAM ociosa tras procesar imágenes. Está pensado para GPUs NVIDIA Blackwell (sm_120 y sm_121), incluidas plataformas de memoria unificada como DGX Spark GB10, con velocidades medidas de hasta 71,25 tok/s en decodificación simple, 108,55 tok/s con MTP-3 y 118,08 tok/s a 89K de contexto.

Su relevancia actual radica en ser una de las primeras integraciones completas (texto + visión + tool calling + decodificación especulativa MTP) de un MoE de 95B activando 7B en GPUs Blackwell de consumo y estaciones compactas, con licencia de pesos abierta de ecosistema Mistral y recetas de construcción bajo MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Mistral NemoChonk) con vision encoder Pixtral y cabezas MTP |
| Parámetros totales | 95B (55D/95B en denominación del base) |
| Parámetros activos | 7B por token |
| Longitud de contexto | hasta 131.072 tokens (contexto evaluado exponencialmente/configurable; verificado a 128K) |
| Tipos de cuantización | MXFP4 (expertos enrutados, sin pérdida), MXFP8 (lm_head lossless), EXL3 4,0 bpw / 6,0 bpw (overlays trunk y head) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | .basalt (pack single-file), .ncto (overlays EXL3), índice vision/pixtral |

## Arquitectura y entrenamiento

Modelo base Mistral NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B parámetros totales con 7B activos por token. El pack Basalt no re-entrena pesos: repackea bit-exact el checkpoint original con cuantización MXFP4 sin pérdida en los expertos enrutados y MXFP8 en `lm_head`. Sobre ese pack se aplican overlays EXL3 calibrados: las 200 proyecciones densas activas del trunk y las 7 proyecciones MTP se cuantifican a 4,0 bpw usando códebook `mul1` y Hessianos FP32 reales (`H = X^T X`) sobre 524.288 tokens disjuntos, manteniendo en precisión alta los tensores sensibles (`gdp_db`, `idx_wq_b`, `idx_wk` y routers MoE en BF16).

La integración de visión incluye los 276 tensores del encoder y projector Pixtral (3,11 GiB / 3,34 GB en BF16) dentro del pack de 61,92 GB, con paridad FP32 de referencia PyTorch (cos=1,0000000, rel_l2 entre 3,53e-6 y 2,24e-5). Incluye cabezas MTP (multi-token prediction) para decodificación especulativa, gestión de memoria unificada en iGPUs tipo GB10 y dynamic expert lending en GPUs discretas de 32 GB o más. El modelo base no proporciona detalles de dataset: no disponible.

## Capacidades

- Generación de texto en contexto largo (verificado hasta 128.000 tokens con needle retrieval exacto).
- Razonamiento y generación de código como LLM generalista del tamaño MoE indicado (benchmarks no publicados).
- Visión: encoder Pixtral ejecutado en el propio motor (`--vision dynamic`), con paridad FP32 y 0 MiB de VRAM ociosa tras procesar las imágenes.
- Tool calling con gramática Mistral y `json_args = true`.
- Respuestas con `json_schema` y `tools` con aislamiento de errores por petición.
- Modo `strict: true` en herramientas y control con `--no-grammar`.
- Decodificación especulativa mediante MTP (multi-token prediction).
- Endpoint `/health` con estados `loading` / `ok` para orquestación en producción.
- Capacidades multilingües específicas: no disponible (idiomas no listados en la ficha).

## Casos de uso

- Atención al cliente multi-turno: el contexto de hasta 131K tokens permite mantener historiales extensos de conversación con documentos adjuntos y tool calling para consultar sistemas internos.
- Asistentes de código en IDE: los 7B activos y la decodificación especulativa MTP reducen el tráfico por token en GPUs Blackwell, haciendo viable un asistente local con completado y function calling.
- Procesamiento de documentos con visión: la integración Pixtral permite extraer información de PDFs, capturas o formularios sin servidor separado, con 0 MiB de VRAM ociosa entre peticiones en entornos de memoria unificada.
- Análisis de documentos extensos (RAG con contexto largo): 128K tokens verificados con needle retrieval exacto encajan con tareas de QA sobre contratos, informes o bases de código.
- Agentes multi-paso: la combinación de `json_schema` estricto, tool calling con gramática Mistral y aislamiento de errores por petición reduce fallos en cadenas de herramientas en producción.
- Despliegue en estaciones compactas: DGX Spark GB10 (128 GB UMA) o GPU discreta de 32 GB son suficientes para el pack completo en BF16/MXFP4 con visión y overlays EXL3.
- Servido en producción con control de estado: `/health` con códigos 503/200 facilita integración con Kubernetes o balanceadores que no deben enrutar tráfico hasta tener los pesos cargados.
- Benchmarking y evaluación reproducible: los SHA-256 publicados y las recetas MIT permiten reconstruir el pack y auditar la paridad bit-exact frente al base de Mistral.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Mean KL full-vocab (262K-way), pack base vs original | 0,0000 (ref); derivados 1,525e-07 a 6,770e-08 según commit y precisión |
| Overlay 4,0 bpw trunk + MXFP8 head | KL 0,0088 (98,05% top-1), 3,59 GB/tok (-34,0%) |
| Overlay 4,0 bpw trunk + 6,0 bpw head | KL 0,0099 (98,05% top-1), 3,36 GB/tok (-38,2%) |
| Overlay 4,0 bpw trunk + 4,0 bpw head | KL 0,0124 (95,70% top-1), 3,16 GB/tok (-41,9%) |
| Top-5 inclusión (8 prompts multi-dominio, 256 pasos) | 100,00% en las tres variantes |
| Needle retrieval a 128K | exacto (`8492-ALPHA-9173` en token 1) |
| Tok/s en 1x DGX Spark GB10, 8K prompt (base, ed2958029) | 71,25 tok/s simple; 108,55 tok/s MTP-3 prosa; 117,02 tok/s JSON; 118,08 tok/s a 89K contexto |
| Tok/s primer overlay (35e0a5594) | 53,6 / 56,4 / 59,3 tok/s simple |
| Memoria en GB10 (UMA 128 GB) | 73,05 GiB ready, 76,46 GiB pico con visión viva; 62,88 GiB a 131.072 de contexto |
| Memoria en GPU discreta 32 GB (simulada) | 31.138 MiB pico con dynamic expert lending |
| Comparativa base (proyección comunidade) | 48,9 tok/s simple Spark sin overlay |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son de rendimiento y paridad numérica, no de capacidades.

## Requisitos de hardware

- Pack base completo: 61,92 GB en disco; en BF16/MXFP4 dentro de memoria.
- Con overlays EXL3: añadir 1,70-2,30 GB en disco; el tráfico por token cae a 3,16-3,59 GB/tok.
- DGX Spark GB10 (128 GB UMA): totalmente residente; 73,05 GiB ready y 76,46 GiB pico con visión viva; 62,88 GiB con `--max-context 131072`.
- GPU discreta de 32 GB o más: soportada con dynamic expert lending; el test simulado en 32 GB reporta 31.138 MiB de pico.
- GPU objetivo recomendadas: NVIDIA Blackwell sm_120 y sm_121 (overlays EXL3 requieren esa generación para máximo rendimiento).
- Despliegue: motor Basalt (`--vision dynamic`, `--vision off`, `--no-grammar`, `--trunk-overlay`, `--max-context`); no se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput medido: decodificación simple 71,25 tok/s; con MTP-3 108,55 tok/s en prosa, 117,02 en JSON, 118,08 a 89K contexto (GB10, 8K prompt, 400 tokens generados, temperature=0).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Basalt (este) | 95B | 7B | hasta 131K | Mistral 5 Ecosystem Open-Weight | HF + pack Basalt |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B | 7B | hasta 131K | Mistral 5 Ecosystem Open-Weight | HF |
| Otros MoEs ~95B/7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |
| Overlay 4,0 bpw + 6,0 bpw head | 95B | 7B | hasta 131K | Mistral 5 Ecosystem Open-Weight | HF (2,30 GB) |

## Limitaciones y advertencias

- El modelo base no publica datos de entrenamiento, composición del dataset, número de tokens, ni procesos de alineación (RLHF/DPO) en la información disponible.
- Riesgo de alucinación no cuantificado: no hay benchmarks de calidad publicados.
- Idiomas soportados no declarados en la ficha; no asumir cobertura multilingüe sin validación.
- La licencia es `mistral-5-ecosystem-open-weight-license`: no es MIT ni Apache; revisar sus términos para uso comercial y redistribución. Las recetas y la model card son MIT, pero los pesos y derivados se rigen por la licencia Mistral.
- Overlays EXL3 y visión in-engine están optimizados para Blackwell sm_120/sm_121; en generaciones anteriores puede no funcionar o degradar rendimiento.
- Los overlays EXL3 introducen pérdida mínima (KL hasta 0,0124 y 95,70% top-1 en el caso más agresivo): si se requiere paridad exacta, usar el pack base sin overlay.
- La decodificación especulativa MTP y las mejoras de throughput requieren flags y builds concretos del motor (`--no-mtp-adaptive`, `--no-prefix-cache`, `--prompt-cache 0` afectan a las mediciones).
- Modo texto por defecto: sin `--vision dynamic` no hay multimodalidad.
- En GPUs discretas de 32 GB el modelo funciona con expert lending, pero el rendimiento varía según número de capas residentes y memoria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/NemoChonk-Nano-95B-A7B-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Recetas y guía de build: https://github.com/aktor-lab/NemoChonk-95B-Basalt
- Motor Basalt: https://github.com/aktor-lab/basalt/tree/nemochonk-nano-95b
- Todos los modelos de aktor-lab: https://huggingface.co/aktor-lab
- Autores: https://x.com/lasse_ai , https://x.com/niklaslenz_ai
- Crédito comunidad: https://x.com/0xBakeer
