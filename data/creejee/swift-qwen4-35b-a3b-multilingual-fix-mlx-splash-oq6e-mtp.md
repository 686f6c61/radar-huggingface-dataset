# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es una compilación híbrida de cuantización publicada por CreeJee sobre la arquitectura Qwen4 (familia MoE de Alibaba/Qwen Team). El modelo parte del esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (expertos MoE y PLE N-gram a 6 bits, tronco no experto a 8 bits) y le injerta en BF16 puro los pesos de razonamiento de `ukisai/Swift-Qwen4-35B-A3B`, además de fusionar dos LoRA de corrección multilingüe (`Baguvics` sobre el tronco y `LPFchan v3.2` sobre el `lm_head`).

El resultado es un checkpoint de aproximadamente 56.800 millones de parámetros totales (con 3.000 millones activos por token, dado el diseño MoE "A3B") empaquetado en 48,7 GB de safetensors distribuidos en 10 shards, pensado para ejecutarse en Apple Silicon mediante MLX con los runtimes oMLX y Splash. La relevancia de esta ficha radica en que documenta una receta de fusión reproducible (transplante BF16 selectivo sobre esqueleto cuantizado) y unas métricas de fidelidad de fusión poco habituales en la comunidad.

La licencia Apache-2.0 y el soporte declarado de image-text-to-text lo sitúan como un modelo multimodal de propósito general para despliegue local en Macs de gama alta, con atención especial a la corrección de fugas de idioma (language leak) en coreano y otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (atención estándar + Gated DeltaNet lineal) y N-gram PLE (Product/Lookup Embedding) |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B por token (variante A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e-mtp: expertos MoE y PLE N-gram a 6 bits (group_size=32), tronco no experto a 8 bits (group_size=64, affine); sin doble cuantización |
| Idiomas soportados | no disponible (la model card menciona corrección multilingüe y coreano; no se detalla la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, ~48,7 GB en repo; ~45,37 GiB de pesos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE: un tronco transformer con capas de atención estándar (`self_attn.{q,k,v,o}_proj`) combinadas con capas Gated DeltaNet de atención lineal (`linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}`), expertos enrutados dispersos (routed MoE), un shared expert y un indexador disperso (sparse indexer). Incorpora además N-gram PLE, una tabla de embeddings de lookup de aproximadamente 16,7 GiB que se puede transmitir desde SSD, y un borrador MTP (Multi-Token Prediction) nativo para decodificación especulativa.

El entrenamiento original corresponde al Qwen Team (no se detallan en la información disponible el número de tokens ni la composición del dataset). Sobre esa base, UkisAI publicó un checkpoint "Swift" con pesos de razonamiento optimizados en BF16, y este repo aplica una receta de fusión concreta: transplante de 191 tensores (190 proyecciones de tronco más el `lm_head`) en BF16 sin cuantizar sobre el esqueleto oQ6e, fusión de la LoRA `Baguvics` (r=16, alpha=16, `trunk_scale=1.0`) sobre el tronco en float32 y fusión de la LoRA `LPFchan v3.2` (r=37, alpha=37, `head_scale=0.80`) sobre el `lm_head`, ambas seguidas de cuantización a 8 bits en una sola pasada.

La fidelidad de la fusión está medida y publicada: para los 190 módulos de tronco, el ratio de proyección direccional medio es 0,993436 (mínimo 0,951279), la similitud coseno del subespacio de entrada LoRA es 0,982399 de media (mínimo 0,917876) y la similitud coseno del peso completo es 0,999946 de media. Para el `lm_head`, 223.789 filas de vocabulario activas alcanzan una similitud coseno de delta por fila de 0,998790.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" explícito (la model card menciona etiquetas think en las pruebas de razonamiento matemático).
- Capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Razonamiento matemático: la model card reporta una prueba de demostración matemática en coreano completada con 1.691 tokens generados.
- Tool calling y function calling: se documenta una prueba multi-herramienta con `search_code` y `read_file` que finaliza con `tool_calls`.
- Soporte de agentes y razonamiento multi-paso con llamadas encadenadas a herramientas.
- Capacidades multilingües reforzadas mediante las dos LoRA de corrección (trunk y head), con énfasis en coreano.
- Decodificación especulativa nativa mediante MTP (Multi-Token Prediction).
- Generación de texto largo: en la prueba de blog en coreano se generaron 4.126 tokens con 4.958 caracteres de contenido.

## Casos de uso

- Razonamiento matemático y demostraciones formales en local: el modelo puede resolver demostraciones paso a paso con modo thinking activado, útil para investigadores que necesitan verificar cadenas de razonamiento sin enviar datos a la nube.
- Agentes de búsqueda y lectura de código: la prueba multi-herramienta con `search_code` y `read_file` demuestra que puede orquestar llamadas a herramientas en pipelines de análisis de repositorios.
- Asistencia multilingüe en coreano y otros idiomas: las LoRA de corrección reducen la fuga de idioma, lo que lo hace adecuado para atención al cliente o generación de contenido en coreano sin mezcla indeseada de tokens de otros alfabetos.
- Generación de documentación técnica y blogs: la prueba de blog en coreano con 4.126 tokens y 4.958 caracteres de contenido muestra capacidad para textos largos coherentes.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, puede emplearse en tareas de captioning, extracción de información de capturas o moderación de contenido visual con salida textual.
- Prototipado de asistentes conversacionales en Apple Silicon: gracias al offload de SSD y al runtime MLX, se puede desplegar en un Mac de 64 GB para desarrollo y pruebas sin GPU dedicada.
- Evaluación de recetas de cuantización: el repo incluye scripts de reproducibilidad (`build_swift_oq4e_hybrid.py`), útil para equipos que investigan fusión de LoRA sobre esqueletos cuantizados.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de throughput y finalización en Apple M5 Max de 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, con `qwen4_ple_ssd_offload=true` y sampling anti-loop (temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7):

| Prueba | Finalización | Tokens | Throughput | Han / `\ufffd` |
|---|---|---|---|---|
| Demostración matemática en coreano (seed=42, max_tokens=4096) | stop | 1.691 (think=1.647 chars) | 246,79 tok/s | 0 / 0 |
| Llamada multi-herramienta (búsqueda + lectura de código, seed=45) | tool_calls | 197 | 120,01 tok/s | 0 / 0 |
| Blog en coreano con Gated DeltaNet (seed=101, max_tokens=8192) | stop | 4.126 (content=4.958 chars) | 121,04 tok/s | 0 / 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/residencia: ~45,37 GiB de pesos en disco; ~28,7 GiB residentes en memoria con SSD N-gram Offload activado en un Mac de 64 GB (la tabla N-gram de ~16,7 GiB se transmite desde SSD).
- GPU recomendadas: Apple Silicon de gama alta (M5 Max 64 GB verificado); no se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: solo en configuraciones Apple Silicon con memoria unificada suficiente (64 GB verificados); no se confirma para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX con oMLX 0.8.6rc1 y Splash 1.7.6 (más DFlash2); requiere `trust_remote_code: true` y `qwen4_ple_ssd_offload: true` en Macs de 64 GB.
- Latencia y throughput: 246,79 tok/s en razonamiento matemático, 120,01 tok/s en tool calling y 121,04 tok/s en generación de texto largo, medidos en M5 Max 64 GB.
- Variantes de cuantización del mismo autor: 4 bits (~33,0 GiB en disco, ~20,9 GiB residentes) y 8 bits (~57,8 GiB en disco, ~36,3 GiB residentes).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ6e-mtp) | ~56,8 B totales / ~3 B activos | no disponible | 6 bits expertos + 8 bits tronco | Apache-2.0 | Hugging Face, MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | ~56,8 B totales / ~3 B activos | no disponible | 4 bits expertos + 8 bits tronco | Apache-2.0 | Hugging Face, MLX |
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp | ~56,8 B totales / ~3 B activos | no disponible | 8 bits expertos + 8 bits tronco | Apache-2.0 | Hugging Face, MLX |
| ukisai/Swift-Qwen4-35B-A3B (base BF16) | ~56,8 B totales / ~3 B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |

Las tres variantes del mismo autor comparten arquitectura y licencia; difieren en el equilibrio entre calidad y huella de memoria. La variante de 4 bits es la más ligera (~20,9 GiB residentes), la de 8 bits la de mayor fidelidad (~36,3 GiB residentes) y esta de 6 bits ocupa el punto intermedio (~28,7 GiB residentes).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen4 cabe esperar los sesgos del corpus original, no evaluados aquí.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el modo thinking puede producir cadenas de razonamiento plausibles pero incorrectas.
- Limitaciones de contexto e idioma: la longitud de contexto no está especificada y la lista de idiomas soportados no está disponible; la corrección multilingüe se centra en coreano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base y de las LoRA fusionadas (`Baguvics`, `LPFchan`) antes de producción.
- Dependencia de runtime: requiere oMLX y Splash concretos, `trust_remote_code: true` y, en Macs de 64 GB, el offload de SSD del N-gram; sin ello el modelo no carga en memoria.
- Reproducibilidad limitada: solo se publica un script de construcción (`build_swift_oq4e_hybrid.py`); no hay resultados de benchmarks estándar que permitan comparar con otros modelos de la misma categoría.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-13), por lo que no hay evidencia de uso en producción.
- El sampler recomendado (anti-loop con repetition_penalty y presence_penalty) sugiere que el modelo puede entrar en bucles de repetición sin ajuste fino de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante 4 bits: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante 8 bits: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Esqueleto base: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Pesos de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
