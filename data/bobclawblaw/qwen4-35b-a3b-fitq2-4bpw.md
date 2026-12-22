# BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw

## Resumen

Qwen4-35B-A3B-FITQ2-4bpw es una cuantización de 4 bits por peso (4,00 bpw efectivos) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario BobClawblaw. El checkpoint emplea el formato propietario FITQ 2.0 (`2.0-dev`, código `fq4`) y está diseñado específicamente para su servicio nativo con TensorFold sobre Apple Silicon Metal (macOS arm64). Solo se cuantizan las matrices de los 256 expertos enrutados (20.480 tensores `gate_up_proj` y `down_proj`); el resto del backbone permanece en BF16 sin modificar.

El modelo base es un MoE híbrido de 40 capas que combina 30 capas Gated DeltaNet con 10 capas Qwen Sparse Attention, 256 expertos enrutados con top-8 activos, un experto compartido, hyper-connections, cabeza MTP en BF16 y una torre de visión Qwen-VL de 27 capas. El checkpoint ocupa 61,03 GiB en disco (17 shards safetensors) y mantiene 19,45 GiB de pesos residentes en GPU en modo texto.

Su relevancia radica en que demuestra una cuantización de expertos MoE con pérdida mínima (KL media de 0,03242 frente a la referencia BF16) y un prefill de 345,29 tok/s en Apple M5 Ultra, superando a la alternativa EXL3 4bpw en velocidad de prefill y precisión top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), 256 expertos enrutados (top-8), experto compartido, hyper-connections, cabeza MTP BF16, torre de visión Qwen-VL de 27 capas, Per-Layer Embeddings (PLE) |
| Parametros totales | 28.670.181.915 (~28,67 mil millones, según metadatos del Hub) |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados; el conteo exacto de activos no se detalla) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 `fq4` (4,00 bpw efectivos) sobre expertos enrutados; backbone, atención, GDN, experto compartido, embeddings, `lm_head`, normas, routers, MTP, torre de visión y PLE en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (17 shards + manifiesto, formato contenedor FITQ versión 2, snapshot `2.0-dev`, `a8_block_size = 128`) |

## Arquitectura y entrenamiento

El modelo base combina 30 capas Gated DeltaNet con 10 capas Qwen Sparse Attention, un diseño híbrido que alterna mecanismos de estado recurrente con atención dispersa. La capa MoE cuenta con 256 expertos enrutados con top-8 activos más un experto compartido, y el modelo incorpora hyper-connections, una cabeza MTP en BF16 y Per-Layer Embeddings (PLE) en BF16 mapeados directamente desde el host.

La cuantización se aplica exclusivamente a los 20.480 tensores de expertos enrutados (`gate_up_proj` y `down_proj`) mediante FITQ 2.0 `fq4`, con búsqueda LDLQ nativa en GPU Metal (`keep = 256`) sobre Hessians BF16 de SDPA causal en streaming, usando 64 x 512 = 32.768 tokens de calibración multidominio con reducción Empirical Bayes. El formato emplea una retícula de 16 códigos (`fq1` a `fq8`), baldosas de 16x16 rotadas con Hadamard, escalas de fila en FP32 y `a8_block_size = 128`. La SQNR media por capa es de 22,68 dB en `down_proj` y 22,19 dB en `gate_up_proj`. No se especifican datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto conversacional y multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante la torre de visión Qwen-VL de 27 capas, cargada al activar `--vision`.
- Razonamiento y matemáticas: la evaluación en `gsm8k_1024` muestra una perplejidad de 1,3319 frente a 1,3422 en BF16.
- Generación de código: la evaluación en `code_1024` muestra una perplejidad de 2,3822 frente a 2,3864 en BF16.
- Servicio mediante API compatible con OpenAI a través de `tensorfold-native serve`.
- Ejecución reproducible bit a bit en modo concurrente y serial (verificado en 20/20 y 4/4 comparaciones).
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de inferencia multimodal en Apple Silicon: el checkpoint está optimizado para TensorFold sobre Metal y permite desplegar un modelo MoE de ~28,67 mil millones de parámetros con 19,45 GiB de pesos residentes en GPU en un Apple M5 Ultra, sirviendo una API compatible con OpenAI.
- Asistentes conversacionales con entrada de imagen: al activar `--vision`, la torre Qwen-VL de 27 capas (0,83 GiB en BF16) habilita diálogo image-text-to-text, adecuado para prototipos de asistencia visual en escritorio.
- Evaluación de calidad de cuantización en investigación: el checkpoint publica métricas KL, top-1, top-5 y dPPL frente a una referencia BF16 y a EXL3 4bpw, lo que lo convierte en un caso de estudio reproducible para comparar métodos de cuantización de expertos MoE.
- Generación de código en local: la perplejidad en `code_1024` es ligeramente inferior a la de BF16 (2,3822 frente a 2,3864), lo que respalda su uso en tareas de autocompletado y generación de código en entornos sin GPU NVIDIA.
- Razonamiento matemático en local: el rendimiento en `gsm8k_1024` (PPL 1,3319, top-1 98,54%) lo hace apto para resolución de problemas aritméticos en escritorio.
- Despliegue en CI/CD o entornos de integración continua sobre macOS arm64: la verificación de exactitud bit a bit entre ejecuciones concurrentes y seriales permite usar el modelo en pipelines de pruebas deterministas.
- Investigación sobre formatos de cuantización: el checkpoint incluye metadatos de integridad del contenedor (histograma de códigos, firmas SHA-256) útiles para validar implementaciones de kernels Metal (los 6 kernels FITQ 2.0 pasan comprobaciones de 0-ULP frente a un oráculo en host).

## Benchmarks y rendimiento

Evaluación retenida en Apple M5 Ultra frente a referencia BF16 con SDPA causal en streaming, en cuatro conjuntos (`multi_2048`, `wiki_2048`, `code_1024`, `gsm8k_1024`):

| Modelo | Pesos GPU | Prefill | Decode | KL media | Top-1 medio | Top-5 medio | dPPL medio |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Reference | - | - | - | 0,00000 | 100,00% | 100,00% | 0,0000 |
| EXL3 4bpw (`v4b`) | 19,59 GiB | 209,98 tok/s | 30,63 tok/s | 0,03094 | 94,91% | 99,79% | -0,0165 |
| FITQ 2.0 4,0 bpw (este repo) | 19,45 GiB | 345,29 tok/s | 28,78 tok/s | 0,03242 | 95,21% | 99,77% | -0,0095 |
| FITQ 2.0 3,0 bpw mixed | 13,48 GiB | 24,85 tok/s | 1,62 tok/s | 0,06385 | 92,96% | 99,66% | +0,0241 |

Desglose por benchmark de FITQ 2.0 4,0 bpw:

| Benchmark | PPL BF16 | PPL FITQ 2.0 | dPPL | Forward KL | Reverse KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `multi_2048` | 5,6071 | 5,5831 | -0,0240 | 0,04305 | 0,04411 | 93,16% | 99,90% |
| `wiki_2048` | 5,6464 | 5,6467 | +0,0003 | 0,04957 | 0,05178 | 92,58% | 99,37% |
| `code_1024` | 2,3864 | 2,3822 | -0,0041 | 0,01921 | 0,02053 | 96,58% | 99,80% |
| `gsm8k_1024` | 1,3422 | 1,3319 | -0,0103 | 0,01784 | 0,01672 | 98,54% | 100,00% |

## Requisitos de hardware

- Pesos residentes en GPU en modo texto: 19,45 GiB (medido en Apple M5 Ultra con `tf-qwen4-eval`).
- Tamaño en disco: 61,03 GiB (17 shards safetensors, 65.527.209.513 bytes), de los cuales 38,15 GiB corresponden a las tablas PLE en BF16 mapeadas desde el host.
- Desglose de memoria: expertos 15,13 GiB, núcleo BF16 3,56 GiB, embeddings y MTP 3,30 GiB, torre de visión 0,83 GiB (solo al activar `--vision`), PLE 38,15 GiB.
- GPU recomendadas: Apple Silicon con Metal (macOS arm64); el autor lo ejecuta en Apple M5 Ultra. No se indican requisitos para GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no disponible; el formato FITQ 2.0 y los kernels están orientados a Metal.
- Opciones de despliegue: `tensorfold-native serve` (API compatible con OpenAI) desde la rama `feat/fitq2-full-stack` de cantkow/TensorFold, compilada con Zig (`zig build -Doptimize=ReleaseFast native-runtime`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 345,29 tok/s y decode de 28,78 tok/s en Apple M5 Ultra (evaluación retenida). La verificación de servicio concurrente muestra 20/20 ejecuciones bit-idénticas con `--tokens 64 --reps 2 --temperatures 0`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-4bpw (este repo) | 28,67 mil millones | No disponible | 0,03242 | Apache 2.0 | Hugging Face (BobClawblaw) |
| Qwen4-35B-A3B-EXL3-4bpw-v2 | No disponible | No disponible | 0,03094 | No disponible | Hugging Face (BobClawblaw) |
| Qwen4-35B-A3B-FITQ2-3bpw-mixed | No disponible | No disponible | 0,06385 | No disponible | Hugging Face (BobClawblaw) |
| Qwen/Qwen4-35B-A3B (BF16) | 28,67 mil millones | No disponible | 0,00000 (referencia) | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,03242 y top-1 medio de 95,21% frente al 100% de la referencia BF16.
- El checkpoint está diseñado para TensorFold sobre Apple Silicon Metal; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni GPUs NVIDIA, pese a que la rama `pr/fitq2-3-cuda` sugiere trabajo en curso.
- El formato FITQ 2.0 (`2.0-dev`) es propietario y experimental; requiere la rama `feat/fitq2-full-stack` del repositorio cantkow/TensorFold.
- El tamaño en disco de 61,03 GiB es elevado para un modelo de 4 bpw debido a las tablas PLE en BF16 (38,15 GiB), lo que limita su despliegue en equipos con poco almacenamiento.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar el rendimiento multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación específicas del checkpoint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por terceros.
- La licencia Apache 2.0 se hereda del modelo base; no se especifican restricciones adicionales del cuantizador.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint hermano (3bpw mixed): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-FITQ2-3bpw-mixed
- Checkpoint hermano (EXL3 4bpw v2): https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-EXL3-4bpw-v2
- Repositorio TensorFold: https://github.com/cantkow/TensorFold
- Rama full stack de TensorFold: https://github.com/cantkow/TensorFold/tree/feat/fitq2-full-stack
