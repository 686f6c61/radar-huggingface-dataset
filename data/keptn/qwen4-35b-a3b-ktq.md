# keptn/qwen4-35b-a3b-ktq

## Resumen

Qwen4-35B-A3B KTQ es una cuantización mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal desarrollado por el equipo Qwen de Alibaba. La versión publicada por el usuario keptn no es un modelo nuevo entrenado desde cero, sino un contenedor de pesos cuantizados en formato KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 con codebook `mad`), diseñado específicamente para el motor de inferencia Radiance v2.6.0 a través del plugin radiance-ktq. El objetivo es reducir el peso del modelo desde los 105,85 GiB del checkpoint BF16 hasta 41,65 GiB, manteniendo una fidelidad de distribución muy alta respecto al original.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B (arquitectura MoE con 40 capas y 256 expertos enrutados por capa, soporte multimodal de visión y vídeo, y decodificación especulativa integrada); por otro, describe una técnica de cuantización poco habitual que combina trellis coding con un solver exacto de mochila (knapsack) para asignar bitrates por capa a lo largo de la frontera de Pareto calidad-tamaño. El resultado es un artefacto listo para desplegar en GPUs de 32 GiB (una o dos, según TP) con contexto declarado de hasta 1.048.576 tokens.

Es importante subrayar que no se dispone de información sobre el pipeline, los idiomas soportados ni datos de entrenamiento del modelo base en la información proporcionada; esta ficha se limita a lo que la model card y los metadatos de Hugging Face permiten afirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B), cuantizado en KTQ-v1 (EXL3-V3, codebook `mad`) |
| Parámetros totales | no disponible (el nombre indica 35B, no confirmado en la información) |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado) |
| Longitud de contexto | hasta 1.048.576 tokens según configuración de ejemplo (`max-model-len: 1048576`) |
| Tipos de cuantización | KTQ-v1 mixto: expertos enrutados ~4.644 bpw promedio; tronco denso y expertos compartidos en int8 rotado (`fwht128`, `i8a8h`); Hyper-Connections en BF16; LM head int8 (group=128); PLE/n-gram en FP8 E4M3; torres visión+vídeo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor Radiance), no safetensors ni GGUF |
| Tamaño exacto | 41,65 GiB (44.719.276.032 bytes) para el tier `m464` |
| VRAM de pesos (TP1 / TP2) | 21,98 GiB / 12,09 GiB por tarjeta |
| RAM de host (PLE + embeddings) | 20,02 GiB |
| Decodificación especulativa | DFlash2 integrado, int8 rotado, 7 tokens especulativos |
| Modelo base | Qwen/Qwen4-35B-A3B (rev 849378c8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, según detalla la model card. Incluye componentes densos (tronco y expertos compartidos), Hyper-Connections (`mix_down`, `mix_up`, `inject_w`), un LM head separado, una tabla de Per-Layer Embeddings (PLE / n-gram) y torres multimodales de visión y vídeo con pesos temporales de parches. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de esta publicación no está en el entrenamiento sino en la cuantización. KTQ (Knapsack Trellis Quant) combina cuantización trellis con pasos fraccionarios de 1/8 bpw sobre el codebook `mad` y un solver exacto de programación dinámica tipo mochila que asigna bitrate por capa maximizando calidad para un tamaño dado. Los expertos enrutados se cuantizan con precisión mixta resuelta sobre una escalera limpia de 0,25 bpw; el tronco denso usa int8 rotado con transformada FWHT de 128; las Hyper-Connections se mantienen íntegramente en BF16 (sin cuantización FP8); el LM head va en int8 sin rotar con escala BF16; la tabla PLE se fija en FP8 E4M3 y reside en RAM de host (19,07 GiB) sin ocupar VRAM; y las torres multimodales permanecen en BF16 (852 MiB). El contenedor incluye además un drafter DFlash2 para decodificación especulativa con acoplamiento y verificación por traversal.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal: visión y vídeo, con torres dedicadas en BF16 y pesos temporales para parches de vídeo.
- Decodificación especulativa integrada (DFlash2, 7 tokens especulativos) para acelerar la generación.
- Soporte de contexto largo: hasta 1.048.576 tokens en la configuración de referencia (reducible a 262.144-524.288 en una sola GPU de 32 GiB).
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información disponible.
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Procesamiento de audio: no disponible.

## Casos de uso

- Inferencia multimodal de documentos: el modelo puede procesar imágenes y texto conjuntamente gracias a las torres de visión en BF16, útil para extracción de información de capturas, formularios o diagramas en pipelines de digitalización.
- Análisis de vídeo con contexto largo: los pesos temporales de parches de vídeo y la ventana de hasta 1M tokens permiten resumir o indexar secuencias extensas en un solo pase, adecuado para monitorización o archivística.
- Asistentes conversacionales de contexto extenso: con `max-model-len` configurable hasta 1.048.576, encaja en escenarios de atención al cliente o análisis de expedientes donde el historial completo debe permanecer en contexto.
- Despliegue en hardware de gama alta de consumo o profesional: con 21,98 GiB de pesos en TP1, cabe en GPUs de 32 GiB (por ejemplo, RDNA4/ROCm según los tags), lo que permite servir el modelo en estaciones de trabajo sin clúster.
- Servicio multi-usuario con decodificación especulativa: el drafter DFlash2 integrado y `max-num-seqs: 8` permiten atender varias peticiones concurrentes con latencia reducida en comparación con decodificación autoregresiva pura.
- Investigación en cuantización: el contenedor y su receta publicada sirven como referencia reproducible para estudiar el impacto de KTQ frente a BF16 con métricas KL y perplejidad documentadas.
- Evaluación de fidelidad de cuantización: los benchmarks `eval160_v2` y `wikitext-2` incluidos permiten comparar tiers (`m464`, y futuros `m379`, `m614`, `m523`, `m401`) antes de fijar un despliegue en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card. Referencia: BF16 del modelo base (105,85 GiB).

**Benchmark diverso de 155 documentos (`eval160_v2`, 204.288 posiciones):**

| Modelo | Tamaño | KV | KL media | Delta vs BF16 | KL mediana | KL p99 | KL p99,9 | Top-1 | Delta Top-1 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| Radiance BF16 | 105,85 GiB | bf16 | 0,01364 | +0,00000 | 0,00323 | 0,1533 | 0,7463 | 95,65% | +0,00 pp |
| ktq-v1-m464 | 41,65 GiB | bf16 | 0,02113 | +0,00749 | 0,00534 | 0,2436 | 1,0373 | 94,60% | -1,05 pp |
| ktq-v1-m464 | 41,65 GiB | i8 | 0,02152 | +0,00788 | 0,00535 | 0,2488 | 1,0574 | 94,64% | -1,01 pp |

**Benchmark `wikitext-2-raw-v1` (488 chunks, 296.565 posiciones, PPL referencia = 8,3837):**

| Modelo | Tamaño | KV | KL media | KL mediana | KL p99 | KL p99,9 | Top-1 | PPL (cand/ref) | PPLx |
|---|---:|---|---:|---:|---:|---:|---:|---|---:|
| Radiance BF16 | 105,85 GiB | bf16 | 0,00000 | 0,00000 | 0,0000 | 0,0000 | 100,00% | 8,3837 / 8,3837 | 1,0000x |
| ktq-v1-m464 | 41,65 GiB | bf16 | 0,03950 | 0,01274 | 0,4411 | 1,5103 | 91,96% | 8,3894 / 8,3837 | 1,0007x |
| ktq-v1-m464 | 41,65 GiB | i8 | 0,03959 | 0,01280 | 0,4432 | 1,5447 | 91,98% | 8,3970 / 8,3837 | 1,0016x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 21,98 GiB por tarjeta en TP1; 12,09 GiB por tarjeta en TP2.
- RAM de host: 20,02 GiB para PLE + embeddings (la tabla PLE se fija en host, 0 GiB de VRAM).
- GPU recomendadas: una o dos GPUs de 32 GiB (el ejemplo usa `tp: 2` con `p2p: on` y `tp-wire: exact`); los tags mencionan ROCm y RDNA4, lo que orienta a GPUs AMD de esa generación. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo/profesional de 32 GiB en TP1; en TP2 se reduce a ~12 GiB por tarjeta.
- Motor de despliegue: exclusivamente Radiance v2.6.0 con el plugin radiance-ktq (`ktq-2.6.0-r0.6.0` o superior) y los kernels `libr4d_qwen4moe,libr4d,libavx,ktqi,spechub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Contexto máximo recomendado: 1.048.576 tokens con TP2; 262.144-524.288 en una sola GPU de 32 GiB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación más directa posible es entre el propio modelo base y sus tiers de cuantización:

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Qwen4-35B-A3B (BF16) | 105,85 GiB | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| ktq-v1-m464 (esta ficha) | 41,65 GiB | hasta 1.048.576 | Apache 2.0 | Hugging Face (keptn/qwen4-35b-a3b-ktq) |
| ktq-v1-m379 / m614 / m523 / m401 | no disponible | no disponible | Apache 2.0 | Anunciados, pendientes de verificación |

## Limitaciones y advertencias

- Dependencia fuerte del motor Radiance v2.6.0 y del plugin radiance-ktq; no es un formato portable a vLLM, llama.cpp u Ollama.
- El formato `.rad` no es safetensors ni GGUF; requiere herramientas específicas para su manipulación.
- Solo está disponible el tier `m464`; los tiers `m379`, `m614`, `m523` y `m401` están anunciados pero no verificados.
- La cuantización introduce una degradación medible: +0,00749 de KL media y -1,05 pp de Top-1 en `eval160_v2`; en `wikitext-2` el PPLx es 1,0007x (bf16 KV) y 1,0016x (i8 KV).
- El uso de KV en i8 añade una pequeña pérdida adicional frente a bf16 (KL media 0,02152 vs 0,02113 en `eval160_v2`).
- La tabla PLE reside en RAM de host (20,02 GiB), lo que condiciona el dimensionado del servidor más allá de la VRAM.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y las atribuciones indicadas en la sección de créditos de radiance-ktq.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Verificar la integridad de las descargas con `sha256sum -c SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Créditos y atribuciones: https://codeberg.org/keptn42/radiance-ktq#credits-and-acknowledgments
