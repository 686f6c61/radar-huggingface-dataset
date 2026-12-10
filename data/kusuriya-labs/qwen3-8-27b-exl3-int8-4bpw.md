# kusuriya-labs/Qwen3.8-27B-EXL3-INT8-4bpw

## Resumen

Qwen3.8-27B-EXL3-INT8-4bpw es una cuantización de 4 bits del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario kusuriya-labs. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado que aplica el formato propietario EXL3-INT8 de ExLlamaV3, modificando el codebook del trellis EXL3 para que cada peso decodificado caiga sobre una rejilla INT8 fija. El objetivo es habilitar inferencia con instrucciones INT8 (dot-product y WMMA) sobre hardware AMD, en concreto GPUs RDNA4 como la R9700 (gfx1201), con una pérdida de calidad medida frente a BF16 de aproximadamente 0,0217 de divergencia KL.

El modelo base, Qwen3.8-27B, es un modelo de la familia Qwen con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen y texto. La cuantización conserva las lineales del modelo de lenguaje en EXL3-INT8 4.0 bpw, la LM head y el módulo de visión en 6 bits, y el módulo MTP en 4 bits, dejando embeddings, normas y controles recurrentes sin cuantizar. El resultado ocupa unos 16 GB en disco, con un repositorio de 23,8 GB que incluye los archivos auxiliares.

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantización poco habitual y específico de un runtime (shelf), no cargable por ExLlamaV3 estándar ni por vLLM; por otro, advierte de que el repositorio está programado para su eliminación el 2026-12-31 tras consolidarse en un repositorio unificado con revisión `4bpw`. Cualquier evaluación debe hacerse con el runtime correcto y con la revisión correcta del repositorio unificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B; el checkpoint es una cuantización EXL3-INT8 |
| Parametros totales | 8.294.323.584 (según safetensors del checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | EXL3-INT8 4.0 bpw en lineales del LM; LM head 6 bit; visión 6 bit; MTP 4 bit; embeddings en Int8W32 (int8_w32_fp16_g32, grupo 32); normas y controles recurrentes sin cuantizar |
| Idiomas soportados | no disponible (la model card menciona tareas de edición de código en inglés y japonés en los benchmarks, pero no declara lista oficial de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8, requiere runtime compatible; no cargable por Transformers, vLLM ni ExLlamaV3 upstream) |

## Arquitectura y entrenamiento

El checkpoint no aporta entrenamiento nuevo: es una cuantización del modelo base Qwen/Qwen3.8-27B. El pipeline declarado es image-text-to-text, por lo que el modelo base combina un codificador visual con un modelo de lenguaje; la cuantización trata de forma diferenciada las lineales del LM (EXL3-INT8 4.0 bpw), la LM head y el módulo de visión (6 bits) y el módulo MTP (4 bits), dejando embeddings, normas y controles recurrentes en precisión original. Los embeddings se pre-cuantizan en formato Int8W32 con grupo 32 y escalas FP16, reduciendo su tamaño de 2.425,0 MiB a 1.288,3 MiB.

La innovación técnica central es el codebook EXL3-INT8. Sobre el formato trellis EXL3 de ExLlamaV3, se cambia el multiplicador por la constante de 24 bits `0xDCD12D` (en lugar del `0x83DCD12D` estándar), se multiplica el estado del trellis, se suman los cuatro bytes del producto y se obtiene el peso INT8 como `q = (B - 509) >> 2`, con valor real `q * 4 * 887 * 2^-17`. Esto permite alimentar directamente instrucciones `iu8` de dot-product y WMMA con activaciones INT8 (escala por grupo de 128, epílogo fp32). La calibración usó 250 secuencias de 2.048 tokens y el mismo quantizer, calibración y asignación de bits que el formato estándar. No se documentan datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), con módulo de visión cuantizado a 6 bits.
- Edición y generación de código, evidenciada por los benchmarks de tareas de edición de código en inglés y japonés usados para medir el drafter DFlash2.
- Razonamiento multi-paso y modo agente: no confirmado explícitamente en la información disponible; el módulo MTP sugiere soporte de decodificación especulativa, no de agentes.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no declaradas oficialmente; los benchmarks mencionan inglés y japonés.
- Decodificación especulativa: soportada mediante el drafter DFlash2 y el módulo MTP incluido en el checkpoint.
- Cuantización INT8 con activaciones INT8: permite aceleración por hardware en GPUs AMD con instrucciones INT8.

## Casos de uso

- Inferencia multimodal en hardware AMD RDNA4: el checkpoint está diseñado para ejecutarse en GPUs como la R9700 (gfx1201) mediante el runtime shelf, aprovechando las instrucciones INT8 para prefill y decode. Es adecuado cuando el objetivo es desplegar un modelo image-text-to-text de 27B en una GPU AMD de consumo o workstation.
- Edición de código asistida en inglés y japonés: los benchmarks del drafter DFlash2 se midieron sobre seis tareas de edición de código en estos idiomas con longitudes de 2k, 8k y 16k tokens, lo que indica un uso realista en asistentes de código con contexto medio-largo.
- Servicio de chat con decodificación especulativa: con el drafter DFlash2 se alcanzaron 93,98 tok/s de media en decode sobre seis tareas, lo que lo hace apto para aplicaciones interactivas donde la latencia importa, siempre que se acepte el ecosistema shelf.
- Investigación en cuantización: el formato EXL3-INT8 es un caso de estudio para medir el impacto de rejillas INT8 fijas frente a trellis estándar, con métricas de KLD y acuerdo top-1 publicadas (0,02167 y 94,03% respectivamente).
- Despliegue con caché de prefijo en cargas concurrentes: las mediciones del PR #53 muestran mejoras de throughput agregado de 160,19 a 173,12 tok/s con 4 peticiones concurrentes y de 190,60 a 205,91 tok/s con 32, usando caché de prefijo; útil en servicios con prompts repetidos.
- Prototipado de pipelines image-text-to-text en entornos con VRAM limitada: al ocupar unos 16 GB en disco, el checkpoint es viable en GPUs con 24 GB o más, permitiendo experimentar con un modelo de 27B multimodal sin infraestructura de datacenter.
- Evaluación comparativa de runtimes: sirve para comparar el rendimiento de shelf frente a ExLlamaV3 estándar y llama.cpp en términos de KLD, throughput y latencia, dado que la model card publica métricas de las tres rutas.

## Benchmarks y rendimiento

Divergencia KL frente a BF16 (referencia llama.cpp), 8 casos y 2.632 posiciones, medidas con la build ROCm de ExLlamaV3:

| Configuracion | KLD media | Acuerdo top-1 |
|---|---|---|
| EXL3 4 bpw estándar (mismo quantizer) | 0,01927 | 94,57% |
| EXL3-INT8 4 bpw, activaciones FP16 | 0,01973 | 94,72% |
| EXL3-INT8 4 bpw, activaciones INT8 (rejilla fija) | 0,02167 | 94,03% |

Mediciones posteriores del runtime shelf en una R9700 (casos-v1, 8 casos, 2.632 posiciones teacher-forced):

| Ruta de prefill | KLD media vs BF16 | Acuerdo top-1 |
|---|---|---|
| Ruta A (por defecto) | 0,021176 | 94,7568% |
| Ruta B | 0,020745 | 94,8708% |

Rendimiento en R9700 con ROCm 10.2, KV en BF16 y una petición: prefill ordinario a 2.048 tokens a 2.324,6 tok/s; decode ordinario a contexto 2.048 a 31,78 tok/s. Con el drafter DFlash2 EXL3-INT8 4 bpw, decode medio de 93,98 tok/s en seis tareas de edición de código en inglés y japonés a 2k, 8k y 16k de entrada. En el PR #53 (sin fusionar), con drafter BF16 original y 48 tokens por petición, K máximo 5: throughput agregado de 160,19 a 173,12 tok/s con 4 peticiones concurrentes y de 190,60 a 205,91 tok/s con 32 (caché de prefijo activada); sin caché, de 215,07 a 235,98 tok/s con 32 peticiones. En V620, decode de aproximadamente 22 tok/s, igual que el formato estándar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 23,8 GB y el checkpoint descomprimido unos 16 GB en disco, por lo que se requiere una GPU con al menos 24 GB para cargar el modelo completo con margen para KV y activaciones.
- GPU recomendadas: AMD R9700 (gfx1201, RDNA4) es el objetivo principal documentado; también se reportan resultados en AMD V620 con la build ROCm parcheada de ExLlamaV3.
- GPU consumer: sí, en GPUs AMD RDNA4 de gama alta con 24 GB o más; no hay soporte documentado para GPUs NVIDIA en la información disponible.
- Opciones de despliegue: runtime shelf (https://github.com/kusuriya-labs/shelf), con soporte nativo del formato EXL3-INT8; la build ROCm parcheada de ExLlamaV3 para V620. No es cargable por ExLlamaV3 upstream, Transformers ni vLLM.
- Latencia y throughput: prefill de 2.324,6 tok/s a 2.048 tokens y decode de 31,78 tok/s a contexto 2.048 en R9700; con drafter DFlash2, 93,98 tok/s de decode medio. En V620, unos 22 tok/s de decode. El prefill con shelf y hipBLASLt int8 GEMM fue un 7-15% más rápido que la ruta W16A16 estándar (2.048 tokens: 1.112 ms, unos 1.840 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-EXL3-INT8-4bpw (este) | 8.294.323.584 en checkpoint | no disponible | EXL3-INT8 4 bpw | Apache-2.0 | Hugging Face, runtime shelf |
| Qwen/Qwen3.8-27B (base) | no disponible | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| EXL3 4 bpw estándar del mismo base | no disponible | no disponible | EXL3 trellis 4 bpw | Apache-2.0 (heredada) | Hugging Face, ExLlamaV3 |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de modelos alternativos de otros autores. El checkpoint EXL3-INT8 4 bpw presenta una KLD media de 0,02167 frente a 0,01927 del EXL3 estándar, es decir, una pérdida de calidad ligeramente mayor a cambio de soporte de instrucciones INT8 y aceleración en hardware AMD.

## Limitaciones y advertencias

- El repositorio está programado para su eliminación después del 2026-12-31; debe usarse el repositorio unificado `kusuriya-labs/Qwen3.8-27B-EXL3-INT8` con `--revision 4bpw`.
- El checkpoint no es cargable por ExLlamaV3 upstream: el multiplicador `0xDCD12D` es parte del codebook y ExLlamaV3 estándar decodificaría los pesos con el multiplicador estándar, produciendo resultados corruptos.
- No es convertible desde un checkpoint EXL3 estándar; requiere el quantizer específico.
- Dependencia de un runtime propietario (shelf) y de builds ROCm parcheadas; el soporte en GPUs NVIDIA no está documentado.
- La model card original se conserva en `SOURCE_MODEL_CARD.md` y sus afirmaciones describen el modelo base, no esta cuantización.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben evaluarse sobre el modelo base.
- Idiomas soportados no declarados oficialmente; los benchmarks solo cubren inglés y japonés.
- Contexto máximo no especificado en la información disponible; los benchmarks llegan a 16k tokens de entrada, pero no confirman el límite del modelo.
- Uso comercial permitido por licencia Apache-2.0, sujeta a las condiciones del modelo base.
- Los archivos `config.json`, `quantization_config.json`, `model.safetensors.index.json` y los del tokenizer/preprocesador deben mantenerse juntos para que el checkpoint funcione.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8-4bpw
- Repositorio unificado: https://huggingface.co/kusuriya-labs/Qwen3.8-27B-EXL3-INT8/tree/4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Informe de calidad de prefill EXL3-INT8: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/exl3-int8-prefill-quality.md
- Benchmark en R9700: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/perf/engine-compare-qwen38-27b-r9700.en.md
- PR #53 de shelf: https://github.com/kusuriya-labs/shelf/pull/53
- Registro de mediciones DFlash2: https://github.com/kusuriya-labs/shelf/blob/2e5e9d68b1a985598defb43c95455d059ee8fe09/docs/research/20261125/qwen4exp_hy4_port_audit.md
