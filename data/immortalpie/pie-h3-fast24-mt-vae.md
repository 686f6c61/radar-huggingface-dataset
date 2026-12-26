# ImmortalPie/Pie-H3-Fast24-MT-VAE

## Resumen

Pie-H3-Fast24-MT-VAE es un VAE de vídeo destilado para el pipeline MiniMax H3, publicado por ImmortalPie como un único fichero safetensors compatible con ComfyUI. Combina un decodificador ViT3D no causal de 24 capas (`fast_h3_vae_v2_24l`), afinado por destilación contra el VAE H3-VAE-MT de 36 capas de lovartai como profesor, con cuantización nativa `int8_convrot` de ComfyUI y el codificador completo de 116 tensores de MiniMax H3 incluido en el mismo fichero.

El problema que resuelve es el coste computacional y de memoria de la fase de decodificación del VAE en generación de vídeo. Frente a la referencia `minimax_h3_mt_video_vae_int8_convrot` (36 capas), decodifica en torno a 2,8 veces más rápido (2,01-2,18 s frente a 5,42-6,06 s para 124 fotogramas a 896×1184 en una RTX 5090) y 6,2 veces más rápido que el FP16 original (11,97 s), partiendo de un fichero de 1,87 GiB que incluye codificador y decodificador. Es relevante porque permite flujos de texto-a-vídeo, imagen-a-vídeo, referencia-a-vídeo y vídeo-a-vídeo dentro del nodo estándar "Load VAE" de ComfyUI sin nodos personalizados y con pérdida perceptual mínima (VMAF 90,75 y PSNR 43,87 dB frente al profesor).

Las especificaciones de parámetros totales, activos, longitud de contexto y cuantizaciones adicionales no están publicadas en la información disponible; el autor solo documenta el tamaño de fichero, las 24 capas del decodificador y la cuantización int8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE de vídeo ViT3D no causal (decodificador de 24 capas) con codificador MiniMax H3 de 116 tensores |
| Parámetros totales | No disponible (2 variantes de 1,87 GiB en disco) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `int8_convrot` nativo de ComfyUI (`comfy_kitchen`) |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | `minimax-h3-community-license-agreement` (etiqueta `license: other`) |
| Formato de pesos | safetensors |
| Modelo base | Efficient-Large-Model/Sol-H3-VAE; lovartai/H3-VAE-MT (profesor) |
| Pipeline | text-to-video |
| Librería | minimax-h3 |
| Tamaño del repositorio | 4,0 GB |
| Variantes | `pie_h3_fast24_mt_crisp_int8_convrot_fullenc.safetensors` (1,87 GiB) y `pie_h3_fast24_mt_int8_convrot_fullenc.safetensors` (1,87 GiB) |

## Arquitectura y entrenamiento

El modelo es un VAE de vídeo para el que no se documentan los parámetros internos del codificador (dimensiones de latente, canales, strides) más allá de que el codificador MiniMax H3 original cuenta con 116 tensores. El decodificador es una arquitectura ViT3D no causal de 24 capas derivada de `fast_h3_vae_v2_24l`, destilada tomando como profesor el VAE H3-VAE-MT de 36 capas (`minimax_h3_mt_video_vae_int8_convrot`). No se indica en la información disponible el número de tokens de entrenamiento, la composición de los datos ni si se aplicaron etapas de RLHF o DPO (no son técnicas típicas en un VAE). Destaca la cuantización `int8_convrot` nativa de ComfyUI, con una pérdida de cuantización declarada de aproximadamente 0,002 dB frente a BF16, y la integración completa del codificador en el mismo fichero, lo que permite funcionar en el nodo estándar "Load VAE" de ComfyUI sin nodos adicionales.

El proceso de afinado incluye dos variantes controladas: `crisp`, que preserva el 97-99 % de la nitidez del profesor (energía de paso alto medida con Laplaciano medio: 1,2233 frente a 1,2594 de la referencia) con VMAF 90,75 y sin sobre-nitidez ni halos, y `smooth`, con mayor PSNR bruto (43,95 dB) y el 94,0 % de la nitidez del profesor.

## Capacidades

- Decodificación de latentes de vídeo a fotogramas RGB mediante uno de los dos decodificadores de 24 capas, con opción de perfil más nítido o más suave.
- Codificación de vídeo a latente con el codificador MiniMax H3 completo incluido en el mismo fichero, lo que habilita los modos T2V, I2V, Ref2V y V2V sin nodos personalizados.
- Compatibilidad directa con el flujo `text-to-video` de ComfyUI y el nodo estándar "Load VAE".
- Cuantización int8 `convrot` que reduce el uso de memoria a aproximadamente 1,87 GiB para el conjunto codificador y decodificador.
- Estabilidad temporal verificada: dispersión de PSNR mínimo-máximo de unos 2,1 dB entre los 124 fotogramas sin picos de parpadeo.
- Fidelidad de color medida: SSIM en los planos U y V superior a 0,993 y desplazamiento de luma y color cercano a cero.
- No se documentan capacidades de texto, razonamiento, herramientas ni agentes, al tratarse de un VAE de vídeo.

## Casos de uso

- Generación de texto-a-vídeo en ComfyUI: el VAE funciona en el nodo estándar "Load VAE" y decodifica 124 fotogramas a 896×1184 en 2,0-2,2 s en una RTX 5090, lo que reduce en 4-6 s el tiempo por generación en caliente dentro de un flujo MiniMax H3 completo.
- Imagen-a-vídeo y referencia-a-vídeo: al incluir el codificador completo de 116 tensores, permite codificar la imagen o vídeo de referencia y decodificar el resultado en un solo fichero, sin cargar un VAE de codificación separado.
- Extensión iterativa de vídeo en bucle (1-3 turnos V2V): la variante `smooth`, con mayor PSNR bruto y actividad temporal del 98,1 % respecto al profesor, está pensada para extensiones encadenadas donde interesa estabilidad frente a detalle extremo.
- Edición de vídeo en corto (V2V): el codificador integrado permite re-codificar entradas y decodificar salidas en el mismo flujo, con SSIM de crominancia superior a 0,993 para preservar color en material con neones o iluminación controlada.
- Despliegue en ComfyUI en tarjetas de gama alta con presupuesto de VRAM ajustado: el fichero pesa un 29 % menos que `minimax_h3_mt_video_vae_int8_convrot` y mantiene el pico de VRAM del flujo completo en 27,1-27,3 GB frente a 31,8 GB de la referencia en la RTX 5090.
- Integración en pipelines de vídeo por lotes: emplear la variante `crisp` para planos con piel, pestañas, pelo, tejido de punto o texto en neón, donde la nitidez de paso alto es crítica (97,1 % de la del profesor), y la variante `smooth` para material con grano grueso o transiciones más suaves.

## Benchmarks y rendimiento

Rendimiento en flujo ComfyUI real (RTX 5090, Ref2V sin imagen de referencia, 896×1184, 124 fotogramas a 24 fps, DiT INT8 de 18,81 GB, VAE de audio FP32, offload automático):

| VAE | Peso | Carga en caliente | Decodificación en caliente | Offload en caliente | Fase VAE total | Pico VRAM del flujo | Extremo a extremo en caliente |
|---|---:|---:|---:|---:|---:|---:|---:|
| `minimax_h3_mt_video_vae_int8_convrot` (36L ref.) | 2,62 GiB | 0,42-0,51 s | 5,42-6,06 s | 1,64-1,79 s | 7,48-8,36 s | 25,3 / 31,8 GB (80 %) | 41,26-44,30 s |
| `fast24_mt_crisp` | 1,87 GiB | 0,34 s | 2,01-2,18 s | 1,50 s | 3,85 s | 27,2-27,3 / 31,8 GB (85-86 %) | 38,28 s |
| `fast24_mt_smooth` | 1,87 GiB | 0,30 s | 2,00-2,27 s | 1,28 s | 3,58 s | 27,1-27,2 / 31,8 GB (85-86 %) | 36,81 s |

Comparación perceptual con semilla fija en 124 fotogramas a 896×1184 (referencia: `minimax_h3_mt_video_vae_int8_convrot`):

| Métrica | Referencia MT | `fast24_mt_crisp` | `fast24_mt_smooth` |
|---|---:|---:|---:|
| Tiempo de decodificación | 6,06 s | 2,18 s (2,78×) | 2,27 s (2,67×) |
| VMAF frente a MT | 100 | 90,75 | 90,07 |
| PSNR medio frente a MT | infinito | 43,87 dB (42,96-45,15) | 43,95 dB (43,07-45,20) |
| SSIM total / Y / U / V | 1,0000 | 0,9846 (Y 0,9804) | 0,9847 (Y 0,9805) |
| Nitidez de paso alto (Laplaciano medio) | 1,2594 (100 %) | 1,2233 (97,1 %) | 1,1840 (94,0 %) |
| Actividad temporal (diff de fotogramas) | 3,3591 (100 %) | 3,3493 (99,7 %) | 3,2969 (98,1 %) |
| Bitrate MP4 | 5 851 kbps | 6 072 kbps | 5 913 kbps |

El autor indica además rendimiento de 57-65 FPS en decodificación y 37,98-38,04 dB de PSNR sobre tensores de test reservados, con una mejora de 1,2 dB sobre el decodificador base de 24 capas sin destilar. Los datos de la sección de benchmarks independientes aparecen truncados en la información disponible.

## Requisitos de hardware

- VRAM estimada para el VAE: el fichero es de 1,87 GiB; en el flujo completo medido, el pico de VRAM fue de 27,1-27,3 GB (85-86 %) sobre 31,8 GB totales, correspondiente sobre todo al DiT INT8 de 18,81 GB del flujo MiniMax H3.
- GPU probada: RTX 5090 de 32 GB. No hay datos publicados de rendimiento en otras GPU.
- Tarjetas del mismo rango de VRAM (H100, B100/B200, RTX PRO) son compatibles a priori por memoria, pero no se han publicado medidas específicas.
- No cabe en GPU de consumo con menos de 24 GB si se ejecuta el flujo completo MiniMax H3 con el DiT de 18,81 GB; el VAE por sí solo sí cabría en una RTX 4090 o RTX 3090 con carga aislada, aunque no hay mediciones publicadas.
- Opciones de despliegue: ComfyUI con el nodo estándar "Load VAE" (requiere el soporte nativo de `int8_convrot` de `comfy_kitchen`) y carga mediante la librería `minimax-h3`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAE de vídeo.
- Latencia y throughput: decodificación en caliente de 2,00-2,27 s para 124 fotogramas a 896×1184 (57-65 FPS) y fase VAE completa (carga, decodificación y offload) de 3,58-3,85 s en RTX 5090.

## Comparativa con modelos similares

| Modelo | Peso | Decodificación (124 frames, 896×1184) | VMAF frente a MT | Nitidez | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| `pie_h3_fast24_mt_crisp_int8_convrot_fullenc` | 1,87 GiB | 2,01-2,18 s | 90,75 | 97,1 % | minimax-h3-community-license-agreement | Este repositorio |
| `pie_h3_fast24_mt_int8_convrot_fullenc` | 1,87 GiB | 2,00-2,27 s | 90,07 | 94,0 % | minimax-h3-community-license-agreement | Este repositorio |
| `minimax_h3_mt_video_vae_int8_convrot` | 2,62 GiB | 5,42-6,06 s | 100 (referencia) | 100 % | minimax-h3-community-license-agreement | Kijai/MiniMax-H3-experimental |
| `lightvae_lite` (12 capas) | No disponible | 1,99 s | No disponible | No disponible | No disponible | No disponible |
| VAE MiniMax H3 FP16 original | No disponible (6,17 GB en FP32 solo decodificador) | 11,97 s | No disponible | 100 % | minimax-h3-community-license-agreement | No disponible |

El autor señala que el modelo también queda a la par con `lightvae_lite` de 12 capas en velocidad sin el efecto de bloques de parche 16×16 descrito para ese modelo.

## Limitaciones y advertencias

- El profesor de 36 capas (`minimax_h3_mt_video_vae_int8_convrot`) sigue siendo la referencia recomendada para bucles V2V iterativos de 5-10 turnos o para presupuestos de VRAM más ajustados, por lo que la destilación a 24 capas degrada ligeramente el detalle extremo en cadenas largas de edición.
- Riesgo de artefactos: se detecta una diferencia de relleno en el borde derecho de aproximadamente 2-4 píxeles, visible solo con una amplificación 12× de la diferencia; irrelevante en visionado normal, pero a considerar en composición o recorte fino.
- La variante `smooth` reduce la nitidez de paso alto al 94,0 % del profesor, lo que puede notarse en texturas de grano fino (poros, pestañas) si se compara lado a lado.
- La licencia es `minimax-h3-community-license-agreement`, no permisiva tipo MIT o Apache: conviene revisar sus términos antes de un uso comercial, uso remoto como API o redistribución, ya que no se detalla su contenido en esta ficha.
- No soporta capacidades de texto, razonamiento o de idioma; las etiquetas "Idiomas" aparecen como no disponibles. No debe evaluarse como modelo de lenguaje ni usarse para tareas textuales.
- Los benchmarks son de un único entorno (RTX 5090, flujo concreto, resolución 896×1184); no se documenta el rendimiento en resoluciones seguidas o mayores ni en tarjetas de VRAM inferior.
- Requiere una versión de ComfyUI con soporte nativo de `int8_convrot`; versiones anteriores pueden no cargar el fichero.
- Los datos publicados son de una destilación mantenida por un autor individual fuera de MiniMax; los resultados pueden variar con cambios posteriores del flujo MiniMax H3 o del nodo Load VAE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImmortalPie/Pie-H3-Fast24-MT-VAE
- Licencia MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- VAE de referencia MT (Kijai): https://huggingface.co/Kijai/MiniMax-H3-experimental
- Modelo base del decodificador: Efficient-Large-Model/Sol-H3-VAE
- Modelo base / profesor: lovartai/H3-VAE-MT
- Imagen comparativa de recortes al 100 % (semilla fija en ComfyUI): images/comfyui_live_fixed_seed_comparison.png (en el repositorio del modelo)
