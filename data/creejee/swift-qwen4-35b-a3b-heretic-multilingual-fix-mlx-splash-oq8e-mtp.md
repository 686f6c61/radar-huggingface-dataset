# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen
Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un modelo moe de Qwen4-35B-A3B en formato MLX para Apple Silicon, publicado por CreeJee. Combina el esqueleto `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` con derivados Heretic v3 (abliterated), el fix de fuga de logits de Baguvics y el Multilingual-Fix v3.2 de LPFchan. La señal de pipeline es `image-text-to-text`, por lo que soporta entradas multimodales de imagen y texto.

El modelo usa 8 bits en los expertos MoE, en el trunk, la cabeza y el MTP, y empaqueta 13 shards safetensors de aproximadamente 57,8 GB en disco. Con `qwen4_ple_ssd_offload: true` la memoria residente baja a unos 36,3 GB, lo que permite ejecutarlo en Macs de 64 GB o más. Incluye soporte MTP (MTP ligado a ngram), DFlash2 para decodificación especulativa y la opción Splash/oMLX.

Es relevante porque unifica varias correcciones en una sola pasada en FP32 desde BF16, sin cuantización doble: sustituye los tensores de proyección ablacionados, corrige el multilingüismo y elimina la fuga en la cabeza, manteniendo la cuantización de 8 bits. La licencia es Apache 2.0, pero se trata de un build sin rechazos de seguridad orientado a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) en formato MLX; MTP y decodificación especulativa DFlash2 |
| Parametros totales | 35B nominales (etiqueta del repo: 35B; recuento sin verificar) |
| Parametros activos | 3B nominales (etiqueta A3B del repo; sin detalle publicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en expertos MoE, PLE, trunk, cabeza y MTP (`oQ8e`; `gs=64`); KV cache int8 opcional |
| Idiomas soportados | no disponible (incluye Multilingual-Fix v3.2; tags `korean`, `multilingual-fix`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (13 shards, aprox. 57,8 GiB) |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos de la familia Qwen4 (etiquetas `qwen4`, `qwen4_moe`) con una rama compacta de parámetros activos, la cual se plasmaría en 35B totales y 3B activos según el nombre del repositorio. Suele incluir cabezas predictivas de múltiples tokens (MTP), aquí integrado con ngram, y se usa DFlash2 como draft para decodificación especulativa. Los pesos se distribuyen en 8 bits, incluidos los expertos MoE, con cuantización por grupos de 64.

El entrenamiento base no se documenta en la información disponible. La construcción es un merge de cinco modelos: el esqueleto MLX, el derivado `Uncensored-Heretic`, la LoRA `langleak-fix-LoRA` (escala 1,0) y la LoRA `Multilingual-Fix-LoRA (rank=37, escala 0,80 en `lm_head`), entre otros. Se reemplazan 44 tensores de proyección BF16 en las capas 18 a 39, sin tocar ninguno de los 40 expertos enrutados, y todo se funde en FP32 en una sola pasada antes de cuantizar a 8 bits. El autor reporta una coseno mínima posterior a la cuantización de 0,999932 (media 0,999956) y una coseno preescritura T1 mínima de 0,993984.

## Capacidades
- Generación de texto conversacional en modo estándar y en modo de razonamiento tangencial (thinking/agente, con las etiquetas think).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento multi-paso y uso como agente con recomendaciones de parámetros para modo thinking y modo no-thinking.
- Decodificación especulativa con DFlash2 y MTP, que acelera la generación en Apple Silicon.
- Multiingüístico, incluye correcciones de fuga de lenguajes (`langleak-fix`) y Multilingual-Fix v3.2; se menciona coreano como idioma destacado.
- Función de llamada a herramientas (tool calling): no se documenta explícitamente en la información disponible.
- Producción de texto sin rechazos de seguridad (apatía ablacionada), orientado a investigación.

## Casos de uso
- Asistente local conversacional en Mac: con 36,3 GiB residentes en cuantización de 8 bits, cabe en Macs de 64 GB o más y se sirve con Splash/oMLX; el modo thinking permite razonamiento de varios pasos y el modo no-thinking ajusta la latencia para chat general.
- Investigación de alineación y jailbreaks: al distribuir un modelo Heretic con 44 tensores ablacionados y documentación de verificación, sirve para estudiar cómo hay que redirigir las respuestas de rechazo.
- Evaluación multilingüe y trabajo con coreano: el merge introduce los parches `langleak-fix` y `Multilingual-Fix v3.2` (rango 37, escala 0,80 en `lm_head`), por lo que es adecuado para medir mejoras en idiomas que el modelo base solía fugar.
- Escritura creativa y generación libre: el modelo ha reducido considerablemente los rechazos incorporados y permite generar textos creativos sin las restricciones habituales, en un entorno local controlado.
- Procesamiento de documentos escaneados y preguntas sobre imágenes: como pipeline `image-text-to-text`, puede responder preguntas sobre páginas, capturas o gráficos en una conversación.
- Agentes con decodificación especulativa en Apple Silicon: DFlash2 junto con MTP reduce la latencia en tareas de varios pasos; las recetas que recomienda el autor para modo thinking/agente aplican `temperature=0,75`, `top_p=0,90`, `top_k=20`.
- Despliegue vía GGUF en hardware no Apple: el mismo linaje se publica en varios repositorios GGUF de CreeJee orientados a pipelines de inferencia clásicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unificada estimada: alrededor de 36,3 GiB residentes con `qwen4_ple_ssd_offload: true`; 57,8 GiB de almacenamiento para los 13 shards. Sin offloading, el modelo cargado completo ocupa más de 57 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o más (perfil «Mac Flagship 64+ GB»). Se mencionan opciones para 16–32 GB Mac solo activando el offload de PLE a SSD y el entrenamiento con menos bits (variantes oQ3e, oQ5e, oQ6e).
- GPU de consumo convencionales (RTX 4090, A100, H100): no se documentan; el formato MLX es específico de Apple Silicon. Existen publicaciones GGUF/ROCm del mismo linaje (referidos en la model card) para otras plataformas.
- Despliegue: `splash serve CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp --kv-format int8` qué pide `trust_remote_code: true`, la selección de `RadixArk/Qwen4-35B-A3B-Dflash2` como modelo draft, y soporte de `qwen4_ple_ssd_offload: true`. También funciona con oMLX (versión 0,8.6rc2 o posterior) y hay variantes equivalentes en GGUF para llama.cpp/Ollama en los repositorios caminos del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp (este) | 35B totales / 3B activos (etiqueta) | no disponible | MLX safetensors, 8 bits | Apache 2.0 | Merge con ablación Heretic y fixes multilingües, MTP y DFlash2 |
| mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp (esqueleto) | 35B / 3B (etiqueta) | no disponible | MLX, 8 bits | no disponible | Base comunitaria de oQ8e + MTP, sin los parches Heretic ni Multilingual-Fix |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B (etiqueta) | no disponible | no disponible | no disponible | Modelo base con la parte abliterated que luego se fusiona |
| CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX | 35B / 3B (etiqueta) | no disponible | MLX oQh v2 Trellis (varios niveles) | no disponible | Publicación revisada con oQ2h–oQ6h-ngram-mtp y todas las variantes de este linaje |

## Limitaciones y advertencias
- Es un build abliterated (Heretic v3): los rechazos de seguridad estándar están notablemente reducidos o eliminados; el autor lo marca como estrictamente «AS IS» para investigación, evaluación de alineación, escritura creativa y experimentación controlada. Quien lo use en producción debe asumir la responsabilidad de sus salidas.
- Riesgo de alucinación: no hay benchmarks publicados; no se dispone de mediciones de precisión ni de tasas de alucinación.
- Longitud de contexto no disponible: no hay datos verificados de la ventana máxima.
- Idiomas: la información de Hugging Face no declara la lista oficial de idiomas; los tags mencionan coreano y el parche multilingüístico, pero no hay listado. El Multilingual-Fix no garantiza para todos los idiomas.
- El recuento de parámetros indicado («35B-A3B») no está verificado; el número real de parámetros no está confirmado por el autor del repositorio.
- Licencia Apache 2.0 declarada, pero conviene revisarla en los modelos base (no disponible para algunos); las condiciones de uso comercial de esos modelos base pueden variar.
- Compatibilidad: los pesos MLX están pensados para Apple Silicon y requieren Splash/oMLX con `trust_remote_code`; para GPU NVIDIA/AMD hay que recurrir a los repositorios GGUF y ROCm del mismo autor, cuyas condiciones específicas no se detallan aquí.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Verificación estática del build: `verification/mlx_heretic_oQ8e_mtp_static_verify.json` en el repositorio citado
- Modelos base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B · https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic · https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp · https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA · https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Publicaciones del mismo linaje: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Apoyo del autor: https://buymeacoffee.com/creejee
