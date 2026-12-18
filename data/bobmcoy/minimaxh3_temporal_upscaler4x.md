# BobMcoy/MinimaxH3_Temporal_Upscaler4x

## Resumen

MinimaxH3_Temporal_Upscaler4x es un upscaler temporal de latentes de 4x en una sola pasada, afinado por BobMcoy sobre el checkpoint base de George0667 (`MiniMax_Temporal_Upscaler`), para el modelo de generacion de video MiniMax H3. Resuelve un problema concreto del VAE 3D de MiniMax H3: su compresion temporal de 4x provoca "smearing" y "ghosting" (estelas fantasma) en extremidades rapidas, armas, giros y movimientos bruscos de camara. Este modelo repara esos estallidos de movimiento directamente en el espacio latente, sin decodificar el VAE de la pasada 1 ni hacer un roundtrip lento por espacio de pixeles, preservando las regiones estaticas y manteniendo el lip-sync del audio estereo original.

La version V2 introduce el modulo `DeGhostTemporalBridge`, un bloque residual temporal multi-dilatacion inicializado a cero (14 tensores) que se inserta tras el remuestreo temporal. Mantiene las embeddings de fase de 17 frames del VAE de H3 (`in_phase_mlp` y `out_phase_mlp`) y el escalado nativo 4x (`max_t_embed = 3.0`). El checkpoint recomendado pesa 659 MB en bf16, con 348 tensores, y se distribuye como safetensors para el nodo de ComfyUI `Minimax-H3-Temporal-Latent-Upscaler` (v2.0.0+).

Es relevante porque permite reparar artefactos de movimiento en pipelines image-to-video de MiniMax H3 sin rehacer la generacion completa, y porque la V2 reduce la divergencia de velocidad del DiT, permitiendo que la pasada 2 converja en solo 2 pasos en lugar de 4-5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de upscaling temporal de latentes sobre el VAE 3D de MiniMax H3; V2 anade `DeGhostTemporalBridge` (GroupNorm, Conv3d 1x1, Conv3d depthwise 5x3x3 con dilation 1 y 2, fusion Conv3d 1x1, modulacion AdaGN via `out_emb`, residual Conv3d 1x1) |
| Parametros totales | No disponible (el repo indica 348 tensores y 659 MB en bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera por bloques de 17 frames) |
| Tipos de cuantizacion | bf16 (unico formato publicado) |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un upscaler temporal de latentes de una sola pasada con factor nativo 4x (`native_4x = 1`, `max_t_embed = 3.0`). Sobre la base de George0667 (`h3_temporal_v2_bf16.safetensors`, 326 tensores), la V1 anadio `t_embed` y las embeddings de fase `in_phase_mlp`/`out_phase_mlp` (8 tensores), y la V2 incorpora el `DeGhostTemporalBridge` de 14 tensores, que se inserta inmediatamente despues de `_resample_temporal`. El bridge aplica campos receptivos temporales multi-dilatacion (5x3x3 con dilation 1 y 2) para limpiar el ghosting residual en arcos de espada, giros y patadas de alta velocidad.

El flujo de trabajo puntua cada bloque de 17 frames directamente desde el latente de la pasada 1: los bloques calmos permanecen en 1x, el movimiento moderado se expande a 2x, el rapido a 3x y los estallidos extremos a 4x nativo en una sola pasada. La pasada 2 ejecuta solo 2 pasos (`distilled_2step` + `DMAD Re-Noise`) sobre la ventana de movimiento recortada y fusiona el resultado en el clip completo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Upscaling temporal de latentes de video con factor nativo 4x en una sola pasada.
- Reparacion de smearing y ghosting en movimiento rapido directamente en espacio latente.
- Escalado adaptativo por bloques de 17 frames: 1x, 2x, 3x o 4x segun la intensidad de movimiento.
- Preservacion de regiones estaticas y mejor separacion entre primer plano movil y fondo estatico.
- Mantenimiento del lip-sync con el audio estereo de la pasada 1.
- Compatibilidad con la pasada 3 opcional de pulido espacial LBH 3D (2.0x-2.85x) para 768p y 1080p.
- Soporte de `guide_latent` y `hold_map_override` con dilatacion sincronizada de guias.
- Decodificacion en tiempo real con `MiniMax H3 Temporal VAE Decode` y recuperacion exacta de frames a 24 fps via `hold_map`.
- Integracion con ComfyUI mediante el nodo `Minimax-H3-Temporal-Latent-Upscaler` v2.0.0+.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Reparacion de video I2V con movimiento rapido: en clips generados por MiniMax H3 con giros, patadas o arcos de espada, el modelo expande y limpia los bloques de movimiento extremo a 4x en espacio latente, evitando las estelas fantasma que produce la compresion temporal 4x del VAE 3D.
- Pipeline de video a 768p o 1080p: tras la pasada 1 a 384p, el modelo genera latentes de-smeared limpios que alimentan el upscaling espacial LBH 3D (2.0x-2.85x) hasta 1344x768 o 1920x1088, evitando que las estelas se amplifiquen en alta resolucion.
- Produccion de video con audio sincronizado: al mantener bloqueado el lip-sync estereo de la pasada 1, es adecuado para clips con dialogo o musica donde no se puede alterar la pista de audio original.
- Generacion de video con camara rapida: los bloques con movimiento de camara intenso se detectan y expanden automaticamente a 3x o 4x, reduciendo el ropeo de la imagen en paneos y zooms.
- Flujos de trabajo en ComfyUI para creadores: el nodo v2.0.0 detecta `has_deghost` y selecciona la V2 por defecto, por lo que se integra como drop-in en grafos existentes sin cambiar la carpeta `ComfyUI/models/h3_temporal_models/`.
- Refinamiento selectivo de clips largos: al recortar solo la ventana de movimiento activa mas un bloque ancla de 17 frames a cada lado, la pasada 2 se ejecuta en 2 pasos y los clips calmos se saltan la pasada 2 en 0 pasos, reduciendo coste computacional.
- Proteccion frente a OOM en GPUs de 8 GB: el nodo incluye `auto_oom_guard` y descarga los pesos del DiT antes de decodificar el VAE, permitiendo ejecutar el pipeline en tarjetas consumer de 8 GB o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el checkpoint bf16 ocupa 659 MB, y el pipeline completo requiere 8 GB o mas segun la model card (`auto_oom_guard` y decodificacion en GPUs de 8 GB+).
- GPU recomendadas: no disponible; la model card menciona GPUs de 8 GB o mas para la decodificacion del VAE.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas segun la model card.
- Opciones de despliegue: ComfyUI con el nodo `Minimax-H3-Temporal-Latent-Upscaler` v2.0.0+; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un upscaler de video).
- Latencia y throughput: no disponible; la model card indica que la pasada 2 converge en 2 pasos (`distilled_2step` + `DMAD Re-Noise`) y que los clips calmos se saltan la pasada 2 en 0 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinimaxH3_Temporal_Upscaler4x V2 (este) | Upscaler temporal de latentes 4x | 659 MB, 348 tensores | Bloques de 17 frames | cc-by-nc-4.0 | Hugging Face |
| minimax_h3_temporal_upscaler_4x_desmear_v1_bf16 | Upscaler temporal 4x (V1 legacy) | 658,6 MB, 334 tensores | Bloques de 17 frames | cc-by-nc-4.0 | Hugging Face |
| h3_temporal_v2_bf16 (George0667) | Upscaler temporal base | 658,6 MB, 326 tensores | Bloques de 17 frames | No disponible | Hugging Face |
| minimax_h3_latent_upscaler_3d_fp16 (LBH-123-AI) | Upscaler espacial 3D 2.0x-2.85x | No disponible | No disponible | No disponible | Hugging Face |

La V2 se diferencia de la V1 y de la base por el modulo `DeGhostTemporalBridge` (14 tensores adicionales, +0,4 MB), que reduce el ghosting residual en movimiento extremo y permite que la pasada 2 converja en 2 pasos. El upscaler espacial LBH 3D es complementario, no alternativo: se usa en la pasada 3 para subir resolucion espacial.

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion; esto afecta a cualquier pipeline de produccion comercial.
- Riesgo de artefactos residuales en movimiento extremo: la model card reconoce que la V1 dejaba ghosting ocasional en arcos de espada, giros y patadas ultrarrrapidos; la V2 lo mitiga pero no se documenta una eliminacion total.
- Dependencia de MiniMax H3: el modelo solo funciona con el VAE 3D y el DiT de MiniMax H3 y su nodo de ComfyUI; no es un upscaler generico de video.
- Requiere el nodo `Minimax-H3-Temporal-Latent-Upscaler` v2.0.0+ para aprovechar `has_deghost`; con versiones anteriores puede no detectarse la V2.
- Sin datos de benchmarks publicados: no hay mediciones objetivas de calidad (PSNR, SSIM, FVD) en la informacion disponible.
- El repo tiene 0 descargas y 50 likes en el momento de la consulta; es un modelo reciente (creado el 2026-12-08) con validacion comunitaria limitada.
- No se documentan sesgos, idiomas ni comportamiento multilingue porque el modelo no procesa texto.
- La pasada 3 de pulido espacial requiere un checkpoint adicional (`minimax_h3_latent_upscaler_3d_fp16.safetensors`) de otro repositorio, con su propia licencia no especificada aqui.

## Enlaces

- Hugging Face: https://huggingface.co/BobMcoy/MinimaxH3_Temporal_Upscaler4x
- Modelo base: https://huggingface.co/George0667/MiniMax_Temporal_Upscaler
- Nodo ComfyUI: https://github.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler
- Upscaler espacial LBH 3D: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
