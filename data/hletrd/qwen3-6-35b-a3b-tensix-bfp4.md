# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada del modelo Qwen/Qwen3.6-35B-A3B, preparada por el usuario hletrd (proyecto comunitario Xylolabs) para su ejecución en aceleradores Tenstorrent Tensix, en concreto las NPU Blackhole. Se trata de un empaquetado en formato tileado `bfloat4_b` (block floating point de 4 bits) que reduce el modelo base a un repositorio de 23,6 GB, manteniendo en `bf16` las capas no cuantizadas.

El modelo base es un modelo multimodal de tipo image-text-to-text de 35B parámetros totales con arquitectura MoE (A3B indica aproximadamente 3B parámetros activos), orientado a generación de texto, razonamiento y comprensión de imágenes. Esta variante concreta no es un modelo nuevo: es un artefacto de despliegue optimizado para hardware Tenstorrent, con benchmarks medidos en Blackhole p300c (TT-QuietBox 2) y una degradación controlada de calidad (KL medio de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano).

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos MoE multimodales de 35B en NPU de bajo consumo (54,8 W en un solo chip, 80,31 tok/s en generación), ofreciendo una alternativa a GPU NVIDIA para inferencia local y en borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); el modelo base Qwen3.6-35B-A3B incluye capas de atención, DeltaNet y expertos enrutados y compartidos |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atención, DeltaNet y expertos enrutados/compartidos; resto en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`); convertible a `bf16` para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con aproximadamente 35B parámetros totales y unos 3B activos por token. La model card de esta exportación menciona explícitamente capas de atención, DeltaNet (mecanismo de atención lineal/recurrente) y expertos enrutados y compartidos, lo que indica una arquitectura híbrida con componentes de atención lineal para eficiencia en contexto largo. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base.

La innovación de esta ficha es el proceso de cuantización: un esquema de block floating point de 4 bits (`bfloat4_b`) aplicado selectivamente a las capas de atención, DeltaNet y expertos, mientras el resto permanece en `bf16`. Los pesos se empaquetan en tiles nativos de Tensix para su carga directa en NPU Tenstorrent mediante `tensix-runner`. La calidad se evalúa con divergencia KL media de 0,05013 frente al modelo original sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. Existe una ruta de desempaquetado a `bf16` para usar el modelo en Transformers.

## Capacidades

- Generación de texto y razonamiento multi-turno (heredadas del modelo base Qwen3.6-35B-A3B).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`); la model card indica que las ejecuciones con `--image` funcionan en Blackhole con `tensix-runner` `75a66da` o posterior.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; el conjunto completo de idiomas del modelo base no está documentado en esta ficha.
- Ejecución en NPU Tenstorrent Tensix (Blackhole) con soporte para 1, 2 y 4 chips en paralelo (TP2/TP4).
- Modo de decodificación trazado (`--kernels`) con coincidencia eager/traced 32/32 en configuraciones de 1, 2 y 4 chips.
- Soporte de tool calling, agentes y modo thinking: no disponible en la información proporcionada para esta variante.

## Casos de uso

- Inferencia local en NPU Tenstorrent: despliegue de un modelo MoE multimodal de 35B en Blackhole p300c con un solo chip a 54,8 W, adecuado para entornos con restricciones energéticas o sin GPU NVIDIA.
- Servicio de generación de texto de bajo consumo: con 80,31 tok/s en un chip y 97,86 tok/s en cuatro chips (TP4), es viable para asistentes conversacionales internos con cargas moderadas.
- Procesamiento multimodal en borde: el soporte `--image` permite clasificación, descripción y preguntas sobre imágenes en hardware Tenstorrent, útil en inspección visual industrial o análisis documental.
- Evaluación de cuantización BFP4: investigadores pueden reproducir el KL de 0,05013 y comparar el impacto de `bfloat4_b` frente a `bf16` usando la ruta de desempaquetado a Transformers.
- Prototipado de pipelines MoE en TT-Metal/TTNN: el repositorio sirve como referencia para integrar modelos Qwen3.6 en el stack `tt-metal`/`tt-forge` con `tensix-runner`.
- Investigación en eficiencia energética: los datos de J/tok (0,606 en 1 chip; 1,712 en 4 chips) permiten estudiar el coste energético del paralelismo tensorial en NPU.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

Calidad de cuantización: KL medio de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 y Wikipedia en coreano). Coincidencia eager/traced 32/32 en 1, 2 y 4 chips.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole (p300c); la model card cita TT-QuietBox 2 con 180 W TDP.
- Tamaño del repositorio: 23,6 GB para la carpeta `bfp4-packed/`.
- Configuraciones soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- VRAM en GPU: no aplica directamente; para ejecución en GPU sería necesario desempaquetar a `bf16` con `tensix_bfp.packed unpack`, lo que requeriría memoria proporcional a un modelo de 35B en `bf16` (no cuantificado en la información disponible).
- Software: `tensix-runner` (commit `e4361257` o posterior; `75a66da`+ para modo imagen), `ttnn 0.83.0`, `tt-metal`, `tt-forge`.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el runtime es específico de Tenstorrent (`tensix-runner`).
- Latencia y throughput: ver tabla de benchmarks (80,31-97,86 tok/s en generación; 1.958-2.947 tok/s en prefill pp512).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento conocido |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Tensix-BFP4 (esta ficha) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Tenstorrent Blackhole | 80-98 tok/s tg128; KL 0,05013 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GPU (Transformers) | No disponible en esta ficha |
| Otras variantes cuantizadas de Qwen3.6-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | GPU (GGUF, AWQ, etc.) | No disponible en esta ficha |

No se dispone de datos comparativos de benchmarks estándar entre esta variante y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce degradación medible: KL medio de 0,05013 frente al modelo base; no se documenta el impacto en tareas específicas (razonamiento, código, visión).
- El modelo está empaquetado en tiles Tensix y requiere `tensix-runner`; no es directamente cargable en Transformers sin desempaquetar a `bf16`.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de contexto o idioma del modelo base.
- El conjunto completo de idiomas soportados no está disponible; la evaluación de cuantización solo cubre inglés y coreano.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; los cambios se listan en `NOTICE`. Uso comercial permitido según la licencia, aunque conviene revisar las obligaciones de atribución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Las ejecuciones con imagen requieren `tensix-runner` `75a66da` o posterior; versiones anteriores pueden no soportar el modo multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio del modelo (enlace relativo en la model card)
