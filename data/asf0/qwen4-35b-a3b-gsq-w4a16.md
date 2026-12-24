# asf0/Qwen4-35B-A3B-GSQ-W4A16

## Resumen

Qwen4-35B-A3B-GSQ-W4A16 es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B publicada por el usuario asf0 el 24 de diciembre de 2026. El objetivo es reducir los 106 GB del checkpoint original en BF16 a 42 GB manteniendo la compatibilidad con vLLM estándar (`compressed-tensors`, formato `pack-quantized`) sin kernels personalizados.

El modelo base es un Mixture of Experts multimodal de 40 capas con 256 expertos enrutados más un experto compartido, atención híbrida Gated DeltaNet + MLA/sparse attention, 4-stream hyper-connections, tabla PLE n-gram y codificador de visión. La cuantización usa W4A16 y W8A16 con escala de grupo, calibración GPTQ por experto, ajuste de sensibilidad (RCO) y destilado KL de escalas (KL-QAD), además de una cabeza MTP Depth-5 horneada para decodificación especulativa.

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B (con 3B activos) en GPUs de 24 GB si se descarga la tabla PLE a disco, y porque, según el autor, empata con la versión FP8 oficial en GSM8K emparejado (97,6%) y mejora el rendimiento de especulación nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 40 capas, Gated DeltaNet + MLA/sparse attention, 4-stream hyper-connections, tabla PLE n-gram, codificador de visión, cabeza MTP Depth-5 |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | Hasta 131.072 tokens configurados en vLLM (`--max-model-len 131072`) |
| Tipos de cuantizacion | W4A16-g32 y W8A16-g128 (formato `compressed-tensors` pack-quantized, `uint4b8` y `uint8b128` simétricos); tablas PLE en `float8_e4m3fn` |
| Idiomas soportados | No disponible (la calibración incluyó datos en inglés, código, GSM8K, francés y español, pero la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`compressed-tensors` pack-quantized) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido multimodal: combina capas Gated DeltaNet con atención MLA/sparse, 256 expertos enrutados más 1 compartido por bloque, hyper-connections de 4 flujos y una tabla PLE (probabilistic lookup embedding) n-gram. Incorpora además un codificador de visión y una cabeza MTP (multi-token prediction) para decodificación especulativa.

La cuantización se realizó en tres fases desde el checkpoint BF16 original de 106 GB. Primero, cuantización GSQ (Gradient-Steered Quantization) con `lr=0.03` sobre 64 secuencias de 1024 tokens en dominios mixtos (WikiText-103, código Python, GSM8K, Wikipedia en francés y español) para las proyecciones lineales densas, y GPTQ con Hessian por experto (`W4A16-g32`) para los 40 × 256 expertos MoE. Segundo, RCO guiado por sensibilidad, que promueve el 15% superior del presupuesto (35 proyecciones densas) a `W8A16-g128`. Tercero, KL-QAD end-to-end con 160 pasos sobre logprobs top-64 del profesor BF16 para ajustar escalas y pesos RMSNorm con las rejillas enteras congeladas. Se reemplazaron los pesos MTP estándar por un destilado Depth-5. Permanecen en BF16: `visual`, `embed_tokens`, `lm_head`, `mtp`, `hyper_connection`, `indexer`, `mlp.gate`, `shared_expert_gate` y `in_proj_a`/`in_proj_b` de GDN.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código (evaluado en GSM8K y prefill de 5262 tokens).
- Visión: soporta entrada de imagen mediante el codificador visual (pipeline `image-text-to-text`).
- Tool calling / function calling: verificado con el parser `qwen4` (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Razonamiento multi-paso con parser de razonamiento `qwen4` (modo thinking, desactivado durante la evaluación de GSM8K).
- Decodificación especulativa nativa mediante cabeza MTP Depth-5 horneada: aceptación de 2,53–2,57 tok/step con MTP=2 y hasta 3,66 tok/step con MTP=5.
- Capacidades multilingües: no documentadas explícitamente; la calibración cubrió inglés, francés y español.
- Compatible con despliegue en vLLM estándar (NVIDIA Marlin, AMD ROCm, GPUs de memoria unificada) y con endpoints compatibles.

## Casos de uso

- Atención al cliente multimodal: el modelo procesa texto e imágenes con contexto de hasta 131.072 tokens, lo que permite gestionar conversaciones multi-turno con historiales largos y adjuntos visuales.
- Asistentes de código en producción: el soporte de tool calling y el parser `qwen4` facilitan integrarlo en pipelines de CI/CD para revisiones, generación de tests o consultas a repositorios.
- Despliegue en estaciones de trabajo o edge con 24 GB de VRAM: con `disk_offload` de la tabla PLE, cabe en una GPU consumer de 24 GB (~21,5 GiB de VRAM), útil para prototipado local con privacidad de datos.
- Inferencia de alto rendimiento en GPUs de 48 GB o más: con la tabla PLE en VRAM ocupa 40,49 GiB, y en AMD Strix Halo alcanza 100–102 tok/s en decodificación con MTP=2 a concurrencia 1.
- Agentes con razonamiento multi-paso: el modo thinking combinado con MTP acelera generaciones largas mediante especulación nativa (hasta 3,04 tok/step con MTP=3).
- Procesamiento de documentos con imágenes: análisis de capturas, diagramas o páginas escaneadas junto a texto largo, aprovechando el pipeline image-text-to-text.
- Clasificación o extracción estructurada mediante tool calling: el modelo puede invocar funciones para devolver JSON u otros formatos controlados en flujos de automatización.

## Benchmarks y rendimiento

Evaluación reportada por el autor en vLLM V1 (WikiText-2 retenido, profundidad 2048, GSM8K emparejado n=250, thinking desactivado, MTP=2):

| Checkpoint | Disco | VRAM (PLE en GPU) | BOS-KLD @ 2k (↓) | PPL vs BF16 (3,762) | MTP=2 tok/step (c=1 / c=4) | GSM8K emparejado (n=250) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen4-35B-A3B (BF16, PLE en disco) | 106 GB | 74,05 GiB (+38 GB disco) | 0,000 | 3,762 | — | — |
| Qwen4-35B-A3B-FP8 | 57 GB | 58,71 GiB | 0,02373 | 3,741 (-0,55%) | 2,49 / 2,49 | 244/250 (97,6%) |
| GSQ-W4A16 (MTP-5 horneado) | 42 GB | 40,49 GiB (~21,5 GiB con PLE offload) | 0,09107 | 3,783 (+0,55%) | 2,53 / 2,57 | 244/250 (97,6%) |

Notas del autor: en GSM8K emparejado hay empate exacto con FP8 (McNemar bilateral p = 1,000). Aceptación MTP a mayor profundidad: MTP=3 3,04 tok/step, MTP=4 3,38 tok/step, MTP=5 3,66 tok/step, con aceptación por profundidad de [83,9%, 65,3%, 50,0%, 37,9%, 29,2%].

En AMD Strix Halo (Radeon 8060S, imagen `strix-vllm`): 63,95 tok/s de decodificación sin especulación (+24,7% frente a FP8) y 2.651 tok/s de prefill (+101% frente a stock). Con MTP=2: 100,1–101,8 tok/s a c=1 y 189,1 tok/s a c=4.

## Requisitos de hardware

- VRAM para inferencia: 40,49 GiB con la tabla PLE FP8 en GPU (disco 42 GB); ~21,5 GiB con `disk_offload` de la tabla PLE (19 GB en NVMe).
- GPU recomendadas: NVIDIA A100/H100 (48 GB o más) con Marlin; AMD ROCm; GPUs de memoria unificada (AMD Strix Halo Radeon 8060S).
- GPU consumer: sí, en tarjetas de 24 GB (RTX 4090/3090) siempre que se active `--engram-config '{"disk_offload": true}'`.
- Opciones de despliegue: vLLM upstream (comando documentado con `--trust-remote-code`, `--speculative-config`, parsers `qwen4`); no se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput: en Strix Halo, 63,95 tok/s (decode) y 2.651 tok/s (prefill) sin especulación; hasta 102 tok/s (c=1) y 189 tok/s (c=4) con MTP. En GPU NVIDIA no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B / 3B activos | 131.072 (config vLLM) | PPL 3,762; GSM8K no reportado | Apache 2.0 | HF |
| Qwen4-35B-A3B-FP8 | 35B / 3B activos | 131.072 | GSM8K 97,6%; MTP=2 2,49 tok/step | Apache 2.0 | HF |
| GSQ-W4A16 (este) | 35B / 3B activos | 131.072 | GSM8K 97,6%; MTP=2 2,53–2,57 tok/step | Apache 2.0 | HF |

Otras alternativas de la misma categoría (otros MoE multimodales de 30–40B) no se detallan en la información disponible.

## Limitaciones y advertencias

- Recuento de parámetros no verificado; no se debe inferir el tamaño de los pesos ni los requisitos de VRAM a partir del nombre.
- Riesgo de alucinación no cuantificado en la model card; el autor no reporta tasas de alucinación.
- Idiomas soportados no declarados oficialmente; la calibración cubrió solo inglés, francés, español y código Python.
- La cuantización introduce una degradación de PPL de +0,55% frente a BF16 (3,783 vs 3,762) y BOS-KLD de 0,09107, superior a la FP8 oficial (0,02373).
- La modalidad multimodal y el tool calling se validaron como PASS funcional, no con benchmarks cuantitativos de visión o tool calling.
- Sin GPU de 48 GB o más, requiere offload de la tabla PLE a disco, lo que añade E/S de NVMe y puede afectar a la latencia.
- La licencia Apache 2.0 permite uso comercial; el modelo base Qwen4-35B-A3B comparte licencia Apache 2.0 según la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; el soporte de la comunidad es nulo.
- Requiere `--trust-remote-code` en vLLM y el parser específico `qwen4`; no se documenta compatibilidad con otros backends.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Overlays MTP Depth-5: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-Overlays
- Imagen vLLM para Strix Halo: https://github.com/asf0/libstrix
- Imagen de contenedor: ghcr.io/asf0/strix-vllm:latest
