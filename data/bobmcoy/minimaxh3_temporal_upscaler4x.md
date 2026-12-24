# BobMcoy/MinimaxH3_Temporal_Upscaler4x

## Resumen

MiniMax H3 Temporal Upscaler 4x (De-Smear / De-Rope) es un upscaler temporal latente de un solo paso con factor 4x, afinado para el modelo de generacion de video MiniMax H3 y distribuido como checkpoint para el nodo de ComfyUI Minimax-H3-Temporal-Latent-Upscaler v3.0.0. Lo publica el usuario BobMcoy como fine-tuning del checkpoint base George0667/MiniMax_Temporal_Upscaler.

El problema que resuelve es concreto: el VAE 3D de MiniMax H3 comprime el video 4x en el eje temporal, de modo que extremos rapidos (patadas de skate, bastones giratorios, paneles rapidos, flips) aparecen con estelas o "cuerdas" fantasma. Este checkpoint repara esas rafagas de movimiento directamente en espacio latente, sin tocar fondos estaticos, manteniendo el lip-sync del audio estereo de Pass-1.

La version V3 anade un resampler temporal con warping optico por pixel, un puente de-ghosting con atencion 3D en ventana y una cabeza auxiliar para los canales 16..23. El checkpoint principal ocupa 661 MB con 385 tensores en bf16, funciona con PyTorch puro sin extensiones compiladas y consume aproximadamente 1 GB de VRAM en inferencia, por lo que cabe en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal latente con resampler de warping optico (`MotionWarpTemporalResampler`), puente de-ghosting con atencion 3D en ventana (`DeGhostTemporalBridge`) y cabeza auxiliar `C16MotionRefiner` (512 -> 128 -> 8); 100% PyTorch puro sin extensiones compiladas |
| Parametros totales | No disponible (el autor solo reporta 385 tensores y 661 MB en bf16 para V3-A; V3-B añade 23.02M parametros con su cabeza RF) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; opera sobre clips de video con grids latentes de hasta 287 tokens (equivalente a 10 s en 4x), con soporte de aspect ratios 16:9, 9:16, 1:1 y grids impares |
| Tipos de cuantizacion | Solo bf16 en los checkpoints publicados; no se ofrecen versiones GGUF, fp16 ni int8 |
| Idiomas soportados | No disponibles (modelo de video, no de texto) |
| Licencia | cc-by-nc-4.0 (Creative Commons No Comercial 4.0) |
| Formato de pesos | safetensors (bf16) |
| Factor de escala temporal | 4x en espacio latente, un solo paso |
| Libreria de inferencia | ComfyUI (nodo Minimax-H3-Temporal-Latent-Upscaler v3.0.0) |
| Tamano del repositorio | 2.8 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del upscaler temporal base de George0667 sobre el VAE 3D de MiniMax H3. La arquitectura combina tres bloques principales: un `MotionWarpTemporalResampler` que predice desplazamientos opticos 2D por pixel (alcance de ±128 px de video) y una puerta de mezcla de oclusion mediante `F.grid_sample` antes de la fusion, para alinear saltos grandes entre fotogramas; un `DeGhostTemporalBridge` actualizado que emplea `GroupNorm` en fp32 (coincidiendo con `ResBlockEmb3D`) y self-attention 3D en ventana de forma arbitraria (`F.scaled_dot_product_attention` con padding y unpadding automaticos) para de-ghosting espacial de ~±64 px; y un `C16MotionRefiner` (512 -> 128 -> 8) que actua como cabeza lateral para los canales auxiliares `ch16..23` de Pass-2, entrenado con reajuste ortogonal con puerta de movimiento y suelo fijo para mantener los fondos estaticos compactos (`f4_bg = 0.1517`) mientras libera los primeros planos de movimiento rapido a la verdad de referencia.

El entrenamiento emplea clips live-action, anime 2D y CGI 3D en formatos 16:9, 9:16 y 1:1, con `Sol-H3-VAE` como VAE, perdida perceptual ConvNeXt y un PatchGAN espacio-temporal 3D. No se detalla en la informacion disponible el volumen de tokens ni si hubo RLHF o DPO (en un modelo generativo de video no seria esperable). La variante experimental V3-B congela los pesos V3 como Pass 0 y anade una cabeza residual rectified-flow de 48 canales inicializada a cero (23.02M parametros extra, rango LoRA 32, sigma inicial 0.200) que permite refinado de 1 paso (1.78 s) o 2 pasos (2.61 s) mediante el selector `rf_steps` del nodo. El autor recomienda V3 deterministico como version principal por ser ~3x mas rapido en el upscaler y evitar pequeñas estelas de ruido RF.

## Capacidades

- Upscaling temporal 4x en espacio latente de video generado por MiniMax H3, en un solo paso nativo.
- Reparacion de motion smear y motion rope en movimiento rapido: extremidades, armas giratorias, skateboards, flips y paneos rapidos.
- Preservacion de fondos estaticos con control de de-ghosting en un radio aproximado de ±64 px espaciales.
- Soporte de multiples aspect ratios: 16:9, 9:16, 1:1 y grids latentes impares.
- Mantenimiento del lip-sync del audio estereo de Pass-1 en los clips procesados.
- Compatibilidad con dos backbones de backbone H3: Hybrid-DMAD y Base MiniMax H3.
- Modo de refinado experimental opcional en V3-B con `rf_steps` (`auto`, `0` deterministico, `1`, `2`).
- No realiza generacion de video desde texto ni desde imagen: es un modulo de post-procesado temporal sobre un video ya generado.

## Casos de uso

- Post-procesado de clips generados con MiniMax H3 en ComfyUI: insertar el nodo entre la generacion y el guardado para corregir estelas de movimiento antes de exportar el MP4 final, aprovechando que la correccion se hace en espacio latente sin reinyectar el video.
- Escenas de accion y deporte (skate, artes marciales, parkour): aplicar la pasada de-Desmear sobre las rafagas de movimiento rapido donde el VAE 3D de H3 introduce ghost trails, manteniendo el fondo estatico nitido.
- Contenido anime 2D con cortes rapidos: el modelo se entreno sobre clips de anime 2D en 16:9 y 9:16, por lo que es adecuado para planos de accion en vertical (formato reel/shorts) con cambios bruscos de fotograma.
- Produccion de videos con dialogo y audio estereo: al mantenerse el lip-sync de Pass-1, se puede usar el upscaler en piezas con narracion o dialogo sin desincronizar la boca.
- Pipeline de mejora en dos etapas (latente 4x y luego HD a 1344x768): combinarlo con el escalado HD del nodo para obtener clips de mayor resolucion a partir del latente upscalado.
- Prototipado rapido en equipos con VRAM limitada: con 1.12 GB de VRAM y ~12 s para un clip de 10 s en una RTX 4060 Laptop, se pueden iterar variantes de clips largos sin moverlos a GPU de datacenter.
- Evaluacion comparativa de VAE y upsclaers temporales en investigacion: los checkpoints V1, V2 y V3 estan publicados y permiten medir el error de velocidad del DiT de H3 con la misma rutina de 3 sondas.

## Benchmarks y rendimiento

| Metrica | V2 | V3 | V3-B (RF experimental) |
|---|---|---|---|
| Error de velocidad `all24` en Hybrid-DMAD (media de 3 sondas) | 0.1706 | 0.1631 | No disponible |
| Error de velocidad `all24` en Base MiniMax H3 | 0.1771 | 0.1689 | No disponible |
| Mejora relativa en 9:16 portrait (Hybrid-DMAD / Base H3) | Referencia | -12.9% / -15.4% | No disponible |
| Sondas legadas superadas respecto a V2 | Referencia | 5/5 | No disponible |
| Sondas OOD superadas respecto a V2 | Referencia | 12/16 | No disponible |
| Tiempo de clip `24x42` 4x | No disponible | 0.81 s | No disponible |
| VRAM en clip `24x42` 4x | No disponible | 0.99 GB | No disponible |
| Tiempo de clip 10 s (287 tokens) 4x | No disponible | ~12 s | 1.78 s (1 paso) / 2.61 s (2 pasos) |
| VRAM en clip 10 s | No disponible | 1.12 GB (RTX 4060 Laptop 8 GB) | No disponible |
| Fondo estatico `f4_bg` | No disponible | 0.1517 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible: estos no aplican a un upscaler de video.

## Requisitos de hardware

- VRAM estimada para inferencia: 0.99 GB para un clip latente `24x42` con 4x y 1.12 GB para un clip completo de 10 s (287 tokens) con 4x, segun medidas del autor en una RTX 4060 Laptop.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia bastar; el autor valido en RTX 4060 Laptop 8 GB. GPU profesionales como A100, H100 o RTX 4090 no son necesarias y no hay datos medidos en ellas.
- Cabe en GPU consumer: si, en toda la gama actual desde 4 GB de VRAM efectiva; el checkpoint en bf16 ocupa 661 MB en disco.
- Opciones de despliegue: nodo de ComfyUI Minimax-H3-Temporal-Latent-Upscaler v3.0.0, con backend PyTorch puro y sin extensiones compiladas; no se han documentado despliegues en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de video).
- Latencia y throughput: 0.81 s para `24x42` y ~12 s para 10 s con 4x en V3; en V3-B, 1.78 s en 1 paso y 2.61 s en 2 pasos para el refinado. El autor indica que V3 es ~3x mas rapido en el upscaler que V3-B.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BobMcoy V3 (este modelo) | 661 MB bf16, 385 tensores | Clips de hasta 287 tokens (10 s 4x), ratios 16:9, 9:16, 1:1 | `all24` 0.1631 (Hybrid-DMAD) y 0.1689 (Base H3) | cc-by-nc-4.0 | Hugging Face y nodo ComfyUI v3.0.0 |
| BobMcoy V3-B RF | 705 MB bf16, 491 tensores, +23.02M parametros RF | Igual que V3 mas refinado RF opcional | No publicado; igualado a V3 en 3-pass HD segun el autor | cc-by-nc-4.0 | Hugging Face |
| BobMcoy V2 (legado) | 660 MB bf16, 348 tensores | Igual que V3 | `all24` 0.1706 / 0.1771 | cc-by-nc-4.0 | Hugging Face |
| George0667 MiniMax_Temporal_Upscaler (base upstream) | 659 MB bf16 | No disponible | Referencia de V1/V2, no publicado en la ficha | cc-by-nc-4.0 (heredada) | Hugging Face |

No se conocen en la informacion proporcionada otros upscalers temporales latentes especificos para MiniMax H3 con los que comparar.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial del modelo y de las salidas derivadas sin autorizacion; revisar la cadena de licencias del modelo base George0667 antes de cadenas de produccion comercial.
- Modelo de proposito muy acotado: solo funciona como upscaler temporal latente para MiniMax H3 y su nodo ComfyUI v3.0.0; no es un generador de video ni acepta prompts de texto.
- Dependencia de versione de nodo: la arquitectura V3 requiere las banderas `has_motion_warp=1`, `has_deghost=1`, `deghost_fp32_norm=1`, `deghost_wide_mode=win_attn` y `has_c16_head=1`; usarlo con versiones anteriores del nodo o con checkpoints no compatibles puede fallar.
- Rendimiento fuera de distribucion: el propio autor reporta que V3 solo ganan en 12/16 sondas OOD; en escenas muy distintas al entrenamiento (estilos, ratios o compresiones raras) el upscaling puede no mejorar a V2.
- V3-B presenta estelas de ruido menores que V3 en comparaciones visuales 1:1, por lo que no esta recomendado como release principal.
- No hay datos de idiomas ni texto porque el modelo no procesa texto; el lip-sync se conserva pero no se puede validar en idiomas concretos con la informacion disponible.
- Solo se distribuye en bf16: si la GPU no soporta bf16 de forma nativa, la ejecucion sera mas lenta o requerira conversion manual no documentada.
- Riesgo de alucinacion en sentido generativo no aplica, pero el "warp optico" de ±128 px puede introducir artefactos de deformacion en escenas con oclusiones parciales muy complejas.

## Enlaces

- Hugging Face: https://huggingface.co/BobMcoy/MinimaxH3_Temporal_Upscaler4x
- Modelo base upstream: https://huggingface.co/George0667/MiniMax_Temporal_Upscaler
- Repositorio del nodo ComfyUI: https://github.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler
- Demo kickflip (still): https://raw.githubusercontent.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler/main/assets/v3_demo_kickflip_still.jpg
- Demo kickflip (MP4 con audio): https://github.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler/raw/main/demos/v3_demo_kickflip.mp4
- Demo bo-staff (still): https://raw.githubusercontent.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler/main/assets/v3_demo_bostaff_still.jpg
- Demo bo-staff (MP4 con audio): https://github.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler/raw/main/demos/v3_demo_bostaff.mp4
- Demo anime vertical (still): https://raw.githubusercontent.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler/main/assets/v3_demo_anime_portrait_still.jpg
- Demo anime vertical (MP4 con audio): https://github.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler/raw/main/demos/v3_demo_anime_portrait.mp4
