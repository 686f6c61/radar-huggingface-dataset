# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es una fusión de pesos publicada por CreeJee sobre la familia Qwen4, en concreto un modelo MoE de 35B de parámetros totales con 3B activos (según la nomenclatura A3B del identificador). El modelo parte del esqueleto cuantizado en 8 bits `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`, al que se le trasplantan en BF16 las proyecciones de tronco y la cabeza `lm_head` del checkpoint de razonamiento `ukisai/Swift-Qwen4-35B-A3B`, y se le aplican dos LoRA de corrección multilingüe: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (rango 16) sobre el tronco y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (rango 37) sobre `lm_head`.

El objetivo declarado es corregir fugas de idioma y mejorar el multilingüismo (con énfasis en coreano) manteniendo la eficiencia de razonamiento del checkpoint Swift, todo empaquetado en formato MLX para ejecución en Apple Silicon con el runtime oMLX y el backend Splash. Incorpora además MTP (multi-token prediction) nativo como draft para decodificación especulativa y una tabla N-gram PLE que puede descargarse a SSD para reducir la memoria residente.

Es relevante ahora porque demuestra un patrón de ingeniería de modelos muy práctico: fusionar correcciones LoRA sobre un esqueleto cuantizado sin doble cuantización, con métricas de fidelidad de la fusión publicadas y un despliegue optimizado para equipos Mac de 64 GB que alcanza más de 250 tok/s en generación con razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (DeltaNet lineal + self-attention), hyper-connections, shared expert, sparse indexer, N-gram PLE y MTP nativo |
| Parametros totales | 35B (según nomenclatura del identificador; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B del identificador) |
| Longitud de contexto | 131.072 tokens (ventana máxima recomendada en la configuración de runtime) |
| Tipos de cuantizacion | 8 bits (oQ8e): expertos MoE enrutados `group_size=64`, N-gram PLE `group_size=32`, tronco y `lm_head` en 8 bits `group_size=64` affine con escalas/sesgos BF16; existe variante oQ6e de 6 bits |
| Idiomas soportados | No disponible (etiquetas: korean, multilingual-fix) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX, 13 shards, ~57,8 GiB en disco |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 con 35B de parámetros totales y 3B activos por token. La arquitectura combina capas de atención lineal DeltaNet (proyecciones `linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`) con capas de self-attention clásica (`self_attn.{q,k,v,o}_proj`), e incluye hyper-connections, un shared expert, un sparse indexer para el enrutado y una tabla N-gram PLE (probablemente positional/lookup embeddings) de aproximadamente 21,5 GiB. Dispone de MTP (multi-token prediction) nativo como cabeza draft para decodificación especulativa, y de 31 tensores `conv1d.weight` alineados a `(8192, 4, 1)` en BF16.

No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que sí está documentado es el proceso de fusión: se parte del esqueleto 8 bits `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` (3.260 tensores en 13 shards), se trasplantan en BF16 sin cuantizar las 190 proyecciones de tronco y `lm_head` de `ukisai/Swift-Qwen4-35B-A3B`, y se fusionan en float32 las dos LoRA multilingües antes de recuantizar en una sola pasada a 8 bits. Las métricas de fidelidad publicadas son altas: ratio de proyección direccional medio 0,9934 (mínimo 0,9513) en los 190 módulos de tronco, similitud coseno del subespacio LoRA medio 0,9824, similitud coseno de pesos completos medio 0,999946, y similitud coseno por fila media 0,99879 en las 223.789 filas activas de `lm_head`.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) y modo no-thinking, con parámetros de muestreo diferenciados para cada uno.
- Razonamiento matemático: la model card verifica una prueba matemática en coreano de 1.441 tokens con 1.219 caracteres de razonamiento.
- Tool calling y function calling: verificado con una llamada multi-herramienta (`search_code`, `read_file`) que termina correctamente en `tool_calls`.
- Capacidades de agente y razonamiento multi-paso, con soporte de modo agente.
- Pipeline `image-text-to-text`, lo que indica soporte de entrada de imagen junto a texto.
- Multilingüismo reforzado mediante dos LoRA de corrección, con énfasis en coreano y eliminación de fugas de idioma.
- Decodificación especulativa mediante MTP nativo y backend Splash con DFlash2.
- Descarga de la tabla N-gram PLE a SSD para reducir la memoria residente.

## Casos de uso

- Asistente de razonamiento matemático en coreano y otros idiomas: el modelo genera cadenas de razonamiento extensas (más de 1.200 caracteres en la prueba verificada) con 251 tok/s en Apple M5 Max, adecuado para tutoría interactiva donde la latencia importa.
- Agente de código con tool calling: la llamada multi-herramienta verificada (`search_code` + `read_file`) demuestra que puede integrarse en flujos de búsqueda y lectura de repositorios, con 109 tok/s en ese escenario.
- Generación de contenido largo multilingüe: la prueba de blog en coreano con 2.649 tokens generados (1.908 de razonamiento y 3.260 caracteres de contenido) muestra capacidad para artículos estructurados con contexto de hasta 131.072 tokens.
- Corrección de fugas de idioma en productos multilingües: las LoRA de `Baguvics` y `LPFchan` están diseñadas específicamente para reducir mezclas de idioma, útil en atención al cliente o traducción donde el modelo base filtraba tokens de otro idioma.
- Despliegue local en Mac de 64 GB: con `qwen4_ple_ssd_offload=true` la huella residente baja a ~36,3 GiB, lo que permite ejecutar el modelo en un equipo de sobremesa Apple Silicon sin GPU dedicada.
- Procesamiento de imagen y texto: el pipeline `image-text-to-text` habilita tareas de descripción de imágenes o问答 visual combinadas con razonamiento textual.
- Evaluación de técnicas de fusión de LoRA: las métricas de fidelidad publicadas y el script `build_swift_oq4e_hybrid.py` lo convierten en referencia reproducible para investigar merge de adaptadores sobre esqueletos cuantizados.

## Benchmarks y rendimiento

Datos verificados por el autor en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 + DFlash2, `qwen4_ple_ssd_offload=true` y `max_context_window=131072`:

| Caso de prueba | Finalización | Tokens | Throughput | Han / `\ufffd` finales |
|---|---|---|---|---|
| Prueba matemática en coreano (`seed=42, max_tokens=4096`) | `stop` | 1.441 (think=1.219 chars) | 251,20 tok/s | 0 / 0 |
| Llamada multi-herramienta (`seed=45`) | `tool_calls` | 112 (`search_code`, `read_file`) | 109,25 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (`seed=101, max_tokens=8192`) | `stop` | 2.649 (think=1.908 chars, content=3.260 chars) | 118,03 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Almacenamiento: ~57,8 GiB en disco (13 shards safetensors).
- Memoria residente: ~57,8 GiB sin offload; ~36,3 GiB con `qwen4_ple_ssd_offload=true` (la tabla N-gram de ~21,5 GiB se transmite desde SSD).
- Hardware verificado: Apple M5 Max de 64 GB. No hay datos de ejecución en GPU NVIDIA.
- Al ser formato MLX, el despliegue está orientado a Apple Silicon mediante el runtime oMLX y el backend Splash; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Throughput medido: 251,20 tok/s en razonamiento matemático, 118,03 tok/s en generación de blog largo y 109,25 tok/s en tool calling.
- Ajustes de muestreo recomendados: modo thinking/agente con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`; modo no-thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.2–1.5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ8e-mtp) | 35B totales / 3B activos | 131.072 | 8 bits | Apache-2.0 | ~57,8 GiB disco, ~36,3 GiB residente con offload |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp` | 35B / 3B | No disponible | 6 bits expertos, 8 bits tronco | Apache-2.0 | ~45,4 GiB disco, ~28,7 GiB residente |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` | 35B / 3B | No disponible | 8 bits | No disponible | Esqueleto base sin las correcciones LoRA multilingües |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / 3B | No disponible | BF16 | No disponible | Checkpoint de razonamiento eficiente, fuente del tronco BF16 |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; los 35B totales y 3B activos se infieren de la nomenclatura del identificador, no de una medición.
- No se documentan datos de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.
- La model card advierte de riesgo de bucles en generación y recomienda parámetros anti-loop específicos (`repetition_penalty=1.05`, `presence_penalty=0.7`); sin ellos la calidad puede degradarse.
- El sesgo y el rendimiento fuera de coreano y los idiomas del modelo base no están evaluados; las etiquetas indican corrección multilingüe pero no se detallan los idiomas cubiertos.
- El despliegue está restringido de facto a Apple Silicon con oMLX y Splash; no hay soporte documentado para otros runtimes.
- En Mac de 64 GB es obligatorio activar `qwen4_ple_ssd_offload` y limitar la ventana a ~131.072 tokens para evitar falta de memoria.
- La licencia Apache-2.0 permite uso comercial, pero las LoRA y checkpoints base tienen sus propias condiciones no detalladas en esta información.
- El modelo tiene 0 likes y 460 descargas en el momento de la ficha; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Checkpoint de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante oQ6e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Script de fusión: `./scripts/build_swift_oq4e_hybrid.py` (incluido en el repositorio)
- Métricas de fidelidad: `./merged-hybrid.json` (incluido en el repositorio)
