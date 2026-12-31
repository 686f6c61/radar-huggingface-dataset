# MATLOWAI/ideogram-4.6-turbo-shrink

## Resumen

Ideogram 4.6 Turbo Shrink es una colección de adaptadores LoRA de tamaño extremadamente reducido (por debajo de 1 MB en sus variantes principales) publicada por MATLOWAI sobre el modelo base Ideogram 4.6, un text-to-image de 9.3B parámetros con arquitectura Zero-Shift. El objetivo del proyecto es destilar el comportamiento de una inferencia lenta de referencia (12 segundos nativos, "teacher") en adaptadores de unos cientos de kilobytes que permiten generar en 2, 3, 4 o 5 pasos, manteniendo o mejorando la fidelidad visual frente al modelo completo de 846,8 MB.

Los pesos se distribuyen como LoRAs en formato safetensors compatibles con ComfyUI, con recetas verificadas visualmente por el autor. La variante destacada de 819,6 KB (24 capas Rank-1 SwiGLU, sin AdaLN) es 1.033 veces más pequeña que el modelo completo, produce 12 de 12 renders sin defectos en 1,59 segundos y corrige errores de tipografía del modelo nativo de 4 segundos (como el conocido "OPEE" por "OPEN"). Existen además variantes de 382,6 KB (2.213 veces más pequeñas) para grafting en el paso 1 y "Zero-Hook Basins" de 397 KB en FP32 Kohya.

Es relevante ahora porque demuestra que es posible comprimir adaptadores de difusión a escala sub-megabyte sin degradar la calidad, lo que reduce drásticamente el almacenamiento y facilita el despliegue de pipelines rápidos en ComfyUI con nodos estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base de difusión text-to-image Zero-Shift (Ideogram 4.6); los adaptadores son LoRA de rango 1 sobre capas SwiGLU y AdaLN |
| Parámetros totales | Modelo base: 9.3B; adaptadores LoRA: rango 1, tamaños de 382,6 KB a 5,69 MB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image, el contexto lo determina el prompt) |
| Tipos de cuantización | FP32 (variantes Kohya Zero-Hook) y BF16 (variantes safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Otra: hereda la licencia del modelo base y del adaptador aguas arriba ("inherits-upstream-base-and-adapter-license") |
| Formato de pesos | safetensors (LoRA); 12 archivos verificados en el repositorio |

## Arquitectura y entrenamiento

El modelo base Ideogram 4.6 es un text-to-image de 9.3B parámetros con arquitectura Zero-Shift. Los adaptadores aquí publicados son LoRAs de rango 1 entrenados sobre capas concretas identificadas mediante ranking de magnitud de pesos (MI por norma de pesos). El autor señala que `adaln_modulation` puntúa entre 4 y 20 veces más alto que SwiGLU, pero que un AdaLN desequilibrado provoca clonación de ganancia en RMSNorm en modos de 4 segundos; por eso la variante principal descarta AdaLN y mantiene 24 capas Rank-1 SwiGLU en los bloques B22–33.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o attention lineal (no aplicables a un modelo de difusión). Las innovaciones descritas por el autor son de tipo metodológico: destilación jerárquica ("Turbo Shrink"), grafting restringido al paso 1, "Zero-Hook Basins" en FP32 Kohya con silenciado tardío SNR hasta 80,4×, y basins 2D ortogonales en profundidad que coexisten con estilos de creador (Realism LoKr, Vintage R32) sin dilución de estilo.

## Capacidades

- Generación de imágenes text-to-image en 2, 3, 4 y 5 pasos según la variante de LoRA.
- Inferencia acelerada: la variante de 819,6 KB rinde en 1,59 segundos frente a los 12 segundos nativos (2,97× más rápida).
- Corrección de artefactos del modelo nativo: elimina la clonación de "playa sin cabeza" del modo TurboTime y corrige errores tipográficos como "OPEE 1244H" a "OPEN 24H / FLAT WHITE $4.50".
- Compatibilidad con ComfyUI sin nodos personalizados en las variantes Zero-Hook DeTangle Basins.
- Escalado espacial a relación 16:9 y 2K (6,36 segundos en la variante de 397 KB).
- Coexistencia con otros LoRAs de estilo (Realism LoKr, Vintage R32) sin dilución apreciable.
- Grafting por pasos: restringir AdaLN Rank-1 al paso 1 de un graft de 5 segundos.
- No se documentan capacidades multilingües, tool calling, agentes, visión ni audio (es un modelo text-to-image puro).

## Casos de uso

- Generación rápida de activos gráficos en ComfyUI: usar la variante de 819,6 KB con receta de 4 pasos para producir renders en menos de 2 segundos, adecuado para iteración de prompts y prototipado visual.
- Producción de cartelería con texto legible: la corrección de tipografía del LoRA (por ejemplo, carteles como "OPEN 24H / FLAT WHITE $4.50") lo hace útil para mockups publicitarios donde el texto del modelo nativo falla.
- Pipelines de batch con restricciones de almacenamiento: adaptadores de menos de 1 MB permiten empaquetar múltiples estilos destilados en un único repositorio o contenedor sin superar presupuestos de disco y de transferencia.
- Mejora de fidelidad frente al modelo completo: la variante de 5.69 MB ("B26–33 AdaLN", Exp 64/66C) gana en rapidez (0,76 segundos en 2 pasos) y se usa cuando se prioriza fidelidad sobre tamaño.
- Generación a 2K y 16:9: las variantes Zero-Hook DeTangle Basins escalan a formatos panorámicos y resolución 2K en 6,36 segundos, útiles para fondos y banners.
- Investigación en compresión de LoRAs de difusión: el repositorio sirve como material reproducible para estudios de pruning, destilación de pasos y técnicas de silenciado por SNR.
- Grafting sobre modelos base customizados: los adaptadores de paso 1 (382,6 KB, 2.213× más pequeños) permiten acelerar un base ya ajustado sin cambiar la configuración global.

## Benchmarks y rendimiento

Los datos publicados por el autor son de tipo visual y métricas subjetivas/objetivas sobre el Space interactivo, no benchmarks estándar. Se incluyen a continuación como referencia.

| Variante | Tamaño | Pasos / tiempo | Resultado reportado |
|---|---|---|---|
| `B22–33 w1+w3` R1 (Exp 58A) | 819,6 KB | 4 pasos, 1,59 s | 12/12 renders sin defectos; `vsTea 14,53` a 4 s y `10,24` a 5 s graft; 1.033× menor que 846,8 MB |
| `B24–33 AdaLN` (Exp 58B) | 382,6 KB | 5 s Native Graft, 1,92 s | 12/12 sin defectos; CLIP 29,20 > 12 s Native 28,97; lap 17,44 vs 17,47 |
| `B26–33 AdaLN` (Exp 64/66C) | 5,69 MB | 2 pasos, 0,76 s | 2-Step single-file |
| Zero-Hook DeTangle Basins (Exp 22C, 31B) | 397 KB | 4 s y 6,36 s (16:9, 2K) | 0/8 duplicados de playa; SNR 80,4× |
| 5 s Graft + 2D Spatial (Exp 24B, 35) | — | 2,30 s | TOP 20-OOD DINO 12,28, LumD +18% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIPScore, etc.) en la información disponible.

## Requisitos de hardware

- Los LoRAs son sub-megabyte, por lo que el requisito real es la VRAM del modelo base Ideogram 4.6 (9.3B). No se especifica VRAM estimada para el base en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con consumer GPU: no confirmada explícitamente; depende del modelo base y no del LoRA.
- Despliegue: ComfyUI (las recetas incluyen nodos estándar para las variantes Zero-Hook); también se puede integrar vía pipelines que carguen safetensors LoRA, pero no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a text-to-image).
- Latencia y throughput reportados: 0,76 s (2 pasos), 1,59 s (4 pasos), 1,92 s (5 s Graft), 6,36 s a 2K/16:9. No se reporta throughput en imágenes por segundo ni memoria pico.

## Comparativa con modelos similares

| Repositorio | Modelo base | Adaptador principal | Tamaño | Licencia |
|---|---|---|---|---|
| MATLOWAI/ideogram-4.6-turbo-shrink | Ideogram 4.6 (9.3B) | Sub-1 MB R1 (Réplica) | 819,6 KB / 382,6 KB | Hereda upstream |
| MATLOWAI/minimax-h3-turbo-shrink | MiniMax-H3 (22B vídeo+imagen) | MiniJerkGuide v2 | 4,0 MB; R1 3,91 MB; Pika R4 21,4 MB; Zero-Hook 463 KB | Hereda upstream |
| MATLOWAI/moss-image-turbo-shrink | MOSS-Image (5B DiT) | R1 B25–41 con M=0,25 | 1,91 MB; Basins 265 KB | Hereda upstream |
| MATLOWAI/krea-2-turbo-shrink | Krea 2 (13B full-weight) | SVD LoRA Deltas + Basins | 9,1–31 MB; 529 KB | Hereda upstream |
| MATLOWAI/z-image-turbo-shrink | Z-Image (6,15B Zero-Shift) | 4s Turbo + 2D Spatial | 1,19 s; Basins 331 KB | Hereda upstream |
| MATLOWAI/qwen-image-2.1-turbo-shrink | Qwen-Image 2.1 | Zero-Hook Basins | 385 KB | Hereda upstream |
| MATLOWAI/flux2-klein-9b-turbo-shrink | FLUX.2-Klein (9B) | Basins + Hybrid 2D Spatial | 481 KB | Hereda upstream |

No hay comparación frente a otros adaptadores de terceros para Ideogram 4.6 en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva heredada: hereda las licencias del modelo base y del adaptador aguas arriba; no se especifica si permite uso comercial. Verificar antes de producción.
- Riesgo de alucinación visual: el autor identifica explícitamente defectos heredados del modelo nativo (clonación de "playa sin cabeza", tipografía errónea) que las variantes buscan corregir; en configuraciones distintas la corrección no está garantizada.
- Las afirmaciones de calidad proceden de "eyeball-verified findings" del autor y de métricas propias (DINO, CLIP, lap); no hay benchmarks independientes ni evaluación de terceros.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta; es un lanzamiento reciente (creado el 14 de diciembre de 2026) sin validación comunitaria.
- No se documentan idiomas soportados, sesgos conocidos ni límites de longitud de prompt.
- Los archivos de adaptadores son LoRA: no contienen los pesos base y requieren descargar Ideogram 4.6 completo (el propio repo ocupa solo 0,1 GB).
- Las recetas de ComfyUI dependen de nodos y flujos propios (ComfyUI-Dials, DeTangle); los autores advierten que un AdaLN desequilibrado induce clonación de ganancia RMSNorm en modos de 4 segundos.
- La nomenclatura del repo (tamaño de archivos en KiB, configuraciones "B22–33", "Exp 64/66C", "w1+w3") requiere seguir las recetas exactas para reproducir los resultados.

## Enlaces

- https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología (pestaña del Space): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- DeTangle (código de investigación): https://github.com/matlowai/DeTangle
- Repositorio hermano MiniMax-H3: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Repositorio hermano MOSS-Image: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Repositorio hermano Krea 2: https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Repositorio hermano Z-Image: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- Repositorio hermano LTX-2.5: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Repositorio hermano Qwen-Image 2.1: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Repositorio hermano FLUX.2-Klein: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
- Suites de demostración:
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp64_2s_loop_ood3
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp58_sub1mb_4s
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp58_sub1mb_5s_graft
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp61_unseen_ood3
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp86b_frame_cleaner_f32
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp35_ood20
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp22c_detangle
  - https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=ig46_exp31a1_triple_stack
