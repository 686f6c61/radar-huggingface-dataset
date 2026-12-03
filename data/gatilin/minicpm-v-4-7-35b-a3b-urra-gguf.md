# gatilin/MiniCPM-V-4.7-35B-A3B-URRA-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-URRA-GGUF es una exportación cuantizada en formato GGUF del modelo multimodal MiniCPM-V-4.7-35B-A3B, publicada por el usuario gatilin bajo el marco de trabajo URRA (Unified Representation-aware Robust Adaptive quantization). El modelo subyacente combina un backbone de lenguaje de tipo `qwen35moe` con 35.2B parámetros totales y aproximadamente 3B activos (arquitectura Mixture of Experts) con un proyector visual SigLIP denominado `minicpmv4_7` que actúa como `mmproj` para el procesamiento de imágenes y vídeo.

El problema que resuelve esta publicación es la falta de artefactos GGUF optimizados para inferencia local de un modelo multimodal de gran tamaño con arquitectura MoE híbrida (atención completa + Gated DeltaNet). URRA aplica una política de precisión mixta sensible a la sensibilidad de cada tensor, manteniendo en F16 las capas de atención completa y los expertos compartidos, en Q8_0 las proyecciones DeltaNet, y en F32 los routers MoE y las puertas de decaimiento, mientras cuantiza a Q4_K/Q6_K los expertos enrutados.

Es relevante ahora porque permite ejecutar un modelo multimodal de 35B en hardware de consumo (Apple M3 Max, GPUs con 24 GB o más) manteniendo una perplejidad de 5.8842 en WikiText-2, ligeramente inferior a la del Q4_K_M oficial (5.9013), con un 11% más de velocidad en prefill y recuperación perfecta en pruebas Needle-in-a-Haystack a 4K y 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`qwen35moe`): atención completa + Gated DeltaNet (SSM) + proyector visual SigLIP `minicpmv4_7` |
| Parametros totales | 34.659.889.792 (~34.66B) |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible (los ejemplos de inferencia usan `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M-mixed (recomendada), Q4_0-mixed, Q4_K_S-mixed; componentes internos en F16, Q8_0, F32, Q4_K, Q6_K |
| Idiomas soportados | no disponible (los ejemplos de la model card están en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-pass mixed K-Quant) + `mmproj` F16 separado |
| Tamano del repo | 68.3 GB |
| Tamano del archivo principal | 21.34 GiB (Q4_K_M-mixed) |
| Proyector multimodal | `mmproj-model-f16.gguf`, 1.04 GiB, 460 tensores |
| Compatibilidad | `ggml-org/llama.cpp` b12774+ / PR #29416 |

## Arquitectura y entrenamiento

El backbone lingüístico es `qwen35moe`, una arquitectura Mixture of Experts con 40 capas que combina mecanismos de atención completa (10 capas `full_attention`) con capas Gated DeltaNet (`linear_attn`, 30 capas) de tipo SSM lineal. Cada capa MoE contiene 40 `shared_expert` siempre activos más expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`). El componente visual es un proyector SigLIP con `vit_merger` y `v.tok_embd_sep`, que emplea canvas M-RoPE para el procesamiento de imágenes y vídeo. El orden de secciones RoPE es `zyxt`.

La model card no proporciona detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica destacable de esta publicación no reside en el entrenamiento sino en la cuantización: URRA aplica una política de precisión mixta por tensor que preserva en F16 las 10 capas de atención completa y los 40 expertos compartidos, en Q8_0 las 30 proyecciones DeltaNet y el `token_embd`, en F32 los routers MoE, las puertas de decaimiento DeltaNet (`ssm_beta`, `ssm_alpha`), `ssm_a/dt/conv1d/norm` y todas las RMSNorm, y en Q4_K/Q6_K los expertos enrutados de las 40 capas.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image understanding) mediante el proyector `mmproj`.
- Procesamiento de vídeo (según la model card, el `mmproj` es necesario para inferencia multimodal de imagen y vídeo).
- Razonamiento sobre contenido visual y textual combinado.
- Inferencia solo texto mediante `llama-cli` sin cargar el proyector.
- Soporte de plantillas de chat vía `--jinja`.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Capacidades multilingües: no disponibles explícitamente; los ejemplos de la model card están en chino.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Descripción y análisis de imágenes en local: mediante `llama-mtmd-cli` con el `mmproj` F16, el modelo puede procesar una imagen y generar descripciones o responder preguntas sobre ella, adecuado para entornos sin conexión o con requisitos de privacidad.
- Procesamiento de documentos escaneados: al combinar visión y contexto de 8K tokens (configuración de ejemplo), puede transcribir y razonar sobre capturas o páginas digitalizadas en un único paso.
- Asistente conversacional multimodal en estación de trabajo: con 21.34 GiB en Q4_K_M-mixed cabe en GPUs de 24 GB, permitiendo un chatbot local que acepte imágenes y texto.
- Análisis de vídeo de corta duración: el proyector `minicpmv4_7` con canvas M-RoPE habilita la extracción de información de fotogramas para tareas de resumen o búsqueda visual.
- Evaluación e investigación de cuantización: el manifiesto `urra_gguf_manifest.json` con SHA-256 y desglose por tensor, junto con los benchmarks iso-bitrate publicados, lo convierten en un artefacto útil para estudiar el impacto de la precisión mixta en modelos MoE multimodales.
- Despliegue en Apple Silicon: los datos de referencia (257.6 t/s prefill en Q4_0-mixed, 192.8 t/s en Q4_K_M-mixed sobre M3 Max Metal) lo hacen viable para prototipado en portátiles de gama alta.
- Generación de texto puro de alta calidad con bajo coste de memoria: usando solo el GGUF principal sin `mmproj`, se obtiene un modelo de 35B MoE con ~3B activos para tareas de redacción y razonamiento en hardware de consumo.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados con `llama.cpp b12774` sobre Apple M3 Max Metal, idénticos chunks de WikiText-2 (30 chunks, ctx=512) y NIAH passkey a 4K/8K:

| Modelo | Tamano (GiB) | bpw | WT2 PPL (↓) | pp512 prefill (t/s) | tg128 decode (t/s) | NIAH 4K | NIAH 8K |
|---|---:|---:|---:|---:|---:|---:|---:|
| official Q4_0 | 18.36 | 4.55 | 6.0258 ± 0.1865 | 192.6 | 11.8 | 100% (3/3) | 100% (3/3) |
| official Q4_K_M | 19.71 | 4.88 | 5.9013 ± 0.1820 | 174.0 | 11.5 | 100% (3/3) | 100% (3/3) |
| URRA Q4_0-mixed (v1) | 20.61 | 5.11 | 6.1534 ± 0.1941 | 257.6 (+48%) | 10.7 | 100% (3/3) | 100% (3/3) |
| URRA Q4_K_S-mixed (v2) | 20.21 | 5.01 | 5.9033 ± 0.1836 | 193.8 (+11%) | 9.1 | 100% (3/3) | 100% (3/3) |
| URRA Q4_K_M-mixed (v2) | 21.34 | 5.29 | 5.8842 ± 0.1829 | 192.8 (+11%) | 8.6 | 100% (3/3) | 100% (3/3) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~21.34 GiB para Q4_K_M-mixed, ~20.61 GiB para Q4_0-mixed, ~20.21 GiB para Q4_K_S-mixed, más ~1.04 GiB del `mmproj` F16 si se usa multimodalidad.
- GPU recomendadas: GPUs con 24 GB o más (RTX 3090, RTX 4090, A100, H100) para cargar el modelo completo en VRAM con `-ngl 99`; Apple Silicon M3 Max validado en los benchmarks.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) ajustando contexto; en GPUs de 16 GB requeriría offload parcial a CPU o cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: `llama.cpp` (build b12774+ o PR #29416), `llama-cli`, `llama-mtmd-cli` para multimodal; compatible con endpoints según los tags.
- Latencia y throughput: en M3 Max Metal, prefill pp512 de 192.8 t/s y decode tg128 de 8.6 t/s para Q4_K_M-mixed; 257.6 t/s y 10.7 t/s para Q4_0-mixed. No hay datos para GPU NVIDIA en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WT2 | Licencia | Formato |
|---|---|---|---|---|---|
| URRA Q4_K_M-mixed (este) | 34.66B totales / ~3B activos | no disponible | 5.8842 | Apache 2.0 | GGUF |
| Official Q4_K_M MiniCPM-V-4.7-35B-A3B | 34.66B totales / ~3B activos | no disponible | 5.9013 | Apache 2.0 | GGUF |
| Official Q4_0 MiniCPM-V-4.7-35B-A3B | 34.66B totales / ~3B activos | no disponible | 6.0258 | Apache 2.0 | GGUF |
| URRA Q4_0-mixed | 34.66B totales / ~3B activos | no disponible | 6.1534 | Apache 2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base publicadas en la model card. No se dispone de datos de otros modelos multimodales MoE comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo derivado de MiniCPM-V, hereda los sesgos del entrenamiento original, no auditados en esta publicación.
- Riesgo de alucinación inherente a los modelos generativos, sin evaluación específica publicada.
- Idiomas soportados no declarados; los ejemplos están en chino, lo que sugiere un sesgo hacia ese idioma.
- Longitud de contexto máxima no especificada; los ejemplos usan 8192 tokens, pero no se confirma si es el límite.
- Requiere un build muy reciente de `llama.cpp` (b12774+ / PR #29416) con soporte específico para `qwen35moe` y `minicpmv4_7`; versiones anteriores no cargarán el modelo.
- El rendimiento medido corresponde a Apple M3 Max Metal; el comportamiento en GPUs NVIDIA no está validado en la información disponible.
- El decode es más lento que el Q4_K_M oficial (8.6 vs 11.5 t/s) pese a la mejora en prefill y PPL.
- El repo ocupa 68.3 GB, lo que implica un coste de almacenamiento considerable.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original MiniCPM-V-4.7-35B-A3B.
- El autor de la publicación (gatilin) no es el desarrollador original del modelo; se trata de una cuantización de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/MiniCPM-V-4.7-35B-A3B-URRA-GGUF
- Repositorio URRA: https://github.com/isLinXu/urra
- llama.cpp (PR #29416): https://github.com/ggml-org/llama.cpp/pull/29416
- llama.cpp (repositorio principal): https://github.com/ggml-org/llama.cpp
