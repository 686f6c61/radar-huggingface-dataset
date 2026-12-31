# NekoPatsu/Anima-NoVAE-PixelDecoder

## Resumen

Anima-NoVAE-PixelDecoder es un conjunto de decodificadores de pixel neuronales "puros 2D" (identificados como Qwen2D PiD v7.0) publicados por NekoPatsu. Sustituyen al VAE 3D pesado de Wan2.1/Qwen-Image (242 MB y unos 2,85 GB de VRAM en decodificacion) por modulos de 24,8 a 61,5 MiB en PyTorch FP16, sin dependencias adicionales y sin necesidad de capturar caracteristicas del DiT (zero DiT feature tap).

Son compatibles con cualquier modelo que comparta el espacio latente de 16 canales de Wan2.1/Qwen-Image, incluidos Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y Wan2.1, independientemente del numero de pasos, sampler, CFG o LoRA empleados. La familia se divide en dos lineas: Full (maxima fidelidad, 48-61 MiB) y Lite (aproximadamente 25 MiB, orientada a velocidad) y tres escalas: base 1x, refinador sharp 1x y decodificacion directa 2x (smooth2x, anime2x y real2x) orientadas a generar imagenes de 2K sin upscaler externo.

Su relevancia actual radica en que elimina el cuello de botella de VAE en pipelines ComfyUI y Forge-Neo: en txt2img real de 832x1216 a 20 pasos con anima_baseV10, el pipeline completo tarda entre 13,3 y 14,6 s frente a 17,2 s con WanVAE 1x. La libreria declarada es tensorrt y el tamano del repositorio es de 1,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de pixel neuronal puro 2D (arch: qwen2d_pid); refactor 2D del VAE de Wan2.1/Qwen-Image sobre espacio latente de 16 canales |
| Parametros totales | No disponible en numero de parametros; pesos de 24,83 a 61,49 MiB por variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | FP16 nativo en PyTorch; fallback automatico a BF16/FP32 en salida no finita o con --vae-in-fp32 / GPUs GTX 16xx; variantes "Lite" destiladas con BPW optimizado (v4_bwopt) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10 ficheros, incluidas variantes 1x, sharp y 2x en lineas Full y Lite) |

## Arquitectura y entrenamiento

La arquitectura `qwen2d_pid` es un refactor 2D de un solo fotograma del VAE de Wan2.1/Qwen-Image que decodifica latentes de 16 canales sin componentes temporales y sin acceder a caracteristicas internas del DiT. Incluye streaming horizontal en tiras con halo exacto y cache L2 para la fusion 1/2 a 1/1 (error de costura de 0,000000), normalizacion F.rms_norm en CUDA y decodificacion directa a 2K (1664x2432 y 2048x2048) en las variantes 2x, evitando depender de upscalers externos.

Las variantes Full (48-61 MiB) se evaluan frente a decodificacion FP32 del VAE (paridad PNG de 52,89 dB), mientras que las variantes 2x se entrenan por destilacion y supervision con maestros de superresolucion concretos: `1x-SuperScale_RPLKSR_S` para sharp, `remacri_extrasmoother + blur33` para smooth2x, `2x-AnimeSharpV4_RCAN + blur33` para anime2x y `4xNomos2_hq_drct-l (s4x=0.20) + blur33` para real2x. Los conjuntos de datos incluyen mezclas etiquetadas como `v5_hybrid2k` y `v4_bwopt`, con proporciones 3D:2D de 8:2 o 9:1 y 1K:2K de 7:3, y fuentes como `curated-danbooru-2026 + niji` para anime. Se aplican saturacion con imagenes no vistas de 1K y 2K (+500N en Full, +2.500 en Lite). No se indica uso de RLHF o DPO, ni numero total de tokens o imagenes, que figuran como no disponibles.

## Capacidades

- Decodificacion de latentes de imagen a pixel para modelos con espacio latente de 16 canales (Anima, Qwen-Image, Wan2.1, Krea-2).
- Decodificacion directa a 1K (832x1216, 1024x1024) y a 2K nativo (1664x2432, 2048x2048) en las variantes 2x.
- Superresolucion 2x integrada en la decodificacion, con especializaciones por estilo (smooth, anime, realista) y sin cambio de color significativo (ColorMAE 0,058-0,442/255).
- Refinador 1x de nitidez (variantes `_sharp`) con `sharp_refine=2`.
- Independencia del numero de pasos, sampler, CFG y LoRA del modelo generador.
- Ejecucion en FP16 nativo con fallback automatico a BF16/FP32.
- Compatibilidad declarada con Forge-Neo y ComfyUI.
- No se indican capacidades de texto, razonamiento, tool calling, agentes ni vision; es estrictamente un decodificador de imagen.

## Casos de uso

- Integracion en ComfyUI como nodo de decodificacion: reemplaza el nodo VAE Decode estandar para reducir VRAM pico de 2,85 GB a 270-751 MB segun variante, permitiendo generar en GPUs con menos memoria.
- Generacion de imagenes 2K sin upscaler externo: usar las variantes `*_2x` con software como Forge-Neo para emitir 1664x2432 directamente en una sola pasada, con latencias de 104-255 ms.
- Produccion de ilustracion anime: la variante `anime2x` (2D:3D = 9:1, distilada con AnimeSharpV4_RCAN) reduce artefactos de piel y mantiene ColorMAE de 0,064/255 en tramas cel-shaded.
- Retrato fotorrealista: `real2x` con maestro `4xNomos2_hq_drct-l` logra 49,91 dB en retrato 2K nativo y 46,70 dB en RealCosplay, util para avatares y fotografia generativa.
- Pipelines de bajo consumo en GTX 16xx o GPUs sin FP8/BF16: el fallback automatico a FP32 permite usar Lite 24,8 MiB con 270 MB de VRAM pico en 1K.
- Prototipado rapido con Anima Turbo o Krea-2: la compatibilidad con cualquier sampler, CFG y LoRA permite usarlo como sustituto directo del VAE sin reentrenar.
- Evaluacion comparativa de modelos generativos: decodificar el mismo latente con Full vs. Lite para medir paridad (52,89 dB frente a WanVAE, 40,80 dB Anime en Lite).

## Benchmarks y rendimiento

| Modelo | Escala | Tamano | 832x1216 (ms) | 1024x1024 (ms) | VRAM pico 1K | VRAM pico 2K | PSNR contexto |
|---|---|---|---|---|---|---|---|
| qwen2d_fullpid | 1x | 48,29 MiB | 119,6 | 125,5 | 291 MB | no disponible | 70-78 dB (FP16 vs FP32); 52,89 dB vs WanVAE |
| qwen2d_fullpid_sharp | 1x | 48,92 MiB | 150,6 | 157,6 | 295 MB | no disponible | 46,551 dB |
| qwen2d_fullpid_smooth2x | 2x | 61,49 MiB | 242,7 | 255,0 | 728 MB | 728-751 MB | 46,71 dB (+10,00 dB vs Bicubic), ColorMAE 0,260/255, retrato 3D 48,17 dB |
| qwen2d_fullpid_anime2x | 2x | 61,49 MiB | 242,5 | 254,7 | 728 MB | 728-751 MB | 42,28 dB (+9,16 dB vs Bicubic), ColorMAE 0,064/255 |
| qwen2d_fullpid_real2x | 2x | 61,49 MiB | 242,5 | 254,7 | 728 MB | 728-751 MB | 42,75 dB (+7,65 dB vs Bicubic), ColorMAE 0,058/255, retrato 2K 49,91 dB, RealCosplay 46,70 dB |
| qwen2d_litepid | 1x | 24,83 MiB | 67,4 | 71,1 | 270 MB | no disponible | Anime 40,80 dB, Skin Pores 51,15 dB, costura 0,000000 |
| qwen2d_litepid_sharp | 1x | 25,47 MiB | 96,5 | 101,0 | 270 MB | no disponible | no disponible |
| qwen2d_litepid_smooth2x | 2x | 25,76 MiB | 104,2 | 109,5 | 623 MB | 623-643 MB | 37,30 dB (+2,99 dB), ColorMAE 0,442/255 |
| qwen2d_litepid_anime2x | 2x | 25,76 MiB | 104,2 | 109,5 | 623 MB | 623-643 MB | 34,12 dB (+2,83 dB), ColorMAE 0,360/255 |
| qwen2d_litepid_real2x | 2x | 25,76 MiB | 104,2 | 109,5 | 623 MB | 623-643 MB | 35,16 dB (+2,43 dB), ColorMAE 0,351/255, retrato 2K 42,95 dB |
| WanVAE 1x (referencia) | 1x | 242 MB | no disponible | no disponible | 2,85 GB decodificacion | no disponible | txt2img 832x1216 20 pasos: 17,2 s; PiD: 13,3-14,6 s |

Nota: los tiempos de 1K corresponden a 832x1216 / 1024x1024 segun el autor; las cifras de 2K nativo se reportan en el rango 104-255 ms segun variante.

## Requisitos de hardware

- VRAM pico: 270-295 MB en 1K con variantes 1x; 623-643 MB en 2K con Lite; 728-751 MB en 2K con Full.
- GPU recomendadas: cualquiera compatible con PyTorch FP16; el autor referencia GTX 16xx como caso con fallback a FP32. No se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, las variantes Lite (24,8-25,8 MiB) caben en GPUs con 1-2 GB de VRAM; las Full requieren hasta 751 MB en 2K.
- Opciones de despliegue: integracion nativa en Forge-Neo y ComfyUI; PyTorch directo con safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un decodificador de imagen). La libreria declarada es TensorRT, aunque la model card describe uso en PyTorch FP16.
- Latencia: 67-71 ms (Lite 1x) y 120-126 ms (Full 1x) en 1K; 104-110 ms (Lite 2x) y 243-255 ms (Full 2x) en 2K.
- Throughput: no disponible en imagenes por segundo. El txt2img completo de 832x1216 a 20 pasos se situa en 13,3-14,6 s frente a 17,2 s con WanVAE 1x.

## Comparativa con modelos similares

| Modelo | Tamano | Decodificacion 1K | Decodificacion 2K | Lit沧海 | Licencia |
|---|---|---|---|---|---|
| Qwen2D PiD Lite (este modelo) | 24,8-25,8 MiB | 67-101 ms, 270 MB | 104-110 ms, 623-643 MB | directa | Apache 2.0 |
| Qwen2D PiD Full (este modelo) | 48,3-61,5 MiB | 120-158 ms, 291-295 MB | 243-255 ms, 728-751 MB | directa | Apache 2.0 |
| Wan2.1 / Qwen-Image VAE 3D | 242 MB | no disponible | no disponible | requiere trucos/upscaler | Apache 2.0 (Qwen-Image) |
| 1x-SuperScale_RPLKSR_S | no disponible | no disponible | no disponible | no disponible | no disponible (maestro de destilacion) |
| remacri_extrasmoother / 4xNomos2_hq_drct-l | no disponible | no disponible | no disponible | no disponible | no disponible (maestros de destilacion) |

No se dispone de otros decodificadores comparables en la informacion proporcionada; las cifras de latencia y PSNR exactas de los maestros de superresolucion no se detallan.

## Limitaciones y advertencias

- Restringido al espacio latente de 16 canales de Wan2.1/Qwen-Image; no es compatible con otros modelos ni con VAEs de otro numero de canales.
- Es un decodificador de imagen: no procesa texto, no razona y no soporta tool calling ni agentes.
- El autor reporta ser un modelo recien creado (0 descargas, 3 likes en el momento de la ficha); no hay validacion externa independiente de las cifras reportadas.
- Las variantes 2x dependen de maestros de superresolucion cuyas licencias no se especifican en la model card; conviene verificar antes de uso comercial.
- Sesgos y riesgo de alucinacion propios de la generacion de imagen: el decodificador reproduce el estilo de los datos de entrenamiento (danbooru, retratos, cosplay) y puede amplificar artefactos ya presentes en el latente.
- En GPUs GTX 16xx o cuando la salida es no finita, se activa el fallback a BF16/FP32, con coste de VRAM y latencia superior al reportado en FP16.
- La model card no documenta limitaciones por idioma ni region; tampoco se indica la licencia de los maestros de destilacion.
- Los datos de 2K nativo (1664x2432 y 2048x2048) corresponden a resoluciones especificas; el comportamiento a otras relaciones de aspecto no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-NoVAE-PixelDecoder
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- README en chino: ./README_zh.md (referenciado en la model card del repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
