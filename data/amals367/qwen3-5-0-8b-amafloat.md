# AmaLS367/Qwen3.5-0.8B-AmaFloat

## Resumen

AmaFloat es un formato de compresion sin perdidas para pesos BF16 aplicado al modelo Qwen3.5-0.8B, desarrollado por el usuario AmaLS367. No se trata de un fine-tuning ni de una cuantizacion: cada peso BF16 conserva exactamente sus bits originales, pero se almacena en menos bytes mediante codificacion Huffman canonica del byte alto (signo, exponente y bit superior de mantisa) y almacenamiento en crudo del byte bajo. La decodificacion se realiza en registros dentro del kernel GEMV, con el mismo orden de evaluacion FMA que el kernel BF16 estandar.

El modelo base es Qwen3.5-0.8B, un transformer de 0.8 mil millones de parametros de la familia Qwen3.5 de Alibaba, con licencia Apache 2.0. AmaFloat reduce el peso en disco de 1.747 GB a 1.177 GB (67.4% del tamano BF16) y, segun el autor, reduce el uso de VRAM en 512 MiB durante la inferencia con mistral.rs, lo que permite ampliar la ventana de contexto efectiva entre 2.2 y 2.6 veces en GPUs con poca memoria.

La relevancia actual radica en que ofrece una via para ejecutar modelos de 0.8B en GPUs de consumo con 4 GB de VRAM (como la RTX 3050 Laptop) manteniendo salidas bit-exactas respecto al modelo original, con una mejora de velocidad de decodificacion del 6.8% en mistral.rs y hasta 120 tok/s en un megakernel persistente. El repositorio tiene 119 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, con DeltaNet segun la model card) |
| Parametros totales | 0.8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor reporta 9,056-10,784 tokens de presupuesto de KV-cache en RTX 3050 4 GB, no el contexto nativo del modelo) |
| Tipos de cuantizacion | No es cuantizacion; compresion sin perdidas BF16 (formato `.amaf`, block size 4096) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor propietario AmaFloat); no incluye `.safetensors` original |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-0.8B, un transformer de la familia Qwen3.5. La model card menciona estados DeltaNet (lecturas y escrituras de ~36 MB de f32 por token), lo que sugiere una arquitectura hibrida con componentes de atencion lineal o state space. No se proporcionan detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO para el modelo base.

La innovacion tecnica de AmaFloat es el esquema de compresion: un valor BF16 se descompone en byte alto (signo, exponente y bit superior de mantisa, con ~2.6 bits de entropia en redes entrenadas) y byte bajo (cola de mantisa, casi uniforme). El byte alto se codifica con Huffman canonico limitado en longitud (codigos de hasta 8 bits, LUT de 256 entradas en memoria compartida) y el byte bajo se almacena en crudo. En GPU, el layout se construye en tiempo de carga con grupos de 4 filas y cuatro flujos de bits independientes por lane. El comando `amafloat verify` decodifica los 488 tensores y verifica el roundtrip SHA-256. No hay datos de calibracion, error de cuantizacion ni cambio de perplejidad.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation).
- Razonamiento y codigo heredados del modelo base Qwen3.5-0.8B (no se detallan capacidades especificas en la model card).
- Salidas bit-exactas respecto al modelo BF16 original: mismos logits y mismo texto greedy en 400 tokens.
- Decodificacion acelerada en GPU mediante kernel GEMV con decodificacion Huffman en registros.
- Soporte de CUDA Graphs y del motor `mistral.rs` con `--isq amaf`.
- Megakernel persistente standalone (`amafloat-run`) con modo `--hz` para pesos comprimidos.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Inferencia en GPUs de consumo con 4 GB de VRAM: el modelo ocupa 1,519 MiB en lugar de 2,031 MiB, dejando 2,171 MiB libres para KV-cache, lo que permite ejecutar Qwen3.5-0.8B en portatiles con RTX 3050 o equivalentes.
- Ampliacion de contexto en hardware limitado: el presupuesto de KV-cache pasa de 4,096 a 9,056-10,784 tokens, util para conversaciones multi-turno o documentos de hasta ~10k tokens en GPUs de 4 GB.
- Servicio de generacion de texto de baja latencia: con 106.8 tok/s en mistral.rs y hasta 120 tok/s en el megakernel `--hz`, adecuado para asistentes conversacionales en tiempo real en hardware modesto.
- Despliegue con requisitos de fidelidad estricta: al ser bit-exacto, sirve para reproducir exactamente las salidas del modelo BF16 en entornos de evaluacion o auditoria sin degradacion por cuantizacion.
- Prototipado de pipelines de inferencia en Rust: la libreria `amafloat` y el binario `amafloat-run` permiten integrar el formato en aplicaciones Rust con CUDA sm_86+.
- Investigacion sobre compresion de pesos: el esquema Huffman canonico sobre byte alto y byte bajo en crudo es un caso de estudio reproducible para tecnicas de compresion sin perdidas en modelos transformer.
- Evaluacion comparativa de motores de inferencia: los benchmarks del autor (candle, per-op CUDA, megakernel, AmaFloat) permiten medir el impacto de la compresion en decode y prefill.

## Benchmarks y rendimiento

Datos reportados por el autor en NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de pico medido, limite de 40 W):

| Metrica | BF16 puro | AmaFloat | Delta |
|---|---|---|---|
| Tamano en disco | 1.747 GB | 1.177 GB | 67.4% (bit-identico, 488 tensores) |
| VRAM al arranque (mistral.rs) | 2,031 MiB | 1,519 MiB | -512 MiB |
| VRAM libre tras arranque | 1,751 MiB | 2,171 MiB | +420 MiB |
| Presupuesto KV-cache | 48 MiB (4,096 tok) | 107-127 MiB (9,056-10,784 tok) | x2.2-2.6 |
| Decode (128 tok, d4, 3 iter) | 100.0 ± 0.1 T/s | 106.8 ± 0.1 T/s | +6.8% |
| Prefill/TTFT (64 tok) | 21.07 ms | 39.84 ms | +18.77 ms |
| Prefill/TTFT (256 tok) | 58.53 ms | 76.94 ms | +18.41 ms |

Rendimiento del megakernel persistente standalone:

| Motor | tok/s | ms/token | % del roofline BF16 |
|---|---|---|---|
| candle reference | 58.6 | 17.1 | 51% |
| per-op CUDA + CUDA graph | 94 | 10.6 | 82% |
| persistent megakernel | ~102.5 | ~9.75 | 90% |
| megakernel con `--hz` | ~120 | ~8.3 | por encima del roofline BF16 |

Perplejidad en WikiText-2 (2048 tokens): 9.52 con megakernel, 9.52 con `--hz`, 9.52 per-op, 9.48 con candle. El modo `--hz` reporta +17% de decode (102.7 vs 120.3 tok/s) y reduce VRAM de 1,638 a 1,222 MiB con logits y texto greedy bit-identicos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,519 MiB al arranque con mistral.rs (`--isq amaf`), frente a 2,031 MiB en BF16; 1,222 MiB con el megakernel `--hz`.
- GPU recomendadas: RTX 3050 Laptop 4 GB (probada por el autor); cualquier GPU NVIDIA con CUDA sm_86 o superior.
- Cabe en GPU de consumo: si, en GPUs con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: `mistral.rs` con `--dtype bf16 --isq amaf`, megakernel standalone `amafloat-run` (con flag `--hz`), libreria Rust `amafloat`. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 106.8 tok/s en mistral.rs (RTX 3050 Laptop); hasta ~120 tok/s con megakernel `--hz`; TTFT de 39.84 ms (64 tok) y 76.94 ms (256 tok) en mistral.rs.
- Almacenamiento: 1.2 GB de repo; pesos en 1.177 GB (`.amaf`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/peso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-AmaFloat | 0.8B | no disponible | `.amaf` 1.177 GB (BF16 bit-exacto) | Apache 2.0 | Hugging Face (119 descargas) |
| Qwen3.5-0.8B (base) | 0.8B | no disponible | `.safetensors` 1.747 GB BF16 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-0.6B | 0.6B | 32,768 tok (segun familia Qwen3) | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa con alternativas cuantizadas (GGUF Q4, AWQ, GPTQ) no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es el tamano (67.4%) y la VRAM (-512 MiB) manteniendo bit-exactitud, a costa de requerir la libreria `amafloat` y un motor compatible.

## Limitaciones y advertencias

- El formato `.amaf` es propietario y requiere la libreria `amafloat` (Rust, CUDA sm_86+); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El prefill es temporalmente mas lento (+18.77 ms en 64 tok, +18.41 ms en 256 tok) porque `M > 1` descomprime a BF16 para cuBLAS; solo el decode se acelera.
- El repositorio no incluye el `.safetensors` original; es necesario reconstruirlo con la herramienta del autor para usar otros motores.
- Solo soporta ingles segun la model card; no se detallan capacidades multilingues.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion.
- Licencia Apache 2.0 permite uso comercial, pero el formato y la libreria `amafloat` tienen su propia licencia (no especificada en la informacion disponible).
- Requiere GPU NVIDIA con CUDA sm_86 o superior; no hay soporte CPU ni ROCm documentado.
- El modelo base Qwen3.5-0.8B tiene 0.8B parametros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores.
- Los datos de rendimiento provienen de una unica GPU (RTX 3050 Laptop 4 GB, 40 W) y pueden no generalizarse a otros hardware.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-0.8B-AmaFloat
- Repositorio GitHub: https://github.com/AmaLS367/AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
