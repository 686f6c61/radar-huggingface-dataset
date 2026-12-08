# IteraCompute/Lumine2-MXFP4

## Resumen

Lumine2-MXFP4 es la versión cuantizada en formato OCP MXFP4 del modelo multimodal LumineResearch/Lumine2, publicada por IteraCompute. Se trata de un modelo de tipo image-text-to-text orientado a agentes generalistas y, de forma específica, a agentes que juegan videojuegos en tiempo real mediante control de teclado y ratón. El repositorio contiene 9.653.104.368 parámetros (aproximadamente 9,65 mil millones) y ocupa 9,2 GB en safetensors, de los cuales los pesos cuantizados y sus escalas suman 3,42 GiB y los tensores protegidos en BF16 suman 5,11 GiB repartidos en dos shards.

La relevancia de esta ficha está en la cuantización: reduce el peso de los pesos de 17,98 GiB (BF16) a 8,53 GiB, un 52,6 % menos, lo que permite ejecutar el modelo en GPUs de consumo de 12–16 GB (RTX 4070 Ti, 4080, 5070 Ti, 5080) o co-residir con juegos AAA en GPUs de 24–32 GB. El checkpoint se exporta en el esquema `compressed-tensors` `mxfp4-pack-quantized` con `group_size=32` y escalas de bloque E8M0 en `uint8`, y funciona tanto con kernels nativos W4A4 FP4 en Blackwell como con kernels Marlin W4A16 en Ampere, Ada y Hopper, además de ROCm en AMD Instinct.

El modelo base emplea una arquitectura híbrida con atención y capas recurrentes Gated DeltaNet, un codificador visual de 27 bloques, una cabeza de acción para teclado y ratón y una cabeza MTP de decodificación especulativa. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal con capas Gated DeltaNet recurrentes, codificador visual de 27 bloques y cabeza de acción (etiqueta `qwen3_5` en el repo) |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | no disponible (no se declara configuración MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se documenta un máximo oficial distinto) |
| Tipos de cuantizacion | MXFP4 W4A4 (Blackwell) y W4A16 Marlin (Ampere/Ada/Hopper), `group_size=32`, escalas E8M0 `uint8`; existe también una variante NVFP4 del mismo autor |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), 2 shards, 9,2 GB de repo |

## Arquitectura y entrenamiento

El modelo base Lumine2 combina atención con capas recurrentes Gated DeltaNet: el checkpoint cuantizado protege en BF16 las 24 compuertas de decaimiento de estado recurrentes (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), lo que indica que el estado recurrente se mantiene en precisión completa. También se preservan íntegramente en BF16 el codificador visual y el merger (`model.visual.*`, 27 bloques), `embed_tokens`, `lm_head` (con un vocabulario de 85 controles de teclado y ratón y los tokens de modo de pensamiento y de acción), las RMSNorm y la cabeza MTP de decodificación especulativa (`mtp.*`). Solo se cuantizan las 200 matrices del backbone lingüístico.

La cuantización se realizó desde el commit fijado `64536d015fde3c5b519b05b314ada4c64beb646f` con una búsqueda de escala por bloque: cada bloque de 32 elementos evalúa tres candidatos de exponente E8M0 (`floor(log2(amax/6)) + {-1, 0, +1}`) y elige el que minimiza el error cuadrático de reconstrucción, con un SQNR medio de 18,936 dB. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de imagen y texto con salida de texto (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante un codificador visual de 27 bloques conservado en BF16.
- Control de teclado y ratón: `lm_head` incluye un vocabulario de 85 controles para emitir acciones de juego.
- Modos de pensamiento y de acción mediante tokens de modo dedicados (etiquetas think y tokens de inicio de acción).
- Agente generalista con razonamiento multi-paso y ejecución de acciones en tiempo real.
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Capacidades de audio: no disponibles.

## Casos de uso

- Agentes que juegan videojuegos en tiempo real: el modelo emite eventos de teclado y ratón a partir de fotogramas de pantalla, y su cabeza de acción y su decodificación especulativa están pensadas para latencias bajas en bucle cerrado.
- Co-residencia con juegos AAA en una sola GPU: con `--gpu-memory-utilization` entre 0,45 y 0,55 en GPUs de 24–32 GB (RTX 4090, RTX 5090) el checkpoint de 8,53 GiB libera unos 9,5 GiB de VRAM frente a BF16 para el juego.
- Servicio dedicado de agente en GPU de consumo: en RTX 4070 Ti, 4080, 5070 Ti o 5080 (12–16 GB) cabe el modelo completo con caché KV en FP8 y contexto de 32.768 tokens.
- Automatización de pruebas de interfaz gráfica: el modelo puede interpretar capturas de pantalla y generar secuencias de clics y pulsaciones para pruebas end-to-end de aplicaciones de escritorio.
- Asistente visual para documentación técnica en inglés o chino: descripción de capturas, diagramas y pantallas con salida textual dentro de la ventana de contexto.
- Despliegue en infraestructura AMD: los kernels ROCm permiten servir el modelo en AMD Instinct sin recompilar a otro formato.
- Prototipado e investigación en agentes multimodales: al ser Apache 2.0 y con scripts de cuantización abiertos, permite reproducir y auditar el proceso de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento publicados son métricas de cuantización y memoria:

| Metrica | Lumine2 BF16 | Lumine2-NVFP4 | Lumine2-MXFP4 |
|---|---|---|---|
| Tamano safetensors | 17,98 GiB (19,31 GB) | 8,73 GiB (9,37 GB) | 8,53 GiB (9,15 GB) |
| Reduccion vs BF16 | referencia | -51,5 % | -52,6 % |
| SQNR lineal medio | referencia | 20,469 dB | 18,936 dB |
| Ecosistemas GPU | 24–32 GB | Blackwell (`group_size=16`) | Blackwell W4A4, Ampere/Ada/Hopper Marlin W4A16, AMD ROCm |

## Requisitos de hardware

- VRAM de pesos: 8,53 GiB en MXFP4; el resto del presupuesto se destina a caché KV (recomendado `--kv-cache-dtype fp8`) y a activaciones.
- GPU Blackwell (SM100+): kernels nativos W4A4 FP4 con FlashInfer, incluidas RTX 50-series, RTX PRO 6000 y B200.
- GPU Ampere, Ada y Hopper (SM80+): kernels W4A16 Marlin en RTX 3090, RTX 4090, A100, L40S y H100.
- AMD: soporte ROCm en AMD Instinct.
- GPU de consumo: cabe en 12–16 GB (RTX 4070 Ti, 4080, 5070 Ti, 5080) para servicio dedicado; en 24–32 GB puede compartir GPU con juegos AAA ajustando `--gpu-memory-utilization` a 0,45–0,55.
- Despliegue: vLLM con `--trust-remote-code`, `--tensor-parallel-size 1`, `--enable-prefix-caching`, `--max-model-len 32768` y `--gpu-memory-utilization 0.85` para uso dedicado. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-MXFP4 (este) | ~9,65 mil millones | 32.768 tokens (config. de despliegue) | 8,53 GiB | Apache 2.0 | Hugging Face, vLLM |
| Lumine2-NVFP4 | ~9,65 mil millones (mismo base) | 32.768 tokens (config. de despliegue) | 8,73 GiB | Apache 2.0 | Hugging Face, vLLM, solo Blackwell |
| Lumine2 (BF16) | ~9,65 mil millones | 32.768 tokens (config. de despliegue) | 17,98 GiB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas frente a modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: el SQNR medio de 18,936 dB es unos 1,5 dB inferior al de la variante NVFP4, lo que puede afectar a tareas sensibles a la precisión numérica.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y no debería asumirse.
- El modelo base está orientado a agentes de juego y control de teclado y ratón; su comportamiento fuera de ese dominio (tool calling, código, matemáticas) no está verificado en la información disponible.
- Riesgo de alucinación y de acciones erróneas en entornos reales: al emitir eventos de teclado y ratón, un fallo del agente puede tener efectos directos en el sistema anfitrión; conviene sandboxing.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; verificar la model card de LumineResearch/Lumine2.
- El despliegue requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio.
- El soporte de kernels depende del hardware: W4A4 nativo solo en Blackwell; en otras GPU se usa Marlin W4A16, con posible diferencia de rendimiento.
- No se documentan límites oficiales de contexto distintos de los 32.768 tokens usados en el ejemplo de servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Lumine2-MXFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Variante NVFP4: https://huggingface.co/IteraCompute/Lumine2-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
