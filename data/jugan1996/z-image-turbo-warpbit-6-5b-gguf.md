# Jugan1996/Z-Image-Turbo-WarpBit-6.5b-GGUF

## Resumen
Z-Image-Turbo-WarpBit-6.5b-GGUF es una cuantizacion de un solo fichero en formato GGUF del modelo de generacion de imagenes Z-Image-Turbo (6,15 B parametros, arquitectura Flow-Matching DiT), publicado por Jugan1996 y desarrollado sobre el modelo base Tongyi-MAI/Z-Image-Turbo. Su objetivo es reducir el consumo de VRAM del DiT en un 57,8 % (de 11,46 GiB a 4,84 GiB) manteniendo entre el 96 % y el 99 % de la velocidad de generacion nativa en BF16 y preservando tipografia, texturas de piel, reflejos y detalles de linea fina.

La cuantizacion emplea el formato WarpBit a 6,5 bits por peso (media medida de 6,48 bpw) sobre los 525 tensores del DiT, y se distribuye como un unico fichero de 4,80 GiB en un repositorio de 5,2 GB. El pipeline declarado es text-to-image, con integracion prevista en ComfyUI y Diffusers y soporte de GPU de consumo (NVIDIA RTX 20/30/40/50 y AMD Radeon RX 7000/9000).

Es relevante ahora porque permite ejecutar un modelo de generacion de imagenes de 6,15 B en GPUs de 8 GB (solo DiT) y de 16 GB sin offload, algo que la version BF16 no permite, con una perdida de calidad medida muy contenida en metricas sin referencia (CLIPScore, estetica y calidad de imagen) frente al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-Matching DiT (Diffusion Transformer) |
| Parametros totales | 6.154.908.796 (6,15 B) segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit 6,5 bits (6,48 bpw medidos) en GGUF; el modelo base admite BF16 |
| Idiomas soportados | no disponible (modelo text-to-image; la model card muestra tipografia bilingue chino/ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico fichero `Z-Image-Turbo-WarpBit-H-6.5b.gguf`, 4,80 GiB, 525 tensores) |

## Arquitectura y entrenamiento
El modelo subyacente es Z-Image-Turbo, un Diffusion Transformer (DiT) con formulacion de Flow Matching de 6,15 B de parametros. Esta ficha corresponde a una version cuantizada de ese checkpoint: el proceso de WarpBit comprime los 525 tensores del DiT en un unico fichero GGUF de 4,80 GiB con una media efectiva de 6,48 bits por peso, sin fallbacks silenciosos en tiempo de ejecucion (`fallback_launches = 0`, `hot_path_mallocs = 0`) y con un 98,3 %–99,4 % del ancho de banda de descompresion STREAM medido.

No se dispone de informacion detallada sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, etapas de RLHF o DPO) en la informacion proporcionada. Si se conocen datos de verificacion de la cuantizacion: la similitud coseno de latentes con la misma semilla es de 0,9639 en A100-40GB y 0,9709 en NVIDIA L4 con `reload diff = 0.0`, y la retencion de espectro de alta frecuencia (FFT) es del 99,46 %, lo que indica que el proceso de cuantizacion conserva el detalle fino.

## Capacidades
- Generacion de imagenes texto-a-imagen en resoluciones evaluadas de 1024x1024 y 2048x1024 con 9 pasos de inferencia.
- Preservacion de tipografia bilingue chino/ingles en carteles (comparativa a 300 % documentada).
- Detalle fotografico fino: textura de piel, ojos, cabello, reflejos y microetiquetas en productos (por ejemplo, frascos de perfume).
- Generacion rapida en pocos pasos (turbo, 9 pasos) compatible con el pipeline estandar de Z-Image-Turbo.
- Integracion con ComfyUI y Diffusers como destino de despliegue.
- Ejecucion en GPU de consumo con kernels nativos especificos para CUDA 12.x y ROCm 7.2+.
- No disponible: tool calling, agentes, razonamiento multi-paso, capacidades de audio o video, ni modo de pensamiento.

## Casos de uso
- Generacion local en equipos de consumo: gracias a un DiT de 4,84 GiB en VRAM, cabe en GPUs de 8 GB (solo DiT) y en el pipeline completo de 1024x1024 en GPUs de 16 GB sin offload (pico medido de 13,04 GiB frente a 19,77 GiB en BF16), permitiendo prototipado de imagen generativa sin infraestructura de datacenter.
- Ilustracion y carteleria con texto: la model card documenta tipografia bilingue chino/ingles con recortes a 300 % y retencion FFT del 99,5 %, lo que es adecuado para disenos con rotulacion legible.
- Fotografia de producto y e-commerce: la evaluacion de producto reporta PSNR 26,31 dB y SSIM 0,9508 frente a BF16 en misma semilla, suficiente para generar variaciones de producto y renders con etiquetas de marca pequeñas.
- Retrato y edicion de personajes: PSNR 25,62 dB y SSIM 0,9426 en retrato retroiluminado, con conservacion de piel, ojos y cabello, util en flujos de generacion de avatares o character sheets.
- Pipeline en ComfyUI para creadores: el modelo se distribuye como GGUF y la model card apunta a ComfyUI y Diffusers, lo que simplifica la sustitucion directa del checkpoint BF16 por el cuantizado sin reescribir grafos.
- Generacion a resolucion panoramica 2048x1024: se mide 30,40 s en L4 (98,9 % de la velocidad BF16), lo que permite usarlo en tareas de fondos panoramicos, wallpapers y composiciones 2:1 dentro de presupuestos de latencia de 30 s.
- Verificacion local en CI de modelos cuantizados: el script `warpbit-verify` con `--check-bandwidth` permite comprobar en cada despliegue la integridad del fichero GGUF y el ancho de banda del kernel nativo.

## Benchmarks y rendimiento

Rendimiento medido en NVIDIA L4 (24 GB):

| Metrica | BF16 oficial | WarpBit 6.5b | Cambio |
|---|---:|---:|---:|
| VRAM de pesos del DiT | 11,46 GiB | 4,84 GiB | -57,8 % |
| VRAM pico del pipeline completo (1024x1024) | 19,77 GiB | 13,04 GiB | -34,0 % |
| 1024x1024, 9 pasos (L4) | 14,07 s | 14,65 s | 96,0 % de la velocidad BF16 |
| 2048x1024, 9 pasos (L4) | 30,08 s | 30,40 s | 98,9 % de la velocidad BF16 |
| Coseno de latentes, misma semilla | 1,000 | 0,971 | reload diff 0,0 |

Calidad de imagen evaluada en NVIDIA A100-40GB, N=30 prompts, misma semilla, 9 pasos, 1024x1024:

| Metrica | BF16 oficial | WarpBit 6.5b | Delta |
|---|---:|---:|---:|
| PSNR | infinito | 23,46 dB | detalle: retrato 25,62 dB, producto 26,31 dB |
| SSIM | 1,0000 | 0,8633 | retrato 0,9426, producto 0,9508 |
| LPIPS | 0,0000 | 0,1070 | retrato 0,0508, producto 0,0363 |
| Coseno de latentes | 1,0000 | 0,9639 | 0,9709 en L4 |
| Retencion FFT de alta frecuencia | 1,0000 | 0,9946 | 99,5 % del espectro fino |
| CLIPScore | 0,2937 | 0,2934 | -0,0004 |
| Calidad estetica | 0,6529 | 0,6516 | -0,0013 |
| Calidad de imagen | 0,6905 | 0,6872 | -0,0033 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; estos no aplican a un modelo text-to-image y las metricas anteriores son las especificas del pipeline de generacion.

## Requisitos de hardware
- VRAM estimada para inferencia: DiT 4,84 GiB; pipeline completo a 1024x1024 alrededor de 13,04 GiB de pico sin offload.
- GPU recomendadas: NVIDIA L4 (24 GB) y A100-40GB son las plataformas donde se han medido los datos; el autor declara soporte nativo en NVIDIA RTX 20/30/40/50 (CUDA 12.x) y AMD Radeon RX 7000/9000 (ROCm 7.2+).
- Cabe en GPU de consumo: si el DiT cabe en tarjetas de 8 GB; el pipeline completo cabe en GPU de 16 GB sin offload. No se especifican modelos concretos de 8 GB o 16 GB en la informacion disponible.
- Opciones de despliegue: runtime nativo WarpBit con binarios precompilados (`libwarpbit_consumer_<arch>.so`) desde GitHub Releases; ComfyUI y Diffusers en el pipeline; no se mencionan vLLM, llama.cpp ni TGI para este modelo de imagen.
- Latencia y rendimiento: 14,65 s para 1024x1024 con 9 pasos y 30,40 s para 2048x1024 con 9 pasos en NVIDIA L4; ancho de banda de descompresion STREAM medido del 98,3 % al 99,4 %, sin fallbacks.
- Requisitos de runtime: CUDA 12.x en NVIDIA o ROCm 7.2 o superior en AMD, y verificacion con `warpbit-verify --check-bandwidth`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad referida | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Z-Image-Turbo-WarpBit 6.5b GGUF (esta ficha) | 6,15 B | no disponible | SSIM 0,8633 / CLIPScore 0,2934 frente a BF16; retencion FFT 99,5 % | Apache-2.0 | Hugging Face (GGUF) y runtime WarpBit en GitHub |
| Z-Image-Turbo (BF16 original) | 6,15 B | no disponible | Referencia (SSIM 1,0, CLIPScore 0,2937) | Apache-2.0 | Tongyi-MAI/Z-Image-Turbo |
| Otras cuantizaciones GGUF de Z-Image-Turbo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos text-to-image de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantizacion introduce perdida de fidelidad frente a BF16: SSIM media de 0,8633, LPIPS de 0,1070 y PSNR de 23,46 dB sobre 30 prompts con misma semilla. Aunque las metricas sin referencia apenas cambian, la diferencia por pixel existe.
- Las cifras de rendimiento y calidad se han medido en NVIDIA L4 y A100-40GB; no se han publicado datos en GPU de consumo concretas, por lo que el rendimiento en tarjetas de 8 GB o 16 GB es una extrapolacion basada en el consumo de VRAM.
- Requiere el runtime nativo de WarpBit con kernels especificos (CUDA 12.x o ROCm 7.2+); no es un GGUF ejecutable con llama.cpp estandar. La distribucion de binarios se ofrece gratis solo para ejecutar modelos WarpBit publicados, segun el NOTICE del proyecto.
- La evaluacion de calidad cubre N=30 prompts, incluidos 6 escenarios de estres; no se reportan estudios demograficos de sesgo ni evaluaciones multilingues, por lo que el riesgo de alucinacion y sesgo en generacion de imagenes no esta caracterizado.
- La licencia Apache-2.0 se hereda de Z-Image-Turbo; el uso comercial del runtime WarpBit y de adaptaciones privadas requiere revisar el NOTICE y los servicios de adaptacion indicados por el autor.
- No hay datos sobre idiomas soportados en la interfaz texto-a-imagen mas alla del ejemplo bilingue chino/ingles de la model card.
- Para produccion, la cuantizacion debe validarse con `warpbit-verify --check-bandwidth` y con comparativas de misma semilla en el hardware objetivo, ya que las metricas de calidad dependen del prompt.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Z-Image-Turbo-WarpBit-6.5b-GGUF
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Runtime WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
- Matriz de soporte de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE_SUPPORT.md
- Servicios de adaptacion: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/SERVICES.md
- Releases y binarios: https://github.com/Lishu-Technologies/WarpBit/releases
- NOTICE del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/NOTICE
