# Aitherium/AitherGale-95B-PTQ1_0

## Resumen

AitherGale-95B-PTQ1_0 es una cuantizacion agresiva del modelo Mistral 5 Nano (identificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicada por Aitherium dentro de su familia Aither. Se trata de un modelo MoE (mixture of experts) con 94,7B parametros totales y 7,3B activos, 512 expertos enrutados repartidos en 29 capas MoE, ventana de contexto de 1M tokens y vision nativa. El objetivo de esta variante es comprimir el modelo hasta un unico archivo GGUF de 23,844 GiB para que quepa en una GPU de consumo de 32 GB (RTX 5090) dejando margen para la cache KV de 1M de contexto.

La innovacion principal es el esquema de cuantizacion ternario `TYPE_PTQ1_0` a 1,75 bits por peso aplicado solo a los 512 expertos enrutados, mientras que el tronco (proyecciones de atencion, router gates, embeddings, normas, parametros SSM y Hyper-Connections) se preserva en Q8_0, Q6_K y F32. Frente al GGUF MXFP4 original de 59,90 GB o al IQ2_M de 37,04 GB, esta version reduce el peso a menos de la mitad manteniendo el tronco en alta precision. Incluye proyectores multimodales separados para vision (Q8_0, 1,702 GiB) y audio nativo basado en Whisper-Small.

Es relevante ahora porque demuestra que un modelo MoE de casi 100B con contexto de 1M y capacidades multimodales puede desplegarse en hardware consumer, aunque el runtime de inferencia para la arquitectura `nemochonk` aun no esta integrado en llama.cpp upstream (depende de un PR pendiente) y no hay mediciones publicadas de calidad (KLD) ni de velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con SSM y Hyper-Connections (`nemochonk`), 29 capas MoE, 512 expertos enrutados |
| Parametros totales | 98.492.739.727 (98,5B segun metadatos del Hub); 94,7B segun la model card |
| Parametros activos | 7,3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | PTQ1_0 ternario (1,75 bpw) en expertos enrutados; Q8_0 en proyecciones 2D de atencion/GDP/shared/latent; Q6_K en `token_embd` y `output`; F32 en normas, router gates, Hyper-Connections y parametros SSM |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (uso local, benchmarks y productos embebidos; API MaaS comercial requiere licencia de Mistral) |
| Formato de pesos | GGUF (archivo unico de 23,844 GiB / 25.602.632.512 bytes) + mmproj Q8_0 y audioproj separados |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 94,7B parametros totales y 7,3B activos, distribuidos en 512 expertos enrutados sobre 29 capas MoE. Incorpora modulos SSM (state space model) junto con atencion clasica, Hyper-Connections (`hc_*`) y proyecciones compartidas y latentes, lo que lo aleja de un transformer denso convencional. La arquitectura se denomina `nemochonk` en el ecosistema GGUF y requiere un grafo de inferencia especifico en llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card de esta variante solo documenta el proceso de cuantizacion: se parte del GGUF MXFP4 de `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` (59,90 GB) y se aplica un cuantizador propio (`deepseek_v4_quantizer.py`, `ptq1_0`, `trunk_quant=q8_0`) ejecutado en una RTX 5070 Laptop en 182,51 segundos. Los expertos enrutados pasan a ternario uniforme a 1,75 bpw (143 tensores PTQ1_0 sobre 512 expertos, 58 tensores en total), mientras que 373 tensores del tronco y 644 tensores preservados mantienen precision alta. Se incluyen proyectores multimodales: vision en `AitherGale-95B-mmproj-Q8_0.gguf` (1,702 GiB) y audio nativo Stage-1 con Whisper-Small a 12,5 Hz (`d_llm=3072`, `libawzeal_whisper.so` con paridad CUDA 1.0000) mas `whisper-small-q8_0.gguf` (255,40 MiB). El fine-tuning LoRA de AudioVision Stage-2 esta en curso y no incluido.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `image-text-to-text`, tag `conversational`).
- Razonamiento y codigo heredados del modelo base Mistral 5 Nano, aunque sin benchmarks publicados para esta cuantizacion.
- Vision nativa mediante el proyector mmproj Q8_0 (entrada de imagen junto a texto).
- Audio nativo Stage-1 mediante proyector Whisper-Small (transcripcion/entrada de audio a 12,5 Hz).
- Contexto largo de hasta 1M tokens, con margen de cache KV planificado en 8+ GiB sobre RTX 5090.
- Arquitectura MoE con 512 expertos y 7,3B parametros activos, lo que reduce el coste de computo por token frente a un modelo denso de 95B.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Despliegue local en estacion de trabajo con RTX 5090: el GGUF de 23,844 GiB mas el proyector de vision (1,702 GiB) y el de audio (72 MiB + 255 MiB) permiten servir un modelo de ~95B con contexto de 1M en una unica GPU de 32 GB, algo inviable con el MXFP4 original de 59,90 GB.
- Analisis de documentos largos con imagenes: la combinacion de 1M de contexto y vision nativa permite procesar contratos, informes o expedientes completos con figuras y tablas en una sola pasada, sin trocear el documento.
- Asistente multimodal de escritorio con audio: el proyector Whisper-Small habilita transcripcion de voz integrada en el mismo pipeline que el LLM, util para dictado, reuniones o asistentes por voz en local.
- Prototipado de agentes con contexto masivo: 1M de tokens permite mantener historiales de conversacion, trazas de herramientas y documentos de referencia simultaneamente, aunque el soporte de tool calling debe validarse en el runtime.
- Evaluacion comparativa de cuantizaciones extremas: este artefacto sirve como referencia para medir el impacto de PTQ1_0 ternario en expertos frente a MXFP4 e IQ2_M, midiendo KLD y calidad en tareas de razonamiento y codigo.
- Investigacion sobre arquitecturas hibridas MoE+SSM: al exponer los parametros SSM y Hyper-Connections en F32 dentro de un GGUF, facilita experimentos de reproducibilidad y analisis de sensibilidad por tipo de tensor.
- Uso embebido en productos on-premise: la licencia permite pesos locales y harnesses de producto embebidos sin licencia comercial adicional, adecuado para despliegues privados donde no se ofrece el modelo como API publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de KLD y de velocidad de decodificacion (`batch=1` tok/s) estan pendientes de integrar el PR `ggml-org/llama.cpp#35028` (grafo de arquitectura `nemochonk`) sobre el runtime propio `PTQ1_0`/`LB2_BIN`.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,844 GiB de pesos (25.602.632.512 bytes) mas cache KV; la model card apunta a 8+ GiB de margen para cache KV de 1M de contexto en una RTX 5090 de 32 GB. Con vision se suma 1,702 GiB (mmproj Q8_0); con audio, 72,06 MiB de proyector mas 255,40 MiB de Whisper-Small Q8_0.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo declarado; cualquier GPU con 32 GB o mas de VRAM. No se documenta soporte en GPUs de 24 GB (RTX 4090) ni en configuraciones multi-GPU.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; no hay datos para RTX 4090 (24 GB).
- Opciones de despliegue: runtime propio de Aitherium basado en llama.cpp con soporte `PTQ1_0`/`LB2_BIN` y el PR `ggml-org/llama.cpp#35028` para el grafo `nemochonk`; vLLM, TGI, Ollama y llama.cpp upstream no estan confirmados para esta arquitectura y cuantizacion.
- Latencia y throughput estimados: no disponible (las mediciones de tok/s estan pendientes segun la model card).
- Verificacion de integridad: `sha256sum -c SHA256SUMS.txt`; SHA-256 del GGUF principal `8578787b47ce81214d15489fbb49529d7cb6e8d978086170a639fe8a6998e72c`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Peso en disco | Notas |
|---|---|---|---|---|---|
| AitherGale-95B-PTQ1_0 | 94,7B totales / 7,3B activos | 1M | Mistral 5 Ecosystem Open-Weight | 23,844 GiB (PTQ1_0) | Vision y audio nativos; runtime pendiente de PR |
| NemoChonk-Nano-95B-A7B-Preview GGUF (MXFP4) | 94,7B / 7,3B activos | 1M | Mistral 5 Ecosystem Open-Weight | 59,90 GB | Original de `ggml-org`; no cabe en 32 GB |
| NemoChonk-Nano-95B-A7B-Preview GGUF (IQ2_M) | 94,7B / 7,3B activos | 1M | Mistral 5 Ecosystem Open-Weight | 37,04 GB | Cuantizacion 2 bits; tampoco cabe en 32 GB |

No se dispone de datos de rendimiento comparado (KLD, MMLU, HumanEval, GSM8K) para ninguno de los tres artefactos en la informacion proporcionada, por lo que la comparativa se limita a tamano, contexto y licencia.

## Limitaciones y advertencias

- La cuantizacion ternaria a 1,75 bpw en los 512 expertos enrutados degrada la precision de forma no medida: no hay KLD ni evaluaciones de calidad publicadas, por lo que el impacto real en razonamiento, codigo y matematicas es desconocido.
- El runtime de inferencia no esta listo en llama.cpp upstream: depende de aplicar el PR `ggml-org/llama.cpp#35028` y del runtime propio `PTQ1_0`/`LB2_BIN`; sin esa integracion el modelo no carga en herramientas estandar.
- No hay mediciones de latencia ni throughput (`batch=1` tok/s) publicadas; no se puede estimar el rendimiento en produccion.
- El fine-tuning LoRA de AudioVision Stage-2 esta en curso y no incluido; las capacidades de audio se limitan al Stage-1 (Whisper-Small).
- Idiomas soportados no declarados: no se puede asumir cobertura multilingue mas alla de la del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los del modelo base Mistral 5 Nano, no evaluados aqui.
- Restriccion de licencia: el hosting como Model-as-a-Service API requiere licencia comercial de Mistral; el uso local, benchmarks y productos embebidos estan permitidos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- La cache KV para 1M de contexto consume 8+ GiB adicionales; contextos muy largos pueden agotar la VRAM de 32 GB segun la configuracion de cuantizacion de la cache.
- El SHA-256 y la integridad de los tensores estan verificados, pero la paridad de audio se declara solo para `libawzeal_whisper.so` en CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherGale-95B-PTQ1_0
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF original MXFP4: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- PR de llama.cpp para la arquitectura `nemochonk`: https://github.com/ggml-org/llama.cpp/pull/35028
- Licencia: https://huggingface.co/Aitherium/AitherGale-95B-PTQ1_0/blob/main/LICENSE.md
