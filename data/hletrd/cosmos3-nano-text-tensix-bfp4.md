# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El modelo lo publica el usuario hletrd y el trabajo de cuantización corresponde a Xylolabs, que aplica block floating point (bfloat4_b en atención y MLP, bf16 en el resto) mediante un pipeline de GPTQ adaptado a Tensix. Se excluyen explícitamente la torre de generación, el codificador de visión, el VAE de vídeo y el tokenizador de sonido: es únicamente el backbone de texto.

La relevancia de esta ficha es doble: por un lado, demuestra que es viable ejecutar un modelo de la familia Cosmos 3 en hardware NPU no-GPU con cuantización de 4 bits por bloques y una degradación medida (KL media de 0,03028 frente a BF16); por otro, sirve como referencia de despliegue en TT-QuietBox 2 con cifras concretas de throughput y consumo energético. El paquete BFP4 ocupa 6,409 GB en disco, frente a 9,881 GB de la variante BFP8 y al modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto derivado de Cosmos3-Nano; inicialización identificada por NVIDIA como Qwen3-VL-8B) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point: `bfloat4_b` (atención y MLP) y `bfloat8_b` (atención y MLP) en las dos variantes; resto de capas en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (la evaluación KL incluye WikiText-2 en inglés y Wikipedia en coreano) |
| Licencia | openmdw-1.1 (con términos Apache 2.0 heredados de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados como packed Tensix tiles; utilidad `tensix_bfp.packed unpack` para desempaquetar a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del backbone de texto de nvidia/Cosmos3-Nano, no un modelo entrenado desde cero. La cuantización emplea block floating point con formato `bfloat4_b` en las capas de atención y MLP, manteniendo el resto en `bf16`, y se aplica con una variante de GPTQ orientada a Tensix (repositorio `tensix-bfp-gptq` de Xylolabs). Los pesos resultantes se empaquetan en tiles nativos de la arquitectura Tensix para su ejecución directa en TT-NN.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La model card sí documenta la fidelidad de la cuantización: la divergencia KL media frente a BF16 es de 0,03028 para BFP4 y 0,00078 para BFP8, medida sobre 16.272 posiciones de WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat. En decodificación greedy de 32 tokens, BFP4 coincide 32/32 con transformers y BFP8 31+1/32, con PCC por capa >= 0,999989.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y respuesta a instrucciones heredados del backbone Cosmos3-Nano.
- Capacidades multilingües: no documentadas formalmente, aunque la evaluación KL cubre inglés y coreano.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades de visión, vídeo y audio: excluidas de este paquete (se eliminan el codificador de visión, el VAE de vídeo y el tokenizador de sonido).
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: despliegue en TT-QuietBox 2 (Blackhole) usando `tensix-runner run` sobre el directorio `text-bfp4-packed/`, con 4.247 tok/s en prefill pp512 y 80,96 tok/s en decode tg128 a batch 1.
- Servicio de bajo consumo energético: la variante BFP4 registra 0,981 J/token a 83,1 W de potencia sostenida, lo que la hace adecuada para entornos con restricción térmica o de presupuesto eléctrico (límite de placa de 180 W en Blackhole p300c).
- Evaluación de calidad de cuantización: usar la variante BFP8 (KL 0,00078) como referencia cuando la fidelidad al BF16 es crítica, y BFP4 cuando prima el rendimiento y el tamaño (6,409 GB frente a 9,881 GB).
- Prototipado de pipelines de texto en hardware no-GPU: integración con `tt-forge` y `tt-metal` para validar flujos de generación antes de portar modelos mayores.
- Investigación en formatos block floating point: el paquete sirve como caso de estudio reproducible de GPTQ sobre tiles Tensix, con métricas KL y PCC por capa publicadas.
- Desempaquetado a BF16 para inspección o reutilización: `python -m tensix_bfp.packed unpack` convierte los tiles empaquetados a BF16 para su carga en frameworks estándar.
- Benchmarking de decodificación especulativa: la model card indica que las mediciones se hicieron con MTP desactivado, por lo que el paquete es una base para medir ganancias con MTP activado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, límite de placa 180 W, batch 1, decode trazado sin MTP):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| `text-bfp8-packed/` | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |

Calidad de cuantización:

| Variante | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `text-bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 6,409 | 0,03028 |
| `text-bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,00078 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está empaquetado para NPU Tensix, no para GPU; el tamaño en disco es de 6,409 GB (BFP4) y 9,881 GB (BFP8).
- GPU recomendadas: no aplica en el formato empaquetado; tras desempaquetar a BF16 podría ejecutarse en GPU, pero no se documentan requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Aceleradores soportados: Tenstorrent Wormhole y Blackhole (probado en TT-QuietBox 2 con Blackhole p300c).
- Opciones de despliegue: `tensix-runner` (commit `ce67aea`) con `tensix-kernels` (commit `02d7470`) sobre TT-NN 0.83.0; descarga vía `hf download`; desempaquetado con `tensix_bfp.packed unpack`.
- Latencia y throughput: 4.247,49 tok/s en prefill pp512 y 80,96 tok/s en decode tg128 para BFP4; 3.492,79 y 51,16 tok/s respectivamente para BFP8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 | no disponible | no disponible | 80,96 tok/s decode tg128 en 1 Blackhole; KL 0,03028 | openmdw-1.1 | Hugging Face (hletrd) |
| Cosmos3-Nano-Text-Tensix-BFP8 | no disponible | no disponible | 51,16 tok/s decode tg128 en 1 Blackhole; KL 0,00078 | openmdw-1.1 | Hugging Face (Xylolabs) |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible | openmdw-1.1 | Hugging Face (nvidia) |
| Qwen3-VL-8B-Instruct (origen de inicialización) | 8B (según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Es un backbone de texto: no incluye visión, vídeo ni audio, pese a que el modelo base Cosmos3-Nano es multimodal.
- La cuantización BFP4 introduce una divergencia KL media de 0,03028 frente a BF16, notablemente mayor que la de BFP8 (0,00078); para tareas sensibles a la fidelidad conviene BFP8.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- No hay información sobre sesgos, tasas de alucinación, longitud de contexto máxima ni idiomas oficialmente soportados.
- La licencia openmdw-1.1 convive con términos Apache 2.0 heredados de Qwen3-VL-8B; es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- El proyecto es una iniciativa comunitaria independiente, sin afiliación ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las mediciones de rendimiento se realizaron con MTP desactivado y batch 1; el throughput con lotes mayores o decodificación especulativa no está documentado.
- El despliegue requiere versiones concretas de TT-NN (0.83.0) y commits específicos de `tensix-runner` y `tensix-kernels`, lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2#S2.T2
