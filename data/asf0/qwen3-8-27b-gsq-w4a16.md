# asf0/Qwen3.8-27B-GSQ-W4A16

## Resumen

Qwen3.8-27B-GSQ-W4A16 es una cuantización mixta de precisión del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario asf0. No se trata de un modelo nuevo, sino de una derivación cuantizada en formato `compressed-tensors` (`pack-quantized`) compatible con vLLM estándar, que combina capas en `W4A16-g32` con un 15% de proyecciones promovidas a `W8A16-g128` mediante selección guiada por sensibilidad (RCO). El objetivo es reducir el peso del modelo hasta unos 19,32 GiB en VRAM (solo texto) para que quepa en una única GPU de 24 GB sin renunciar a la visión, al módulo MTP ni a los pesos GDN `in_proj_a`/`in_proj_b`, que se conservan en BF16.

La relevancia de esta ficha radica en que propone una alternativa a cuantizaciones INT4 agresivas (como AMD Quark AWQ INT4) con una pérdida de calidad notablemente menor: según los datos del autor, reduce el KLD un 37,6–39,6% y el KLD de cola p95 un 42–43% frente a AWQ INT4, con una mejora de +1,65–1,71 puntos en acuerdo top-1. Además, incluye soporte automático de prefill en la NPU XDNA2 en AMD Strix Halo a través de `libstrix`, lo que la convierte en una opción orientada a hardware de consumo de gama alta y a estaciones de trabajo con GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (GDN) y atención completa (64 capas según la model card) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configuración de ejemplo con `--max-model-len 262144`) |
| Tipos de cuantizacion | `compressed-tensors` `pack-quantized`; mixta `W4A16-g32` (uint4b8) + `W8A16-g128` (uint8b128); visión, MTP, embeddings, lm_head e `in_proj_a`/`in_proj_b` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 22,3 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida con capas Gated DeltaNet (GDN) y capas de atención completa, además de un codificador visual y un módulo MTP (multi-token prediction). La cuantización de asf0 se aplica en tres etapas: primero, calibración con 150 pasos de Gradient-Steered Quantization (GSQ) con straight-through estimator sobre 64 secuencias de 1024 tokens de dominios diversos (WikiText-103, código Python, GSM8K, Wikipedia en francés y español); segundo, RCO guiado por sensibilidad, que promueve el 15% del presupuesto extra de bytes (66 proyecciones lineales fusionadas) a `W8A16-g128`; y tercero, ajuste KL-QAD de escalas por grupo y pesos RMSNorm durante 160 pasos contra logprobs top-64 del profesor BF16.

Los elementos que no se cuantizan incluyen el codificador visual, el módulo MTP, `embed_tokens`, `lm_head` y las proyecciones GDN `in_proj_a`/`in_proj_b`. El formato resultante es `compressed-tensors` estándar, sin operadores personalizados, lo que permite servirlo con vLLM upstream sin parches. La model card también describe integración con decodificación especulativa DFlash2 (`incoai/Qwen3.8-27B-DFlash2`) y prefill en NPU XDNA2 en Strix Halo mediante `libstrix`.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes y texto combinados, incluyendo prefill largo con imágenes (hasta 5521 tokens en la prueba de humo del autor).
- Soporte de tool calling / function calling con parser `qwen3_coder`.
- Modo de razonamiento con parser `qwen3` (etiquetas think).
- Decodificación especulativa mediante MTP y DFlash2.
- Atención con contexto largo (hasta 262.144 tokens configurados).
- Capacidades multilingües: no disponibles explícitamente, aunque el dataset de calibración incluye Wikipedia en francés y español.
- Prefill acelerado en NPU XDNA2 en AMD Strix Halo (47 capas GDN).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) gracias al pipeline `image-text-to-text` y a la ventana de hasta 262k tokens, manteniendo el historial completo sin truncar.
- Asistentes de código en producción: con tool calling (`qwen3_coder`) y modo de razonamiento (`qwen3`), puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o resolución de incidencias con acceso a herramientas externas.
- Análisis de documentos largos con OCR visual: la combinación de visión en BF16 y contexto extendido permite procesar informes, contratos o expedientes con tablas e imágenes en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de 24 GB: al ocupar 19,32 GiB en VRAM (solo texto) con vLLM estándar, es adecuado para entornos donde no hay GPU de 48–80 GB pero se necesita un modelo de 27B multimodal.
- Inferencia local en AMD Strix Halo: con `libstrix`, DFlash2 y prefill en NPU XDNA2, el modelo alcanza 42,3 tok/s con concurrencia 1 y 121,2 tok/s con concurrencia 4, lo que lo hace viable para asistentes interactivos en equipos de consumo de gama alta.
- Evaluación comparativa de cuantizaciones: sirve como referencia reproducible para medir el impacto de GSQ+RCO frente a AWQ INT4 o FP8 en tareas de razonamiento (GSM8K) y modelado de lenguaje (KLD, perplejidad).
- Generación aumentada por recuperación (RAG) con contexto largo: los 262k tokens configurados permiten incluir muchos fragmentos recuperados y citas sin recortes agresivos.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en AMD Strix Halo (Radeon 8060S) con `ghcr.io/asf0/strix-vllm:latest` (vLLM V1):

| Checkpoint | Disco | VRAM (solo texto) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | Top-1 (↑) | PPL vs BF16 (`3.802`) | GSM8K emparejado (`n=250`) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.8-27B (BF16 ref) | 52 GB | 51,5 GiB | 0,000 | 0,000 | 100,0% | `3.802` | — |
| Qwen3.8-27B-FP8 | 29 GB | 28,2 GiB | 0,00455 | 0,0126 | 97,76% | `3.810 (+0,22%)` | 237/250 (94,8%) |
| AMD Quark AWQ-INT4 | 19 GB | 17,5 GiB | 0,04563 | 0,1609 | 92,06% | `3.906 (+2,74%)` | 241/250 (96,4%) |
| GSQ-W4A16 (vLLM stock) | 21 GB | 19,32 GiB | 0,02758 (-39,6%) | 0,0911 (-43,4%) | 93,77% | `3.757 (-1,19%)` | — |
| GSQ-W4A16 (`libstrix`) | 21 GB | 22,06 GiB | 0,02846 (-37,6%) | 0,0929 (-42,2%) | 93,71% | `3.753 (-1,30%)` | 242/250 (96,8%) |

Rendimiento adicional reportado: decodificación de 12,23 tok/s en modo plano (`depth=2048`, 2,79× BF16), prefill de 618,0 tok/s (+110% frente a vLLM stock), y con DFlash2 (`SPEC_TOKENS=7`, KV `int8`) 42,3 tok/s con `c=1` y 121,2 tok/s con `c=4`.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,32 GiB en modo solo texto con vLLM stock; 22,06 GiB con `libstrix`; 27,46 GiB de pesos en la prueba multimodal con visión, DFlash2 y `w4rescore` (con `GPU_UTIL=0.80`).
- GPU recomendadas: cualquier GPU NVIDIA o AMD con 24 GB o más para vLLM stock; en AMD Strix Halo (Radeon 8060S) con `libstrix` se obtiene prefill en NPU XDNA2.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090, RX 7900 XTX) en modo solo texto; la configuración multimodal completa requiere más margen.
- Opciones de despliegue: vLLM upstream (recomendado, con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--reasoning-parser qwen3`), `ghcr.io/asf0/strix-vllm:latest` para Strix Halo, y presumiblemente llama.cpp/Ollama al ser safetensors no se indica soporte directo; no disponible.
- Latencia y throughput: 12,23 tok/s en decodificación plana y 618 tok/s en prefill en Strix Halo; 42,3–121,2 tok/s con DFlash2 según concurrencia. En NVIDIA no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (BF16) | No disponible | No disponible | Referencia (KLD 0, PPL 3,802) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-FP8 | No disponible | No disponible | KLD 0,00455; GSM8K 94,8% | Apache 2.0 | Hugging Face |
| AMD Quark AWQ-INT4 | No disponible | No disponible | KLD 0,04563; GSM8K 96,4% | Apache 2.0 | Hugging Face |
| GSQ-W4A16 (esta ficha) | No disponible | 262.144 (config.) | KLD 0,02758; GSM8K 96,8% | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño real del modelo a partir de él.
- La model card no detalla sesgos conocidos ni riesgos específicos de alucinación; al ser una cuantización, hereda los del modelo base Qwen3.8-27B.
- Los benchmarks se han medido únicamente en AMD Strix Halo con una imagen de vLLM concreta; el rendimiento en NVIDIA u otras plataformas no está documentado.
- La cuantización W4A16 introduce degradación medible frente a BF16 (KLD 0,02758, PPL +1,19% en valor absoluto negativo según la tabla del autor); para tareas sensibles a precisión numérica conviene validar con datos propios.
- El soporte de NPU XDNA2 y DFlash2 depende de `libstrix` y de una imagen de vLLM no oficial; en vLLM upstream esas aceleraciones no están disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.8-27B por si hubiera condiciones adicionales no reflejadas en esta ficha.
- No se especifican idiomas soportados ni evaluación multilingüe formal.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Qwen3.8-27B-GSQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio `libstrix`: https://github.com/asf0/libstrix
- Modelo DFlash2 citado: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Imagen de vLLM para Strix Halo: `ghcr.io/asf0/strix-vllm:latest` (referenciada en la model card)
