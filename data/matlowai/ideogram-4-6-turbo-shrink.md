# MATLOWAI/ideogram-4.6-turbo-shrink

## Resumen

`MATLOWAI/ideogram-4.6-turbo-shrink` es una colección de adaptadores LoRA de muy bajo rango (del orden de cientos de kilobytes) publicada por MATLOWAI para el modelo base Ideogram 4.6, un modelo de texto-a-imagen de aproximadamente 9.3B parámetros con arquitectura de tipo DiT (Diffusion Transformer) y "Zero-Shift". El paquete no entrenó un modelo nuevo: destila y comprime el comportamiento de un profesor de 12 pasos en adaptadores Rank-1 de tamaño sub-megabyte, de modo que el modelo pueda generar imágenes coherentes en 2, 3, 4 o 5 pasos con una fracción mínima del coste de almacenamiento y de cómputo.

La propuesta técnica se apoya en tres ideas: seleccionar capas SwiGLU (`w1`/`w3`) en lugar de las capas de modulación AdaLN, que según el autor provocan clonación de sujetos por ganancia de RMSNorm; aplicar los adaptadores solo en el paso 1 de un proceso "graft" de 5 pasos; y usar "Zero-Hook DeTangle Basins", LoRA estándar en FP32 que no requieren nodos personalizados de ComfyUI. El resultado declarado son renderizados sin duplicados y corrección de errores de texto en la imagen en tiempos de 0.76 s a 6.36 s según la receta.

Es relevante ahora porque demuestra que el ajuste fino de modelos de difusión grandes puede empaquetarse en menos de 1 MB sin perder fidelidad frente al profesor, algo útil para despliegues en ComfyUI con VRAM y disco limitados. La licencia es heredada del modelo base y del adaptador original, por lo que el uso comercial depende de las condiciones de Ideogram 4.6, no de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA Rank-1 sobre modelo base de difusión texto-a-imagen tipo DiT (Ideogram 4.6, ~9.3B parámetros según la model card) |
| Parametros totales | No es un modelo completo: los adaptadores van de ~383 KB a ~5.69 MB; el modelo base ronda los 9.3B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen, no de lenguaje) |
| Tipos de cuantizacion | Pesos LoRA en BF16 y FP32; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | No disponibles (la generación de texto en imagen se muestra en inglés) |
| Licencia | `other` — `inherits-upstream-base-and-adapter-license` (hereda la licencia del modelo base y del adaptador upstream) |
| Formato de pesos | `safetensors` (LoRA) |
| Tamaño del repositorio | 0.1 GB |
| Pipeline | `text-to-image` |
| Descargas / likes | 0 descargas, 4 likes |

## Arquitectura y entrenamiento

El repositorio contiene LoRA de rango 1 aplicados sobre las capas SwiGLU (`w1` y `w3`) de los bloques 22 a 33 del DiT de Ideogram 4.6, con exclusión explícita de las capas `adaln_modulation`. Según la model card, el análisis de norma de pesos mostró que `adaln_modulation` tiene una importancia 4×–20× mayor que SwiGLU, pero aplicar AdaLN de forma desequilibrada provoca clonación por ganancia de RMSNorm; de ahí la decisión de eliminarla del adaptador principal. La variante "Sub-400 KB Step-1 Graft" aplica 10 capas Rank-1 de AdaLN puro (bloques 24–33) únicamente durante el paso 1 de una receta de 5 pasos, eliminando duplicados.

El entrenamiento no se describe en detalle (no se indica número de tokens, composición del dataset ni uso de RLHF/DPO). Lo que se documenta es el proceso de destilación: se compara cada adaptador frente a un "profesor" de 12 pasos usando métricas como DINO, CLIP, `lap` (sharpness) y `vsTea`, y se seleccionan las combinaciones de bloques y pasos con mejor compromiso velocidad/fidelidad. Las variantes "Zero-Hook DeTangle Basins" son LoRA Kohya en FP32 con silenciamiento de pasos tardíos (`SNR -> 80.4×`) que no requieren nodos personalizados en ComfyUI. También se documenta compatibilidad con apilado de estilos (Realism LoKr, Vintage R32) sin dilución aparente.

## Capacidades

- Generación de imágenes texto-a-imagen en 2, 3, 4 y 5 pasos según la receta elegida, con el modelo base Ideogram 4.6.
- Aceleración de inferencia: el adaptador de 800.4 KiB declara 12/12 renderizados "spotless" en 1.59 s (2.97× más rápido que el nativo de 12 pasos).
- Corrección de errores de texto renderizado en imagen (la model card cita la corrección del typo `OPEE 1244H` a `OPEN 24H / FLAT WHITE $4.50`).
- Eliminación de artefactos de clonación de sujetos ("beach-clone bug") mediante el diseño sin AdaLN o con AdaLN confinada al paso 1.
- Compatibilidad con resoluciones 16:9 y 2K (receta documentada con 6.36 s).
- Apilado con otros LoRA de estilo (Realism LoKr, Vintage R32) sin dilución declarada.
- Integración nativa en ComfyUI sin nodos personalizados en las variantes "Zero-Hook".
- No se documentan capacidades de tool calling, agentes, visión ni audio: es un adaptador de generación de imagen.

## Casos de uso

- **Generación rápida en ComfyUI con VRAM limitada**: cargar el LoRA de 800.4 KiB sobre Ideogram 4.6 y generar en 2 pasos (0.76 s en la receta Exp 64) reduce el tiempo por imagen frente a los 12 pasos nativos, útil en flujos interactivos o de previsualización.
- **Renderizado de carteles con texto**: la corrección del typo `OPEE` a `OPEN 24H / FLAT WHITE $4.50` indica que el adaptador mejora la fidelidad del texto renderizado, aplicable a cartelería, packaging y mockups con copy en inglés.
- **Producción por lotes con coste de almacenamiento mínimo**: empaquetar el adaptador en menos de 1 MB permite distribuirlo dentro de imágenes Docker o repositorios de CI sin inflar el artefacto, manteniendo el modelo base en un volumen compartido.
- **Iteración de estilo sobre un modelo base fijo**: al ser LoRA y no un modelo completo, se puede apilar con LoRA de estilo (Realism LoKr, Vintage R32) para explorar variaciones sin reentrenar el base.
- **Prototipado de alta resolución (16:9 y 2K)**: la receta Zero-Hook escala a 2K en 6.36 s, adecuada para fondos de escritorio, banners y assets de marketing que requieren resolución superior a 1K.
- **Investigación en destilación de modelos de difusión**: el repositorio documenta métricas (`vsTea`, DINO, CLIP, `lap`) y comparativas entre variantes, útil como referencia para estudiar compresión de LoRA en DiT.
- **Generación de imágenes sin nodos personalizados**: las variantes "Zero-Hook" funcionan con LoRA Kohya estándar en FP32, lo que simplifica el despliegue en entornos ComfyUI gestionados donde no se permiten extensiones.

## Benchmarks y rendimiento

Los datos de la model card son métricas internas del autor, no benchmarks públicos estandarizados. Se recogen tal cual:

| Variante | Tamaño | Tiempo | Métrica declarada |
|---|---|---|---|
| Sub-1 MB `B22–33 w1+w3` R1 | 800.4 KiB (819.6 KB) | 1.59 s (4 s) | 12/12 spotless; `vsTea` 14.53 (4 s), 10.24 (5 s Graft); 1,033× menor que 846.8 MB |
| Sub-400 KB Step-1 Graft `B24–33 AdaLN` | 382.6 KB | 1.92 s (5 s Graft) | 12/12 spotless; CLIP 29.20 vs 28.97 del nativo 12 s; `lap` 17.44 vs 17.47 |
| Zero-Hook 397 KiB DeTangle Basins | 397 KiB | 6.36 s (2K) | 0/8 duplicados; SNR 80.4× |
| 2D Orthogonal Depth Basins + 5 s Graft | no disponible | 2.30 s | DINO 12.28 en 20-OOD; LumD +18% |
| 2-Step single-file (`B26–33 AdaLN`, Exp 64/66C) | 5.69 MB | 0.76 s | "single-file 2-step winner" |

No se han publicado resultados de benchmarks públicos (MMLU, FID, CLIP score estándar) en la información disponible.

## Requisitos de hardware

- **VRAM**: no disponible de forma explícita; depende del modelo base Ideogram 4.6 (~9.3B parámetros), que en BF16 requiere del orden de 18–20 GB solo para pesos, más activaciones y VAE. Los adaptadores LoRA añaden menos de 6 MB.
- **GPU recomendadas**: no disponibles. Por el tamaño del base, se esperan GPU de 24 GB o superiores (RTX 4090, A100 40/80 GB, H100) para BF16; no se documenta soporte en GPU de consumo de 8–12 GB.
- **Cabe en consumer GPU**: probablemente en RTX 4090 (24 GB) con el base en BF16; no se documenta en tarjetas de 16 GB o menos.
- **Opciones de despliegue**: ComfyUI (flujo principal documentado, con o sin nodos personalizados según variante). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- **Latencia y throughput**: 0.76 s (2 pasos), 1.59 s (4 pasos), 1.92 s (5 pasos Graft) y 6.36 s (2K) según las recetas del autor; no se especifica hardware de medida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ideogram 4.6 Turbo Shrink (este repo) | LoRA sobre DiT 9.3B | 383 KB – 5.69 MB | 2–5 pasos | Heredada del base y adaptador | Hugging Face, ComfyUI |
| Ideogram 4.6 base (referencia) | DiT texto-a-imagen | ~9.3B | 12 pasos nativos | Comercial (Ideogram) | API / pesos según proveedor |
| MiniMax-H3 Turbo Shrink | LoRA sobre vídeo+imagen 22B | 463 KB – 21.4 MB | 12–70 s, 12–24 fps | Heredada | Hugging Face, ComfyUI |
| FLUX.2-Klein Turbo Shrink | LoRA sobre 9B | 481 KB | 2K | Heredada | Hugging Face, ComfyUI |
| Qwen-Image 2.1 Turbo Shrink | LoRA sobre 32 bloques | 385 KB | 1K–2K | Heredada | Hugging Face, ComfyUI |

La comparativa directa con modelos de la misma categoría (LoRA de destilación sub-megabyte sobre DiT) se limita a otras publicaciones del mismo autor; no se han encontrado terceros comparables en la información disponible.

## Limitaciones y advertencias

- **Licencia**: `other` con herencia del modelo base y del adaptador upstream. El uso comercial depende de las condiciones de Ideogram 4.6 y del adaptador original; hay que revisarlas antes de producción.
- **Dependencia del modelo base**: los LoRA no son autónomos; requieren Ideogram 4.6 cargado y con la arquitectura exacta (bloques 22–33, SwiGLU `w1`/`w3`, AdaLN en bloque 24–33 para la variante Graft).
- **Métricas no auditadas**: todos los números (DINO, CLIP, `vsTea`, `lap`, tiempos) provienen del autor y no de benchmarks públicos; no hay evaluación independiente.
- **Idioma**: no se documentan idiomas soportados; los ejemplos de texto en imagen son en inglés. El comportamiento con texto en castellano no está verificado.
- **Riesgo de alucinación visual y artefactos**: aunque el autor reporta 12/12 renderizados "spotless", la clonación de sujetos y los errores de texto son fallos conocidos en el ecosistema de destilación de pasos; conviene validar en el dominio de uso.
- **Repositorio joven**: creado el 2026-12-14, con 0 descargas y 4 likes en el momento de la consulta; sin historial de mantenimiento ni issues.
- **Sin cuantizaciones alternativas**: solo se ofrecen BF16 y FP32; no hay GGUF ni versiones para hardware de gama baja.
- **Trazabilidad de la receta**: las recetas ComfyUI dependen de combinaciones concretas de bloques y pasos; usar un LoRA con el número de pasos equivocado puede degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- DeTangle Research Code: https://github.com/matlowai/DeTangle
- MiniMax-H3 Turbo Shrink: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- MOSS-Image Turbo Shrink: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Krea 2 Turbo Shrink: https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Z-Image Turbo Shrink: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- LTX-2.5 Turbo Shrink: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Qwen-Image 2.1 Turbo Shrink: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- FLUX.2-Klein Turbo Shrink: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
