# MIThridate/Qwen4-35B-A3B-SAMI-AsymQ

## Resumen

Qwen4-35B-A3B-SAMI-AsymQ es una cuantización GGUF experimental del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MIThridate (Valentin Spiridon, TSV Consulting SRL, Timișoara, Rumanía). El modelo base es un transformer híbrido MoE que combina un backbone de 40 capas con Gated DeltaNet y Qwen Sparse Attention, una tabla de búsqueda de n-gramas Engram PLE de 20,5B parámetros, una cabeza de predicción multi-token (MTP) de 858,6M y un codificador de visión SigLIP, con un total de 56,82B parámetros repartidos entre submódulos.

La aportación de esta release es una cuantización asimétrica mixta (`AsymQ-Prod`, 4,6405 BPW, 18,93 GiB) diseñada para ejecutarse en una única GPU de 24 GB (RTX 4090) manteniendo la tabla Engram PLE en RAM del host mediante `mlock` y la codificación de visión con cero VRAM. El autor reporta métricas de perplexidad equivalentes al baseline vanilla (6,6446 frente a 6,6437 en WikiText-2) con un ahorro de 1.004 MiB de VRAM y una reducción del 54,9% en divergencia KL máxima frente a BF16.

Es relevante ahora porque demuestra una técnica de despliegue de modelos MoE híbridos de gran tamaño en hardware de consumo, con soporte para visión, tool calling y razonamiento, aunque su naturaleza exploratoria y la falta de validación independiente exigen cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: Gated DeltaNet + Qwen Sparse Attention (40 capas), Engram PLE, MTP draft head, SigLIP vision encoder |
| Parametros totales | 56,82B (35B backbone + 20,5B Engram PLE + 858,6M MTP + SigLIP); metadatos Hub: 35.037.607.040 |
| Parametros activos | No disponible (etiqueta A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 16.384 tokens en el ejemplo de lanzamiento (`-c 16384`); maximo nativo no disponible |
| Tipos de cuantizacion | GGUF AsymQ `IQ4_XS` (4,6405 BPW); tensores criticos en BF16 (213 tensores); companion modules en Q8_0 y BF16 |
| Idiomas soportados | ro, en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13004 o superior) |

## Arquitectura y entrenamiento

El backbone de Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que alterna Gated DeltaNet (atención recurrente lineal) con Qwen Sparse Attention, dentro de un diseño MoE. A esto se añaden tres submódulos: una tabla Engram PLE de 20,5B parámetros para memoria condicional basada en n-gramas, una cabeza MTP de 858,6M parámetros para decodificación especulativa y un codificador de visión SigLIP. La release SAMI-AsymQ aplica una cuantización asimétrica mixta con refinamiento isométrico (adaptación acotada por norma de Frobenius del 0,107%) y fija en BF16 213 tensores críticos (80/80 proyecciones Multi-Stream Hyper-Connection, `ple_conv1d`, `ssm_beta_alpha`, `indexer.{k,q}_proj`) para evitar violaciones de precisión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta release es el esquema de colocación modular: el backbone (18,93 GiB) y la cabeza MTP (1,87 GiB) residen en GPU, mientras la tabla Engram PLE (20,27 GiB) y el proyector de visión (861 MiB) permanecen en RAM del host sin consumo de VRAM. El autor reporta una reducción del 54,9% en divergencia KL máxima frente a BF16 puro.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (etiquetas think en el modelo base, según los tags de reasoning).
- Generación y comprensión de código; el autor reporta 100% en HumanEval.
- Capacidades matemáticas (hasta 152,77 tok/s en tareas de Math según el autor).
- Visión: pipeline image-text-to-text con codificador SigLIP, ejecutable con `--no-mmproj-offload`.
- Tool calling y function calling (tag `tool-calling`).
- Soporte de agentes y razonamiento multi-paso.
- Multilingüe en rumano, inglés, francés y chino; el autor destaca pureza en rumano (5/5 sin fuga CJK en tres regímenes de muestreo).
- Decodificación especulativa mediante cabeza MTP (`--spec-type draft-mtp`).
- Memoria condicional Engram PLE para recuperación de n-gramas.

## Casos de uso

- Atención al cliente multilingüe en rumano, inglés, francés y chino: el modelo gestiona conversaciones multi-turno con 16K tokens de contexto y tool calling para consultar sistemas internos, adecuado por su soporte declarado de cuatro idiomas y pureza en rumano.
- Generación de código en pipelines de CI/CD: con 100% en HumanEval reportado y soporte de function calling, puede integrarse como asistente de revisión o generación de parches en entornos con GPU única de 24 GB.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o formularios usando el codificador SigLIP con cero VRAM adicional.
- Evaluación de seguridad y ciberseguridad: el autor reporta 95% en CyberMetric-500 y 92% en CyberSecEval Prompt Injection, lo que lo hace candidato para pruebas de robustez en entornos de SecOps.
- Despliegue en estación de trabajo con RTX 4090: con 131,85 tok/s interactivos y 270-287 tok/s agregados con `-np 8`, es viable para prototipado y benchmarking de hardware.
- Investigación en cuantización y arquitecturas híbridas: la release incluye metodología publicada en GitHub, útil para estudiar DeltaNet, Engram y cuantización asimétrica.
- Asistente de razonamiento con decodificación especulativa: la cabeza MTP acelera la generación en tareas de matemáticas y lógica en entornos de un solo usuario.

## Benchmarks y rendimiento

| Benchmark | SAMI-AsymQ | Vanilla (según autor) | Delta |
|---|---|---|---|
| WikiText-2 perplexity | 6,6446 | 6,6437 | +0,0009 |
| WT16 Max KLD vs BF16 | 4,1805 | 9,2651 | -54,9% |
| HumanEval | 100% | 93,33% | +6,67% |
| CyberMetric-500 | 95% | 90% | +5% |
| CyberSecEval Prompt Injection | 92% | 84% | +8% |
| MMLU-Pro (600 items) | 60% | 66% | -6% |
| ARC-Challenge (600 items) | 96% | 98% | -2% |
| Pureza en rumano | 5/5 (0 fuga CJK) | no disponible | no disponible |
| Seguridad (benignos/harmful) | 0/24 falsos rechazos, 8/8 bloqueos | no disponible | no disponible |

Rendimiento de inferencia reportado por el autor: 131,85 tok/s interactivo (`-np 1`, MTP d=1) y 270,6-287,6 tok/s agregado (`-np 8`) en RTX 4090 con 24 GB. Estos datos proceden exclusivamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: 21.356-22.464 MiB en RTX 4090 con KV cache, incluyendo backbone (18,93 GiB) y MTP (1,87 GiB); la tabla Engram PLE (20,27 GiB) y el proyector de visión (861 MiB) residen en RAM del host.
- RAM del host requerida: al menos ~21 GiB adicionales para Engram PLE y visión con `mlock`.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) como objetivo principal; GPUs con 24 GB o más (A5000, L4, A100, H100) también son compatibles.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB); no cabe en GPUs de 16 GB o menos con este esquema.
- Opciones de despliegue: llama.cpp b13004 o superior con soporte de `qwen4_moe`, `--ple`, `--spec-type draft-mtp` y `--no-mmproj-offload`; llama-server; endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: 131,85 tok/s interactivo y 270,6-287,6 tok/s agregado con `-np 8`, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAMI-AsymQ | 56,82B totales (35B backbone) | 16K en ejemplo | Apache 2.0 | GGUF en HF | Cuantizacion experimental, autor independiente |
| Qwen/Qwen4-35B-A3B (base) | 56,82B totales | no disponible | Apache 2.0 | HF oficial | Baseline vanilla; AsymQ reporta menor VRAM y KLD |
| Qwen4-35B-A3B-GGUF (unsloth) | 56,82B totales | no disponible | Apache 2.0 | GGUF en HF | Mirror de companion modules sin modificar |
| Otros MoE de ~30-40B activos | no disponible | no disponible | variable | variable | No se dispone de datos comparables en la informacion |

La comparativa se limita a variantes del mismo modelo base; no hay datos de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Release experimental y exploratoria: el propio autor la califica como investigación de sistemas, no como modelo listo para producción.
- Regresiones documentadas: MMLU-Pro baja de 66% a 60% y ARC-Challenge de 98% a 96% frente al vanilla en ablaciones de 600 items.
- Riesgo de deriva recurrente en DeltaNet con contextos ultra-largos, señalado por el autor.
- Posibles anomalías de enrutamiento MoE y casos límite de cuantización; el autor solicita reportes reproducibles.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a ro, en, fr y zh; rendimiento en castellano no documentado.
- La metodología, scripts de refinamiento y datasets de calibración son propietarios de TSV Consulting SRL; la reproducibilidad completa no está garantizada.
- Requiere una versión muy concreta de llama.cpp (b13004 o superior) y configuración específica de flags; no funciona con runtimes estándar sin esos parches.
- Licencia Apache 2.0 permite uso comercial, pero el autor la restringe a fines de investigación y benchmarking de hardware.
- Métricas de rendimiento y benchmarks proceden únicamente del autor y no han sido verificados de forma independiente.
- El modelo base Qwen4-35B-A3B no está documentado en la información disponible; sus capacidades reales pueden diferir de las declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/MIThridate/Qwen4-35B-A3B-SAMI-AsymQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub del autor: https://github.com/MIThriade/sami-qwen4
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Mirror de companion modules (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- TSV Consulting SRL: https://tsvconsulting.online/
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
