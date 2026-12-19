# Dave-Lab/Qwen4-35B-A3B-Unbound-StyleTune-Gufo-GGUF

## Resumen
`Dave-Lab/Qwen4-35B-A3B-Unbound-StyleTune-Gufo-GGUF` es una cuantización GGUF mixta Q4_K_XL del modelo fusionado `nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune`, preparada por Dave-Lab específicamente para AMD Strix Halo (`gfx1151`) mediante el runtime Gufo. Se trata de un modelo de arquitectura MoE (35B parámetros totales, ~3B activos según el nombre A3B) orientado a roleplay, escritura creativa y conversación sin censura, construido sobre Qwen4-35B-A3B.

La ficha técnica incluye un head MTP (multi-token prediction) integrado (`blk.40.*`) para decodificación especulativa y un proyector de visión BF16 opcional (`mmproj-BF16.gguf`) que habilita capacidades multimodales. El repo ocupa 37,7 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que empaqueta un modelo de 35B MoE en un formato GGUF compatible con `llama.cpp` y con Gufo, permitiendo ejecutar inferencia local con decodificación especulativa y visión en hardware de consumo tipo Strix Halo, donde las cuantizaciones convencionales no siempre respetan los requisitos de tensores del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), head MTP integrado, proyector de visión tipo `clip` / `qwen3vl_merger` |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); ~35B según el nombre del modelo |
| Parametros activos | ~3B (indicado por "A3B" en el nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q4_K`, `IQ4_NL`, `Q6_K`, `Q8_0`, `BF16`, `F32` (mezcla por tensor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal `Q4_K_XL` de 36,75 GB + `mmproj-BF16.gguf` de 0,90 GB) |

## Arquitectura y entrenamiento
El modelo base es un MoE Qwen4-35B-A3B fusionado en BF16 por `nsrag2030` a partir de `nokeepai/Qwen4-35B-A3B-Unbound` v1.4 y un blend `0.80 / 0.20` del `lm_head` de `Gryphe/Qwen4-35B-A3B-StyleTune`, sobre `Qwen/Qwen4-35B-A3B`. La cuantización de Dave-Lab emplea `llama-quantize` con `--allow-requantize --imatrix`, usando una importance matrix de 316 chunks × 2048 tokens (incluyendo calibración de la capa MTP) procedente de `mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF`.

La receta de cuantización respeta la whitelist de tensores de Gufo (`weights.cpp` de la familia `qwen4exp_model`, sin `Q5_0`, `Q4_0` ni `IQ*` en expertos enrutados): `token_embd.weight` y `output.weight` en `Q8_0`, head MTP (`blk.40.*`) en `Q8_0` con hyper-connection/indexer en `BF16`, atención/SSM/expertos compartidos en `Q8_0`, tabla PLE/Engram en `IQ4_NL`, y expertos enrutados con `ffn_down_exps` en `Q6_K` y `ffn_gate_exps`/`ffn_up_exps` en `Q4_K`. Las dimensiones de tensor se normalizan a 1D-3D eliminando `1`s finales para compatibilidad con Gufo y `llama.cpp` PR #31845+. El proyector de visión se toma sin modificar de `nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF` (334 tensores: 224 F32, 110 BF16).

No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de alineamiento (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno orientada a roleplay y escritura creativa.
- Modo de razonamiento configurable (`--reasoning-effort low` recomendado para roleplay/creativo).
- Decodificación especulativa mediante head MTP integrado (`blk.40.*`).
- Capacidad multimodal (visión) al cargar `mmproj-BF16.gguf` con `--mmproj`.
- Modelo "uncensored" / sin censura según las etiquetas del repo (comportamiento no verificado más allá de las etiquetas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso
- Roleplay y narrativa interactiva: el modelo está específicamente afinado con StyleTune y etiquetado como roleplay/creative-writing; se sirve con `--reasoning-effort low` y decodificación especulativa MTP para reducir latencia en sesiones largas de SillyTavern (existe preset upstream).
- Escritura creativa asistida: generación de ficción, diálogos y continuaciones estilísticas aprovechando el blend de `lm_head` con StyleTune.
- Inferencia local en AMD Strix Halo: la cuantización está verificada contra la whitelist de tensores de Gufo para `gfx1151`, permitiendo ejecutar un modelo de ~35B MoE en un APU de consumo con memoria unificada.
- Asistente multimodal en local: cargando `mmproj-BF16.gguf` con `--mmproj` se habilitan entradas de imagen para descripción o análisis visual en el mismo runtime.
- Experimentación con decodificación especulativa: el head MTP integrado permite medir aceleraciones de throughput frente a decodificación estándar en `llama.cpp`/Gufo.
- Despliegue con `llama.cpp`: al ser GGUF estándar con imatrix, puede servirse en `llama.cpp` (sujeto a compatibilidad con la normalización de dimensiones 1D-3D).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: ~36,75 GB para el GGUF principal; ~37,65 GB si se añade `mmproj-BF16.gguf`. En Strix Halo se emplea memoria unificada del APU.
- GPU recomendadas: AMD Strix Halo (`gfx1151`) es el objetivo declarado. No se documentan otras GPU en la información proporcionada.
- Cabe en GPU de consumo: sí, en APUs Strix Halo con memoria unificada suficiente (~38 GB). No hay datos para RTX 4090 (24 GB) ni otras consumer.
- Opciones de despliegue: Gufo (`gufo serve llm` con `--speculative mtp` y `--mmproj`), y `llama.cpp` (requiere PR #31845+ por la normalización de dimensiones).
- Latencia y throughput: no disponibles; el uso de `--speculative mtp` está orientado a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`Dave-Lab/...Gufo-GGUF`) | ~35B MoE (~3B activos) | No disponible | GGUF Q4_K_XL | Apache 2.0 | Optimizado para Gufo / Strix Halo, MTP + visión |
| `nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune` | ~35B MoE | No disponible | BF16 (merged) | Apache 2.0 | Modelo base fusionado, sin cuantizar |
| `mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF` / `-i1-GGUF` | ~35B MoE | No disponible | GGUF (Q8_0, imatrix) | Apache 2.0 | Fuente del Q8_0 y de la importance matrix |
| `Qwen/Qwen4-35B-A3B` | ~35B MoE | No disponible | No disponible | Apache 2.0 | Modelo original de Qwen |

## Limitaciones y advertencias
- Modelo etiquetado como "uncensored": puede producir contenido no filtrado; requiere controles de seguridad propios en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- La cuantización Q4_K_XL degrada precisión frente al BF16 original, especialmente en expertos enrutados (`Q4_K`/`Q6_K`).
- Compatibilidad de `llama.cpp` sujeta a PR #31845+ por la normalización de dimensiones; versiones antiguas pueden fallar al cargar.
- Optimizado para Gufo/Strix Halo; el rendimiento en otras GPU no está documentado.
- Longitud de contexto, idiomas soportados y soporte de tool calling no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" traslada la responsabilidad de moderación al despliegue.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Dave-Lab/Qwen4-35B-A3B-Unbound-StyleTune-Gufo-GGUF
- Modelo base fusionado: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- GGUF del modelo base: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune-GGUF
- Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- StyleTune: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 (mradermacher): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- GGUF imatrix (mradermacher): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF
- Gufo: https://github.com/gufo-org/gufo
- llama.cpp: https://github.com/ggml-org/llama.cpp
