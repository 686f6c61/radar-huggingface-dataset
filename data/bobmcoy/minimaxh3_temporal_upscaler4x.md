# BobMcoy/MinimaxH3_Temporal_Upscaler4x

## Resumen

MinimaxH3_Temporal_Upscaler4x es un ajuste fino (fine-tune) de un upscaler temporal latente para el modelo de generacion de video MiniMax H3. Lo publica el usuario BobMcoy sobre el trabajo previo de George0667 (upscaler temporal v2) y LBH-123-AI (upscaler latente 3D base de MiniMax H3). Su funcion concreta es eliminar el emborronamiento y el efecto de estela (smearing y roping) que introduce la compresion temporal 4x del VAE de MiniMax H3, actuando directamente en el espacio latente en una sola pasada nativa 4x.

El modelo no genera video desde cero ni procesa texto: es un componente de post-proceso para pipelines de video-to-video en ComfyUI. Recibe latentes temporales de MiniMax H3 y los reconstruye con una resolucion temporal 4x mas limpia, evitando la cascada 2x -> 2x del modelo stock v2 que acumulaba desenfoque y fundia siluetas en movimientos rapidos.

Es relevante para quien trabaje con MiniMax H3 en produccion de video: ofrece recuperacion de fotogramas alineada exactamente con la rejilla temporal 17k + 5 del modelo base, soporte de dilataciones temporales 1x, 2x, 3x y 4x, y un modo adaptativo que detecta movimiento para elegir el factor de upscaling. El repositorio ocupa 0,7 GB y los pesos estan en BF16 (659 MB, 334 tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Upscaler temporal latente para el VAE 3D de MiniMax H3 (no disponible el detalle de capas) |
| Parametros totales | no disponible (334 tensores, 659 MB en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/video, no de texto) |
| Tipos de cuantizacion | BF16 (unico formato publicado) |
| Idiomas soportados | no aplica (modelo de video) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Metadatos safetensors | `native_4x="1"`, `max_t_embed="3.0"` |
| SHA-256 | `82f1300bb549811d0ac5092d69d3e3de5ba2866c18ff43b2c63340d58b2b47fb` |
| Dilataciones temporales | 1x (identidad y 1.5x espacial), 2x, 3x, 4x nativo en una pasada |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un upscaler latente temporal que opera sobre el espacio latente del VAE 3D de MiniMax H3, no sobre pixeles. La innovacion principal frente al v2 stock es el upscaling temporal 4x nativo en una sola pasada, que sustituye la cascada 2x -> 2x y elimina el desenfoque compuesto y la fusion de siluetas en movimientos rapidos. Incorpora una alineacion exacta del reloj de fotogramas para 2x, 3x y 4x que respeta la rejilla temporal 17k + 5 de MiniMax H3 y recupera fotogramas en tiempo real sin deriva de fase en 3x.

El fine-tune se entreno de forma equilibrada en multiples dominios: secuencias de fotograma completo de 24x40 y secuencias de longitud variable, cubriendo artes marciales de accion real, movimiento rapido, paneos globales de camara, CGI 3D, fluidos y clima, y anime 2D. Tambien se trabajo la estabilidad del manifold en la Pass-2: mantiene nitidos los canales 0..15 y fuertemente anclados los canales 16..23, de modo que la segunda pasada evita estelas de fondo y reproduce el deroping a resolucion nativa 1:1. Conserva la identidad 1x y la compatibilidad con `1x spatial_scale=1.5`. No se detalla el numero de tokens, la composicion exacta del dataset ni si se uso RLHF o DPO.

## Capacidades

- Upscaling temporal latente 4x nativo en una sola pasada sobre latentes de MiniMax H3, sin cascada 2x -> 2x.
- Eliminacion de smearing y roping en movimiento rapido causados por la compresion temporal 4x del VAE.
- Alineacion exacta de reloj de fotogramas para 2x, 3x y 4x sobre la rejilla 17k + 5.
- Modo adaptativo `auto_adaptive_4x` que alterna entre 1x, 2x, 3x y 4x segun el movimiento detectado.
- Modos forzados `full_4x` y `auto_4x` para paneos globales donde la deteccion adaptativa se queda en 2x.
- Preservacion de regiones 1x sin tocar y compatibilidad con escalado espacial 1.5x.
- Estabilidad de Pass-2 con BlockSparseAttention configurable (min_tokens, tau, start/end percent, dense_blocks, sink_conditioning).
- Integracion con ComfyUI mediante un node pack complementario y flujos de trabajo predefinidos.
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un componente de video.

## Casos de uso

- Post-proceso de video generado con MiniMax H3: insertar el upscaler como Pass-2 tras la generacion para recuperar detalle temporal en movimientos rapidos sin las estelas del VAE 4x.
- Anime 2D con cortes de espada o acciones rapidas: el modelo se entreno especificamente con anime 2D de movimiento rapido, por lo que reduce el smearing en contornos y lineas de velocidad.
- Accion real con artes marciales: secuencias de patadas giratorias o desenvaines rapidos se benefician del 4x nativo y de la alineacion de fotogramas, evitando la fusion de siluetas.
- Paneos globales de camara: con `motion_mode = full_4x` o `auto_4x` se evita que la deteccion adaptativa se quede en 2x y deje el fondo con menor resolucion temporal.
- Escenas CGI 3D con rotaciones metalicas rapidas: ajustando `inject` en el rango 0.30-0.42 se evita el ghosting de color que aparece con valores bajos (<= 0.17).
- Produccion de video con requisitos estrictos de fidelidad de trayectoria: limitando `inject` por debajo de 0.55 se mantiene la fidelidad de la Pass-1.
- Fluidos y clima en movimiento: el entrenamiento multi-dominio incluye fluidos y clima, util para planos de agua, humo o lluvia con movimiento continuo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparativas visuales de ejemplo (anime slash, close-up draw, live-action spinning kick) sin metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan 659 MB en BF16, pero el consumo real depende del VAE de MiniMax H3, la resolucion y el numero de fotogramas procesados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un componente de un pipeline de video MiniMax H3, las necesidades vendran dominadas por el modelo base y el VAE.
- Cabe en GPU consumer: no confirmado; el tamano de pesos es reducido (659 MB), pero el pipeline completo de MiniMax H3 condiciona el requisito real.
- Opciones de despliegue: ComfyUI con el node pack complementario (referenciado como `[GITHUB_NODES_REPO_LINK_HERE]` en la model card, enlace no publicado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La configuracion recomendada usa `total_steps = 12` con `inject = 0.30-0.42` (por defecto 0.42, equivalente a 5 pasos) y sampler `res_multistep` con scheduler `beta`.

## Comparativa con modelos similares

| Modelo | Tipo | Factor temporal | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BobMcoy/MinimaxH3_Temporal_Upscaler4x | Fine-tune de upscaler temporal latente | 1x/2x/3x/4x nativo | safetensors BF16 | no disponible | Hugging Face, 0 descargas |
| George0667/MiniMax_Temporal_Upscaler (v2) | Upscaler temporal latente base | 2x (cascada 2x -> 2x para 4x) | no disponible | no disponible | Hugging Face |
| LBH-123-AI/Minimax_h3_latent_Upscaler | Upscaler latente 3D base de MiniMax H3 | no disponible | no disponible | no disponible | Hugging Face |

La diferencia principal frente al v2 de George0667 es el 4x nativo en una pasada (sin cascada) y la alineacion exacta de reloj de fotogramas. Frente al upscaler latente base de LBH-123-AI, este modelo anade el ajuste especifico de de-smearing y el entrenamiento multi-dominio. No se dispone de datos de rendimiento cuantitativos para comparar numericamente.

## Limitaciones y advertencias

- Evitar `inject <= 0.17` en escenas 3D metalicas con rotacion rapida: con 2 pasos queda un leve ghosting de color que se corrige a partir de `inject = 0.30`.
- Evitar `inject >= 0.55` cuando se necesita fidelidad estricta de la trayectoria de la Pass-1.
- En paneos globales de camara a fotograma completo donde la deteccion adaptativa se queda en 2x, hay que forzar `motion_mode` a `full_4x` o `auto_4x`.
- La licencia no esta declarada en la informacion disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Es un componente dependiente de MiniMax H3 y de su VAE 3D; no funciona de forma autonoma ni como modelo de generacion.
- El enlace al node pack de ComfyUI aparece como marcador de posicion (`[GITHUB_NODES_REPO_LINK_HERE]`) en la model card, por lo que la ruta de instalacion no esta publicada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni reportes independientes de calidad.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluacion de idiomas (no aplica al ser un modelo de video).

## Enlaces

- Hugging Face: https://huggingface.co/BobMcoy/MinimaxH3_Temporal_Upscaler4x
- Modelo base temporal v2 (George0667): https://huggingface.co/George0667/MiniMax_Temporal_Upscaler
- Modelo base latente 3D (LBH-123-AI): https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
- Node pack de ComfyUI: no disponible (la model card contiene un marcador de posicion sin enlace real)
- Paper, blog o demo oficial: no disponible
