# Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF es una cuantización GGUF de tercera generación (Speed-D3 v2) del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin a partir del repositorio base `unsloth/Qwen4-35B-A3B-GGUF`. Su objetivo es comprimir un modelo MoE de 56.376.690.560 parámetros totales hasta un peso de 15,74 GB (clase 15-16 GB) manteniendo intactos los 256 expertos MoE y la capacidad de decodificación especulativa nativa mediante `blk.40` (MTP), de modo que pueda ejecutarse en equipos con 16 GB de memoria unificada o VRAM.

La propuesta técnica combina una asignación de tipos de tensor guiada por sensibilidad KL (D3), un importance matrix multidominio (inglés, chino y código) y una tabla PLE N-Gram de 20B cuantizada a `Q1_0` (2,88 GB). El repositorio incluye además un proyector de visión `mmproj-BF16.gguf` (0,90 GB) y un conjunto de scripts en `tw_filter/` que implementan un proxy compatible con OpenAI con bloqueo de chino tradicional, un solucionador adaptativo de tres marchas para preguntas de opción múltiple y una puerta de confianza sobre MTP.

Su relevancia actual radica en que demuestra que un MoE de ~56B parámetros puede caber en 16 GB con decodificación especulativa activa y sin poda de expertos, alcanzando 57,51 tok/s en decodificación en Apple M4 Pro (frente a 51,35 tok/s sin MTP) y mejoras de precisión de hasta +13,86 pp en MMLU-570 mediante técnicas de inferencia sin entrenamiento adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 256 expertos y capa MTP (`blk.40`) para decodificación especulativa |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); ~35B denotados en el nombre del modelo |
| Parámetros activos | No disponible (el nombre indica A3B, ~3B activos, pero no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible como valor máximo; los ejemplos de uso emplean `-c 8192` |
| Tipos de cuantización | `Q1_0` (tabla PLE), `IQ3_XXS` (8 capas), `IQ2_S` (16 capas), `IQ2_XS` (16 capas), BF16 (proyector de visión) |
| Idiomas soportados | No disponibles oficialmente; el imatrix cubre inglés, chino y código; se menciona bloqueo de chino tradicional |
| Licencia | No disponible |
| Formato de pesos | GGUF (dividido en 2 shards: 12,86 GB + 2,88 GB) más `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos y una cabeza de predicción multi-token (MTP) ubicada en la capa `blk.40`, que permite decodificación especulativa nativa en `llama.cpp` mediante `--spec-type draft-mtp`. La cuantización Speed-D3 v2 asigna tipos de tensor de forma empírica según la sensibilidad KL por capa: 8 capas en `IQ3_XXS`, 16 en `IQ2_S` y 16 en `IQ2_XS`, sin podar ninguno de los 256 expertos. La tabla PLE N-Gram de 20B se cuantiza a `Q1_0` (2,88 GB), y se aplica un importance matrix multidominio (inglés, chino y código) para calibrar la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Las innovaciones destacadas del repositorio son de inferencia, no de entrenamiento: decodificación especulativa MTP con puerta de confianza (`--spec-draft-p-min 0.70`), un solucionador adaptativo de tres marchas para preguntas de opción múltiple (`--auto-gear`) y un bloqueo de chino tradicional mediante `logit_bias` sobre 27.835 tokens estrictamente simplificados.

## Capacidades

- Generación de texto conversacional en modo instruct (variante Original Instruct).
- Razonamiento de múltiples pasos con modo de pensamiento extendido (etiquetas think) activable en la marcha 3 del solucionador adaptativo.
- Resolución de preguntas de opción múltiple con permutación cíclica de opciones y CoT condicional.
- Capacidades de visión mediante el proyector `mmproj-BF16.gguf` (0,90 GB, opcional).
- Soporte multilingüe parcial: inglés y chino (el imatrix cubre EN + ZH + Code); bloqueo opcional de chino tradicional con 0,00% de fuga a simplificado.
- Decodificación especulativa nativa MTP con tasa de aceptación del 78,73% en configuración `n=1`.
- Compatibilidad con endpoint OpenAI mediante el proxy incluido en `tw_filter/`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque el proxy y el modo de razonamiento multi-marcha facilitan flujos multi-paso.

## Casos de uso

- Evaluación de modelos MoE en hardware de 16 GB: el modelo permite ejecutar un MoE de ~56B parámetros en un Apple M4 Pro o en una GPU con 16 GB de VRAM, con 57,51 tok/s de decodificación y 608,73 tok/s de prefill, lo que lo hace adecuado para pruebas de concepto y benchmarking local.
- Asistentes conversacionales en local con contexto de 8K: el ejemplo de `llama-server` con `-c 8192` y MTP activo ofrece respuestas en streaming a ~62 tok/s con puerta de confianza, suficiente para chat interactivo en escritorio.
- Razonamiento de opción múltiple en dominios STEM: el solucionador de tres marchas eleva MMLU-570 de 75,09% a 88,95% y Hard-8 STEM de 57,5% a 93,8%, por lo que es útil para evaluación automática de exámenes o bancos de preguntas técnicas.
- Procesamiento de documentos con imágenes: el proyector de visión BF16 permite tareas de comprensión visual (descripción de capturas, extracción de texto de imágenes) en el mismo entorno de 16 GB, aunque el coste adicional de 0,90 GB reduce el margen disponible.
- Despliegue de API compatible con OpenAI en local: el proxy `tw_proxy_gguf.py` expone un endpoint en el puerto 8081 que puede conectarse a Open WebUI, Cherry Studio o clientes `curl`, facilitando integraciones sin modificar el código del cliente.
- Filtrado de variantes lingüísticas en chino: el bloqueo de chino tradicional con 27.835 máscaras de `logit_bias` y 0,00% de fuga permite generar contenido exclusivamente en chino simplificado o tradicional según la configuración, útil para mercados con requisitos lingüísticos estrictos.
- Investigación sobre decodificación especulativa: el repositorio documenta curvas de rendimiento con `n=1`, `n=5` y puerta de confianza, sirviendo como referencia reproducible para estudiar el equilibrio entre tasa de aceptación y rollbacks.

## Benchmarks y rendimiento

Datos medidos en Apple M4 Pro con `llama.cpp` b12973 y `-ngl 99`:

| Métrica | Valor |
|---|---|
| WikiText-2 EN (20 chunks, ctx 512) | PPL 8,4498 |
| Held-out ZH PPL (10 chunks, ctx 512) | 10,9989 |
| `llama-bench` prefill (`-p 512`) | 608,73 tok/s |
| `llama-bench` decode (`-n 128`) | 51,24 tok/s |
| `llama-server` decode sin MTP | 51,35 tok/s |
| `llama-server` decode con MTP `n=1` | 57,51 tok/s (1,12x, aceptación 78,73%) |
| MTP con puerta de confianza (`n=5`, `p-min 0.70`) | 62,0 tok/s (Original) / 62,1 tok/s (Uncensored) |

Ablación del solucionador de tres marchas sobre MMLU-570 (570 preguntas):

| Etapa | Estrategia | MMLU-570 | STEM (180) | Hard-8 STEM (80) | Tiempo medio |
|---|---|---|---|---|---|
| Baseline | Argmax 1 token A/B/C/D | 75,09% | 72,22% | 57,50% | 0,37 s |
| Gear 1 | + permutación cíclica 4 vías | 81,23% (+6,14 pp) | 78,33% | 65,00% | 0,68 s |
| Gear 2 | + CoT corto con puerta de confianza | 87,72% (+12,63 pp) | 89,44% | 85,00% | 2,51 s |
| Gear 3 | + árbitro profundo con etiquetas think | 88,95% (+13,86 pp, p < 1e-6) | 91,67% | 93,75% | 3,29 s |

También se reporta que la variante MLX v2 pasa de 78,60% a 87,02% (+8,42 pp) en MMLU con el mismo esquema.

## Requisitos de hardware

- VRAM/memoria estimada: 15,74 GB para el modelo completo (12,86 GB backbone + 2,88 GB tabla PLE); 16,64 GB si se añade el proyector de visión BF16 (0,90 GB).
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM (RTX 4080, RTX 4090, RTX 5080, A100 40/80 GB, H100) o Apple Silicon con 16 GB o más de memoria unificada (M4 Pro verificado).
- Cabe en GPU de consumo: sí, en RTX 4080/4090 y en Apple M4 Pro de 16 GB, siempre que se reserve margen para el contexto (`-c 8192`).
- Opciones de despliegue: `llama.cpp` (b12973 verificado), `llama-server` con `--spec-type draft-mtp`, proxy OpenAI incluido (`tw_filter/tw_proxy_gguf.py`), y fallback con `--grammar-file` para el bloqueo de chino tradicional. Ollama, vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: prefill 608,73 tok/s, decode 51,24-57,51 tok/s según MTP, hasta 62,0-62,1 tok/s con puerta de confianza; 76,0 tok/s en modo think según la model card. Tiempos por pregunta en MMLU: 0,37 s (baseline) a 3,29 s (Gear 3).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SpeedD3-v2-16GB (este) | 56,38B totales (A3B) | No disponible (ejemplos a 8K) | 88,95% con solucionador de 3 marchas | No disponible | Hugging Face, GGUF |
| Variante MLX v2 del mismo modelo | 56,38B totales | No disponible | 87,02% con solucionador | No disponible | Hugging Face (formato MLX) |
| Variante Uncensored Speed-D3 | 56,38B totales | No disponible | No disponible | No disponible | Hugging Face (colección del autor) |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,38B totales | No disponible | No disponible | No disponible | Hugging Face |

No se han publicado comparativas frente a modelos de otros autores (por ejemplo, Llama, Mistral o DeepSeek) en la información disponible.

## Limitaciones y advertencias

- La cuantización agresiva (`IQ2_S`, `IQ2_XS`, `Q1_0`) introduce pérdida de precisión respecto al modelo base; los benchmarks reportados corresponden a esta variante cuantizada, no al modelo original en BF16.
- El solucionador de tres marchas y el bloqueo de chino tradicional dependen de scripts Python externos (`tw_filter/`) y de un proxy intermedio, lo que añade latencia y complejidad operativa.
- El modo `--auto-gear` está diseñado para preguntas de opción múltiple A/B/C/D; su generalización a otros formatos no está documentada.
- La licencia no está declarada en la información disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio base `unsloth/Qwen4-35B-A3B-GGUF`.
- Los idiomas soportados no están listados oficialmente; el imatrix cubre inglés, chino y código, pero no hay garantía para otros idiomas.
- El rendimiento medido (57-62 tok/s) corresponde a Apple M4 Pro con `llama.cpp` b12973; en otras GPU el throughput puede variar y no se han publicado cifras.
- El modelo incluye una variante "Uncensored" en la colección del autor; la presente ficha corresponde a la variante Original Instruct, pero conviene verificar la variante descargada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinación en la información disponible.
- El contexto máximo no está documentado; los ejemplos usan 8192 tokens y no se garantiza un rendimiento estable por encima de ese valor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colección Speed-D3 y Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
