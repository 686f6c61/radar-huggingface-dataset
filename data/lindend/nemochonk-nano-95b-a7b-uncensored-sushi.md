# lindend/NemoChonk-Nano-95B-A7B-Uncensored-Sushi

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Sushi es un checkpoint cuantizado y empaquetado del modelo MoE NemoChonk-Nano-95B-A7B en su variante "uncensored" (abliterated), publicado por el usuario lindend. Deriva de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez basado en mistralai/NemoChonk-Nano-95B-A7B-Preview, y se distribuye en el formato nativo del motor de inferencia Sushi (v1.11.0+) para Apple Silicon, con 31 shards safetensors que suman 52,59 GB (49,0 GiB).

El modelo es un transformer MoE con 95B de parametros totales y 7B activos, con torre de vision Pixtral de 30 capas, cabeza especulativa MTP y una ventana de contexto de hasta 1.048.576 tokens. El empaquetado aplica codecs mixtos: FAST6-G1 al tronco denso, FAST8 a embeddings, lm_head y vision, y MXFP4 con poda de filas muertas a los 14.848 expertos enrutados, sin recuantizar los expertos que ya venian del modelo abliterated.

Su relevancia es acotada pero clara: permite ejecutar un MoE de 95B con vision y contexto de 1M en Macs de 64-96 GB de RAM unificada, con un pipeline de decodificacion especulativa que reporta hasta +27,1% de velocidad, y con las modificaciones de abliteration del modelo base preservadas intactas en las 72 proyecciones residuales densas de los bloques 8-35.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE, top-10) con tronco denso (32 GDP + 8 DSA), torre de vision Pixtral de 30 capas y cabeza MTP |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | Hasta 1.048.576 tokens (FP8 DSA KV cache + indexer FP8; ~805 MiB a 128k con MTP) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, ragged con poda de filas muertas), FAST6-G1 (6,125 bpw, tronco denso), FAST8 (8,125 bpw, embeddings, lm_head y vision), BF16/F32 (routers, indexers DSA, norms y convoluciones) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Safetensors (31 shards + index + params.json + tekken.json), formato nativo Sushi |

## Arquitectura y entrenamiento

La arquitectura es un MoE de 95B totales y 7B activos con 28 capas MoE y 512 expertos enrutados por capa (top-10), mas expertos MTP, lo que da 14.848 expertos enrutados en total. El tronco combina 32 bloques GDP y 8 bloques DSA, con routers, indexers DSA, normalizaciones y convoluciones mantenidas en BF16/F32 sin cuantizar. Incluye una torre de vision Pixtral de 30 capas, lo que habilita el pipeline image-text-to-text, y una cabeza especulativa MTP para decodificacion especulativa.

El empaquetado se realizo con `bento pack-mistral5` (bento 1.11.0) sobre una Apple M5 Pro Mac mini. La abliteration del modelo base se preserva porque solo difieren de la linea base de Mistral las 72 proyecciones densas residual-writer del tronco (bloques 8-35); los 14.848 expertos MXFP4, la torre Pixtral, la cabeza MTP y los routers se empaquetan directamente sin recuantizacion adicional de expertos. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto con razonamiento y contexto largo de hasta 1M de tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante la torre de vision Pixtral de 30 capas.
- Generacion de codigo y matematicas (capacidades inferidas de la arquitectura y del pipeline, sin benchmarks publicados en la informacion disponible).
- Decodificacion especulativa mediante cabeza MTP y drafter externo DFlash2-A4g64, con muestreo estocastico exacto (Leviathan) en modo T=1.0.
- Modo "uncensored": las proyecciones residuales de los bloques 8-35 estan abliterated, lo que reduce los rechazos del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de 95B con vision y 128k de contexto en un Mac de 64 GB con limite wired elevado (`iogpu.wired_limit_mb=57344`), o en 96 GB 100% residente, usando `sushi --serve` con `--memory-budget-gb 54` o 56.
- Servicio de API compatible con OpenAI en local: `sushi --serve` expone un endpoint HTTP en el puerto 8081 que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Analisis de documentos e imagenes de gran extension: con 1.048.576 tokens de contexto y torre de vision, es adecuado para procesar PDFs extensos, capturas o diagramas junto con texto en una sola pasada.
- Generacion de codigo asistida con decodificacion especulativa: el combo con DFlash2-A4g64 alcanza 63,8 tok/s en Python (T=0.0) y 58,3 tok/s en modo estocastico, lo que lo hace util para autocompletado interactivo en local.
- Flujos de streaming por SSD en Macs de 64 GB con RAM compartida: con `--memory-budget-gb 32 --no-vision` y Cooler SSD streaming, el modelo puede convivir con otros servicios locales a cambio de renunciar a vision.
- Investigacion sobre modelos abliterated: permite estudiar el efecto de la abliteration en un MoE de 95B con expertos intactos, comparando contra el checkpoint original de Mistral.
- Despliegue con presupuesto de memoria acotado: el KV cache FP8 DSA ocupa ~805 MiB a 128k con MTP, lo que facilita mantener sesiones largas sin agotar la RAM unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de velocidad de inferencia en Apple M5 Pro 64 GB con el combo DFlash2-A4g64 + Jaynes:

| Benchmark (Apple M5 Pro 64 GB, 512/512 resident, 100% lossless) | Baseline (Serial) | Combo (DFlash2-A4g64 + Jaynes) | Speedup |
|---|---:|---:|---:|
| Prosa clinica (T=0.0) | 55,0 tok/s | 69,9 tok/s | +27,1% |
| Codigo Python (T=0.0) | 55,0 tok/s | 63,8 tok/s (~72+ en caliente) | +16,0% |
| Codigo estocastico (T=1.0, min_p=0.005) | 50,3 tok/s | 58,3 tok/s (Leviathan exacto) | +15,9% |

## Requisitos de hardware

- VRAM/RAM unificada: 49,0 GiB (52,59 GB) en disco; 100% residente en Mac de 96 GB o superior con `--memory-budget-gb 56`; en Mac de 64 GB es posible 100% residente con `iogpu.wired_limit_mb=57344` y `--memory-budget-gb 54`, o con streaming por SSD y `--memory-budget-gb 32 --no-vision`.
- GPU recomendadas: Apple Silicon (macOS 26.2+, Sushi v1.11.0+); el modelo se empaqueto en un Apple M5 Pro Mac mini. No hay datos de despliegue en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no hay informacion sobre GPUs NVIDIA o AMD; el formato Sushi es especifico de Apple Silicon.
- Opciones de despliegue: Sushi v1.11.0+ (`sushi run`, `sushi --serve`), sushi-combo v1.11.1-combo con Cooler Mistral-5 DFlash2, y drafter lindend/NemoChonk-Nano-95B-A7B-DFlash2-A4g64 (712 MB). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,0 tok/s en baseline serial y hasta 69,9 tok/s con el combo en Apple M5 Pro 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Sushi (este) | 95B totales / 7B activos | 1.048.576 tokens | 55-69,9 tok/s en M5 Pro 64 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, formato Sushi para Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1.048.576 tokens | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |
| beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi | 95B totales / 7B activos | 1.048.576 tokens | No disponible | No disponible | Hugging Face, formato Sushi |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: las 72 proyecciones residuales de los bloques 8-35 estan modificadas para reducir rechazos, lo que puede degradar la calidad en tareas sensibles y aumentar la probabilidad de contenido inapropiado; no es apto para produccion sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles: se desconoce la cobertura multilingue real.
- Licencia "mistral-5-ecosystem-open-weight-license": las condiciones de uso comercial no estan detalladas en la informacion proporcionada; es necesario consultar LICENSE.md antes de desplegar en produccion.
- Dependencia de plataforma: el formato Sushi solo funciona en Apple Silicon con macOS 26.2+ y Sushi v1.11.0+; no hay pesos GGUF ni safetensors estandar para otros motores.
- Presupuesto de memoria: en Macs de 64 GB sin elevar el limite wired, es necesario renunciar a vision (`--no-vision`) o usar streaming por SSD, lo que reduce el rendimiento.
- Repositorio con muy baja traccion (45 descargas, 0 likes): no hay validacion comunitaria ni soporte garantizado.
- El modelo base es un "Preview", por lo que puede haber cambios en versiones posteriores de Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/lindend/NemoChonk-Nano-95B-A7B-Uncensored-Sushi
- Modelo base abliterated: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor de inferencia y packer Sushi: https://github.com/beamivalice/sushi
- Releases de Sushi: https://github.com/beamivalice/sushi/releases
- Drafter DFlash2-A4g64: https://huggingface.co/lindend/NemoChonk-Nano-95B-A7B-DFlash2-A4g64
- Combo sushi-combo: https://github.com/lindendoss/sushi-combo
- Checkpoint Sushi de referencia: https://huggingface.co/beamster/NemoChonk-Nano-95B-A7B-Preview-Sushi
