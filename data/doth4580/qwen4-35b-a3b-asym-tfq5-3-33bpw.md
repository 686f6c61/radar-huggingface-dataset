# doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw

## Resumen

Qwen4-35B-A3B-Asym-TFQ5-3.33bpw es una cuantización asimétrica del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario doth4580. Se trata de un empaquetado de precisión reducida (3,33 bits por peso de media) que comprime los pesos originales en BF16 (113,68 GB) hasta 32,13 GB, un factor de compresión de 3,54x, manteniendo las matrices críticas no enrutadas en BF16 sin cuantizar. El modelo base es un transformer híbrido con mezcla de expertos (MoE) de arquitectura GDN + QSA, con 4-stream Hyper-Connection, embeddings por capa (PLE) de 128 dimensiones, vision ViT de 27 capas y Multi-Token Prediction (MTP) nativo.

La relevancia de esta ficha radica en que demuestra una técnica de cuantización basada en trellis con ventana de 16 estados, calibración Hessiana y asignación asimétrica de bits según la sensibilidad de cada matriz dentro de los bloques SwiGLU. Las matrices gate_proj reciben 3,00 bpw, mientras que up_proj y down_proj reciben 3,50 bpw, aprovechando que la compuerta SiLU atenúa las preactivaciones negativas. El resultado es un modelo que cabe en una única GPU de 128 GiB (GB10) o que puede ejecutarse con offload de la tabla PLE a SSD.

El modelo mantiene capacidades multimodales (image-text-to-text) y está pensado para razonamiento largo y generación de código, con licencia Apache 2.0 que permite uso comercial. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería de carga es "custom", lo que implica que requiere código específico del autor para su despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet (GDN) + 10 capas Sparse QSA full-attention, 4-stream Hyper-Connection, PLE de 128 dim, Vision ViT de 27 capas, MTP nativo |
| Parámetros totales | 3.325.242.003 (según safetensors del repo cuantizado); el modelo base se describe como "35B active-architecture" con 256 expertos top-8 |
| Parámetros activos | No disponible con precisión (el nombre "A3B" sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | 1M tokens (las capas QSA son full-attention con contexto de 1M) |
| Tipos de cuantización | Trellis asimétrica TFQ5/TFP5/PWV5 v5: gate_proj 3,00 bpw, up_proj 3,50 bpw, down_proj 3,50 bpw (media 3,333 bpw); PLE en NVFP4 4,50 bpw; subespacios no enrutados en BF16 |
| Idiomas soportados | en, zh, code |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (contenedor TFP5 v5 / PWV5 v5 para Tensor Cores), más `ple_ngram_nvfp4.bin` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de Gated DeltaNet (atención recurrente lineal) con 10 capas de Sparse QSA full-attention, lo que permite una ventana de contexto de 1M tokens con coste computacional reducido en la mayoría de capas. Los bloques MoE usan 256 expertos con enrutamiento top-8 y SwiGLU en tres matrices (gate_proj, up_proj, down_proj), más un experto compartido con compuerta. La arquitectura incluye 4-stream Hyper-Connection para mezclar residuales, una tabla de Per-Layer Embedding (PLE) de 128 dimensiones con 160.003.584 filas, un Vision ViT de 27 capas en BF16 y un trunk MTP denso.

La cuantización de doth4580 aplica codificación trellis con ventana de 16 estados (L=16) y asignación asimétrica de bits calibrada con información Hessiana (Hessian-LDLQ) y decodificación Viterbi. La calibración se realizó sobre un corpus de 384 secuencias de 1.024 tokens (393.216 tokens) en 4 dominios (prosa, código con tool calls, matemáticas con etiquetas think, y chat), y la evaluación se hizo en FP64 log-softmax sobre 64 secuencias de 1.024 tokens por dominio, con 0 solapamiento de 32-gramas con el corpus de calibración. Las 31.488 matrices de expertos cuantizadas fueron verificadas con hash XXH64. La tabla PLE se comprimió a NVFP4 con escalas de bloque de 16 y escala global FP32 por shard, logrando 21,21 dB de SNR medio.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo thinking mediante etiquetas think.
- Generación de código, incluido formato XML de tool calls (`<tool_call>`) verificado en el corpus de calibración.
- Razonamiento matemático (evaluado sobre GSM8K en el corpus de calibración).
- Capacidades multimodales image-text-to-text gracias al Vision ViT de 27 capas en BF16.
- Soporte de tool calling / function calling (formato XML nativo de Qwen4).
- Capacidades de agente y razonamiento multi-paso (MTP nativo para decodificación especulativa).
- Multilingüe: inglés, chino y código.
- Contexto largo de hasta 1M tokens mediante capas QSA full-attention.
- Decodificación especulativa nativa vía Multi-Token Prediction (MTP).

## Casos de uso

- Razonamiento largo y análisis de documentos extensos: la ventana de 1M tokens permite procesar libros técnicos, expedientes o bases de código completas en una sola pasada, con las capas GDN reduciendo el coste frente a atención completa.
- Generación de código en producción: el soporte nativo de tool calls en XML y el modo thinking permiten integrar el modelo en pipelines de CI/CD para revisión de parches, generación de tests y corrección automática de errores.
- Agentes autónomos multi-paso: el MTP nativo y el formato de function calling permiten construir bucles de agente con decodificación especulativa, reduciendo latencia en tareas de varias etapas.
- Asistencia multimodal sobre capturas y diagramas: el pipeline image-text-to-text y el ViT de 27 capas en BF16 permiten interpretar diagramas de arquitectura, capturas de error o documentación visual junto a texto.
- Despliegue en una única GPU de 128 GiB: el tamaño de 32,13 GB y la posibilidad de offload de la tabla PLE a SSD permiten servir el modelo en un GB10 sin clúster multi-GPU.
- Atención al cliente técnica multi-turno: el contexto de 1M tokens y el soporte de inglés y chino permiten gestionar conversaciones largas con historial extenso y documentación de referencia.
- Evaluación de fidelidad de cuantizaciones: el modelo sirve como referencia para estudiar el impacto de la asignación asimétrica de bits en modelos MoE SwiGLU, con métricas de PPL, KL y Top-1 Agreement publicadas.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente a BF16 gold, evaluadas en FP64 log-softmax sobre 65.472 predicciones next-token:

| Métrica | Asym-TFQ5 3.33bpw | BF16 gold |
|---|---|---|
| PPL (held-out, 248.320 vocab) | 6,2206 | 6,2611 (implícito, ΔPPL -0,0405) |
| KL(T=1.0) | 0,09584 nats | 0 (referencia) |
| KL(T=0.7) | 0,13530 nats | 0 (referencia) |
| Top-1 Agreement | 91,15% | 100% (referencia) |
| H_SNR down_proj (Stage-2) | 21,6–25,9 dB (media 22,38 dB) | no aplica |
| SNR tabla PLE (NVFP4) | 21,21 dB | no aplica |

Comparativa dentro de la escalera de cuantización del mismo autor:

| Repo | bpw (gate/up/down) | Tamaño | PPL | KL(T=1.0) | Top-1 |
|---|---|---|---|---|---|
| Asym-TFQ5-4.00bpw | 4,0/4,0/4,0 | 34,88 GB | 6,2198 | 0,07273 | 92,51% |
| Asym-TFQ5-3.33bpw (este) | 3,0/3,5/3,5 | 32,13 GB | 6,2206 | 0,09584 | 91,15% |
| Asym-TFQ5-3.00bpw | 2,5/3,0/3,5 | 30,75 GB | 6,1763 | 0,11060 | 90,28% |
| Asym-TFQ5-2.67bpw | 2,0/2,5/3,5 | 29,48 GB | 6,1134 | 0,14763 | 88,74% |
| Asym-TFQ5-2.33bpw | 2,0/2,0/3,0 | 28,17 GB | 6,1805 | 0,17015 | 87,80% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización en la información disponible.

## Requisitos de hardware

- VRAM estimada: 32,13 GB de pesos más overhead de activaciones y KV cache. Con contexto de 1M tokens, la KV cache de las 10 capas QSA puede ser considerable; se recomienda planificar al menos 48-64 GB para contexto largo.
- GPU recomendadas: NVIDIA GB10 (128 GiB) para ejecución completa en dispositivo; A100 80 GB, H100 80 GB o H200 para despliegue en servidor; el formato TFP5/PWV5 v5 está diseñado para Tensor Cores Blackwell (GB10).
- Cabe en consumer GPU: no de forma completa en RTX 4090 (24 GB); requeriría offload parcial o cuantización adicional. En GB10 sí cabe con la tabla PLE en dispositivo.
- Opciones de despliegue: la librería es "custom", por lo que no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin adaptación. El autor menciona offload de PLE a SSD mediante `--ple-offload ssd`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Asym-TFQ5-3.33bpw (este) | 3,33B (safetensors del repo) | 1M | 32,13 GB | Apache 2.0 | Hugging Face, librería custom |
| RadixArk/Qwen4-35B-A3B-NVFP4 | mismo base | 1M | 46,92 GB | no disponible | Hugging Face |
| Qwen4-35B-A3B-Asym-TFQ5-4.00bpw | mismo base | 1M | 34,88 GB | Apache 2.0 | Hugging Face, librería custom |
| Qwen4-35B-A3B (BF16 original) | 35B (nombre) | 1M | 113,68 GB | no disponible | Hugging Face |

El formato NVFP4 de RadixArk ocupa un 46% más de disco que esta cuantización, mientras que la variante 4.00bpw del mismo autor ofrece mejor fidelidad (PPL 6,2198, Top-1 92,51%) a cambio de 2,75 GB adicionales.

## Limitaciones y advertencias

- Librería "custom": requiere código específico del autor para cargar los pesos en formato TFP5/PWV5 v5; no es compatible con runtimes estándar como vLLM o llama.cpp sin adaptación.
- Formato orientado a Tensor Cores Blackwell (GB10): el rendimiento puede degradarse en GPUs no Blackwell.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier LLM; la cuantización introduce una degradación medible (KL 0,09584 nats, Top-1 91,15%) que puede amplificar errores en tareas sensibles.
- Idiomas limitados a inglés, chino y código; el rendimiento en castellano no está evaluado.
- Contexto de 1M tokens: aunque soportado, la KV cache a esa longitud puede exceder la VRAM disponible en GPUs de 80 GB.
- La tabla PLE en NVFP4 (4,50 bpw) introduce una pérdida adicional de fidelidad (SNR 21,21 dB) respecto a los pesos BF16.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación comunitaria independiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.33bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-4.00bpw
- Variante 3.00bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-3.00bpw
- Variante 2.67bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.67bpw
- Variante 2.33bpw: https://huggingface.co/doth4580/Qwen4-35B-A3B-Asym-TFQ5-2.33bpw
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper adicional citado: https://arxiv.org/abs/2611.22019
