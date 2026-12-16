# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un checkpoint híbrido de la familia Qwen4 MoE (35B parámetros totales, 3B activos) publicado por el usuario CreeJee para el runtime MLX de Apple. No es un entrenamiento desde cero: es un merge quirúrgico que combina el esqueleto cuantizado en 6 bits de `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` con pesos de razonamiento en BF16 puro de `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de corrección multilingüe (Baguvics para el trunk, LPFchan v3.2 para el `lm_head`).

El objetivo declarado es corregir fugas de idioma (language leak) en coreano y otros idiomas sin degradar el razonamiento, manteniendo una huella de almacenamiento de ~45,4 GiB y ~28,7 GiB residentes en memoria con offload SSD de la tabla N-gram PLE. El pipeline es `image-text-to-text`, por lo que el modelo admite entradas de imagen y texto, y la licencia es Apache-2.0.

Su relevancia práctica es acotada pero clara: es una receta reproducible (incluye script de construcción) para ejecutar un MoE de 35B en Macs de 64 GB con velocidades medidas de 120-247 tok/s, algo relevante para desarrolladores que trabajan en local con Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE Qwen4 con DeltaNet/atención híbrida, Hyper-Connections, Shared Expert, Sparse Indexer, N-gram PLE y MTP nativo (draft multi-token) |
| Parámetros totales | 35B (según nomenclatura del repo; recuento no verificado) |
| Parámetros activos | 3B (A3B, según nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | oQ6e-mtp: 6 bits en expertos MoE enrutados y N-gram PLE (`group_size=32`); 8 bits en trunk no-experto, embeddings, shared expert, sparse indexer y MTP draft (`group_size=64`, affine) |
| Idiomas soportados | no disponible en la model card; incluye correcciones multilingües orientadas a coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, ~45,37 GiB; sin tensores float16 (BF16: 2381, U32: 876, I64: 3) |

## Arquitectura y entrenamiento

El modelo es un merge de precisión mixta sobre el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp`. Los 190 módulos del trunk (proyecciones `linear_attn.{in_proj_qkv, in_proj_z, out_proj, in_proj_a, in_proj_b}` y `self_attn.{q,k,v,o}_proj`) más el `lm_head` (191 tensores en total) se cargan en BF16 sin cuantizar desde `ukisai/Swift-Qwen4-35B-A3B`. Sobre esos pesos se fusionan dos LoRA en float32: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16, alpha=16, `trunk_scale=1.0`) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (r=37, alpha=37, `head_scale=0.80`). Después se cuantiza en una sola pasada a 8 bits con `group_size=64` affine y escalas/sesgos en BF16, sin doble cuantización.

La fidelidad del merge está documentada en `merged-hybrid.json`: ratio de proyección direccional medio 0,993436 (mínimo 0,951279) en los 190 módulos del trunk, similitud coseno del subespacio activo 16-D de 0,982399 de media, y similitud coseno de pesos completos 0,999946 de media frente al merge en fp32. En el `lm_head`, 223.789 filas de vocabulario tienen delta activo (`||ΔW_i||_2 > 1e-3`) con coseno medio por fila de 0,998790.

No hay información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO; el modelo hereda lo que aporten los checkpoints base de Qwen Team y UkisAI.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think) y modo no-thinking, con parámetros de muestreo distintos recomendados para cada uno.
- Generación y razonamiento matemático: la model card incluye una prueba de demostración matemática en coreano con 1.647 caracteres de razonamiento.
- Tool calling y function calling: se documenta una llamada múltiple a herramientas (`search_code`, `read_file`) con finalización en `tool_calls`.
- Capacidades de agente y razonamiento multi-paso, con decodificación especulativa nativa vía MTP (multi-token prediction) y runtime Splash/DFlash2.
- Entrada image-text-to-text según el pipeline declarado, aunque no se detallan capacidades de visión concretas.
- Multilingüe con corrección específica de fugas de idioma orientada a coreano; en las pruebas medidas no aparecen caracteres Han ni `\ufffd` en la salida.
- N-gram PLE (Probabilistic Lookup Embeddings) con offload a SSD para reducir memoria residente.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo está empaquetado en MLX con cuantización oQ6e-mtp y offload SSD de la tabla N-gram, lo que permite ejecutar un MoE de 35B en un Mac de 64 GB con ~28,7 GiB residentes.
- Asistentes de programación con tool calling: el soporte de llamadas a herramientas y el modo thinking encajan en flujos de búsqueda de código y lectura de ficheros, como demuestra el caso de prueba con `search_code` y `read_file`.
- Razonamiento matemático asistido: la prueba de demostración matemática en coreano con 1.691 tokens y 246,79 tok/s muestra viabilidad para tareas de prueba formal en local.
- Generación de contenido en coreano y multilingüe: las LoRA de corrección de fugas de idioma están pensadas para evitar mezcla de idiomas en salidas largas, como el blog de 4.126 tokens medido con 0 caracteres Han.
- Pipelines de agentes multi-paso: el MTP nativo y el modo thinking permiten cadenas de razonamiento con decodificación especulativa, útil en agentes que planifican y ejecutan herramientas.
- Evaluación de recetas de merge: el repositorio incluye el script `build_swift_oq4e_hybrid.py` y métricas de fidelidad, útil para investigadores que quieran reproducir o auditar fusiones de LoRA sobre MoE cuantizados.
- Prototipado de aplicaciones image-text-to-text en local: el pipeline declarado permite experimentar con entradas mixtas imagen y texto sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye mediciones de runtime en Apple M5 Max 64GB con oMLX 0.8.6rc1 y Splash 1.7.6 + DFlash2:

| Caso de prueba | Finalización | Tokens | Throughput | Han / `\ufffd` |
|---|---|---|---|---|
| Demostración matemática en coreano (`seed=42`, `max_tokens=4096`) | `stop` | 1.691 (think=1.647 chars) | 246,79 tok/s | 0 / 0 |
| Llamada múltiple a herramientas (`seed=45`) | `tool_calls` | 197 (`search_code`, `read_file`) | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (`seed=101`, `max_tokens=8192`) | `stop` | 4.126 (content=4.958 chars) | 121,04 tok/s | 0 / 0 |

## Requisitos de hardware

- Almacenamiento: ~45,4 GiB en disco (10 shards safetensors).
- Memoria residente: ~28,7 GiB con offload SSD de la tabla N-gram activado (`qwen4_ple_ssd_offload=true`); la tabla N-gram ocupa ~16,7 GiB y se transmite desde SSD.
- Hardware medido: Apple M5 Max con 64 GB de memoria unificada.
- GPU recomendadas: no disponible para CUDA; el formato MLX está orientado a Apple Silicon. No hay datos de despliegue en A100, H100 o RTX 4090.
- Cabe en consumer GPU: no disponible; el formato y el runtime son específicos de Apple Silicon.
- Opciones de despliegue: oMLX 0.8.6rc1 con Splash 1.7.6 y DFlash2, con `trust_remote_code: true` obligatorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 120-247 tok/s según el caso, medidos en M5 Max 64GB.
- Parámetros de muestreo recomendados: modo thinking/agente con `temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`; modo no-thinking con `temperature=0.70`, `top_p=0.80`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=1.2-1.5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Almacenamiento | Residentes | Licencia |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B / 3B activos | 4 bits MoE, 8 bits trunk | ~33,0 GiB | ~20,9 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp (este) | 35B / 3B activos | 6 bits MoE, 8 bits trunk | ~45,4 GiB | ~28,7 GiB | Apache-2.0 |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | 35B / 3B activos | 8 bits MoE, 8 bits trunk | ~57,8 GiB | ~36,3 GiB | Apache-2.0 |

Las tres variantes comparten esqueleto, receta de merge y correcciones multilingües; difieren solo en la precisión de los expertos MoE y, por tanto, en almacenamiento y memoria residente. La variante 4bit es la más ligera, la oQ8e la de mayor precisión y esta oQ6e el punto intermedio. No hay datos de benchmarks comparativos entre las tres variantes.

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) procede de la nomenclatura del repositorio y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No hay información sobre longitud de contexto máxima, composición del dataset ni idiomas soportados de forma oficial.
- Las métricas de fidelidad del merge son de reconstrucción de pesos, no de calidad de salida; no sustituyen a una evaluación de benchmarks.
- El modelo está empaquetado exclusivamente para MLX y requiere oMLX + Splash con `trust_remote_code: true`; no hay soporte documentado para runtimes CUDA.
- El offload SSD de la tabla N-gram es necesario en Macs de 64 GB; sin él, la memoria residente aumenta y puede no caber.
- Riesgo de bucles de repetición: la propia model card recomienda parámetros anti-loop específicos, lo que indica que el modelo puede entrar en repeticiones con ajustes de muestreo por defecto.
- Las correcciones multilingües están orientadas a coreano; el comportamiento en otros idiomas no está medido.
- Al ser un merge de terceros sobre checkpoints de terceros, la trazabilidad de datos de entrenamiento y posibles sesgos heredados no está documentada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los checkpoints base y LoRA de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Pesos de razonamiento BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de corrección del trunk: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección del lm_head: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
