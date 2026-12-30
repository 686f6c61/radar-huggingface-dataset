# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un modelo derivado de la familia Qwen4-35B-A3B, publicado por el usuario CreeJee en el ecosistema MLX (Apple Silicon). Se trata de un merge de pesos que combina el esqueleto cuantizado en 8 bits de `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` con los pesos BF16 de razonamiento de `ukisai/Swift-Qwen4-35B-A3B`, y sobre los que se aplican dos LoRA de corrección multilingüe: una de tronco (`Baguvics`, r=16) y otra en la cabeza `lm_head` (`LPFchan v3.2`, r=37). El objetivo declarado es corregir fugas de idioma y mejorar el multilingüismo manteniendo la precisión de un esqueleto MoE en 8 bits.

La arquitectura es MoE (`qwen4_moe`) con atención híbrida: el modelo declara proyecciones de DeltaNet con compuertas (*gated DeltaNet*) junto con proyecciones de `self_attn` estándar, más un flujo MTP (multi-token prediction) nativo y un índice disperso con PLE de N-gramas. El nombre indica 35B de parámetros totales y 3B activos, aunque el recuento no está verificado en la información disponible. El repositorio ocupa 62,1 GB con pesos en safetensors y el pipeline declarado es `image-text-to-text`, con etiquetas de coreano y *multilingual-fix*.

Su relevancia es de nicho pero clara: es una de las variantes 8-bit optimizadas para Apple Silicon que agrupa fixes multilingües y razonamiento en un único artefacto. Los benchmarks publicados por el autor recogen qué tan bien funciona (nombre en coreano, `\ufffd` = 0) y rendimiento esperado en Apple M5 Max 64GB con oMLX 0.8.6rc1 + Splash 1.7.6.

## Test técnico

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: atención `self_attn` + gated DeltaNet, ruta MTP nativa, índice disperso y PLE de N-gramas |
| Parámetros totales | ~35B (según el nombre, recuento sin verificar) |
| Parámetros activos | ~3B (según el nombre, no disponible de forma verificada) |
| Longitud de contexto | Hasta 131.072 tokens (`max_context_window=131072` en la medición del autor) |
| Tipos de cuantización | 8-bit (oQ8e); pesos MoE 8-bit `group_size=64`, PLE 8-bit `group_size=32`, tronco y `lm_head` 8-bit `group_size=64`; existe variante 6-bit (oQ6e) externa |
| Idiomas soportados | No disponible en la metadata; etiquetas de coreano y *multilingual-fix*, con validación publicada sobre coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en MLX (13 shards, ~57,8 GiB de almacenamiento según el autor) |
| Tamaño del repositorio | 62,1 GB |
| Biblioteca | MLX |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un merge multi-fuente, no un entrenamiento nuevo. La receta declarada por el autor es: (1) cargar los pesos de `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` como esqueleto 8-bit (expertos MoE enrutados, PLE de N-gramas, *hyper-connections*, experto compartido, *sparse indexer*, embeddings y draft MTP de 3.260 tensores); (2) sustituir 191 tensores del tronco y de `lm_head` (`linear_attn.{in_proj_qkv, in_proj_z, out_proj, in_proj_a, in_proj_b}`, `self_attn.{q,k,v,o}_proj` y `lm_head`) con los pesos BF16 sin cuantizar de `ukisai/Swift-Qwen4-35B-A3B`; (3) fusionar en `float32` un LoRA de tronco (`Baguvics`, r=16, alpha=16, `trunk_scale=1.0`) para corregir fugas de idioma y recuantizar a 8-bit (`group_size=64`, escalas y sesgos BF16); (4) fusionar en `float32` un LoRA de cabeza (`LPFchan v3.2`, r=37, alpha=37, `head_scale=0.80`) sobre `lm_head` y recuantizar a 8-bit; (5) alinear los 31 tensores `conv1d.weight` a `(8192, 4, 1)` en BF16 e incluir `tokenizer-compat/` y `chat_template.jinja`.

El autor publica métricas de fidelidad del merge (`merged-hybrid.json`): para los 190 módulos del tronco, ratio de proyección direccional medio 0,993436 (mín. 0,951279), coseno de subespacio de entrada activo medio 0,982399 (mín. 0,917876) y coseno de pesos total medio 0,999946 (mín. 0,999883). Para `lm_head`, 223.789 filas de vocabulario con delta activo, coseno por fila del delta medio 0,998790. No se indica kilometraje de datos de entrenamiento ni fases de RLHF/DPO del modelo Qwen4 original: no disponible. El ranking declara compatibilidad con *SSD N-gram Offload* (RAM residente ~36,3 GiB en 64 GB).

## Capacidades

- Razonamiento de cadena larga mediante *thinking mode* (`think`), validado en demostraciones con 1.219–1.908 caracteres de bloque de razonamiento.
- Generación de texto en coreano y presumiblemente multilingüe tras los LoRA de corrección (no se listan los idiomas exactos).
- Resolución de problemas matemáticos: validado con una demostración de prueba matemática en coreano (`seed=42`).
- Llamada a herramientas y function calling: la demo *Multi-Tool Call* emite `search_code` y `read_file` de forma secuencial.
- *Multi-step reasoning* y comportamiento de agente, con terminación por `tool_calls` en la medición.
- Multimodal imagen-texto (`pipeline_tag: image-text-to-text`); no se especifica cuidado o alcance de entrada en los datos disponibles.
- Decodificación especulativa/draft mediante ruta MTP nativa y compatibilidad con `DFlash2` (runtime Splash 1.7.6).
- Offload de PLE en SSD (`qwen4_ple_ssd_offload=true`), pensado para Macs de 64 GB.
- Atención híbrida DeltaNet + self-attention que reduce coste de long-context en Apple Silicon.

## Casos de uso

- Atención al cliente en coreano y otros idiomas: el modelo gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, y el fix multilingüe sirve para evitar que un prompt en coreano derive a inglés o a jirones de caracteres (`\ufffd` = 0 en las pruebas publicadas). Adecuado si el despliegue es en Macs anfitriones y el tráfico es moderado.
- Demostraciones matemáticas y razonamiento formal con *thinking mode*: puede producir pruebas largas con cadena de razonamiento ocupando los tokens de pensar; encaja en tareas de acompañamiento de estudiante o investigación donde la latencia no es crítica (el autor ofrece 251 tok/s en M5 Max con math proof).
- Agente de código sobre repositorios locales: durante la demo `search_code` y `read_file` se encadenan en un solo turno con 109 tok/s; útil como asistente de búsqueda y lectura en pipelines de revisión donde el modelo actúe como planner.
- Generación de blogs y documentación técnica en coreano: validado en la prueba *Gated DeltaNet Korean Blog* con 2.649 tokens generados, 118 tok/s y bloque de think de 1.908 caracteres; es un caso directo de producción de contenido largo.
- Evaluación de fugas de idioma posteriores a un merge: quien use este artefacto como referencia puede medir ratios de coseno y reproducir el pipeline; el repo incluye `merged-hybrid.json` con las métricas.
- Experimentación de inferencia local en Apple Silicon: la variante `oQ8e-mtp` está pensada para Macs de 64 GB con oMLX y Splash, con offload SSD activo, como alternativa a ejecutar llama.cpp/GGUF equivalentes.
- Evaluación comparativa de cuantizaciones: es un caso de laboratorio para medir la pérdida de precisión de oQ8e frente al BF16 original y frente a la variante oQ6e; el autor publica las métricas de fidelidad como línea base.

## Benchmarks y rendimiento

Los únicos números publicados por el autor son mediciones del propio runtime (Apple M5 Max 64GB, oMLX 0.8.6rc1, Splash 1.7.6 + DFlash2, `qwen4_ple_ssd_offload=true`, `max_context_window=131072`). No son benchmarks estándar tipo MMLU/HumanEval/GSM8K.

| Caso de prueba | Terminación | Tokens | Rendimiento | Han / `\ufffd` finales |
|---|---|---|---|---|
| Prueba matemática en coreano (`seed=42, max_tokens=4096`) | stop | 1.441 (`think=1.219`) | 251,20 tok/s | 0 / 0 |
| Multi-tool call (`seed=45`) | tool_calls | 112 (`search_code`, `read_file`) | 109,25 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (`seed=101, max_tokens=8192`) | stop | 2.649 (`think=1.908`, `content=3.260`) | 118,03 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GPQA, MT-Bench…) en la información disponible ni por parte del autor.

## Requisitos de hardware

- VRAM/RAM estimada: no se puede inferir del recuento de parámetros (el autor advierte que el recuento no está verificado). El propio autor reporta ~57,8 GiB de almacenamiento y ~36,3 GiB de RAM residente con *SSD N-gram Offload* activo en un Mac de 64 GB.
- Plataforma: Apple Silicon con MLX. No hay pesos GGUF en este repositorio; el autor ofrece otras variantes GGUF enlazadas.
- GPU recomendadas: Apple M5 Max de 64 GB con oMLX 0.8.6rc1 y Splash 1.7.6 es la configuración en la que se midió. Macs de 128 GB o mayores son el nicho natural para el tamaño completo. En GPUs NVIDIA tipo A100 80GB o H100 80GB podría caber el esqueleto 8-bit, pero no está validado en el repo.
- Cabe en GPU de consumo: en Macs de 64 GB con offload. En RTX 4090 (24 GB) no cabe el tamaño total, aunque la variante 6-bit (~45,4 GiB) tampoco. En GPUs de 48 GB (RTX A6000, L40S) podría plantearse con offload, no verificado.
- Opciones de despliegue: MLX vía oMLX y Splash; GGUF equivalente disponible en otros repos del autor para llama.cpp/Ollama (no validado en este repo).
- Latencia y throughput: 251 tok/s en razonamiento matemático en coreano; 118 tok/s en generación de blog; 109 tok/s en una ronda de tool calling. Todo con `qwen4_ple_ssd_offload=true`.
- Ajustes recomendados: `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7` para evitar bucles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp (este) | ~35B / ~3B activos (sin verificar) | hasta 131.072 | Apache 2.0 | safetensors MLX, 8-bit | Merge de fixes de idioma + razonamiento; runtime Apple Silicon |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp | ~35B / ~3B activos (sin verificar) | hasta 131.072 | Apache 2.0 | safetensors MLX, 6-bit | Variante 6-bit (~45,4 GiB almacenamiento, ~28,7 GiB residentes) |
| Swift-Qwen4-35B-A3B-oQ8e-mtp (mlx-community) | ~35B / ~3B activos (sin verificar) | no disponible | no disponible en la información | safetensors MLX, 8-bit | Esqueleto base sin los LoRA multilingües ni el tronco BF16 de ukisai |
| Swift-Qwen4-35B-A3B (ukisai, BF16) | ~35B / ~3B activos (sin verificar) | no disponible | no disponible en la información | safetensors MLX, BF16 | Fuente de los pesos de razonamiento, sin cuantizar |
| Qwen4-35B-A3B original | ~35B / ~3B activos (sin verificar) | no disponible | Apache 2.0 (según la ficha del repo) | safetensors | Modelo origen de la familia; sin fixes multilingües |

No se dispone de datos comparativos de rendimiento entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un merge experimental: el autor documenta métricas de fidelidad, pero no hay evaluación estándar independiente ni informe de regresiones cualitativas.
- Los LoRA de corrección multilingüe (Baguvics r=16 con `trunk_scale=1.0`; LPFchan r=37 con `head_scale=0.80`) están calibrados para fugar menos en coreano; su efecto general sobre el cualitativo en otras lenguas no está documentado en la ficha.
- No se indica el conjunto de idiomas cubiertos: la ficha habla de multilingüe, pero solo se ha validado coreano en las pruebas mostradas.
- `pipeline_tag: image-text-to-text` pero la descripción del autor no detalla el tratamiento de imágenes; la calidad multimodal no está reportada.
- El término `parameters` del repo declara recuento sin verificar; por tanto, cualquier cálculo de VRAM derivado del tamaño nominal (35B) es de riesgo. El autor recomienda explícitamente activar `qwen4_ple_ssd_offload=true` en Macs de 64 GB.
- Requiere el runtime oMLX + Splash en versiones concretas (oMLX 0.8.6rc1, Splash 1.7.6) y, en la práctica, GPU Apple Silicon; no es un artefacto portable a pipelines CUDA sin recuantizar o pasar por los GGUF equivalentes.
- Riesgo de alucinación: no hay evaluaciones específicas (TruthfulQA, HaluEval). La razón `think` se recomienda controlar con `max_tokens` para evitar derivas.
- Riesgo de bucles de generación si no se aplican las recomendaciones de muestreo (el autor documenta penalizaciones anti-bucle).
- El repo pesa 62,1 GB; seis shards suman 57,8 GiB según el autor, lo que exige disco y ancho de banda escalonado.
- Sin garantía de actualización: el autor publica un porfolio amplio de variantes (oQ6e, GGUF, Strata, Basalt, Heretic, Cyber) y la ficha no aclara cuál es la versión recomendada a futuro.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Porfolio unificado Apple Silicon (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante 6-bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Hubs GGUF relacionados: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF ; https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF ; https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF ; https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variantes Strata y Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata ; https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base (esqueleto 8-bit): https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Modelo base (pesos BF16 de razonamiento): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Métricas de fidelidad del merge (`merged-hybrid.json`): ver repositorio del propio modelo
- Kit de tokens y plantilla de chat: `./tokenizer-compat/` y `./chat_template.jinja` dentro del repo

No se han encontrado en los resultados de búsqueda enlaces técnicos adicionales relevantes sobre este modelo (los resultados obtenidos tratan de SharePoint multilingüe y no guardan relación).
