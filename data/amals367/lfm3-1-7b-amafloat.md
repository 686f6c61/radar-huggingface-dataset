# AmaLS367/LFM3-1.7B-AmaFloat

## Resumen

LFM3-1.7B-AmaFloat es un reempaquetado sin perdidas del modelo LiquidAI/LFM3-1.7B en el contenedor `.amaf`, un formato propietario desarrollado por el autor del repositorio (AmaLS367) que combina un codec de pesos BF16 con un runtime de inferencia CUDA. No se trata de un fine-tune ni de una cuantizacion: los 286 tensores del checkpoint original se preservan bit a bit y se verifican mediante SHA-256, de modo que la salida del modelo es identica a la del BF16 original. El objetivo es reducir el espacio en VRAM de los pesos para que modelos que no caben en GPUs de gama baja puedan ejecutarse completamente en ellas.

El modelo base, LFM3-1.7B, es un transformer de LiquidAI con 1.700 millones de parametros, disenado para generacion de texto y con soporte para 16 idiomas (incluido el castellano). Este reempaquetado concreto esta pensado para hardware muy limitado: el autor demuestra que en una RTX 3050 Laptop de 4 GB el modelo pasa de requerir 3439 MiB (imposible de alojar al completo, con 6 capas en CPU) a 2415 MiB, permitiendo las 24 capas en GPU y multiplicando por 16,7 la velocidad de decodificacion.

La relevancia es fundamentalmente practica: propone una via de compresion sin perdida (Huffman canonico sobre el byte alto de cada BF16, byte bajo en crudo) que se descomprime dentro del kernel GEMV en registros, sin datos de calibracion ni degradacion de perplejidad. La contrapartida es que el formato `.amaf` solo lo lee el runtime propio (integrado en una bifurcacion de `mistral.rs`), no `transformers` ni `vLLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B); contenedor `.amaf` con codec Huffman canonico sobre BF16 |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks usan `--max-model-len 512`) |
| Tipos de cuantizacion | Sin cuantizacion: compresion sin perdida BF16 (`.amaf`, block size 4096); ratio 67,2 % del tamano original |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (pesos); codigo del runtime Apache-2.0 |
| Formato de pesos | `.amaf` (contenedor propietario); el `model.safetensors` original no se incluye y debe regenerarse con `amafloat decompress` |

## Arquitectura y entrenamiento

El modelo subyacente es LFM3-1.7B de LiquidAI, un transformer de 1.700 millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base y no se reproducen aqui. Lo que si se describe con precision es la capa de compresion anadida por AmaFloat: cada valor BF16 se descompone en un byte alto (signo, exponente y bit superior de mantisa, con una entropia medida de aproximadamente 2,6 bits en redes entrenadas) y un byte bajo (cola de mantisa, casi uniforme). El byte alto se codifica con un codigo Huffman canonico con limitacion de longitud y el byte bajo se almacena en crudo.

La innovacion tecnica clave es que la decodificacion ocurre en tiempo real dentro del kernel GEMV, en registros, reproduciendo el mismo orden de evaluacion FMA que el kernel BF16 plano. Esto garantiza resultados bit-identicos, no solo aproximados. El autor verifica el roundtrip completo de los 286 tensores mediante SHA-256. La integracion en `mistral.rs` se expone como `QuantMethod` / `IsqType::AmaFloat` y cubre tambien Llama, Gemma y otras arquitecturas; el motor independiente `amafloat-run` del repositorio es, por el momento, especifico de Qwen3.5.

## Capacidades

- Generacion de texto multilingue en 16 idiomas, incluido el castellano.
- Razonamiento y respuesta conversacional multi-turno (heredadas del modelo base LFM3-1.7B).
- Salidas bit-identicas al checkpoint BF16 original: la compresion no altera ninguna prediccion.
- Ejecucion completa en GPU en hardware de 4 GB, sin offload a CPU.
- Integracion con `mistral.rs` mediante `IsqType::AmaFloat` para arquitecturas Llama, Gemma y otras.
- Roundtrip verificable: `amafloat decompress` reconstruye el `model.safetensors` byte a byte.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio para este reempaquetado.

## Casos de uso

- Inferencia en portatiles con GPU de 4 GB: cargar las 24 capas del modelo en una RTX 3050 Laptop sin offload a CPU, algo imposible con el BF16 plano (3439 MiB frente a 2415 MiB comprimido).
- Prototipado y demos locales de bajo coste: desplegar un modelo de 1.7B multilingue en equipos de desarrollo sin GPU de gama alta, con 1345 MiB libres para cache KV tras el arranque.
- Evaluacion de modelos en entornos con VRAM restringida: usar el reempaquetado para comparar salidas contra el original sabiendo que son bit-identicas, sin introducir sesgo de cuantizacion en las metricas.
- Archivado y distribucion de checkpoints: almacenar los pesos en un 67,2 % de su tamano original y reconstruir el `.safetensors` exacto cuando se necesite con `amafloat decompress`.
- Investigacion sobre codecs de pesos: servir como referencia reproducible para estudiar compresion sin perdida de BF16 (Huffman sobre byte alto, byte bajo en crudo) y su impacto en throughput.
- Pipelines de generacion de texto multilingue en produccion ligera: atender peticiones en castellano, ingles, arabe, chino y otros 12 idiomas con un modelo que cabe en una GPU consumer.
- Benchmarking de kernels: medir el efecto del offload PCIe comparando BF16 (18 capas GPU + 6 CPU) frente a AmaFloat (24 GPU + 0 CPU) en el mismo hardware.

## Benchmarks y rendimiento

Entorno declarado por el autor: NVIDIA GeForce RTX 3050 Laptop GPU (4 GB, sm_86, ~172 GB/s de pico medido, limite de 40 W).

Compresion (`.safetensors` a `.amaf`):

| Tamano BF16 | Tamano `.amaf` | Ratio | Roundtrip |
|---|---|---|---|
| 3,458 GB | 2,325 GB | 67,2 % | Bit-identico (SHA-256), 286 tensores |

Inferencia en `mistral.rs` (`--dtype bf16 --isq amaf -n 0:24 --max-model-len 512 --kv-cache 16MiB`):

| Metrica | BF16 puro | AmaFloat | Delta |
|---|---|---|---|
| Cabe al 100 % en GPU de 4 GB (24/24 capas) | No (3439 MiB, 0 MiB para KV) | Si (ISQ AmaFloat x154, 24 en GPU) | Cabe en 4 GB |
| Ocupacion de VRAM (24 capas en GPU) | 3439 MiB | 2415 MiB | −1024 MiB |
| VRAM libre tras arranque | 0 MiB | 1345 MiB (KV de 16 MiB / ctx 512) | +1345 MiB |
| Colocacion de capas | 18 GPU + 6 CPU | 24 GPU + 0 CPU | Sin offload |
| Decodificacion (64 tok, d4, 2 iter) | 3,1 ± 0,0 T/s | 51,7 ± 0,1 T/s | x16,7 |
| Prefill / TTFT (64 tok) | 506,95 ms | 82,16 ms | x6,2 |
| Prefill / TTFT (256 tok) | 1052,17 ms | 140,03 ms | x7,5 |

El autor advierte que el factor x16,7 se debe principalmente al efecto del offload (eliminar el trafico PCIe por token); en una GPU donde el modelo ya cabe, la ganancia es del +6-7 % habitual en decodificacion limitada por memoria. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2415 MiB para los pesos comprimidos con las 24 capas en GPU; 3439 MiB para el BF16 plano.
- VRAM libre tras arranque: 1345 MiB con cache KV de 16 MiB y contexto de 512 tokens.
- GPU recomendadas: NVIDIA RTX 3050 Laptop (4 GB, sm_86) es el hardware de referencia validado; cualquier GPU consumer con al menos 4 GB deberia poder alojar el modelo completo.
- Cabe en GPU consumer: si, demostrado en 4 GB; el BF16 original no cabe al completo en esa misma GPU.
- Opciones de despliegue: runtime AmaFloat integrado en una bifurcacion de `mistral.rs` (workspace `mistralrs-amafloat`, no upstream). `transformers` y `vLLM` no pueden leer `.amaf`. El motor `amafloat-run` del repositorio es especifico de Qwen3.5.
- Latencia y throughput: 51,7 tok/s de decodificacion y TTFT de 82,16 ms (64 tok) / 140,03 ms (256 tok) en la RTX 3050 Laptop de referencia.
- Compilacion: requiere clonar el repositorio y `cargo build --release`; despues, `amafloat decompress` para regenerar el checkpoint original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / compresion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-AmaFloat | 1,7B | no disponible | `.amaf` sin perdida (67,2 %) | LFM Open License v1.0 | Hugging Face + runtime propio |
| LiquidAI/LFM3-1.7B (BF16) | 1,7B | no disponible | safetensors BF16 | LFM Open License v1.0 | Hugging Face, `transformers`, `vLLM` |
| LiquidAI/LFM3-1.7B cuantizado (GGUF/AWQ, si existe) | 1,7B | no disponible | cuantizacion con perdida | LFM Open License v1.0 | no disponible en la informacion proporcionada |

La comparacion directa mas relevante es contra el propio modelo base en BF16: misma calidad (bit-identica), pero 1024 MiB menos de VRAM y ejecucion completa en GPU de 4 GB. Frente a una hipotetica cuantizacion con perdida, AmaFloat no reduce la precision numerica, a costa de requerir un runtime especifico.

## Limitaciones y advertencias

- `transformers` y `vLLM` no pueden leer `.amaf`; el modelo solo se ejecuta con el runtime AmaFloat (bifurcacion de `mistral.rs`).
- El prefill con `--isq amaf` es temporalmente mas lento que BF16 porque las matrices con `M > 1` se desempaquetan a BF16 para cuBLAS.
- En logits casi empatados, continuaciones greedy largas pueden divergir de `UnquantLinear`/cuBLAS unicamente por el distinto orden de suma FMA entre kernels; los pesos individuales no cambian.
- El motor independiente `amafloat-run` es especifico de Qwen3.5; LFM3 solo se sirve a traves de la integracion generica en `mistral.rs`.
- La licencia de los pesos es la LFM Open License v1.0, que puede imponer restricciones al uso comercial; conviene revisar el enlace de licencia antes de desplegar en produccion.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni calidad en benchmarks de este reempaquetado; deben heredarse del modelo base LFM3-1.7B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano declarado de 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que el dato no es fiable.
- El modelo base es de 1,7B parametros: su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmaLS367/LFM3-1.7B-AmaFloat
- Codigo, runtime y benchmarks de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
