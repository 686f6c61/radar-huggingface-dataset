# MATLOWAI/krea-2-turbo-shrink

## Resumen

Krea 2 Turbo Shrink es una colección de LoRAs extraídos por diferencia de pesos (weight-diff) a partir del checkpoint fusionado Krea 2 Turbo (13B) sobre la base Krea 2 Raw. El autor, MATLOWAI, aplica una extracción SVD sobre la resta `(krea-2-turbo − krea-2-raw)` para obtener adaptadores de rango bajo que reproducen el comportamiento turbo sobre el modelo base sin necesidad de disponer de un LoRA oficial, que no existe para esta familia. El repositorio incluye además LoRAs "Zero-Hook DeTangle Basins" de 529 KB que actúan como basins de diversidad sin hooks explícitos.

La relevancia del proyecto es metodológica: demuestra que es posible destilar el efecto de un checkpoint turbo fusionado en adaptadores de 9,1 MB (rango 1) o 31,0 MB (rango 4) en BF16, y que apilando esos adaptadores con los basins Zero-Hook se multiplica por 2,08 la diversidad DINO en prompts OOD no vistos (20,93 frente a 10,08) manteniendo señalización legible. No obstante, el propio autor advierte de que no es un "shrink" del checkpoint: sigue siendo necesario cargar el checkpoint completo `krea-2-raw`, y los hooks BF16 sin fusionar son más lentos (3,16-3,45 s) que el Turbo fusionado en int8 (1,69 s).

El repositorio ocupa 0,1 GB y contiene 8 archivos verificados, incluyendo recetas de uso para ComfyUI mediante `MAIDialTurboUnclamp` o `LoraLoaderModelOnly`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Krea 2 de 13B, arquitectura no detallada en la información proporcionada) |
| Parametros totales | 13B (modelo base Krea 2); los LoRAs son adaptadores de rango bajo (9,10 MB rango 1, 31,03 MB rango 4 en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (adaptadores); FP32 (basins Zero-Hook); el checkpoint base turbo se distribuye en int8 según la model card |
| Idiomas soportados | no disponible (modelo text-to-image) |
| Licencia | other — inherits-upstream-base-and-adapter-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: extrae adaptadores LoRA mediante SVD de la diferencia de pesos entre el checkpoint fusionado Krea 2 Turbo y el modelo base Krea 2 Raw. El resultado son dos variantes principales: un LoRA de rango 1 (8,68 MiB / 9,10 MB en BF16) y un LoRA de rango 4 (29,59 MiB / 31,03 MB en BF16), ambos pensados para aplicarse sobre `krea-2-raw`. Adicionalmente se incluyen "Zero-Hook DeTangle Basins" de 529,2 KiB en FP32, que funcionan como adaptadores de diversidad sin requerir hooks de atención explícitos.

La innovación técnica destacada es el "2D Coastline-Mirror Grid" (experimentos 15 y 16B), una disociación doble por profundidad: los bloques tempranos-medios B06+10+14 controlan la geometría global del paisaje (el canal `c7` refleja la costa del Pacífico y el muelle izquierda↔derecha), mientras que los bloques tardíos B17+20+23 controlan de forma independiente la iluminación de estudio y los props (de "sunlit ivory" a "moody chiaroscuro"). Los basins Zero-Hook se combinan con SNR 31,1× y 17,2× en modo quiet.

## Capacidades

- Generación de texto a imagen (pipeline `text-to-image`) sobre el modelo base Krea 2 Raw.
- Aplicación de comportamiento turbo (4 pasos, CFG 1,0) mediante LoRA extraído por SVD.
- Control de diversidad OOD mediante apilado de LoRA rango 1 + tres basins Zero-Hook (2,08× DINO en 20 prompts no vistos).
- Recuperación de nitidez con LoRA rango 4 y `M=0.25` (lap 18,21 frente a 18,54 del modelo completo).
- Disociación independiente de geometría global y de iluminación/props mediante la rejilla 2D Coastline-Mirror.
- Compatibilidad con ComfyUI mediante `MAIDialTurboUnclamp` y `LoraLoaderModelOnly`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Exploración de diversidad en generación de imágenes: apilando el LoRA rango 1 (9,10 MB) con los tres basins Zero-Hook de 529 KB se obtiene 2,08× DINO en prompts OOD, útil para pipelines que necesitan variaciones diversas sin reentrenar.
- Control de iluminación y composición en producción: la disociación por bloques (B06+10+14 para geometría, B17+20+23 para luz y props) permite ajustar la iluminación de una escena sin alterar la disposición del paisaje.
- Reproducción de comportamiento turbo sobre Krea 2 Raw: aplicar el LoRA rango 4 con `M=0.25` permite generar en 4 pasos con CFG 1,0 manteniendo nitidez cercana al modelo completo (lap 18,21 vs 18,54).
- Investigación en extracción de pesos: el método weight-diff + SVD sirve como referencia para destilar checkpoints fusionados en adaptadores de rango bajo cuando no existe un LoRA oficial.
- Integración en ComfyUI: los archivos safetensors se cargan directamente con `LoraLoaderModelOnly` o `MAIDialTurboUnclamp` para flujos de trabajo de generación de imágenes.
- Evaluación comparativa de métodos de destilación: los experimentos 14, 15, 16B y 39 documentados permiten reproducir y comparar estrategias de basins Zero-Hook frente a hooks explícitos.
- Generación de cartelería y señalización legible: el LoRA rango 1 con basins produce señalización nítida ("BOULANGERIE 1924") en prompts OOD, adecuado para pruebas de fidelidad textual.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / contexto |
|---|---|---|
| DINO OOD (20 prompts, Exp 39) | 20,93 | 10,08 del modelo base (2,08×) |
| Lap (nitidez) | 16,61 | 18,54 del modelo completo |
| CLIP | 29,72 | 30,26 del modelo completo |
| Lap con R4 `M=0.25` | 18,21 | 18,54 del modelo completo |
| DINO con R4 `M=0.25` | +70% | frente al base |
| LumD con R4 `M=0.25` | +40% | frente al base |
| Tiempo de inferencia (hooks BF16 sin fusionar) | 3,16-3,45 s | Turbo fusionado int8: 1,69 s |
| SNR de basins Zero-Hook | 31,1× (17,2× quiet) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 13B y requiere cargar el checkpoint completo `krea-2-raw`, por lo que la VRAM vendrá determinada por el checkpoint base y su cuantización (no por los LoRAs, que ocupan entre 9 MB y 31 MB).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; depende del checkpoint base de 13B.
- Opciones de despliegue: ComfyUI (con `MAIDialTurboUnclamp` o `LoraLoaderModelOnly`), según las recetas de la model card.
- Latencia y throughput: los hooks BF16 sin fusionar tardan 3,16-3,45 s; el Turbo fusionado en int8 tarda 1,69 s. No se detalla el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Turbo Shrink (este repo) | LoRAs 9,10-31,03 MB sobre base 13B | no disponible | 2,08× DINO OOD; lap 18,21 con R4 | other (hereda upstream) | Hugging Face, 0 descargas |
| Ideogram 4.6 Turbo Shrink | LoRAs 820 KB-5,69 MB sobre base 9,3B | no disponible | 0,76 s en 2 pasos (Exp 64/66C) | other (hereda upstream) | Hugging Face (misma colección) |
| MiniMax-H3 Turbo Shrink | LoRAs 463 KB-21,4 MB sobre base 22B | no disponible | +15% a +47% nitidez en vídeo | other (hereda upstream) | Hugging Face (misma colección) |
| MOSS-Image Turbo Shrink | LoRAs 265 KB-1,91 MB sobre base 5B DiT | no disponible | 0,98 s; 82% del DINO del teacher | other (hereda upstream) | Hugging Face (misma colección) |

## Limitaciones y advertencias

- No es un "shrink" del checkpoint: sigue siendo obligatorio cargar el checkpoint completo `krea-2-raw`; los LoRAs solo aportan el delta turbo.
- Los hooks BF16 sin fusionar son más lentos (3,16-3,45 s) que el Turbo fusionado en int8 (1,69 s).
- El LoRA rango 1 con basins Zero-Hook reduce ligeramente la nitidez (lap 16,61 frente a 18,54) y el CLIP (29,72 frente a 30,26) del modelo completo.
- La licencia es "other" y hereda las restricciones del modelo base y del adaptador upstream; no se especifican términos de uso comercial en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria todavía.
- Los resultados de benchmarks se basan en evaluaciones "eyeball-verified" del autor, no en benchmarks estándar independientes.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma (es un modelo text-to-image).
- Los archivos están pensados para ComfyUI; no se documenta compatibilidad con otros frameworks de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/krea-2-turbo-shrink
- Space interactivo Turbo Shrink: https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Metodología completa: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials: https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Repositorio hermano Ideogram 4.6: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink
- Repositorio hermano MiniMax-H3: https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink
- Repositorio hermano MOSS-Image: https://huggingface.co/MATLOWAI/moss-image-turbo-shrink
- Repositorio hermano Z-Image: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- Repositorio hermano LTX-2.5: https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink
- Repositorio hermano Qwen-Image 2.1: https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink
- Repositorio hermano FLUX.2-Klein: https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
- Suite OOD 20 prompts (Exp 39): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=krea2_exp39_ood20
- Rejilla 2D Camera × Lighting (Exp 16B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=krea2_exp16b_2d_grid
- Disociación de profundidad 2×2 (Exp 15): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=krea2_exp15_depth_dissoc
- Basins Zero-Hook 529 KB (Exp 14): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=krea2_exp14_detangle_529kb
