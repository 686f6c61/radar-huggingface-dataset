# Grawnch/Qwen4-35B-A3B-WV-v6.5-TokenWing

## Resumen

Qwen4-35B-A3B-WV-v6.5-TokenWing es una distribucion cuantizada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Grawnch bajo el formato propietario Weave (WV-v6.5) y TokenWing. Se trata de un unico fichero `.tokenwing.gguf` que empaqueta los pesos del modelo base sin re-cuantizacion respecto a los checkpoints nativos, empleando formatos de cable WV-v6.5, metadatos `aux_blob` v2 y tablas Per-Layer Embedding (PLE) embebidas. El modelo base es un Mixture-of-Experts (MoE) de 35B parametros nominales con aproximadamente 3B activos por token, y esta release anade la torre de vision `Qwen4-35B-mmproj-bf16.gguf` para tareas image-text-to-text.

La relevancia de esta ficha radica en su enfoque de despliegue: soporta streaming MoE entre VRAM, RAM y NVMe, lo que permite ejecutar un modelo de 55.500 millones de parametros reales (segun safetensors) en GPUs de consumo de 8-12 GiB de VRAM, e incluso en CPU pura con AVX2 o AVX-512 VNNI. Se ofrecen tres niveles de cuantizacion (12GB, 16GB y Ultra) con tamanos de 22,98 GiB, 26,57 GiB y 39,92 GiB respectivamente, y requiere un plugin binario externo (`wv-runtime-binaries`, ABI v3) para Vulkan, CUDA o CPU.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para entornos donde el hardware es heterogeneo o limitado, priorizando compatibilidad (Vulkan 1.3+, CUDA sm_75..sm_120a, AVX2/AVX-512) sobre el rendimiento bruto de los formatos GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision (ViT de 27 bloques + merger 2x2); formato de pesos Weave WV-v6.5 (ABI v3) |
| Parametros totales | 55.518.065.792 (segun safetensors); nominal 35B en nomenclatura del modelo base |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | Hasta 32.768 tokens en los ejemplos de quickstart (`-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Tres niveles WV-v6.5: 12GB (2.292 bpw MoE, PLE Q4_0), 16GB (2.883 bpw MoE, PLE Q4_0) y Ultra (3.959 bpw MoE, PLE Q8_0); torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tokenwing.gguf` (Weave WV-v6.5), mmproj en GGUF BF16, ficheros sidecar JSON y TXT |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts con aproximadamente 3B parametros activos por token sobre un total nominal de 35B. Esta release no re-entrena ni modifica los pesos: empaqueta bit-a-bit los tensores del checkpoint nativo SM120 en el formato de cable WV-v6.5, preservando el ordenamiento GDN V-head, los metadatos `aux_blob` v2 y las tablas Per-Layer Embedding (PLE) embebidas. La torre de vision se distribuye por separado como `Qwen4-35B-mmproj-bf16.gguf` (0,84 GiB), con un ViT de 27 bloques y un merger 2x2, y una paridad coseno de 0,99965 frente al original.

El aspecto tecnico mas destacable es el soporte de streaming MoE: los expertos pueden residir en VRAM, RAM o NVMe, y el runtime decide su ubicacion en funcion de perfiles precalculados (`vram-experts.json`, `layer-order.json`, `usage-seed.json`, `share-file.txt`). Esto permite ejecutar el modelo en GPUs de 8-12 GiB o en CPU pura. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento aritmetico y factual (verificado en la model card con `17*23=391` y recuperacion de `Saturn`).
- Comprension de imagenes y respuesta a preguntas visuales (VQA) mediante `llama-mtmd-cli` y la torre de vision BF16.
- Procesamiento de video (se incluye `video_preprocessor_config.json`).
- Recuperacion en contexto largo: verificado con prueba NIAH a 4K tokens (`AMBER-7492`).
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat.
- Ejecucion en CPU (AVX2, AVX-512 VNNI), Vulkan 1.3+ y CUDA (sm_75..sm_120a).
- Streaming MoE con pinning de expertos calientes en VRAM.
- Capacidades de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Despliegue en GPUs de consumo con VRAM limitada: con el tier 12GB y `--moe-stream`, el modelo cabe en tarjetas de 8-12 GiB manteniendo calidad aceptable (Top-1 Agree 82,41% frente a BF16), adecuado para prototipos y demos locales.
- Inferencia en CPU sin GPU: el tier 12GB funciona con `-ngl 0` y el plugin `wv_quant_plugin_vk_cpu`, util para servidores sin acelerador o entornos air-gapped.
- Analisis de imagenes y VQA: mediante `llama-mtmd-cli` y el mmproj BF16, permite describir objetos, colores y escenas en imagenes, con contexto de hasta 8.192 tokens en los ejemplos.
- Procesamiento de documentos largos: gracias a la ventana de 32.768 tokens y la paridad NIAH a 4K, sirve para resumir o extraer informacion de contratos, informes y articulos extensos.
- Despliegue heterogeneo en clústeres mixtos: el soporte simultaneo de Vulkan (NVIDIA, AMD, Intel), CUDA y CPU permite usar el mismo fichero en nodos con hardware diverso, simplificando la gestion de artefactos.
- Experimentacion con cuantizacion extrema: los tres tiers (2,29, 2,88 y 3,96 bpw) permiten estudiar el trade-off entre calidad (KLD 0,184 / 0,108 / 0,052 frente a BF16) y requisitos de memoria, util para investigacion en compresion de modelos.
- Asistente conversacional local: con plantillas Jinja y contexto de 16K-32K, se puede integrar en aplicaciones de chat privadas sin dependencia de la nube.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (verificados en Modal L4, sm_89):

| Tier | Tamano | MoE Avg BPW | PLE | KLD vs BF16 | Top-1 Agree | WikiText-2 PPL (8x512) | L4 pp128 / tg64 |
|---|---|---|---|---|---|---|---|
| 12GB | 22,98 GiB | 2,292 | Q4_0 | 0,18384 | 82,41% | 6,6289 | 743,0 / 38,61 tok/s |
| 16GB | 26,57 GiB | 2,883 | Q4_0 | 0,10781 | 86,61% | 6,6942 | 716,5 / 36,59 tok/s |
| Ultra | 39,92 GiB | 3,959 | Q8_0 | 0,05187 | 90,57% | 6,6436 | 495,0 / 31,57 tok/s |

Pruebas de verificacion adicionales reportadas: paridad exacta en `17*23=391`, recuperacion de `Saturn`, NIAH a 4K (`AMBER-7492`), validacion Vulkan 1.4 (38/38 tests PASS en Quadro T1000) y `compute-sanitizer` en CUDA (memcheck, synccheck, racecheck, initcheck) sin errores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8-12 GiB con el tier 12GB y streaming MoE activado; 12-16 GiB con el tier 16GB; 24 GiB o mas recomendable para el tier Ultra sin streaming.
- GPU recomendadas: NVIDIA L4 (sm_89) validada en la model card; Quadro T1000 (Vulkan) validada; compatible con CUDA sm_75 a sm_120a (incluye RTX 20xx, 30xx, 40xx, A100, H100 y Blackwell).
- GPU de consumo: si, cabe en RTX 3060 12GB, RTX 4070, RTX 4080 y similares usando los tiers 12GB o 16GB con `--moe-stream`.
- Opciones de despliegue: `llama-cli` y `llama-mtmd-cli` de `runmyai/tokenwing` con el plugin `wv_quant_plugin_*` correspondiente; no es compatible con vLLM, TGI, Ollama ni llama.cpp upstream sin el plugin Weave.
- Latencia y throughput: en L4, 38,61 tok/s (tg64) con el tier 12GB, 36,59 tok/s con 16GB y 31,57 tok/s con Ultra; pp128 de 743,0, 716,5 y 495,0 respectivamente.
- CPU: soporte AVX2 y AVX-512 VNNI con `-ngl 0`; throughput en CPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WV-v6.5-TokenWing | 55,5B totales / ~3B activos | 32K (en ejemplos) | Apache 2.0 | `.tokenwing.gguf` | Requiere plugin Weave ABI v3; streaming MoE |
| Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Apache 2.0 | Safetensors BF16 | Requiere ~70 GB VRAM en BF16 |
| Qwen4-35B-A3B-2.29bpw-Weave | ~35B nominales | No disponible | Apache 2.0 | Weave nativo SM120 | Checkpoint nativo, sin streaming |
| Qwen4-35B-A3B-2.88bpw-Weave | ~35B nominales | No disponible | Apache 2.0 | Weave nativo SM120 | Checkpoint nativo, sin streaming |
| Qwen4-35B-A3B-3.96bpw-Weave | ~35B nominales | No disponible | Apache 2.0 | Weave nativo SM120 | Checkpoint nativo, sin streaming |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un plugin binario propietario (`wv-runtime-binaries`, ABI v3): sin el, el modelo no es ejecutable en llama.cpp, vLLM, Ollama ni TGI estandar.
- Formato `.tokenwing.gguf` no estandar: requiere el runtime `runmyai/tokenwing`, lo que limita la portabilidad y la integracion con tooling existente.
- Calidad degradada en tiers bajos: el tier 12GB presenta KLD de 0,184 y Top-1 Agree del 82,41% frente a BF16, lo que puede afectar a tareas sensibles a la precision.
- El streaming MoE desde NVMe introduce latencia adicional no cuantificada en la model card.
- Sesgos conocidos: no disponible en la informacion proporcionada (heredados del modelo base Qwen4-35B-A3B).
- Riesgo de alucinacion: no cuantificado; el modelo base no publica tasas de alucinacion en esta release.
- Idiomas soportados: no disponible; la cobertura multilingue depende del modelo base y no se documenta.
- Licencia Apache 2.0 permite uso comercial, pero el plugin runtime puede tener condiciones propias no detalladas.
- El modelo tiene 0 likes y 2.695 descargas en el momento de la ficha, lo que sugiere validacion comunitaria limitada.
- Fecha de creacion (2026-12-05) y actualizacion (2026-12-06): release muy reciente, sin historial de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.5-TokenWing
- Repositorio de binarios del plugin: https://huggingface.co/Grawnch/wv-runtime-binaries
- Checkpoint nativo 2.29 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.29bpw-Weave
- Checkpoint nativo 2.88 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.88bpw-Weave
- Checkpoint nativo 3.96 bpw: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.96bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
