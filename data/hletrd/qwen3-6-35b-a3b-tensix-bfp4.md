# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada del modelo base Qwen/Qwen3.6-35B-A3B, publicada por el usuario hletrd (proyecto comunitario Xylolabs) y empaquetada específicamente para aceleradores Tenstorrent Tensix mediante el formato de bloque flotante `bfloat4_b`. El objetivo no es ofrecer un modelo nuevo, sino una representación tile-packed de 23,586 GB optimizada para ejecutarse en NPUs Tenstorrent Blackhole a través de `tensix-runner` (v0.2.0 o superior).

La cuantización aplica `bfloat4_b` a las capas de atención, DeltaNet, expertos enrutados y expertos compartidos, manteniendo el resto en `bf16` con el diseño de teselas (tiles) propio de Tensix. El autor reporta una divergencia media de KL de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano), lo que permite evaluar la pérdida de fidelidad respecto al modelo original.

Su relevancia actual reside en que habilita la inferencia de un modelo híbrido de tipo MoE de 35B parámetros totales sobre hardware no-GPU, con benchmarks medidos en Blackhole p300c (1, 2 y 4 chips) que alcanzan hasta 116,97 tok/s en régimen estable con 4 chips en TP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con DeltaNet y mezcla de expertos (MoE), según el modelo base Qwen3.6-35B-A3B; empaquetado en teselas Tensix |
| Parámetros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | A3B, es decir, aproximadamente 3B activos (según nomenclatura del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `bfloat4_b` (block floating point) en atención, DeltaNet, expertos enrutados y compartidos; `bf16` en el resto |
| Idiomas soportados | No disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados en teselas Tensix (`bfp4-packed/`), descomprimibles a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo deriva del Qwen/Qwen3.6-35B-A3B, un transformer híbrido que combina capas de atención con DeltaNet (mecanismo de estado recurrente lineal) y una arquitectura de mezcla de expertos con aproximadamente 35B parámetros totales y unos 3B activos por token. El autor no documenta el proceso de entrenamiento del modelo base, por lo que no hay datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta exportación es el uso de cuantización en bloque flotante `bfloat4_b` con empaquetado en teselas Tensix, lo que reduce el peso del repositorio a 23,586 GB y permite la ejecución nativa en NPUs Tenstorrent. El proceso de cuantización se apoya en el repositorio `tensix-bfp-gptq` (XylolabsInc), que también ofrece la utilidad `tensix_bfp.packed unpack` para reconstruir los pesos en `bf16` y usarlos desde Transformers. La evaluación de fidelidad se realizó con una divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto (`image-text-to-text`), según el pipeline declarado en la model card.
- Mezcla de expertos con activación dispersa, lo que reduce el coste computacional por token.
- Ejecución en aceleradores Tenstorrent Tensix (Blackhole) mediante `tensix-runner` v0.2.0 o superior.
- Soporte de ejecución multi-chip con paralelismo tensorial (TP2 y TP4) y trazado de kernels (`--trace --kernels`).
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, aunque no se declara una lista completa de idiomas.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Inferencia sobre NPUs Tenstorrent Blackhole: el modelo está empaquetado para ejecutarse con `tensix-runner` en 1, 2 o 4 chips, con lo que se puede desplegar en servidores TT-QuietBox 2 sin depender de GPUs NVIDIA o AMD.
- Evaluación de cuantización en bloque flotante: sirve como referencia para estudiar el impacto de `bfloat4_b` en modelos MoE híbridos, comparando la divergencia KL de 0,05013 frente al modelo original en `bf16`.
- Investigación en hardware alternativo: permite validar el rendimiento de kernels Tensix en tareas de decodificación de texto con métricas publicadas (pp512, tg128, energía por token).
- Despliegue de bajo consumo energético: con 54,8 W y 0,606 J/token en 1 chip, es adecuado para entornos con restricciones de potencia donde se prioriza la eficiencia energética sobre el rendimiento absoluto.
- Prototipado de aplicaciones imagen-texto: al declarar el pipeline `image-text-to-text`, puede emplearse en tareas de descripción de imágenes o razonamiento multimodal, siempre que el runtime lo soporte.
- Reconstrucción a `bf16` para pipelines estándar: mediante `tensix_bfp.packed unpack` se puede obtener una versión compatible con Transformers para entornos de desarrollo sin hardware Tenstorrent.
- Benchmarking de paralelismo tensorial: los datos de TP2 y TP4 permiten estudiar escalado de throughput (de 90,53 a 116,97 tok/s en régimen estable) y consumo energético.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Fidelidad de cuantización: divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c), con soporte documentado para 1, 2 (TP2) y 4 chips (TP4).
- Tamaño del repositorio: 23,6 GB, correspondiente a los pesos cuantizados en `bfp4-packed/`.
- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en memoria de NPU Tensix, no en GPU convencional.
- GPU recomendadas: no aplica para la ejecución nativa; para la versión descomprimida a `bf16` se requeriría hardware con capacidad suficiente para un modelo de 35B parámetros, dato no especificado.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior (requerido), `ttnn 0.83.0`, y Transformers tras descomprimir con `tensix_bfp.packed unpack`.
- Latencia y throughput: 90,53 tok/s en régimen estable con 1 chip; 108,28 tok/s con 2 chips; 116,97 tok/s con 4 chips. Prefill pp512 de 1.958 a 2.906 tok/s según número de chips.
- Consumo energético: 54,8 W (1 chip), 103,1 W (2 chips) y 183,9 W (4 chips); energía por token de 0,606 a 1,573 J/tok.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 | 35B totales / ~3B activos | No disponible | Apache 2.0 | Tenstorrent Tensix (Blackhole) | Hugging Face, 102 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GPU convencional | Hugging Face |
| Otras cuantizaciones del modelo base | 35B totales / ~3B activos | No disponible | Apache 2.0 | GPU convencional | No disponible en la información |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y plataforma de ejecución.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,05013 respecto al modelo original, lo que puede degradar la calidad en tareas sensibles a la precisión numérica.
- El modelo está empaquetado en teselas Tensix y requiere `tensix-runner` v0.2.0 o superior; no es ejecutable directamente en GPUs sin descomprimir a `bf16`.
- El recuento de parámetros de 35B y 3B activos proviene del nombre del modelo base y no está verificado en la model card.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de contexto o idioma más allá de la evaluación KL en inglés y coreano.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los benchmarks se han medido con batch 1 y decodificación simple; el rendimiento en cargas concurrentes o con lotes mayores no está documentado.
- El soporte de tool calling, agentes y modo de razonamiento no está confirmado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4/blob/main/BENCHMARKS.md
