# doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw

## Resumen

`doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw` es una cuantización asimétrica y calibrada por Hessiano del modelo `Qwen/Qwen4-35B-A3B`, publicada por el usuario doth4580. Se trata de la variante de máxima calidad ("Ultra") de una escalera de cinco cuantizaciones que comprimen el modelo original de 113,68 GB en BF16 hasta 34,88 GB (32,48 GiB), es decir, una ratio de compresión de 3,26x, manteniendo el 100 % de los subespacios críticos no enrutados en BF16 original.

El modelo base es un Mixture-of-Experts híbrido de 35B parámetros totales con 3B activos por token, que combina 30 capas de Gated DeltaNet (atención recurrente lineal) con 10 capas de QSA (atención completa dispersa con contexto de 1M tokens), mixers de hiperconexión de 4 flujos, una tabla de embeddings por capa (PLE) de 128 dimensiones y un ViT de 27 capas para visión. La cuantización emplea un esquema de trellis con ventana de 16 estados (`L=16`) y reparto asimétrico de bits entre las tres matrices del SwiGLU de cada experto.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (trellis bitshift con calibración Hessiana y asignación asimétrica de tasa), y por otro ofrece un punto de entrada práctico a un modelo multimodal de contexto millón que, sin comprimir, no cabe en una GPU de consumo. Los pesos se distribuyen en formato `TFP5` v5 / `PWV5` v5, un contenedor propietario para Tensor Cores Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet (GDN) + 10 capas QSA (atención completa dispersa), SwiGLU MoE top-8 con 256 expertos, hiperconexión de 4 flujos, PLE de 128 dimensiones, ViT de 27 capas, MTP nativo |
| Parametros totales | 3.325.242.003 (según safetensors; el nombre del repo indica 35B-A3B) |
| Parametros activos | ~3B por token (según nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (vía capas QSA) |
| Tipos de cuantizacion | Trellis asimétrico `L=16` a 4,00 bpw uniforme en expertos enrutados; PLE en NVFP4 a 4,50 bpw; subespacios críticos en BF16 |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con contenedor `TFP5` v5 / `PWV5` v5 (Tensor Cores Blackwell) |

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` es una arquitectura híbrida que alterna 30 capas de Gated DeltaNet (atención recurrente con estado lineal, eficiente en contexto largo) con 10 capas de QSA, una atención completa dispersa que habilita la ventana de 1M tokens. Cada bloque incluye mixers de hiperconexión de cuatro flujos (`attn_hyper_connection`, `mlp_hyper_connection`, `hyper_connection_mixer`) que combinan las salidas de atención y MLP. La capa MLP es un MoE con 256 expertos y enrutamiento top-8, más un experto compartido con puerta SwiGLU. Se añade una tabla PLE (Per-Layer Embedding) de 128 dimensiones con 160.003.584 filas y un módulo MTP (Multi-Token Prediction) denso. Para visión incorpora un ViT de 27 capas.

La cuantización aplicada por doth4580 sigue los principios de SealKV (asignación asimétrica de bits entre matrices no lineales y lineales, codificación trellis co-diseñada con hardware) extendidos de MoEs con ReLU² a MoEs con SwiGLU. Las tres matrices de cada experto (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a 4,00 bpw con ventana trellis de 16 estados, calibrando `down_proj` mediante un Hessiano post-cuantización (Stage-2) con SNR entre 24,6 y 29,0 dB. El corpus de calibración consta de 384 secuencias de 1.024 tokens (393.216 tokens) en cuatro dominios: prosa, código con tool calling, matemáticas con etiquetas think y chat. Todos los subespacios no enrutados (embeddings, lm_head, atención, mixers, routers, experto compartido, MTP y ViT) permanecen en BF16 sin cuantizar.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Generación de código, incluido formato XML de tool calling nativo de Qwen4.
- Razonamiento matemático con modo de pensamiento (etiquetas think).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, ViT de 27 capas en BF16).
- Tool calling y function calling estructurado.
- Razonamiento agéntico multi-paso gracias a la ventana de contexto extendida y al módulo MTP.
- Soporte de inglés, chino y código; el castellano no figura entre los idiomas declarados.
- Predicción multi-token (MTP) para decodificación especulativa interna.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir varios ficheros de código y responder preguntas cruzadas sobre dependencias, sin recuperación externa.
- Asistentes de código en producción: el soporte de tool calling en formato XML permite integrarlo en pipelines de CI/CD para revisión automática de parches y generación de tests.
- Documentación técnica multimodal: al aceptar imagen y texto, puede procesar diagramas de arquitectura junto con su especificación escrita y generar documentación coherente.
- Razonamiento matemático asistido: el modo de pensamiento con etiquetas think permite trazar cadenas de razonamiento verificables en tareas de análisis numérico o verificación de fórmulas.
- Atención al cliente multilingüe (inglés y chino): la ventana de 1M tokens admite historiales de conversación muy largos sin truncamiento.
- Despliegue en una única GPU Blackwell de 128 GiB: al ocupar 34,88 GB en disco y mantener los subespacios críticos en BF16, es viable como servicio de inferencia local en estaciones GB10.
- Investigación sobre cuantización: sirve como referencia reproducible para estudiar el impacto de esquemas trellis asimétricos frente a NVFP4 en modelos MoE híbridos.

## Benchmarks y rendimiento

Datos de fidelidad publicados por el autor frente al BF16 original, evaluados en FP64 sobre 64 secuencias de 1.024 tokens (65.472 predicciones, sin solapamiento de 32-gramas con el corpus de calibración):

| Metrica | Valor |
|---|---|
| Perplejidad (held-out, 248.320 vocab) | 6,2198 (ΔPPL -0,0413 vs. BF16) |
| KL divergence (T=1.0) | 0,07273 nats |
| KL divergence (T=0.7) | 0,10303 nats |
| Top-1 agreement | 92,51 % |
| SNR de `down_proj` (Hessiano) | 24,6–29,0 dB (media 25,39 dB) |
| SNR de la tabla PLE (NVFP4) | 21,21 dB media |
| Compresión vs. BF16 | 3,26x (113,68 GB → 34,88 GB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~35 GB para los pesos cuantizados más overhead de activaciones y caché KV; con contexto de 1M tokens el consumo de KV crece de forma significativa.
- GPU recomendadas: NVIDIA GB10 (128 GiB) para carga completa en dispositivo; A100 80 GB y H100 80 GB son viables con margen.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090; requeriría offload parcial o streaming de la tabla PLE desde SSD (`--ple-offload ssd`).
- Opciones de despliegue: el formato `TFP5`/`PWV5` es propietario y requiere el runtime del autor; no es compatible con llama.cpp, Ollama, vLLM ni TGI de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Formato |
|---|---|---|---|---|---|
| `doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw` | 35B totales / ~3B activos | 1M | 34,88 GB | Apache 2.0 | TFP5/PWV5 |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | 35B totales / ~3B activos | 1M | 46,92 GB | Apache 2.0 | NVFP4 |
| `Qwen/Qwen4-35B-A3B` (BF16) | 35B totales / ~3B activos | 1M | 113,68 GB | Apache 2.0 | safetensors BF16 |
| `doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw` | 35B totales / ~3B activos | 1M | 30,75 GB | Apache 2.0 | TFP5/PWV5 |

La variante de 4,00 bpw es un 25,7 % más pequeña que la NVFP4 de RadixArk y mantiene mayor fidelidad (Top-1 del 92,51 % frente a valores no publicados para NVFP4 en la información disponible).

## Limitaciones y advertencias

- El formato `TFP5`/`PWV5` no es estándar: requiere el runtime específico del autor y no funciona con las herramientas habituales de inferencia.
- El castellano no está entre los idiomas declarados (solo inglés, chino y código), por lo que el rendimiento en español no está garantizado.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una divergencia de KL de 0,07273 nats que puede amplificar errores en generaciones largas.
- La tabla PLE en NVFP4 (21,21 dB de SNR) es el componente con mayor pérdida relativa; consultas que dependan fuertemente de embeddings por capa pueden degradarse.
- El autor reporta ΔPPL negativo (mejor perplejidad que BF16) en varias variantes, lo que sugiere que las métricas de fidelidad no capturan todos los aspectos de calidad; conviene validar en la tarea concreta.
- Aunque la licencia es Apache 2.0, el uso comercial del formato propietario puede depender de los términos del runtime del autor.
- El contexto de 1M tokens exige gestión cuidadosa de memoria; sin cuantización de caché KV el consumo puede superar la VRAM disponible.
- No hay benchmarks de tareas downstream publicados, solo métricas de fidelidad de distribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 comparada: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante 3,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Variante 3,00 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante 2,67 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Variante 2,33 bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado: https://arxiv.org/abs/2611.22019
