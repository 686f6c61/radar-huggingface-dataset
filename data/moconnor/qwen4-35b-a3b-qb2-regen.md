# moconnor/qwen4-35b-a3b-qb2-regen

## Resumen

`moconnor/qwen4-35b-a3b-qb2-regen` es un paquete de despliegue bare-metal en C++20 (denominado `tt-lab`) para el modelo multimodal Qwen4-35B-A3B de Qwen, empaquetado como bundle v6 de `tt-model-manager` y orientado exclusivamente al acelerador Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips). No es un modelo entrenado desde cero: es una reempaquetado de inferencia con pesos pre-cuantizados (~42 GB en el repo `moconnor/Qwen4-35B-A3B-QB2-ttq`) y firmware embebido BRISC/TRISC/ERISC1, sin Python, PyTorch, TT-Metal ni Docker en el host.

El objetivo es servir Qwen4-35B-A3B (arquitectura MoE con 35B parámetros totales y ~3B activos, según el sufijo A3B) con decodificación especulativa adaptativa MTP-3/1 por defecto y DFlash2+SAM opcional, contexto de 1.048.576 tokens, batching continuo B=1..8 y torre de visión de 480 núcleos a 1024×1024. El autor reporta 386 tok/s/usuario a 8K de contexto con MTP-3/1 y 407 tok/s/usuario con DFlash2+SAM en hardware QuietBox 2 físico.

Es relevante porque documenta una alternativa de serving de alto rendimiento sobre silicio Tenstorrent (no GPU NVIDIA) con cifras de rendimiento y calidad verificadas en el propio README, incluyendo AIME 2025 (96,7%), GPQA Diamond (88,9%) y SWE-100 Verified (78,0% con MTP, 83,0% con DFlash2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4) con Gated DeltaNet y sparse QSA, más torre de visión de 480 núcleos; motor de inferencia bare-metal C++20 (`tt-lab`) |
| Parametros totales | 35B (según nombre del modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | ~3B (según sufijo A3B; no confirmado en la información disponible) |
| Longitud de contexto | 1.048.576 tokens (1M), con pool KV paginado CoW de 3,75M tokens y 64 snapshots de prefijo GDN |
| Tipos de cuantizacion | BFP8 (tabla PLE mmap'd), pesos TTQ pre-cuantizados (~42 GB); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Bundle v6 bare-metal de `tt-model-manager` + pesos TTQ pre-cuantizados en repo separado (`moconnor/Qwen4-35B-A3B-QB2-ttq`); no safetensors/GGUF estándar |
| Modelo base | Qwen/Qwen4-35B-A3B y RadixArk/Qwen4-35B-A3B-Dflash2 |
| Hardware objetivo | Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips), KMD >= 2.11.0, >= 32 GiB RAM host |
| Carga en chip | 30,81 GiB/chip, carga en frío de 8,6 s |
| Pipeline | image-text-to-text |
| Tamaño del repo | 0,1 GB (bundle sin pesos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con mecanismos de atención híbridos: Gated DeltaNet (atención lineal con estado recurrente) combinado con sparse QSA (atención dispersa). El paquete `regen` no reentrena el modelo; implementa un motor de inferencia bare-metal en C++20 sobre 480 núcleos Tensix activos (4 chips Blackhole), con firmware BRISC/TRISC/ERISC1 embebido y sin dependencias de Python, PyTorch, TT-Metal ni JIT warmup.

Incluye decodificación especulativa adaptativa MTP-3/1 por defecto (sin pesos drafter externos) y, de forma opcional, DFlash2 + SAM en dispositivo con TP=4. El servidor expone API compatible con OpenAI en `http://127.0.0.1:20000`, con batching continuo B=1..8, cache de prefijo GDN, validación de JSON Schema Draft 2020-12 en dispositivo mediante PDA, tool calling XML `qwen4`, logprobs exactos sobre vocabulario de 248.320 tokens e invarianza de batch bit-exacta a T=0. La torre de visión procesa hasta 1024×1024 con `smart_resize` y paralelismo en 4 chips vía BAR4-WC y ViT AVX2+FMA de 16 hilos.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto.
- Razonamiento matemático avanzado (AIME 2025: 96,7% con 29/30).
- Razonamiento científico de nivel posgrado (GPQA Diamond: 88,9%).
- Generación y resolución de código en tareas de ingeniería de software real (SWE-100 Verified: 78,0% con MTP, 83,0% con DFlash2).
- Capacidades multimodales image-text-to-text con torre de visión de alta resolución (1024×1024).
- Tool calling / function calling con formato XML `qwen4` no ordenado.
- Salidas estructuradas con JSON Schema Draft 2020-12 validado en dispositivo (suite 16/16).
- Soporte de agentes y razonamiento multi-paso (usado con `mini-swe-agent` en SWE-100).
- Logprobs exactos sobre vocabulario de 248.320 tokens.
- Batching continuo hasta B=8 y contexto de hasta 1M tokens con cache de prefijo.
- Decodificación especulativa adaptativa MTP-3/1 y DFlash2+SAM opcional.

## Casos de uso

- Agentes de ingeniería de software: el modelo resuelve tareas reales de repositorios (78–83% en SWE-100 Verified) integrándose en pipelines tipo `mini-swe-agent` + `swebench` con tool calling XML y contexto de 1M tokens para navegar codebases extensas.
- Asistente de razonamiento matemático y científico: con modo thinking y `max_tokens` hasta 65.536–81.920, adecuado para problemas de competición (AIME) y preguntas de nivel posgrado (GPQA), donde reporta 96,7% y 88,9% respectivamente.
- Atención al cliente multimodal: la torre de visión a 1024×1024 permite procesar capturas, documentos e imágenes de producto junto con conversaciones multi-turno de hasta 1M tokens, con batching B=8 para servir a varios usuarios simultáneos.
- Generación de salidas estructuradas para integración de APIs: la validación de JSON Schema Draft 2020-12 en dispositivo (16/16 en la suite del autor) garantiza respuestas conformes a esquema sin post-procesado en el host, útil para pipelines de extracción de datos.
- Serving OpenAI-compatible en entornos sin GPU NVIDIA: el servidor expone endpoint compatible con OpenAI en `127.0.0.1:20000`, permitiendo sustituir backends CUDA por hardware Tenstorrent Blackhole en despliegues on-premise con requisitos de eficiencia energética (664–738 W de placa completa).
- Procesamiento de documentos largos: el contexto de 1M tokens con cache de prefijo GDN (64 snapshots) y pool KV de 3,75M tokens permite analizar contratos, informes o codebases completos en una sola pasada con TTFT p50 de 10,56 s a 128K.
- Evaluación y benchmarking reproducible: el bundle incluye comandos `tt-model check` para texto, herramientas y visión, facilitando la verificación de calidad en producción antes de desplegar.

## Benchmarks y rendimiento

Rendimiento de serving en QuietBox 2 físico (4 chips, Thinking ON, T=1.0, top_p=0.95, top_k=20, max_tokens=1024, cache de prefijo OFF):

| Config | B=1 E2E / Dec (tok/s) | B=2 Agg | B=4 Agg | B=8 Agg | Potencia placa |
|---|---:|---:|---:|---:|---:|
| Adaptive MTP-3/1 (por defecto) | 386,0 / 484,9 | 407,3 | 565,2 | 691,9 | 664–738 W |
| DFlash2 + SAM (opt-in) | 407,1 / 537,4 | 426,2 | 532,4 | 611,2 | 685–719 W |

Velocidad decode-only B=1 vs. longitud de contexto (tok/s/usuario, TTFT p50 entre paréntesis):

| Config | 1K | 8K | 32K | 128K |
|---|---:|---:|---:|---:|
| MTP-3/1 | 399,5 (0,10 s) | 429,3 (0,54 s) | 473,9 (2,25 s) | 430,1 (10,56 s) |
| DFlash2+SAM | 529,4 (0,11 s) | 527,2 (0,56 s) | 565,9 (2,27 s) | 463,0 (10,53 s) |

Calidad (runs a presupuesto completo, T=1.0, Thinking ON, C=8):

| Suite | QuietBox 2 (MTP-3/1) | Referencia |
|---|---:|---:|
| AIME 2025 (30) | 96,7% (29/30, 5,6 min) | 96,7% |
| GPQA Diamond (198) | 88,9% (176/198, 29,5 min) | 86,9% / 88,4% |
| SWE-100 Verified | 78,0% (DFlash2: 83,0%) | 75,0% |
| MMMU-Pro Vision (200) | 76,5% (153/200) | 79,5% |
| OpenRouter AutoExacto | 61/61 (100%) | >= 96,0% |
| JSON Schema Live Suite | 16/16 (100%) | 16/16 |
| Torre de visión 480c | PCC 0,999766 | >= 0,998 |

Nota: los benchmarks de calidad corresponden al modelo base Qwen4-35B-A3B servido por este paquete; no se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 (2× p300c, 4 chips), con KMD >= 2.11.0.
- Memoria host: >= 32 GiB RAM para la tabla PLE BFP8 mmap'd.
- Carga por chip: 30,81 GiB/chip, con carga en frío de 8,6 s.
- Almacenamiento: bundle v6 de ~20 MB más pesos pre-cuantizados de ~42 GB (`moconnor/Qwen4-35B-A3B-QB2-ttq`).
- No cabe en GPU consumer (RTX 4090, etc.): el paquete está compilado para silicio Tenstorrent, no para CUDA.
- Despliegue: exclusivamente mediante `tt-model-manager` v6 (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`); no soporta vLLM, llama.cpp, Ollama ni TGI en el host (aunque el tag `vllm` aparece en los metadatos, el README indica que no se requiere Python ni PyTorch).
- Potencia de placa: 664–738 W (MTP-3/1), 685–719 W (DFlash2+SAM).
- Throughput agregado: hasta 691,9 tok/s con B=8 (MTP-3/1); 940,5 tok/s agregados en AIME y 1.025,7 tok/s agregados en GPQA Diamond.
- Latencia TTFT p50: 0,10 s a 1K, 0,54 s a 8K, 2,25 s a 32K, 10,56 s a 128K.
- Eficiencia: 38,3–69,2 tok/s/$1K con precio de QuietBox 2 de 9.999 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible en la ficha | Referencia de los evals: AIME 96,7%, GPQA 86,9–88,4%, SWE-100 75,0%, MMMU-Pro 79,5% | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales (variante con drafter DFlash2) | no disponible | Actúa como drafter para decodificación especulativa; mejora SWE-100 a 83,0% | no disponible | Hugging Face |
| moconnor/qwen4-35b-a3b-qb2-regen (este) | 35B totales / ~3B activos | 1.048.576 tokens | MTP-3/1: 386 tok/s/u a 8K; DFlash2: 407 tok/s/u; SWE-100 78–83% | apache-2.0 | Hugging Face + tt-model-manager |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35B con serving en aceleradores no NVIDIA) en la documentación proporcionada.

## Limitaciones y advertencias

- Hardware propietario: requiere Tenstorrent Blackhole QuietBox 2 con 4 chips y KMD >= 2.11.0; no es desplegable en GPU NVIDIA ni en CPU convencional.
- Dependencia de pesos externos: el repo pesa 0,1 GB y no contiene los pesos; es obligatorio descargar ~42 GB de `moconnor/Qwen4-35B-A3B-QB2-ttq`.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar cobertura multilingüe fuera del inglés.
- Riesgo de alucinación no cuantificado en la documentación proporcionada; como modelo de razonamiento con modo thinking, puede generar cadenas largas antes de responder, con impacto en latencia y coste.
- MMMU-Pro Vision (76,5%) queda por debajo de la referencia (79,5%), lo que sugiere una ligera degradación en tareas visuales respecto al modelo base.
- DFlash2+SAM es opt-in y muestra menor throughput agregado a B=4 y B=8 (532,4 y 611,2 tok/s) que MTP-3/1 (565,2 y 691,9 tok/s), aunque mayor velocidad single-user.
- Licencia Apache 2.0 del paquete; las condiciones de uso comercial del modelo base Qwen4-35B-A3B deben verificarse en su propia ficha, no disponibles aquí.
- El paquete está orientado a un autor individual (`moconnor`) con 0 descargas y 5 likes en el momento de la consulta; madurez y soporte de comunidad limitados.
- La fecha de creación (2026-12-06) y actualización (2026-12-16) indican un artefacto muy reciente; los resultados de benchmarks son autoinformados por el autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pesos pre-cuantizados: https://huggingface.co/moconnor/Qwen4-35B-A3B-QB2-ttq
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Código fuente del motor: `extra_code/qwen4_regen/` dentro del repo del paquete
