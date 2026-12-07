# AmaLS367/Qwen3.5-0.8B-AmaFloat

## Resumen

Qwen3.5-0.8B-AmaFloat es un reempaquetado del checkpoint Qwen/Qwen3.5-0.8B en el contenedor `.amaf`, un codec de compresion sin perdida para pesos BF16 desarrollado por AmaLS367. No es un fine-tune ni una cuantizacion: cada peso conserva sus bits originales y el runtime los decodifica al vuelo dentro del kernel GEMV, en registros, sin aproximacion alguna. El resultado es un checkpoint un 33 % mas pequeno en disco y en VRAM, con salidas bit-identicas al modelo base.

El modelo subyacente es Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros desarrollado por el equipo Qwen de Alibaba. AmaFloat no modifica la arquitectura ni el entrenamiento; solo cambia el formato de almacenamiento de los pesos y el runtime de inferencia. La relevancia practica esta en que reduce el consumo de memoria de un modelo pequeno hasta el punto de liberar VRAM suficiente para duplicar el presupuesto de KV-cache en GPUs de gama baja.

La ficha se centra en el artefacto empaquetado (el contenedor `.amaf` y su runtime), ya que las capacidades cognitivas son las del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 7 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, modelo base) |
| Parametros totales | 0,8 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en el megakernel standalone; KV-cache autoajustada a 9.056-10.784 tokens en mistral.rs |
| Tipos de cuantizacion | BF16 sin perdida en contenedor `.amaf` (no es cuantizacion); compatible con `--isq amaf` en mistral.rs |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 (codigo y pesos heredados del modelo base) |
| Formato de pesos | `.amaf` (contenedor propietario, block size 4096); reconstruible a `.safetensors` byte a byte |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 0,8 mil millones de parametros. AmaFloat no altera ni la arquitectura ni el proceso de entrenamiento: no hay RLHF, DPO ni datos adicionales. La innovacion es puramente de representacion y runtime. Un valor BF16 se descompone en un byte alto (signo, exponente y bit superior de mantisa, con unos 2,6 bits de entropia por la distribucion sesgada de las redes entrenadas) y un byte bajo (cola de mantisa, casi uniforme). AmaFloat codifica el byte alto con un codigo canonico de Huffman con longitud limitada y almacena el byte bajo en crudo.

El decodificador de GPU reproduce exactamente el mismo orden de evaluacion FMA que el kernel BF16 estandar, de modo que logits y texto greedy son bit-identicos, no solo aproximados. La verificacion SHA-256 confirma que los 488 tensores decodifican byte a byte al checkpoint original. El runtime incluye un megakernel persistente que alcanza unos 102,5 tok/s (90 % del roofline de memoria BF16) y, con pesos comprimidos (`--hz`), unos 120 tok/s, por encima del roofline BF16, con perplejidad identica (9,52 en WikiText-2 a 2048 tokens).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-0.8B.
- Inferencia bit-identica al modelo base: misma distribucion de logits y mismo texto greedy.
- Ejecucion con pesos comprimidos en VRAM mediante megakernel persistente (`--hz`).
- Integracion en mistral.rs mediante `--dtype bf16 --isq amaf` con CUDA Graphs.
- Reconstruccion byte a byte del checkpoint original con `amafloat decompress`.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).

## Casos de uso

- Inferencia en GPUs de gama baja con 4 GB de VRAM: el contenedor reduce la ocupacion de 2031 MiB a 1519 MiB en una RTX 3050 Laptop, liberando 420 MiB adicionales para KV-cache.
- Ampliacion de contexto en produccion: el presupuesto automatico de KV-cache pasa de 48 MiB (4.096 tokens) a 107-127 MiB (9.056-10.784 tokens), multiplicando por 2,2-2,6 la ventana efectiva sin cambiar de GPU.
- Despliegue de chat conversacional en dispositivos con memoria limitada: el modo `--chat` del runtime permite conversaciones multi-turno con pesos comprimidos en VRAM.
- Servicio de generacion de texto con latencia de decodificacion critica: el decode es un 6,8 % mas rapido que BF16 puro en mistral.rs (106,8 vs 100,0 tok/s) porque el trafico de memoria se reduce.
- Archivado y distribucion de checkpoints: el contenedor `.amaf` reduce el tamano en disco de 1,747 GB a 1,177 GB con roundtrip SHA-256 verificado, util para almacenar o transferir pesos sin perdida.
- Investigacion en codecs de pesos y runtimes CUDA: el repositorio incluye benchmarks reproducibles de compresion, megakernel y perplejidad que sirven como referencia para estudiar decodificacion en registros y roofline de memoria.
- Reconstruccion de checkpoints para pipelines existentes: `amafloat decompress` regenera el `.safetensors` original para usarlo en herramientas que no leen `.amaf`.

## Benchmarks y rendimiento

Compresion (`.safetensors` → `.amaf`):

| BF16 size | `.amaf` size | Ratio | Roundtrip |
|---|---|---|---|
| 1,747 GB | 1,177 GB | 67,4 % | Bit-identico (SHA-256), 488 tensores |

En mistral.rs (`--dtype bf16 --isq amaf`, sin flash-attn, CUDA Graphs activos), RTX 3050 Laptop (4 GB, sm_86, ~172 GB/s, 40 W):

| Metrica | BF16 puro | AmaFloat | Delta |
|---|---|---|---|
| VRAM en arranque | 2031 MiB | 1519 MiB | -512 MiB |
| VRAM libre tras arranque | 1751 MiB | 2171 MiB | +420 MiB |
| Presupuesto KV-cache | 48 MiB (4.096 tok) | 107-127 MiB (9.056-10.784 tok) | x2,2-2,6 |
| Decode (128 tok @ d4, 3 iter) | 100,0 ± 0,1 T/s | 106,8 ± 0,1 T/s | +6,8 % |
| Prefill / TTFT (64 tok) | 21,07 ms | 39,84 ms | +18,77 ms |
| Prefill / TTFT (256 tok) | 58,53 ms | 76,94 ms | +18,41 ms |

Megakernel persistente standalone (`amafloat-run`):

| Motor | tok/s | ms/token | % roofline BF16 |
|---|---|---|---|
| candle referencia | 58,6 | 17,1 | 51 % |
| kernels CUDA por operacion + CUDA graph | 94 | 10,6 | 82 % |
| megakernel persistente | ~102,5 | ~9,75 | 90 % |
| megakernel con pesos comprimidos (`--hz`) | ~120 | ~8,3 | por encima del roofline BF16 |

Perplejidad WikiText-2 (2048 tokens): 9,52 megakernel, 9,52 con `--hz`, 9,52 por operacion, 9,48 candle. El build `--hz` es un 17 % mas rapido en decode (102,7 vs 120,3 tok/s en A/B intercalado, 3 x 400 tokens) y reduce VRAM de 1638 a 1222 MiB, con logits y texto greedy de 400 tokens bit-identicos a BF16.

## Requisitos de hardware

- VRAM estimada: 1519 MiB en arranque con mistral.rs y `--isq amaf`; 1222 MiB con el megakernel `--hz`; 1638 MiB con el megakernel sin compresion.
- GPU recomendadas: cualquier GPU CUDA con sm_86 o superior; los benchmarks se midieron en una RTX 3050 Laptop (4 GB). Para mayor throughput, A100 o H100, aunque el modelo es lo bastante pequeno para GPUs consumer.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o mas (RTX 3050 y superiores).
- Opciones de despliegue: runtime AmaFloat (`amafloat-run`, requiere Rust y CUDA toolkit) y mistral.rs con `--isq amaf` (integracion en el workspace `mistralrs-amafloat`, no upstream). `transformers` y vLLM no pueden leer `.amaf`.
- Latencia y throughput: decode de 106,8 tok/s en mistral.rs (BF16 puro: 100,0 tok/s); megakernel persistente ~102,5 tok/s y ~120 tok/s con `--hz`. Prefill penalizado en +18,4 a +18,8 ms por el desempaquetado temporal a BF16 para cuBLAS cuando `M > 1`.
- Requisitos de compilacion: Rust y CUDA toolkit; `CUDA_COMPUTE_CAP` ajustable en `.cargo/config.toml` (por defecto sm_86).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-AmaFloat | 0,8 B | 8192 (megakernel) | `.amaf` (BF16 sin perdida) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | safetensors (BF16) | Apache-2.0 | Hugging Face |
| Modelos comparables de 0,8 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base: mismos pesos, mismo comportamiento, pero 1,747 GB frente a 1,177 GB en disco y 2031 MiB frente a 1519 MiB de VRAM en arranque. No se dispone de datos de benchmarks de otros modelos de 0,8 B en la informacion proporcionada.

## Limitaciones y advertencias

- El megakernel standalone es de secuencia unica, batch 1, con `head_dim == 256` y contexto maximo de 8192 tokens.
- `transformers` y vLLM no pueden leer `.amaf`; hay que usar el runtime AmaFloat o mistral.rs con `--isq amaf`.
- La integracion `--isq amaf` vive en el workspace `mistralrs-amafloat`, no en el mistral.rs upstream.
- En logits casi empatados, continuaciones greedy largas pueden divergir de `UnquantLinear`/cuBLAS solo por el orden de suma FMA entre kernels; los pesos individuales no cambian.
- El prefill es mas lento que BF16 puro (+18,4 a +18,8 ms) por el desempaquetado temporal a BF16 para cuBLAS cuando `M > 1`.
- Idioma documentado: solo ingles; el rendimiento multilingue depende del modelo base y no esta documentado aqui.
- Riesgo de alucinacion y sesgos: heredados del modelo base Qwen3.5-0.8B; no se documentan en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero los pesos se heredan del modelo base y estan sujetos a su licencia.
- Repositorio con 0 descargas y 0 likes; sin validacion independiente de la comunidad en el momento de la consulta.
- Requiere compilar con Rust y CUDA toolkit; no es plug-and-play con el ecosistema Python habitual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-0.8B-AmaFloat
- Codigo, runtime y benchmarks: https://github.com/AmaLS367/AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
