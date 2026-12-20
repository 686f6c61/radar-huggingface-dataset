# AmaLS367/Qwen3.5-0.8B-AmaFloat

## Resumen

Qwen3.5-0.8B-AmaFloat es una version reempaquetada del modelo Qwen3.5-0.8B de Qwen (Alibaba) en la que los pesos BF16 originales se almacenan comprimidos sin perdida mediante el formato propietario AmaFloat, desarrollado por el usuario AmaLS367. No se trata de un finetune ni de una cuantizacion: cada peso BF16 conserva sus bits exactos y se descomprime al vuelo dentro del kernel GEMV durante la inferencia.

El modelo base es un transformer de 0,8 mil millones de parametros con arquitectura hibrida que incluye capas DeltaNet (mecanismo de atencion lineal con estado recurrente), orientado a generacion de texto y conversacion en ingles. La relevancia de este repositorio radica en la tecnica de compresion: reduce el peso en disco de 1,747 GB a 1,177 GB (67,4 % del tamano BF16) manteniendo una salida bit a bit identica, lo que permite ampliar la ventana de contexto efectiva en GPUs con poca VRAM.

El proyecto incluye un runtime propio en Rust con soporte CUDA (sm_86 o superior) y un megakernel persistente que alcanza unos 120 tok/s en decodificacion sobre una RTX 3050 Laptop de 4 GB, superando el roofline de memoria del modelo en BF16 sin comprimir. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (atencion lineal con estado recurrente); detalles completos no disponibles |
| Parametros totales | 0,8 mil millones (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; en el benchmark con AmaFloat se reporta una ventana efectiva de 9.056-10.784 tokens limitada por la VRAM asignada a KV-cache en una GPU de 4 GB |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida de pesos BF16 (formato AmaFloat, bloques de 4096); no se listan otros formatos |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (contenedor AmaFloat con pesos BF16 comprimidos sin perdida); no se incluye el `.safetensors` original |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura hibrida que combina capas de atencion estandar con capas DeltaNet, un mecanismo de atencion lineal con estado recurrente que reduce el coste de memoria del contexto largo. El repositorio AmaFloat no modifica ni reentrena el modelo: redistribuye los mismos pesos BF16 en un contenedor comprimido. El unico dato de entrenamiento disponible es que se trata de un modelo base de Qwen; no se proporcionan detalles sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del repositorio es el esquema de compresion: un valor BF16 se divide en byte alto (signo, exponente y bit superior de mantisa) y byte bajo (cola de mantisa). El byte alto, con una entropia de aproximadamente 2,6 bits en redes entrenadas, se codifica con un codigo Huffman canonico de longitud limitada y se decodifica mediante una LUT de 256 entradas en memoria compartida; el byte bajo se almacena en bruto. La descompresion ocurre en registros dentro del kernel GEMV respetando el mismo orden de evaluacion FMA que el kernel BF16 sin comprimir, lo que garantiza la identidad bit a bit. El layout de GPU se construye en tiempo de carga con grupos de filas de 4 y cuatro flujos de bits independientes por lane. La verificacion `amafloat verify` decodifica los 488 tensores y comprueba el roundtrip con SHA-256.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y respuesta a instrucciones (pipeline `text-generation`, tag `conversational`).
- Procesamiento de contexto largo gracias a las capas DeltaNet y a la mayor ventana efectiva que permite la compresion en GPUs con poca VRAM.
- Inferencia con pesos comprimidos sin perdida: las salidas (logits y texto greedy) son bit a bit identicas a las del modelo BF16 original.
- Decodificacion acelerada mediante megakernel persistente y CUDA Graphs en el runtime AmaFloat.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en GPUs de consumo con 4 GB de VRAM: el modelo comprimido ocupa 1.519 MiB de VRAM al arrancar frente a 2.031 MiB en BF16, lo que deja 420 MiB extra libres y permite ejecutar el modelo en portatiles con RTX 3050 o similares donde el BF16 puro apenas cabe.
- Ampliacion de la ventana de contexto en hardware limitado: al liberar 512 MiB de VRAM, el presupuesto automatico de KV-cache pasa de 48 MiB (4.096 tokens) a 107-127 MiB (9.056-10.784 tokens), multiplicando por 2,2-2,6 la longitud de contexto efectiva sin cambiar el modelo.
- Servicio de chat o generacion de texto en produccion con requisitos de fidelidad: al ser una compresion sin perdida, es adecuado cuando se necesita que el modelo se comporte exactamente igual que el BF16 original (mismos logits, misma perplejidad de 12,6243 en WikiText-2) pero con menor huella de memoria.
- Investigacion en compresion de pesos: el repositorio sirve como referencia reproducible para evaluar tecnicas de codificacion Huffman sobre bytes altos de BF16 y su integracion en kernels GEMV con LUT en memoria compartida.
- Inferencia de baja latencia en batch 1: el megakernel persistente alcanza 102,5 tok/s (90 % del roofline de memoria) y 120 tok/s con pesos comprimidos, adecuado para asistentes interactivos en tiempo real sobre GPUs modestas.
- Evaluacion comparativa de runtimes: permite medir el impacto de la compresion en prefill (TTFT de 39,84 ms frente a 21,07 ms para 64 tokens) y en decode (+6,8 % en `mistral.rs`) para decidir en que cargas de trabajo compensa el coste de descompresion temporal.
- Prototipado de pipelines de generacion en ingles con presupuesto de memoria estricto, integrando el formato `.amaf` en `mistral.rs` mediante `--dtype bf16 --isq amaf`.

## Benchmarks y rendimiento

Todos los datos proceden de una NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de ancho de banda medido, limite de 40 W).

Compresion:

| Metrica | BF16 | AmaFloat | Diferencia |
|---|---|---|---|
| Tamano en disco | 1,747 GB | 1,177 GB | 67,4 % del original |
| Roundtrip | - | Bit-identico (SHA-256), 488 tensores | Sin perdida |

Inferencia en `mistral.rs` (`--dtype bf16 --isq amaf`, CUDA Graphs activos):

| Metrica | BF16 puro | AmaFloat | Delta |
|---|---|---|---|
| VRAM al arranque | 2.031 MiB | 1.519 MiB | -512 MiB |
| VRAM libre tras arranque | 1.751 MiB | 2.171 MiB | +420 MiB |
| Presupuesto de KV-cache | 48 MiB (4.096 tok) | 107-127 MiB (9.056-10.784 tok) | x2,2-2,6 |
| Decode (128 tok, 3 iteraciones) | 100,0 ± 0,1 tok/s | 106,8 ± 0,1 tok/s | +6,8 % |
| Prefill / TTFT (64 tok) | 21,07 ms | 39,84 ms | +18,77 ms |
| Prefill / TTFT (256 tok) | 58,53 ms | 76,94 ms | +18,41 ms |

Megakernel persistente standalone (`amafloat-run`, batch 1):

| Motor | tok/s | ms/token | Roofline BF16 |
|---|---|---|---|
| Referencia candle | 58,6 | 17,1 | 51 % |
| Kernels por operacion + CUDA Graph | 94 | 10,6 | 82 % |
| Megakernel persistente | ~102,5 | ~9,75 | 90 % |
| Megakernel con pesos comprimidos (`--hz`) | ~120 | ~8,3 | Por encima del roofline |

Perplejidad en WikiText-2 (`wiki.test.raw`, 2.047 tokens): 12,6243 con megakernel, 12,6243 con `--hz`, 12,6377 por operacion y 12,6363 con candle. Con `--hz`, el decode mejora un 17 % (102,7 frente a 120,3 tok/s en A/B intercalado de 3 x 400 tokens) y la VRAM baja de 1.638 a 1.222 MiB.

## Requisitos de hardware

- VRAM estimada: 1.519 MiB al arranque en `mistral.rs` con AmaFloat (2.031 MiB en BF16); 1.222 MiB con el megakernel `--hz`; el presupuesto de KV-cache depende de la VRAM libre (48-127 MiB en una GPU de 4 GB).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA sm_86 o superior; los benchmarks se midieron en una RTX 3050 Laptop de 4 GB. No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en GPUs de 4 GB o mas (probado en RTX 3050 Laptop 4 GB).
- Opciones de despliegue: runtime propio AmaFloat en Rust (megakernel persistente, `amafloat-run`), `mistral.rs` con `--dtype bf16 --isq amaf`, y verificacion con `amafloat verify`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de ~120 tok/s con `--hz` en megakernel y 106,8 tok/s en `mistral.rs`; TTFT de 39,84 ms (64 tokens) y 76,94 ms (256 tokens) en `mistral.rs`.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, la comparativa relevante es frente al mismo modelo en BF16 sin comprimir:

| Criterio | Qwen3.5-0.8B BF16 | Qwen3.5-0.8B-AmaFloat |
|---|---|---|
| Precision de pesos | BF16 exacto | BF16 exacto (bit-identico) |
| Tamano en disco | 1,747 GB | 1,177 GB |
| VRAM al arranque | 2.031 MiB | 1.519 MiB |
| Contexto efectivo (GPU 4 GB) | 4.096 tok | 9.056-10.784 tok |
| Decode en `mistral.rs` | 100,0 tok/s | 106,8 tok/s |
| Prefill en `mistral.rs` | 21,07 ms (64 tok) | 39,84 ms (64 tok) |
| Licencia | Apache 2.0 | Apache 2.0 |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado.
- El formato `.amaf` es propietario y requiere el runtime AmaFloat o `mistral.rs` con soporte ISQ AmaFloat; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks existentes.
- El prefill es mas lento que en BF16 (+18,77 ms para 64 tokens y +18,41 ms para 256 tokens en `mistral.rs`) porque las matrices con M > 1 se descomprimen temporalmente a BF16 para cuBLAS; en cargas con prompts largos el coste puede ser significativo.
- El repositorio no incluye el `.safetensors` original, por lo que no se puede cargar el modelo sin el runtime AmaFloat salvo que se regenere el safetensors desde el contenedor `.amaf`.
- Los benchmarks se midieron unicamente en una RTX 3050 Laptop de 4 GB; no hay datos de rendimiento en GPUs de datacenter ni en otros modelos de GPU.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales no detalladas en este repositorio; conviene revisar la model card del modelo base.
- El proyecto AmaFloat tiene un autor individual y un ecosistema muy incipiente (178 descargas, 0 likes en el momento de la consulta), lo que implica menor soporte y madurez que runtimes establecidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Qwen3.5-0.8B-AmaFloat
- Repositorio GitHub del proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
