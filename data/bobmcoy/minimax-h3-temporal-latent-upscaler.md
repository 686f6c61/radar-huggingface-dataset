# BobMcoy/Minimax-H3-Temporal-Latent-Upscaler

## Resumen

`BobMcoy/Minimax-H3-Temporal-Latent-Upscaler` es un repositorio de Hugging Face que actúa como punto de distribución de un pack de nodos para ComfyUI y de un checkpoint de reescalado temporal en espacio latente para el modelo de vídeo MiniMax H3. El autor, BobMcoy, publica aquí la documentación, los flujos de trabajo de ejemplo y los enlaces a los pesos, mientras que el checkpoint principal (`minimax_h3_temporal_upscaler_4x_desmear_v2_bf16.safetensors`) y el código fuente se alojan en repositorios separados.

El problema que aborda es concreto: el VAE 3D de MiniMax H3 comprime el vídeo 4x en el eje temporal, lo que provoca estelas fantasma ("smear" o "rope") en miembros rápidos, armas, volteretas y giros bruscos de cámara. La propuesta es corregirlo directamente en espacio latente, sin decodificar a píxeles, mediante un upscaler temporal nativo de 4x (`DeGhostTemporalBridge`) que detecta el movimiento rápido por bloques de 17 fotogramas y expande solo esos tramos, manteniendo sincronizado el audio estéreo de la primera pasada.

El repositorio en sí tiene un tamaño de 0,0 GB y no declara licencia, idiomas ni pipeline. Su relevancia es de nicho: se dirige a usuarios de ComfyUI que generan vídeo con MiniMax H3 y necesitan reducir artefactos de movimiento sin salir del espacio latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de reescalado temporal en espacio latente para el VAE 3D de MiniMax H3; el autor lo denomina `DeGhostTemporalBridge`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible (opera por bloques de 17 fotogramas; hasta 68K tokens en una sola pasada según el autor) |
| Tipos de cuantizacion | No disponible (el checkpoint publicado usa precisión bf16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) |
| Factor de reescalado temporal | 1x / 2x / 3x adaptativo y 4x nativo en una sola pasada |
| Factor de reescalado espacial | 2x (LBH 3D), hasta 1920x1088 a 2,85x |
| Integracion | Pack de nodos para ComfyUI (Core v0.48+, ComfyUI-GGUF, rgthree) |
| VRAM objetivo | 8 GB (con protección OOM automática) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint más allá de su función: es un módulo de reescalado temporal que opera sobre los latentes del VAE 3D de MiniMax H3. El flujo descrito por el autor consta de cinco etapas: puntuación del movimiento por bloque de 17 fotogramas directamente desde el latente de la primera pasada; expansión temporal de los bloques de alto movimiento mediante `DeGhostTemporalBridge` (3-5 segundos) con estirado del audio para preservar el lip-sync; recorte de la ventana de movimiento con `MiniMax H3 Crop Motion Window` y reparación en 2 pasos de una segunda pasada; pulido espacial opcional en una tercera pasada (`768p` / `1080p`); y decodificación final con `MiniMax H3 Temporal VAE Decode` usando un `hold_map` para recuperar los 24 fps originales.

El autor menciona que la versión 2 incorpora "multi-dilation de-ghosting", mejor preservación de regiones estáticas en 1x y menos deformación de caras y torsos que la versión 1 o el cascado 2x2. También describe una caché de difusión con guarda de parches espaciales 3x3 que omite los 50 bloques del DiT en RAM de CPU durante pasos intermedios seguros (9 de 12 NFE en beta 12, con un 24% de reducción de tiempo en la primera pasada). No hay datos sobre el dataset de entrenamiento, número de tokens, ni si se empleó RLHF o DPO.

## Capacidades

- Eliminación de artefactos de movimiento rápido (estelas, ghosting) en vídeo generado por MiniMax H3, directamente en espacio latente.
- Reescalado temporal adaptativo por bloques de 17 fotogramas: 1x en zonas calmas, 2x en movimiento moderado, 3x en acción rápida y 4x nativo en picos extremos.
- Reescalado espacial opcional 2x con LBH 3D (de 672x384 a 1344x768, o hasta 1920x1088 a 2,85x).
- Anclaje de keyframes I2V/FL2V a resolución completa en la tercera pasada, con re-codificación automática de `first_frame` y `last_frame`.
- Preservación del audio estéreo de la primera pasada y del lip-sync durante la expansión temporal.
- Dilatación sincronizada de latentes guía (`guide_latent`) y `hold_map_override` compartido entre ramas.
- Protección automática contra OOM en 8 GB de VRAM mediante MLP SwiGLU por chunks, atención dispersa y ventanas de contexto de 46K con solapamiento mínimo.
- Compatibilidad con flujos T2V, I2V, FL2V y Ref2V de MiniMax H3.
- No se describen capacidades de generación de texto, razonamiento, código, tool calling ni agentes: el artefacto es exclusivamente de procesado de vídeo.

## Casos de uso

- Post-procesado de vídeo generado con MiniMax H3: aplicar el upscaler temporal sobre clips ya generados para eliminar estelas en escenas de acción sin volver a decodificar a píxeles, lo que reduce el coste frente a un reescalado en espacio de imagen.
- Producción de anime 2D con golpes de espada y volteretas: el modo adaptativo 1x/2x/3x más el pulido espacial está pensado para este tipo de planos, donde las extremidades rápidas son el principal foco de artefactos.
- Vídeo live-action con parkour, giros y patadas: el autor incluye comparativas específicas de estos planos, donde el guard de parches espaciales 3x3 evita el ghosting en miembros y objetos en movimiento.
- Flujos I2V/FL2V con keyframes de alta resolución: el anclaje a resolución completa en la tercera pasada permite partir de una foto nítida y mantener la fidelidad facial y de texto (+3,9 a +4,5 dB de PSNR según el autor).
- Generación de vídeo en equipos con 8 GB de VRAM: los tres flujos incluidos están diseñados para una RTX 4060 de 8 GB, con protección OOM automática y tiempos declarados de 90-240 segundos para clips de 3 segundos a 768p.
- Integración en pipelines ComfyUI existentes: al ser un pack de nodos con dependencias acotadas (Core v0.48+, ComfyUI-GGUF, rgthree), se puede insertar en flujos T2V/Ref2V ya montados sin reescribir el grafo completo.
- Restauración de clips con audio: la expansión temporal estira el audio de la primera pasada sobre la nueva línea de tiempo, útil cuando el lip-sync no puede perderse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta métricas internas cualitativas y de tiempo, no comparativas estandarizadas:

| Metrica | Valor declarado por el autor |
|---|---|
| Tiempo flujo 01 (2 pasadas, 384p, 3s) | ~90-105 s en RTX 4060 8 GB |
| Tiempo flujo 02 (3 pasadas, 768p, 3s) | ~145-170 s en RTX 4060 8 GB |
| Tiempo flujo 03 (ultra calidad, 768p, 3s) | ~185-240 s en RTX 4060 8 GB |
| Reduccion de tiempo Pass-1 con cache de difusion | -24% (9/12 NFE en beta 12) |
| Mejora PSNR con anclaje de keyframes a resolucion completa | +3,9 a +4,5 dB |
| Mejora de fidelidad facial y de texto con reescalado espacial | +4 dB |
| Tokens maximos en una sola pasada | 68K (~226 fotogramas dilatados a 1344x768) |

## Requisitos de hardware

- VRAM estimada: el pack está diseñado para funcionar en 8 GB de VRAM con protección OOM automática; no se publica una cifra de VRAM mínima absoluta ni el consumo del checkpoint bf16 por separado.
- GPU recomendadas: el autor cita explícitamente una RTX 4060 de 8 GB como referencia de tiempos; no se mencionan A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, según la documentación, en tarjetas de 8 GB como la RTX 4060.
- Opciones de despliegue: ComfyUI (Core v0.48+), con dependencias opcionales ComfyUI-GGUF y rgthree; reescalado espacial opcional con RTX VSR.
- Latencia y throughput: 90-240 segundos para clips de 3 segundos a 768p según el flujo elegido, en RTX 4060 8 GB.
- Mecanismos de ahorro: MLP SwiGLU por chunks, atención dispersa, ventanas de contexto de 46K con solapamiento mínimo y decodificación `Sol-H3-VAE` por chunks cuando el clip excede el presupuesto de GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (upscalers temporales en espacio latente para vídeo) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El repositorio de Hugging Face no declara licencia: no se puede asumir uso comercial sin consultar al autor o al repositorio del checkpoint.
- El tamaño del repo es de 0,0 GB, por lo que los pesos reales no están en este repositorio sino en `BobMcoy/MinimaxH3_Temporal_Upscaler4x`; hay que descargarlos por separado.
- Dependencia fuerte de MiniMax H3 y de su VAE 3D: el upscaler no es un modelo genérico y no se describe su uso con otros modelos de vídeo.
- Requiere ComfyUI Core v0.48 o superior y, para los flujos de producción y ultra calidad, ComfyUI-GGUF y rgthree.
- Los tiempos declarados corresponden a una RTX 4060 de 8 GB; en otras GPU pueden variar y no se publican cifras para hardware de datacenter.
- Los datos de mejora de calidad (PSNR, fidelidad facial) son afirmaciones del autor sin metodología de benchmark publicada.
- Al operar en espacio latente, los errores del upscaler temporal pueden propagarse a la decodificación final; el autor recomienda el guard de parches espaciales 3x3, pero no se documentan tasas de fallo.
- No hay información sobre sesgos, idiomas ni evaluación cualitativa independiente.
- El proyecto se encuentra en versión 2.0 y el autor menciona explícitamente que la versión 1 tenía más problemas de deformación de caras y torsos, lo que sugiere un historial de inestabilidad en versiones anteriores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BobMcoy/Minimax-H3-Temporal-Latent-Upscaler
- Checkpoint V2 (upscaler temporal 4x): https://huggingface.co/BobMcoy/MinimaxH3_Temporal_Upscaler4x
- Código del pack de nodos (GitHub): https://github.com/HyRo34/Minimax-H3-Temporal-Latent-Upscaler
- Carpeta de demos del repositorio: `demos/README.md` (dentro del repo de Hugging Face)
- Carpeta de flujos de trabajo: `workflows/` (dentro del repo de Hugging Face)
