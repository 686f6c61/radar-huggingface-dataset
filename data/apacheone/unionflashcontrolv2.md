# ApacheOne/unionflashcontrolv2

## Resumen

UnionFlashControl v2 (`unionflashcontrolv2`) es un modelo de difusion de imagenes derivado de SD 1.5 LCM que incorpora control espacial 4-en-1 (Canny, Depth, Segmentation y NormalBAE) en un unico sidecar, junto con un decodificador DWD (Direct Wavelet Decoder) de 8 pasos que permite refinar de 512x512 hasta 4096x4096 sin pasos extra de UNet. Lo desarrolla ApacheOne y se publica bajo licencia CreativeML OpenRAIL-M. Su propuesta es reducir la huella de despliegue a ~492 MB (w4a4 tras el pipeline MACaQ) frente a los ~1,1 GB de una pila de tres piezas y los 635 MB de un Union FP8, manteniendo control preciso y decodificacion rapida en resoluciones 4K.

La arquitectura se apoya en `Lykon/dreamshaper-8-lcm` como modelo base, un UNet2DConditionModel estandar (SD1.5, crossover de 8 pasos LCM) y un sidecar hibrido ConvHint64 + TAESD con cuatro AutoAdapter congelados/ligeros. La generacion es tiled y con Hann-blending de eps, con un DWD de 8 pasos adaptado que decodifica sin un pase extra de UNet.

Es relevante para desarrolladores que buscan control denso multi-senal en modelos de imagen SD1.5 con requisitos de memoria muy reducidos y pipeline de alta resolucion. La ficha se basa en la model card y los resultados publicados por el autor en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DConditionModel (SD 1.5) + sidecar hibrido ConvHint64 + TAESD + 4 AutoAdapter + cabeza DWD de 8 pasos |
| Parametros totales | Parte UNet: 1,719.13 MB FP16 (loRA FFN r=64 mergeada, atencion y ResNets congelados); sidecar 13.36 MB FP16; cabecera DWD 11.45 MB BF16. Recuento de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es modelo de lenguaje) |
| Tipos de cuantizacion | w4a4 con pipeline MACaQ (post-cuantizacion); mxfp4 y `macaq` presentes en tags; FP16 y BF16 en los artefactos originales |
| Idiomas soportados | No disponible |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (repo diffusers); sidecar en `.pt`; cabecera DWD en `.pt` BF16; `macaq_calib_pack.pt` como calibracion |

## Arquitectura y entrenamiento

El modelo parte de `Lykon/dreamshaper-8-lcm` (SD 1.5 con distilacion LCM) y se forma como un stack de tres piezas: (1) UNet mergeado con un adaptador FFN LoRA de rango 64, dejando congelados atencion y ResNets; (2) un sidecar `option_b_v2_sidecar_fp16.pt` de 13.36 MB que combina un `ConvHint64` para Canny, un `TAESD` congelado para Depth, Seg y Normal, y cuatro `AutoAdapter`; (3) una cabecera DWD de 8 pasos adaptada (`sd15_dwd_optb_v2_8step_adapted.pt`, 11.45 MB BF16) que consume `h_up2 [640]`, `h_up3 [320]`, `lat [4]` y el embedding temporal `t=139`.

Segun el autor, la destilacion en tiempo de ejecucion se realiza con DeltaControl + AutoAdapter (referencias `arXiv:2610.22537`, NeurIPS 2026) y la decodificacion sin VAE con un decodificador de pixel DWD de 8 pasos (referencia `arXiv:2611.22287`). El refinado tiled de 512 a 4K usa dos pasos de cola (`t=259, 139`), mezcla Hann de eps y un bloqueo de color de baja frecuencia RGB. La cuantizacion post-entrenamiento con MACaQ lleva el stack a w4a4 con ~492 MB totales. No se detalla el corpus de entrenamiento, el numero de tokens ni la composicion del dataset.

## Capacidades

- Generacion de imagenes SD1.5 con scheduler LCM de 8 pasos (CFG 1.2 en las pruebas publicadas).
- Control espacial 4-en-1 en un mismo sidecar: Canny, Depth, Segmentation y NormalBAE, con adaptadores dedicados.
- Refinado tiled de 512 a 1K, 2K y 4K (4096x4096) con mezcla Hann y bloqueo de color de baja frecuencia.
- Decodificacion DWD sin pase extra de UNet (hasta 8,8x mas rapida que SD-VAE en 512 y 8,7x en 4K segun el autor).
- Cuantizacion w4a4 via MACaQ con reduccion de huella del stack (~492 MB).
- Compatibilidad con el pipeline `diffusers`.
- No es un modelo de texto, no tiene tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Flujos de edicion guiada por mapa de bordes: usar el `ConvHint64` (Canny) para mantener contornos exactos de un diseno y variar solo el contenido generativo, util en ilustracion y storyboards.
- Tratamiento de imagen a partir de profundidad: el `TAESD` congelado con adaptador de Depth permite conservar la geometria de una escena (p. ej., re-skining de un plano arquitectonico) sin reentrenar.
- Segmentacion semantica y normal maps como control combinado: mantiene etiquetas de segmentacion y orientaciones de superficie para composiciones de producto o entornos.
- Restauracion y superresolucion 512 -> 4K en produccion: el refinado tiled con DWD es adecuado para impresion o catalogos donde se necesita 4096x4096 con detalle consistente y sin re-pase UNet.
- Despliegue en GPU de gama media o servidores con memoria limitada: la version w4a4 (~492 MB) permite servir el modelo en tarjetas consumer o L4 sin pila de VAE SD.
- Generacion en lote con latencia controlada: 4K en ~33,6 s con DWD (~1,48 s de decodificacion) en NVIDIA L4 FP16 segun las tablas del autor.
- Integracion en pipelines `diffusers` para investigacion en control multi-senal y comparacion de adaptadores.

## Benchmarks y rendimiento

| Run / Decoder | Tiles x Steps | Refine (ms) | Decode (ms) | PSNR (DWD vs VAE) | Drift color (dMean/dStd) |
|---|---:|---:|---:|---:|---:|
| 512x512 OptBv2 All-4 + SD-VAE | 1 x 8 | 580 | 101,9 | ref | — |
| 512x512 OptBv2 All-4 + DWD adaptado | 1 x 8 | 580 | 11,52 | 33,21 dB | — |
| 1K VAE -> DWD, 2 pasos | 9 x 2 | 1.118 | 69,1 | — | 0,49 / 0,42 |
| 1K VAE -> DWD, 3 pasos | 9 x 3 | 1.697 | 71,1 | — | 0,48 / 0,83 |
| 2K VAE -> DWD, 3 pasos | 49 x 3 | 9.190 | 368,1 | — | 0,96 / 1,18 |
| 4K VAE -> Tiled SD-VAE | 225 x 2 (bs=4) | 23,83 s | 12.811,9 | ref | 1,41 / 1,63 |
| 4K VAE -> Zero-Pass DWD | 225 x 2 (bs=4) | 23,83 s | 1.475,5 | 41,44 dB | 1,42 / 1,54 |

Precision de control 4-en-1 (4 imagenes no vistas de `jxie/flickr8k`, LCM 8 pasos, CFG 1.2):

| Run | Canny F1 | Depth r | Seg mIoU | Seg pAcc | Normal grados |
|---|---:|---:|---:|---:|---:|
| Bare SD1.5 LCM | 0,264 | 0,566 | 0,173 | 0,324 | 31,3 |
| OptBv2 - Canny | 0,452 | (cortado) | (cortado) | (cortado) | (cortado) |

Los datos de la fila OptBv2 estan parcialmente truncados en la informacion proporcionada. Tiempos de 4K en NVIDIA L4 FP16: entre 32,9 y 33,7 s por ejemplo segun la galeria del autor.

## Requisitos de hardware

- VRAM estimada: la pila FP16 ocupa ~1,71 GB (UNet) + 13,36 MB (sidecar) + 11,45 MB (DWD); la version w4a4 con MACaQ baja a ~492 MB. Espacio para activaciones y buffers tiled no cuantificado en la informacion.
- GPU recomendadas segun las pruebas del autor: NVIDIA L4 en FP16 (referencia de latencia: 4K en 33,7 s, DWD en 1,48 s).
- Cabe en GPU consumer: si, con la version w4a4 (~492 MB) en tarjetas con >= 8 GB VRAM (estimacion basada en los tamaños, no confirmada por el autor); la pila FP16 completa cabe en GPUs con >= 4 GB.
- Despliegue: compatible con `diffusers`; la model card cita `infer_sd15_dwd_l4.py`, `sidecar_manifest.json` (especificacion de hook C++/SM120) y `upscale/upscale_recipe.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a diffusion en este contexto).
- Latencia y throughput: 4K ~33,6 s por imagen en L4 FP16; decodificacion DWD ~1,48 s frente a ~12,8 s de SD-VAE tiled.

## Comparativa con modelos similares

| Modelo | Parametros / Huella | Control | Resolucion | Licencia | Notas |
|---|---|---|---|---|---|
| UnionFlashControl v2 (este) | ~492 MB w4a4 / 1,74 GB FP16 | Canny + Depth + Seg + Normal en un sidecar | hasta 4096x4096 | creativeml-openrail-m | DWD de 8 pasos sin pase extra UNet |
| Lykon/dreamshaper-8-lcm | SD1.5 LCM (~860M UNet, ~2 GB FP16) | No (solo texto) | 512 base | creativeml-openrail-m | Sin control espacial ni refinado 4K |
| Union FP8 (citado por el autor) | 635 MB | Control unificado 4-en-1 | no disponible | no disponible | El sidecar de UnionFlashControl v2 es 47,5x mas pequeño |
| Pila 3-piezas previa del autor | 1.113,97 MB | 4-en-1 | 1K/2K/4K | no disponible | 2,26x mas grande que la actual w4a4 |

Otros modelos comparables de control (p. ej. ControlNet SD1.5 especificos) no aparecen en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- La licencia CreativeML OpenRAIL-M impone restricciones de uso derivadas de los terminos de la OpenRAIL; revisar antes de uso comercial y de redistribucion.
- Es un modelo de imagen: no soporta generacion de texto, razonamiento, codigo ni multi-turno.
- Los benchmarks de control solo cubren 4 imagenes de validacion no vistas; la generalizacion a dominios fuera de Flickr8k no esta cuantificada.
- Los datos de la fila OptBv2-Canny estan parcialmente truncados en la informacion disponible; el resto de metricas de control no son verificables.
- El refinado 4K depende de recetas propias (`upscale_recipe.json`) y de la mezcla Hann con bloqueo de color; el drift de color reportado (dMean/dStd hasta 1,42/1,54 en 4K) indica desviacion respecto a la generacion 512.
- La parte de codigo C++/SM120 y el manifest de hooks pueden no ser portables a otras GPUs o frameworks.
- Riesgo de sesgos tipicos de SD1.5 y de su base Dreamshaper: sesgos demograficos y estilisticos en la generacion.
- El modelo no tiene capacidades multilingues cuantificadas (prompts en ingles en los ejemplos).

## Enlaces

- Hugging Face: https://huggingface.co/ApacheOne/unionflashcontrolv2
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Referencias arXiv citadas: arXiv:2610.22537 (DeltaControl + AutoAdapter, NeurIPS 2026), arXiv:2611.22287 (DWD pixel decoder head)
- Dataset de validacion citado: jxie/flickr8k
- Archivos en el repo: `merged_unet_fp16/`, `option_b_v2_sidecar_fp16.pt`, `sd15_dwd_optb_v2_8step_adapted.pt`, `macaq_calib_pack.pt`, `sidecar_manifest.json`, `infer_sd15_dwd_l4.py`, `report_option_b_v2.json`, `upscale/upscale_recipe.json`, `reports/`, `showcase/`
