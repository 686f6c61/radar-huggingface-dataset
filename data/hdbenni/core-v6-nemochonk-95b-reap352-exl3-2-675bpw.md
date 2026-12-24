# hdbenni/Core-v6-NemoChonk-95B-REAP352-EXL3-2.675bpw

## Resumen

Este repositorio contiene una cuantización quirúrgica de precisión mixta (EXL3, 2,675 bpw efectivos) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario hdbenni bajo el identificador `hdbenni/Core-v6-NemoChonk-95B-REAP352-EXL3-2.675bpw`. Se trata de un modelo de generación de texto de arquitectura híbrida MoE con 40 bloques y 72 subcapas, sobre el que se ha aplicado una poda de expertos por dominio mediante REAP (de 512 a 352 expertos por capa, 9.856 expertos en el tronco) antes de cuantizar con EXL3 half-bit y la receta "Opus-#14".

El modelo se publica como núcleo base congelado y limpio (`Core_0`), sin ajuste fino supervisado ni desensurado integrado en los pesos, y con el vocabulario Tekken recortado de 262.144 a 147.456 tokens. Está pensado como pieza de investigación para el ecosistema MegaSlot, no como un checkpoint listo para producción.

Es relevante ahora precisamente por su carácter experimental: documenta una metodología concreta de poda y cuantización agresiva de un MoE grande, pero el propio autor advierte de que el checkpoint está incompleto (cabecera especulativa MTP sin exportar, diagnóstico de recuperación OPD marcado como `INCOMPLETE` y evaluación limitada a un conjunto de humo de n=19 pares).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (40 bloques / 72 subcapas: 32 GDP-H3, 8 NoPE-DSA; 28 capas MoE, 4 densas, 8 FFN-free GDP; dim=3072, hidden_dim=12288, top-10, latent_dim=768) |
| Parametros totales | No disponible (el autor no da el recuento total; el recuento de parámetros del repo está sin verificar y no debe inferirse de él) |
| Parametros activos | 7B (según el nombre del modelo base `A7B`) |
| Longitud de contexto | No disponible como cifra formal; el vocabulario y las pruebas mencionadas aluden a pruebas needle de 256K no ejecutadas aún |
| Tipos de cuantizacion | EXL3 half-bit 2,5/3,0 bpw con RTAQ (0 % de expertos en 2 bits; 2,6406 bpw de media RTAQ); columna vertebral "Opus-#14" con mezcla de 4b GDP, 5b DSA, 8b DSA KV, 16b BF16 indexador, 5b compartido/denso, 8b puente latente y 6b lm_head |
| Idiomas soportados | Inglés y alemán (`en`, `de`) |
| Licencia | Otra (`other`; no se detallan los términos en la información disponible) |
| Formato de pesos | Safetensors con clave `nefon` / formato `nemochonk_exl3_v5` (hadamard_size=128, codebook=mul1), 6 shards y 80.843 tensores |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de 40 bloques y 72 subcapas que combina bloques GDP-H3, subcapas NoPE-DSA y 28 capas MoE con enrutamiento top-10, además de 4 capas densas y 8 bloques GDP sin FFN. La dimensión del modelo es 3072, la oculta 12288 y el espacio latente 768. Sobre esta base, el autor aplica poda REAP por dominio reduciendo de 512 a 352 expertos por capa (9.856 en el tronco, con 5 capas estrechadas a 3328-3968 y 23 a 4096) y posteriormente cuantiza con EXL3 half-bit y RTAQ. La precisión de la columna vertebral sigue un reparto quirúrgico: 4 bits para GDP, 5 para DSA y capas compartidas/densas, 8 para KV de DSA y el puente latente, 16 en BF16 para el indexador DSA y 6 bits para el `lm_head`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF/DPO. Sí se indica explícitamente que el checkpoint no tiene desensurado integrado (`decensor_baked: false`) ni ajuste supervisado, y que el vocabulario se ha recortado de 262.144 a 147.456 tokens con un mapa externo `vocab_trim_map.json`, conservando `tekken.json`. La cabecera especulativa MTP (`FastMTP-v6-208`, 3 bits) está presupuestada pero no exportada en estos shards.

## Capacidades

- Generación de texto en inglés y alemán.
- Razonamiento y generación de código: no hay evaluación formal publicada en la información disponible, por lo que las capacidades reales en estas tareas están sin verificar.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: restringidas a inglés y alemán según las etiquetas del repositorio.
- Encoder de visión complementario (`companion/vision_mmproj_bf16.safetensors`, 3,31 GB / 3,08 GiB) que no consume VRAM si no se carga.
- Modo de pensamiento ("thinking") y Directrices de razonamiento definidos en tiempo de ejecución por el motor MegaSlot (Slot liviano de "Living-Core Thinking"), no integrados en los pesos.
- Características de velocidad (TurboChip v3, salida anticipada en grafo, CLM K=7, rewind FP32 en límites de turno) residen en el motor MegaSlot, no en el checkpoint.

## Casos de uso

- Investigación sobre cuantización extrema de MoE: el repositorio sirve como referencia reproducible para estudiar el impacto de podar de 512 a 352 expertos por capa y cuantizar a 2,675 bpw efectivos en un MoE de 95B (7B activos).
- Experimentación con el motor MegaSlot: permite probar las funciones de servicio (TurboChip v3, salida anticipada en grafo, cartuchos LoRA por slot) sobre un núcleo base congelado y limpio.
- Evaluación comparada de pérdidas de diagonalización: el autor mide la descomposición de pérdida en 568 trazas emparejadas (212.679 tokens puntuados) sobre RTX PRO 6000 Blackwell, útil para calibrar recetas de cuantización.
- Generación de texto en inglés y alemán en entornos de prueba privados: el modelo está etiquetado como privado y con evaluación limitada a un conjunto de humo de 19 pares, lo que lo hace apto para pruebas internas, no para servicio público.
- Estudio de recorte de vocabulario: el mapa `vocab_trim_map.json` de 262.144 a 147.456 tokens permite analizar el efecto del recorte en idiomas no latinos o en tokens de código.
- Integración multimodal experimental: el encoder de visión complementario permite montar pruebas de imagen-texto sin penalizar VRAM cuando no se usa el componente visual.
- Reproducción de la línea NemoChonk: el checkpoint forma parte de una estirpe documentada (v5 y v6) y se puede usar para comparar con `Swift-NemoChonk-95B-v5-EXL3-2.1bpw`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. El autor indica explícitamente que GSM8K, AA-Omniscience, la prueba de terminación de 600 prompts, needle de 256K y SWE-bench no se han ejecutado sobre `Core v6`. La única medición reportada es un conjunto de humo emparejado de n=19 en una RX 7900 XTX, y un diagnóstico de recuperación OPD en etapa 3 marcado como `INCOMPLETE` (KL_trunk/KL_0 = 1,0948 > 0,10; kl_corr = 0,4183 > kl_0 = 0,3581).

| Prueba | Estado | Resultado |
|---|---|---|
| GSM8K | No ejecutado | No disponible |
| AA-Omniscience | No ejecutado | No disponible |
| Terminación (600 prompts) | No ejecutado | No disponible |
| Needle 256K | No ejecutado | No disponible |
| SWE-bench | No ejecutado | No disponible |
| Conjunto de humo (RX 7900 XTX) | Ejecutado, n=19 pares | Sin cifras publicadas |
| Recuperación OPD etapa 3 | `INCOMPLETE` | KL_trunk/KL_0 = 1,0948; kl_corr = 0,4183 |

## Requisitos de hardware

- VRAM estimada: el payload de tensores ocupa 23,6 GB (21,98 GiB) y el repo completo 30,8 GB. El autor no publica una cifra formal de VRAM en inferencia; dado el tamaño del payload, cabe en GPUs de 32 GB o más y con holgura en 48-96 GB. Las cifras exactas no están disponibles.
- GPUs recomendadas: el autor ha medido la descomposición de pérdida en una NVIDIA RTX PRO 6000 Blackwell (96 GB) y la evaluación de humo en una AMD RX 7900 XTX (24 GB).
- GPU de consumo: posible en tarjetas de 32 GB o más; no hay datos publicados para 16 GB o 24 GB con esta cuantización concreta.
- Opciones de despliegue: NO es compatible de fábrica con llama.cpp, vLLM, SGLang, transformers ni ExLlamaV3 estándar. Para servicio en vivo requiere el motor MegaSlot (repositorio `BenjaminHornung/MegaSlot`, rama `feat/nemochonk-engine`). Para entrenamiento, evaluación o fold-back en PyTorch se usa `nemochonk_torch/exl3_loader.py` con cargador de trellis half-bit 1,5/2,5/3,5 bpw y transformadas Hadamard-128.
- Latencia y throughput: no disponibles. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base original) | 95B (7B activos) | No disponible | MXFP4, safetensors, 4 shards, 58,98 GiB | No disponible | Público |
| `hdbenni/Swift-NemoChonk-95B-v5-EXL3-2.1bpw` | 95B (7B activos), 416-480 expertos por capa | No disponible | EXL3-v5, 7 shards, 22,98 GiB, incluye FastMTP-v5-208 | Otra | Público |
| `hdbenni/Core-v6-NemoChonk-95B-REAP352-EXL3-2.675bpw` (este repo) | 95B (7B activos), 352 expertos por capa | No disponible | EXL3-v5 half-bit, 6 shards, 23,6 GB, sin MTP | Otra | Privado |

No se dispone de comparativas frente a otros modelos fuera de la estirpe NemoChonk. Las diferencias clave entre v5 y v6 son la poda adicional de expertos (de 416-480 a 352 por capa), la receta de cuantización quirúrgica Opus-#14, la ausencia de la cabecera MTP en los shards actuales y la visibilidad privada del repositorio.

## Limitaciones y advertencias

- Incompatibilidad de fábrica con los motores estándar (llama.cpp, vLLM, SGLang, transformers, ExLlamaV3): requiere MegaSlot en servicio y un cargador específico para PyTorch.
- Checkpoint privado y con recuento de parámetros sin verificar: los datos de parámetros del repositorio no deben usarse para inferir tamaño de pesos ni VRAM.
- Cabecera especulativa MTP ausente en los 6 shards actuales (`mtp_export.present: false`), por lo que no funciona la decodificación especulativa nativa hasta que se exporte `FastMTP-v6-208`.
- Diagnóstico de recuperación OPD en etapa 3 marcado como `INCOMPLETE` con KL_trunk/KL_0 = 1,0948 y kl_corr = 0,4183 > kl_0 = 0,3581, lo que sugiere degradación de calidad tras la cuantización.
- Evaluación muy limitada: solo un conjunto de humo de n=19 pares en RX 7900 XTX; no hay GSM8K, AA-Omniscience, terminación de 600 prompts, needle de 256K ni SWE-bench.
- Idioma restringido a inglés y alemán; no se documenta cobertura de otros idiomas.
- Vocabulario recortado a 147.456 tokens frente a los 262.144 originales: puede degradar idiomas no latinos y tokens especiales; requiere el mapa `vocab_trim_map.json`.
- Licencia `other` sin términos explícitos en la información disponible: hay que consultar el repositorio antes de cualquier uso comercial.
- Riesgo de alucinación no cuantificado; al ser un núcleo base sin ajuste supervisado ni alineación documentada, la fiabilidad en instrucciones no está garantizada.
- El modelo se describe como núcleo base congelado (`Core_0`) sin SFT ni desensurado; cualquier función de "thinking" o LoRA de cartucho se aplica en tiempo de ejecución desde el motor, no está en los pesos.
- Repositorio marcado como privado, con solo 11 descargas y 0 likes en el momento de la consulta: el soporte de la comunidad y la documentación adicional son escasos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hdbenni/Core-v6-NemoChonk-95B-REAP352-EXL3-2.675bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Referencia congelada v5: https://huggingface.co/hdbenni/Swift-NemoChonk-95B-v5-EXL3-2.1bpw
- Motor MegaSlot: https://github.com/BenjaminHornung/MegaSlot
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
