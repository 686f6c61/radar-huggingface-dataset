# Grawnch/Qwen4-35B-A3B-3.95bpw-Weave

## Resumen

Qwen4-35B-A3B-3.95bpw-Weave es una cuantización vectorial de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario Grawnch bajo el códec propietario Weave WV-v6.6. El objetivo es comprimir un modelo MoE de gran tamaño (56,82B parámetros totales, de los cuales 32,21B corresponden al bloque enrutado y 20,5B a una tabla de embeddings N-gram por capa) hasta 18,55 GiB de pesos residentes en VRAM, de modo que quepa íntegramente en GPUs de consumo con 24 GB o más.

La propuesta técnica combina cuantización vectorial con asignación de precisión por sensibilidad (knapsack lagrangiano global), SVD rotado de rango 8 en FP16, códecs sin pérdida SWZ8_G32 para el núcleo denso, la torre de visión y el cabezal de salida, y un esquema de streaming de la tabla PLE desde RAM del host mediante memoria UVA fijada, de forma que no consume VRAM. Incluye además un drafter especulativo DFlash2 y una capa MTP nativa para decodificación especulativa.

El resultado declarado es un KLD combinado de 0,04823 sobre 49.120 tokens evaluados en cuatro dominios, frente a 0,04952 de UD-Q3_K_XL de Unsloth y 0,07762 de RadixArk NVFP4, con una tasa Top-1 del 92,27%. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Qwen4 MoE): 40 capas enrutadas con 256 expertos, núcleo denso con 30 capas GDN y 10 capas QSA, torre de visión ViT de 27 bloques, capa MTP nativa y drafter especulativo DFlash2 |
| Parámetros totales | 56,82B (incluye 20,5B de tabla de embeddings N-gram PLE) |
| Parámetros activos | 32,21B en el bloque MoE enrutado (más núcleo denso y shared experts) |
| Longitud de contexto | 128k tokens (configuración de KV cache paginada q8 usada en la evaluación) |
| Tipos de cuantización | Weave WV-v6.6: WV6_4B38 (4,375 bpw) y VQ4096 en expertos enrutados; SWZ8_G32 (8,5 bpw) en núcleo denso, visión y lm_head; BF16 en routers, normas e indexers; PLE en ple_q8_0 (8,5 bpw) con alternativa ple_q4_0 |
| Idiomas soportados | No disponible (la model card menciona evaluación multilingüe en ja, de, es, fr, zh, pero no declara lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repackeados; incluye ple_q8_0.safetensors y vision_swz8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados, complementado por un núcleo denso que alterna 30 capas GDN (atención lineal de estado) y 10 capas QSA, más shared experts. Incorpora una torre de visión de 27 bloques ViT con merger, una capa MTP (multi-token prediction) nativa de una capa y un drafter especulativo DFlash2. La tabla PLE (Per-Layer Embedding N-gram) añade 20,5B parámetros que actúan como memoria léxica por capa.

Esta ficha no es un modelo entrenado desde cero, sino una cuantización. El proceso de Weave WV-v6.6 asigna precisión por sensibilidad mediante un knapsack lagrangiano global: el down_proj de las 40 capas enrutadas se cuantiza al 100% en WV6_4B38 (4,375 bpw), mientras que gate_up recibe una mezcla de WV6_4B38 y VQ4096 sin valles por debajo de 3 bits, con una media de 3,955 bpw, más una SVD de rango 8 en FP16 rotada. El núcleo denso, la torre de visión y el lm_head se comprimen con SWZ8_G32 (8,5 bpw) sin pérdida, y routers, normas e indexers se mantienen en BF16. La calibración se realizó con pesos en inglés y Python, lo que explica el sesgo de dominio observado en las evaluaciones multilingües y de código Rust.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable (reasoning_effort, incluyendo xhigh).
- Razonamiento matemático avanzado: 29/30 en AIME 2025 con configuración xhigh.
- Generación de código y soporte de tool calling / function calling, con auditoría específica de JSON de tool calls.
- Capacidades multimodales de visión: torre ViT de 27 bloques con merger, verificada mediante smoke test de VQA con 100 tokens visuales.
- Decodificación especulativa integrada mediante drafter DFlash2 SWZ4 y capa MTP nativa.
- Soporte multilingüe (japonés, alemán, español, francés, chino) evaluado en KLD, aunque con calibración sesgada al inglés.
- Contexto largo de hasta 128k tokens con KV cache paginada en q8.
- Streaming de la tabla PLE desde RAM del host o SSD NVMe con O_DIRECT, sin consumo de VRAM.

## Casos de uso

- Razonamiento matemático y científico de alta exigencia: el modelo alcanza 29/30 en AIME 2025 con modo xhigh, por lo que es adecuado para asistentes de resolución de problemas competitivos, verificación de demostraciones y tutoría avanzada, siempre que se acepte un consumo de hasta 130k tokens por consulta.
- Agentes autónomos con tool calling: la evaluación específica de json_toolcall (KLD 0,07528, un 16,9% mejor que la versión anterior) indica que el modelo mantiene formatos estructurados fiables, lo que permite integrarlo en pipelines de agentes que invocan APIs, bases de datos o servicios externos.
- Asistencia de código en producción: soporta generación y razonamiento sobre código con contexto de 128k, útil para revisión de repositorios completos, generación de tests y refactorización asistida; el rendimiento en Rust es algo peor que en Python, por lo que conviene validar en ese lenguaje.
- Análisis de documentos e imágenes (VQA): la torre de visión permite responder preguntas sobre capturas, diagramas y documentos escaneados, con la ventaja de que el modelo completo cabe en una GPU de 24 GB.
- Despliegue en estación de trabajo con GPU de consumo: al residir en 18,55 GiB de VRAM, puede ejecutarse en una RTX 4090 o RTX PRO 6000 Blackwell con contexto largo, lo que habilita prototipado local de asistentes conversacionales sin infraestructura de centro de datos.
- Servicio de atención al cliente multilingüe: con contexto de 128k y soporte de varios idiomas europeos y asiáticos, puede gestionar conversaciones multi-turno con historial extenso, aunque el sesgo de calibración hacia el inglés obliga a validar la calidad en español y otros idiomas antes de producción.
- Evaluación e investigación de cuantización: el repo incluye logits de referencia BF16 y métricas KLD por dominio, lo que lo convierte en un banco de pruebas útil para estudiar el impacto de la cuantización vectorial en modelos MoE multimodales.

## Benchmarks y rendimiento

Evaluación ciega de 49.120 tokens sobre cuatro dominios (wt2_test, c4_val, math_heldout, code_heldout), comparando contra logits de referencia BF16:

| Modelo / variante | VRAM residente | KLD combinado | Top-1 | wt2_test | c4_val | math_heldout | code_heldout |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (3,96 bpw) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| WV-v6.6-Ultra PLE-Q4_0 | 18,55 GiB | 0,05063 | 92,05% | — | — | — | — |
| WV-v6.6-Ultra PLE-Q8_0 (este repo) | 18,55 GiB | 0,04823 | 92,27% | 0,0615 | 0,0388 | 0,0500 | 0,0388 |

Evaluación AIME 2025 completa (30 problemas, configuración xhigh, 1× RTX PRO 6000 Blackwell, batching B=30):

| Variante | Aciertos | Precisión | AIME I | AIME II | Tokens medios / máx. | Tiempo | tok/s efectivos |
|---|---:|---:|---:|---:|---:|---:|---:|
| WV-v6.6-Ultra (3,955 bpw) | 29/30 | 96,67% | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| WV-v6.5-Ultra (3,96 bpw) | 29/30 | 96,67% | 14/15 | 15/15 | 8.703 / 51.148 | 8m 57s | 486,3 |
| WV-v6.5-16GB (2,88 bpw) | 28/30 | 93,33% | 14/15 | 14/15 | 15.582 / 83.092 | 14m 54s | 523,0 |
| WV-v6.5-12GB (2,29 bpw) | 26/30 | 86,67% | 12/15 | 14/15 | 23.342 / — | — | — |

Auditoría fuera de dominio (32.744 posiciones, PLE-Q8_0): json_toolcall 0,07528 frente a 0,09057 de la versión anterior (−16,9%); multilang_prose (ja/de/es/fr) 0,07143 frente a 0,07335 (−2,6%); zh_prose 0,12002 frente a 0,11232 y rust_code 0,05083 frente a 0,04624, ambos ligeramente peores.

## Requisitos de hardware

- VRAM para pesos: 18,55 GiB con todos los pesos activos residentes en GPU. La tabla PLE (20,27 GiB en q8_0) no ocupa VRAM: se sirve desde RAM UVA fijada del host o desde SSD NVMe con O_DIRECT.
- RAM del host: aproximadamente 20,3 GiB para la PLE en q8_0, o unos 10,1 GiB si se usa ple_q4_0 (KLD 0,05063). Con restricción de RAM, mantener la PLE en NVMe con un anillo LRU de hasta 1 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en la evaluación oficial), RTX 4090 de 24 GB, y en general cualquier GPU con 24 GB o más. No cabe en GPUs de 16 GB o menos con esta variante.
- Despliegue: el runtime propietario wv-serve (v1.5.12 o superior), que soporta decodificación especulativa con --spec, KV cache paginada q8 y streaming de PLE. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Throughput: 537,6 tok/s efectivos con batching continuo B=30 en una RTX PRO 6000 Blackwell, con una media de 13.246 tokens generados por problema AIME. La latencia por consulta depende de la longitud de razonamiento configurada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD combinado | VRAM | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-3.95bpw-Weave (este) | 56,82B totales / 32,21B activos | 128k | 0,04823 | 18,55 GiB | Apache 2.0 | Hugging Face (Grawnch) |
| Qwen4-35B-A3B UD-Q3_K_XL (Unsloth) | 56,82B totales / 32,21B activos | 128k | 0,04952 | 18,87 GiB | Apache 2.0 | Hugging Face (Unsloth) |
| Qwen4-35B-A3B NVFP4 (RadixArk) | 56,82B totales / 32,21B activos | 128k | 0,07762 | 25,32 GiB | Apache 2.0 | Hugging Face (RadixArk) |
| Qwen4-35B-A3B WV-v6.5-Ultra (Grawnch, anterior) | 56,82B totales / 32,21B activos | 128k | 0,05069 | 18,49 GiB | Apache 2.0 | Hugging Face (Grawnch) |

## Limitaciones y advertencias

- Calibración sesgada hacia inglés y Python: el rendimiento en chino (KLD 0,12002) y en código Rust (0,05083) es peor que en la versión anterior, según reconoce el propio autor, con expansión multilingüe prevista para WV-v6.7.
- Dependencia del runtime propietario wv-serve: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y obliga a usar la herramienta del autor.
- Requisito de RAM del host elevado (unos 20 GiB para la PLE en q8_0) o, en su defecto, almacenamiento NVMe rápido con O_DIRECT; sin esto, el modelo no puede servirse.
- Riesgo de alucinación inherente al modelo base Qwen4-35B-A3B, no cuantificado en la información disponible; la cuantización añade una degradación adicional de logits (KLD 0,04823) que puede afectar a tareas de baja tolerancia.
- La cuantización introduce divergencias de dominio: aunque la tasa Top-1 global es del 92,27%, dominios específicos como math_heldout (0,0500) empeoran ligeramente frente a variantes anteriores (0,0505 en v6.5), por lo que conviene validar en la tarea concreta.
- Sin datos de sesgos sociales, tóxicos o de seguridad; no se han publicado evaluaciones de alineación para esta variante.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial, pero el runtime wv-serve y el códec Weave son componentes del autor cuya licencia de uso no se detalla en la información disponible.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas declaradas.

## Enlaces

- [Hugging Face: Grawnch/Qwen4-35B-A3B-3.95bpw-Weave](https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-Weave)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Logits de referencia BF16: Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits](https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits)
- [Benchmark AIME 2025: MathArena/aime_2025](https://huggingface.co/datasets/MathArena/aime_2025)
