# austindixson/qwen4-35b-a3b-mlx-fused

## Resumen

Qwen4-35B-A3B MLX Port (nombre interno `qwen4-mlx-neon`) es una implementación de inferencia en MLX para el modelo Qwen/Qwen4-35B-A3B, publicada por el usuario austindixson. No se redistribuyen pesos: el repositorio es una release solo de código que implementa el runtime de inferencia optimizado para memoria unificada de Apple Silicon. El modelo base es un transformer híbrido de 40 capas que combina Gated DeltaNet (GDN) con Qwen Sparse Attention (QSA) en una arquitectura MoE de 35B parámetros totales y 3B activos, más una tabla n-gram PLE de 20B y una torre ViT de 27 capas para visión.

La relevancia de este port radica en las optimizaciones específicas para hardware Apple: tabla n-gram PLE con `np.memmap` de copia cero (mantiene ~11,5 GiB fuera de la RAM cableada, con pesos activos de 18,39 GiB frente a los 32,18 GiB del checkpoint completo en 4 bits), decodificación especulativa con rollback de caché híbrida, caché KV cuantizada a 8 bits afines y fusión de kernels de decodificación/prefill. Todas las cifras publicadas están medidas en un M1 Max de 64 GB con MLX 0.32.5.

El modelo está pensado para desarrolladores que quieran ejecutar un MoE de 35B en un Mac con memoria unificada, con soporte de decodificación especulativa (dflash2 y mtp), visión y contexto largo. La licencia del checkpoint base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas con Gated DeltaNet (GDN) + Qwen Sparse Attention (QSA) en MoE, más tabla n-gram PLE y torre ViT de 27 capas |
| Parametros totales | 35B (MoE) + 20B en tabla n-gram PLE + torre ViT de 27 capas |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 32K verificado en benchmarks (prefill medido a 4K, 16K y 32K) |
| Tipos de cuantizacion | Checkpoint 4-bit (32,18 GiB); KV cache full-attention en 8-bit afín (group_size=64); pesos activos 18,39 GiB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (checkpoint 4-bit descargable por separado; el repositorio no redistribuye pesos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido de 40 capas que alterna capas Gated DeltaNet (un mecanismo de espacio de estados, SSM) con capas de Qwen Sparse Attention (QSA) dentro de un bloque MoE. Solo 3B de los 35B parámetros están activos por token. Además incorpora una tabla n-gram PLE de 20B parámetros con 16 cabezas de 10M filas cada una, y una torre ViT de 27 capas para procesamiento de imágenes con deltas de imagen mRoPE.

El port MLX añade varias innovaciones de runtime. La tabla PLE se carga con `np.memmap` de copia cero y hashing splitmix64 en CPU, lo que la mantiene fuera de la RAM cableada de la GPU con exactitud bit a bit (diferencia máxima 0,0 en las 16 cabezas). El modo `QWEN4_FUSED=1` compila hyper-conexiones de 4 flujos, fusión elementwise de GDN/QSA/MoE y proyecciones fusionadas por fila con `S=1`. La caché KV de atención completa se cuantiza a 8 bits afines solo en las 10 capas QSA, manteniendo las claves del indexador en BF16 y los estados GDN nativos. La decodificación especulativa (`QWEN4_SPEC=dflash2|mtp`) usa rollback de caché híbrida sin lectura de pesos (replay de SSM GDN, cola conv/PLE y recorte QSA), política adaptativa de longitud de borrador y taps auxiliares DFlash2 en las capas 19, 23, 27, 31 y 35. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto con decodificación greedy y decodificación especulativa (dflash2 y mtp) con aceptación cercana a sin pérdidas.
- Razonamiento multi-paso y prompts de tipo chat, código y prosa (los tres conjuntos de prompts usados en los benchmarks).
- Generación de código: el benchmark `code_0` alcanza 67,26 tok/s con dflash2 y una tasa de aceptación del 61,7%.
- Soporte de tool calling: los benchmarks incluyen prompts de tipo tool en la validación G1 contra upstream.
- Visión: torre ViT de 27 capas con deltas de imagen mRoPE; smoke test con PNG sintéticos 384×384 verificando formas, colores y posiciones.
- Contexto largo: prefill medido hasta 32K tokens.
- Capacidades multilingües: no disponible.
- Etiquetas think: no se mencionan en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: ejecutar un MoE de 35B en un M1 Max de 64 GB gracias a la tabla PLE fuera de RAM cableada (18,39 GiB activos frente a 32,18 GiB del checkpoint completo).
- Generación de código asistida: usar dflash2 con prompts de código, donde se miden 67,26 tok/s y una aceptación del 61,7%, adecuado para autocompletado interactivo en el IDE.
- Chat multi-turno con contexto largo: aprovechar la caché KV de 8 bits que reduce el uso de memoria de atención completa un 46,88% a 4K, 16K y 32K, permitiendo conversaciones largas sin agotar memoria.
- Procesamiento de documentos con imágenes: la torre ViT de 27 capas permite tareas de comprensión visual combinadas con texto en el mismo runtime.
- Pipelines de agentes con tool calling: el soporte de prompts de tipo tool y la decodificación especulativa con rollback exacto facilitan flujos multi-paso con latencia reducida.
- Prefill de contextos largos en batch: el modo fusionado mejora el prefill un 34,38% a 4K, un 29,82% a 16K y un 13,97% a 32K, útil para resumir o analizar documentos extensos.
- Investigación en decodificación especulativa: el código expone políticas adaptativas de longitud de borrador, gates de tasa de aceptación y taps auxiliares, útil para experimentar con técnicas de aceleración.

## Benchmarks y rendimiento

Mediciones reales en Apple M1 Max 64 GB, MLX 0.32.5, Python 3.13.14, decodificación greedy, 512 tokens generados, n=3, sin crecimiento de swap.

| Configuración | Métrica | Antes | Después | Delta |
|---|---|---:|---:|---:|
| `QWEN4_FUSED=1` decode (512 tok) | tok/s | 34,61 | 38,56 | +11,41% |
| `QWEN4_FUSED=1` prefill 4K | tok/s | 317,73 | 426,98 | +34,38% |
| `QWEN4_FUSED=1` prefill 16K | tok/s | 325,34 | 422,35 | +29,82% |
| `QWEN4_FUSED=1` prefill 32K | tok/s | 365,78 | 416,89 | +13,97% |
| `QWEN4_KV_BITS=8` KV 4K | MiB | 80,0 | 42,5 | −46,88% |
| `QWEN4_KV_BITS=8` KV 16K | MiB | 320,0 | 170,0 | −46,88% |
| `QWEN4_KV_BITS=8` KV 32K | MiB | 640,0 | 340,0 | −46,88% |
| `QWEN4_SPEC=dflash2` media | tok/s | 38,75 | 51,38 | +32,59% |
| `QWEN4_SPEC=dflash2` código | tok/s | 38,93 | 67,26 | +72,77% |
| `QWEN4_SPEC=dflash2` chat | tok/s | 38,33 | 43,28 | +12,91% |
| `QWEN4_SPEC=dflash2` prosa | tok/s | 38,98 | 43,60 | +11,85% |

Tabla de corrección:

| Puerta | Ámbito | KL medio (nats) | Top-1 | SHA greedy |
|---|---|---:|---:|---|
| PLE memmap vs QuantizedEmbedding | 16 cabezas reales, 777 tok | 0,000000 | 1,0000 | bit-exacto |
| G1 vs upstream mlx-lm | 8 prompts, 256 tok | 0,000000 | 1,0000 | 8/8 exacto |
| G3 sanity | 40 capas + logits | — | — | 40/40 finito |
| `QWEN4_FUSED=1` vs sin fusión | 8 prompts, 512 tok | 0,000000 | 1,0000 | 8/8 SHA256 |
| `QWEN4_KV_BITS=8` 4K | 128 posiciones | 0,001677 | 1,0000 | no exacto |
| `QWEN4_KV_BITS=8` 8 prompts | 2.048 posiciones | 0,0356 (mediana 0,0022) | 0,9590 | no exacto |
| `QWEN4_SPEC=dflash2` | 3 prompts, 512 tok | 0,00192–0,09983 | 87,5–99,2% | 0/3 SHA |
| `QWEN4_SPEC=mtp` | 3 prompts, 512 tok | 0,00286–0,12046 | 84,4–97,7% | 0/3 SHA |

## Requisitos de hardware

- VRAM/RAM unificada: pesos activos 18,39 GiB frente a 32,18 GiB del checkpoint completo en 4 bits; tabla PLE de ~11,5 GiB mantenida fuera de la RAM cableada mediante `np.memmap`.
- Hardware medido: Apple M1 Max de 64 GB con memoria unificada y 0,0 MB de crecimiento de swap.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M1 Max 64 GB es la configuración de referencia); no se proporcionan datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 64 GB de memoria unificada; no se dispone de datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: runtime MLX propio (`qwen4-mlx-neon`), con variables de entorno `QWEN4_FUSED`, `QWEN4_KV_BITS` y `QWEN4_SPEC`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 38,56 tok/s en decode fusionado, 51,38 tok/s de media con dflash2, prefill de 426,98 tok/s a 4K y 416,89 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE + 20B PLE | 3B | hasta 32K verificado | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Este port MLX | 35B MoE + 20B PLE | 3B | hasta 32K verificado | Apache 2.0 | Solo código en este repositorio |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no redistribuye pesos: es una release solo de código; hay que descargar el checkpoint 4-bit y los drafters opcionales desde sus repositorios oficiales.
- La decodificación especulativa es casi sin pérdidas pero no bit a bit: 0/3 coincidencias SHA greedy, con diferencias de 1 ULP BF16 en el kernel `qmm` de MLX con `S>1` frente al `qmv` con `S=1`, que se acumulan en 40 capas MoE y pueden invertir tokens casi empatados.
- La caché KV de 8 bits no es exacta: KL medio de 0,0356 y top-1 del 95,90% en 2.048 posiciones; KL de 0,001677 en 4K.
- El modo dflash2 en prosa tiene KL de 0,09983 y top-1 del 87,5%, el peor caso entre los prompts medidos.
- Solo se han publicado mediciones en Apple M1 Max 64 GB; el rendimiento en otros chips Apple Silicon o en GPUs NVIDIA no está documentado.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura de idiomas del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse en el repositorio del checkpoint base.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un estado muy temprano y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/austindixson/qwen4-35b-a3b-mlx-fused
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream mlx-lm (referencia `qwen4_exp`, commit `9e1accb`): no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada
