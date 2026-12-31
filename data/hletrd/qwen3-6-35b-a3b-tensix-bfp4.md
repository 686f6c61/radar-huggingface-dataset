# hletrd/Qwen3.6-35B-A3B-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tensix-BFP4 es una exportación cuantizada en formato block floating point (`bfloat4_b`) del modelo multimodal Qwen3.6-35B-A3B de Qwen, empaquetada en teselas (tiles) para su ejecución en aceleradores NPU Tenstorrent Tensix mediante el runtime `tensix-runner`. El autor de la conversión es el usuario de Hugging Face `hletrd`, y la model card referencia el proyecto Xylolabs (`tensix-bfp-gptq`, `tensix-runner`, `tensix-kernels`). El objetivo es permitir la inferencia de un modelo de 35.000 millones de parámetros con arquitectura MoE (35B-A3B, es decir, aproximadamente 3.000 millones activos por token, según la nomenclatura del modelo base) sobre hardware Tenstorrent Blackhole/Wormhole en lugar de GPUs convencionales.

La relevancia de esta ficha radica en que el artefacto no es un checkpoint de PyTorch estándar, sino un formato específico de hardware: los pesos están empaquetados en tiles Tensix con cuantización BFP4 en atención, DeltaNet, expertos enrutados y compartidos, mientras que el resto de capas permanece en `bf16`. El repo ocupa 23,6 GB, con una calidad medida de KL media de 0,05013 frente al modelo base sobre 8.188 posiciones de texto plano en inglés y coreano.

El pipeline declarado es `image-text-to-text`, por lo que el modelo base soporta entrada de imagen además de texto. La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales reseñadas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y atención (según model card y model base); exportación en tiles Tensix con cuantización block floating point |
| Parametros totales | No disponible (nombre del modelo base: 35B; recuento de parámetros sin verificar por el autor) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos, dato no verificado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point BFP4) en atención, DeltaNet, expertos enrutados y compartidos; resto en `bf16` |
| Idiomas soportados | No disponibles (la medición de KL cubre inglés y coreano: WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetado en `bfp4-packed/` (tiles Tensix); descomprimible a `bf16` |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del checkpoint Qwen/Qwen3.6-35B-A3B, que según la model card emplea atención, capas DeltaNet y una mezcla de expertos (routed + shared experts). La conversión aplica cuantización block floating point de 4 bits (`bfloat4_b`) a las capas de atención, DeltaNet y expertos, manteniendo en `bf16` el resto de componentes. Los tensores se reempaquetan en tiles Tensix para que el runtime `tensix-runner` (versión v0.4.0 o superior) y los kernels de `tensix-kernels` puedan ejecutarlos directamente en NPUs Tenstorrent.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La cuantización reporta una KL media de 0,05013 sobre 8.188 posiciones de texto plano (WikiText-2 y Wikipedia en coreano), lo que da una medida objetiva de la fidelidad respecto al modelo original. La model card enlaza un `BENCHMARKS.md` con tablas completas que no aparecen reproducidas en la información disponible.

## Capacidades

- Generación de texto y procesamiento de entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`).
- Inferencia en decodificación simple (plain decode) con trazas `--kernels` en Blackhole p300c; la model card reporta coincidencia 32/32 con ejecución eager en configuraciones de 1, 2 y 4 chips.
- Soporte de ejecución multi-chip con paralelismo tensor (TP2, TP4) en `tensix-runner`.
- Ejecución en NPUs Tenstorrent mediante `tensix-runner`, `tensix-kernels` y `oTensix` (nombre corto `qwen3.6:35b-a3b`).
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, tool calling, agentes) no están documentadas en la información proporcionada; deben consultarse en la model card de Qwen/Qwen3.6-35B-A3B.

## Casos de uso

- Inferencia en NPUs Tenstorrent Blackhole: el formato `bfp4-packed` está diseñado para ejecutarse directamente en chips Blackhole p300c con `tensix-runner v0.4.0`, permitiendo desplegar un MoE de ~35B en hardware de 180 W TDP con throughput medido de 80–117 tok/s según número de chips.
- Despliegue multi-chip con paralelismo tensor: el soporte TP2 y TP4 permite escalar el throughput de 80 hasta 117 tok/s (steady) repartiendo el modelo entre 2 o 4 chips, útil en nodos TT-QuietBox 2.
- Investigación en cuantización block floating point: el modelo sirve como caso de estudio reproducible para evaluar la pérdida de calidad de BFP4 (KL 0,05013) frente a otros esquemas como GPTQ o AWQ en el mismo modelo base.
- Integración en `oTensix` y flujos `tt-forge`: la model card indica que el modelo se puede lanzar como `qwen3.6:35b-a3b` con `--kernels`, encajando en pipelines de compilación y despliegue de Tenstorrent.
- Evaluación de eficiencia energética: los datos de energía por token (0,606 J/tok en 1 chip; 0,952 en 2 chips; 1,573 en 4 chips) permiten comparar costes energéticos frente a GPU en tareas de generación de texto.
- Conversión y desarrollo con Hugging Face Transformers: el paquete `tensix-bfp-gptq` permite descomprimir a `bf16` (`python -m tensix_bfp.packed unpack`) para ejecutar el modelo en Transformers o para servir de base a nuevas cuantizaciones.
- Experimentación con entrada multimodal en Blackhole: la model card indica que la inferencia imagen+texto (`--image`) está soportada en Blackhole con `tensix-runner v0.4.0` o superior, lo que permite prototipar tareas de visión-lenguaje sobre NPU.

## Benchmarks y rendimiento

Datos medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, plain decode, `ttnn 0.83.0`, `tensix-runner` con trazas `--kernels`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

Calidad de cuantización: KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano).

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para este artefacto; la model card remite a `BENCHMARKS.md` para las tablas completas.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent, específicamente Blackhole p300c (TT-QuietBox 2) y Wormhole por la nomenclatura de la plataforma; no es un formato para GPU.
- VRAM estimada: no aplica directamente, pero el repo ocupa 23,6 GB; el despliegue de referencia usa 1, 2 o 4 chips en TP, por lo que el reparto de memoria depende de la configuración.
- Consumo medido: 54,8 W (1 chip), 103,1 W (2 chips, TP2) y 183,9 W (4 chips, TP4).
- Ejecución en un solo chip: sí, `bfp4-packed/` se ejecuta con `--chips 1` a 90,53 tok/s steady.
- Opciones de despliegue: `tensix-runner` v0.4.0 o posterior con `tensix-kernels` (rama v0.4.0), `oTensix` (nombre corto `qwen3.6:35b-a3b`), y descompresión a `bf16` para Transformers mediante `tensix-bfp-gptq`.
- Latencia y throughput: pp512 de 1.958–2.906 tok/s; decodificación tg128 entre 80,31 y 104,99 tok/s; estado estable (Steady) entre 90,53 y 116,97 tok/s según configuración.
- La primera ejecución compila kernels y tarda más, según la model card.
- La inferencia multimodal con `--image` requiere `tensix-runner` v0.4.0 o posterior en Blackhole.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.6-35B-A3B-Tensix-BFP4 (este) | 35B totales (recuento sin verificar), ~3B activos según nombre | No disponible | 80–117 tok/s en Blackhole; KL 0,05013 | Apache 2.0 | Hugging Face, 31 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos (según nombre) | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face (referenciado) |
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix | Mismo modelo base cuantizado | No disponible | Mismas métricas de Blackhole citadas en su card | Apache 2.0 | Hugging Face (referenciado en la model card) |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Formato específico de hardware: los pesos en `bfp4-packed/` requieren `tensix-runner` v0.4.0 o superior y, para las trazas optimizadas, `tensix-kernels` y `ttnn 0.83.0`; no son cargables directamente por Transformers sin descompresión a `bf16`.
- La cuantización BFP4 introduce una pérdida de fidelidad medida de KL 0,05013; la calidad en tareas concretas no está documentada en la información disponible.
- El recuento de parámetros no está verificado por el autor, por lo que no se debe inferir tamaño de pesos o memoria a partir de él.
- El modelo base pertenece a la familia Qwen3.6; conviene revisar la model card de Qwen/Qwen3.6-35B-A3B para sesgos, alucinaciones, longitud de contexto y restricciones de uso específicas, no detalladas aquí.
- Idiomas soportados no disponibles; la única evidencia de multilingüismo es la medición de KL sobre inglés y coreano.
- Los benchmarks de calidad y tareas no están publicados en la información disponible; solo se ofrecen métricas de rendimiento en Blackhole.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El soporte multimodal (`--image`) está declarado para Blackhole con `tensix-runner` v0.4.0 o posterior; en versiones anteriores no está garantizado.
- La licencia Apache 2.0 proviene del modelo base y los cambios están recogidos en `NOTICE`; no se identifican restricciones adicionales en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model card referenciada en el prompt de inicio rápido: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels` (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Herramientas de cuantización/desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `oTensix`: https://github.com/XylolabsInc/oTensix
- Tablas completas de benchmarks (referenciado, no incluido en el prompt): `./BENCHMARKS.md`
- Licencia: `LICENSE`; cambios: `NOTICE` (referenciados en la model card)
