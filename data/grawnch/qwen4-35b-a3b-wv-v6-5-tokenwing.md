# Grawnch/Qwen4-35B-A3B-WV-v6.5-TokenWing

## Resumen

Qwen4-35B-A3B-WV-v6.5-TokenWing es una distribucion cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el formato propietario TokenWing (WV-v6.5, ABI v3). Se trata de un empaquetado en un unico fichero `.tokenwing.gguf` que incluye el modelo de lenguaje, el proyector de vision (mmproj en BF16) y metadatos auxiliares para streaming de expertos MoE entre VRAM, RAM y NVMe. El modelo base es un transformer de tipo mixture-of-experts con vision, disenado para tareas image-text-to-text.

La propuesta diferencial de esta ficha no es el modelo en si, sino el formato de empaquetado y el runtime asociado (plugin binario `wv_quant_plugin` de Grawnch/wv-runtime-binaries). El autor afirma que los tensores se empaquetan de forma bit-identica respecto a los checkpoints nativos BF16 de Qwen, sin re-cuantizacion, y ofrece tres niveles de cuantizacion (12GB, 16GB y Ultra) con tamanos de fichero de entre 22,98 GiB y 39,92 GiB.

Es relevante para desarrolladores que quieran ejecutar un MoE multimodal de gran tamano en hardware modesto (GPU consumer de 8-12 GiB, CPU con AVX2/AVX-512 o Vulkan), gracias al streaming de expertos. Sin embargo, el modelo depende de un plugin propietario y de un formato no estandar, lo que limita su portabilidad fuera del ecosistema RunMyAi/TokenWing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision); pesos empaquetados en formato TokenWing WV-v6.5, ABI v3 |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | hasta 32768 tokens en los ejemplos de quickstart del autor (no confirmado como maximo oficial) |
| Tipos de cuantizacion | Tres tiers: 12GB (2.292 bpw medio MoE), 16GB (2.883 bpw), Ultra (3.959 bpw); tabla PLE en Q4_0 o Q8_0; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.tokenwing.gguf` (single-file), mmproj `.gguf` separado, sidecars JSON |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con capacidad multimodal (image-text-to-text). La model card de esta distribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce aqui. Lo que si se describe es el proceso de empaquetado: cada tensor se empaqueta de forma bit-identica respecto a los checkpoints nativos Blackwell SM120, con formatos de wire WV-v6.5, metadatos `aux_blob` v2, ordenacion GDN V-head y tablas Per-Layer Embedding (PLE) embebidas.

La innovacion tecnica destacable es el soporte de streaming de expertos MoE entre VRAM, RAM y NVMe (`--moe-stream`), con perfiles de fijacion de expertos calientes en VRAM (`.vram-experts.json`), orden de capas (`.layer-order.json`) y pesos de reparto por capa (`.share-file.txt`). El runtime es un plugin binario externo (ABI v3) que cubre CPU (AVX2, AVX-512 VNNI), Vulkan 1.3+ (NVIDIA, AMD, Intel) y CUDA (sm_75 a sm_120a). El autor reporta verificaciones de paridad matematica, recall factual, NIAH a 4K y perplejidad WikiText-2 sobre los tres tiers.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Razonamiento aritmetico basico y recall factual (verificado por el autor con `17*23=391` y `Saturn`).
- Comprension de imagenes y respuesta visual a preguntas (VQA) mediante el proyector mmproj BF16 (ViT de 27 bloques con merger 2x2).
- Procesamiento de video (se incluye `video_preprocessor_config.json`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidad de contexto largo: NIAH verificado a 4K; quickstart con `-c 32768`.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Analisis de imagenes en local con GPU consumer: usando el tier 12GB con `--moe-stream`, un equipo con 8-12 GiB de VRAM puede ejecutar VQA sobre imagenes sin depender de la nube, gracias al streaming de expertos a RAM/NVMe.
- Despliegue en CPU sin GPU: con `-ngl 0` y el plugin Vulkan+CPU, el tier 12GB permite inferencia puramente en CPU (AVX2 o AVX-512 VNNI), util para entornos sin acelerador grafico.
- Servicios de atencion al cliente con contexto largo: la ventana de hasta 32K tokens permite mantener conversaciones multi-turno con historial extenso, siempre que se acepte la dependencia del runtime TokenWing.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text y el preprocesador de video permiten extraer informacion de capturas, diagramas o fotogramas en pipelines internos.
- Prototipado de asistentes multimodales en hardware heterogeneo: el soporte de Vulkan 1.3+ cubre GPUs NVIDIA, AMD e Intel, lo que facilita desplegar el mismo modelo en estaciones de trabajo diversas.
- Evaluacion comparativa de cuantizaciones: los tres tiers (12GB, 16GB, Ultra) con sus metricas de KLD, Top-1 Agree y PPL permiten medir el compromiso entre tamano y fidelidad antes de fijar un tier en produccion.
- Investigacion sobre MoE streaming: los sidecars de fijacion de expertos y reparto por capas permiten experimentar con politicas de colocacion de expertos entre VRAM, RAM y NVMe.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (verificados sobre Modal L4, sm_89):

| Tier | Tamano | BPW medio MoE | KLD vs BF16 | Top-1 Agree | PPL WikiText-2 (8x512) | L4 pp128 / tg64 |
|---|---:|---:|---:|---:|---:|---:|
| 12GB | 22,98 GiB | 2,292 | 0,18384 | 82,41 % | 6,6289 | 743,0 / 38,61 tok/s |
| 16GB | 26,57 GiB | 2,883 | 0,10781 | 86,61 % | 6,6942 | 716,5 / 36,59 tok/s |
| Ultra | 39,92 GiB | 3,959 | 0,05187 | 90,57 % | 6,6436 | 495,0 / 31,57 tok/s |

Verificaciones adicionales reportadas: paridad matematica exacta (`17*23=391`), recall factual (`Saturn`), NIAH a 4K (`AMBER-7492`), paridad CPU sin CUDA en AVX2/AVX-512, validacion Vulkan 1.4 sobre Quadro T1000 (38/38 tests, 0 errores) y paso de `compute-sanitizer` (memcheck, synccheck, racecheck, initcheck) sin errores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8-12 GiB para el tier 12GB con streaming de expertos; el tier 16GB y el Ultra requieren mas VRAM o bien delegar expertos a RAM/NVMe.
- GPU compatibles: NVIDIA con CUDA sm_75 a sm_120a (incluye L4, Quadro T1000, RTX 4090, A100, H100 segun el rango de arquitecturas); AMD e Intel via Vulkan 1.3+.
- Cabe en GPU consumer: si, el tier 12GB esta disenado para GPUs de 8-12 GiB (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4060 Ti 16GB) usando `--moe-stream`.
- CPU pura: soportada con AVX2 o AVX-512 VNNI y `-ngl 0`.
- Opciones de despliegue: `llama-cli` y `llama-mtmd-cli` del runtime RunMyAi/tokenwing con el plugin `wv_quant_plugin` (variantes `vk_cpu` y `cu13` para Linux Ubuntu 22.04+ y Windows x64). No se menciona compatibilidad con vLLM, Ollama, TGI ni llama.cpp estandar.
- Latencia y throughput: en L4, entre 31,57 y 38,61 tok/s en generacion (tg64) y entre 495,0 y 743,0 tok/s en prefill (pp128) segun tier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WV-v6.5-TokenWing (esta ficha) | 55,5B totales (A3B) | hasta 32K en quickstart | apache-2.0 | `.tokenwing.gguf` + plugin propietario | Streaming MoE, multimodal, tres tiers |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,5B totales (A3B) | no disponible | apache-2.0 | safetensors / ecosistema Qwen | Referencia BF16; sin cuantizacion propia |
| Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120 | no disponible | no disponible | apache-2.0 | checkpoint nativo SM120 | Version anterior del mismo autor, sin empaquetado single-file |

No se dispone de datos de benchmarks estandar para establecer una comparacion de rendimiento con alternativas de la misma categoria; la comparacion se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia de un plugin binario propietario (`wv_quant_plugin`) y de un formato no estandar (`.tokenwing.gguf`); no es compatible con llama.cpp, vLLM, Ollama ni TGI convencionales.
- El nombre comercial (35B-A3B) no coincide con el recuento real de parametros del safetensors (55,5B); conviene verificar el numero de parametros activos antes de dimensionar el hardware.
- Los benchmarks publicados son del autor y se centran en paridad y perplejidad; no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones independientes.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingue.
- Sesgos conocidos no documentados en la informacion proporcionada.
- La licencia apache-2.0 se hereda del modelo base, pero el uso comercial del plugin runtime y de los sidecars debe verificarse con el autor.
- El tier 12GB presenta una fidelidad notablemente inferior (KLD 0,184; Top-1 Agree 82,41 %) frente a Ultra (KLD 0,052; 90,57 %), lo que puede afectar a tareas sensibles a la precision.
- El repo ocupa 97,0 GB y contiene multiples tiers y sidecars; el despliegue requiere descargar tambien el binario del plugin desde otro repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.5-TokenWing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Binarios del plugin runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Checkpoint relacionado v6.4 12GB SM120: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120
- Checkpoint relacionado v6.4 16GB SM120: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120
- Checkpoint relacionado v6.4 3.84bpw SM120: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120
