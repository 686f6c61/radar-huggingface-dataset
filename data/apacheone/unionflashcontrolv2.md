# ApacheOne/unionflashcontrolv2

## Resumen

UnionFlashControl v2 (`unionflashcontrolv2`) es un paquete de controlabilidad 4-en-1 para Stable Diffusion 1.5 en modo LCM, publicado por el usuario ApacheOne. No es un modelo de lenguaje, sino un bundle de difusion compuesto por tres piezas: un UNet fusionado (`UNet2DConditionModel` estandar con LoRA de FFN `r=64` ya integrada), un sidecar de control de 13,36 MB que combina `ConvHint64` (Canny) con un TAESD congelado y cuatro `AutoAdapter`, y una cabeza decodificadora de pixeles sin VAE (`SD15L4DWDHeadFinal`) de 11,45 MB. El objetivo es sustituir la rama paralela de ControlNet Union (635 MB) mas el SD-VAE (335 MB) por un runtime de tres piezas de ~492 MB tras cuantizacion MACaQ W4A4.

La propuesta tecnica se apoya en dos articulos citados en la model card (`arXiv:2610.22537`, NeurIPS 2026, sobre DeltaControl y AutoAdapter, y `arXiv:2611.22287`, sobre el decodificador DWD No-VAE). El modelo base es `Lykon/dreamshaper-8-lcm`, afinado durante 3.000 pasos sobre 2.500 imagenes de `jxie/flickr8k` con destilacion desde los profesores ControlNet v1.1 (canny, depth, seg, normalbae) y un blend por separacion de frecuencias `STAGE_ALPHA_13`.

Es relevante porque reduce el coste de memoria de un stack controlable SD1.5 a menos de la mitad (2,26x mas pequeno que el stack de tres piezas de 1.113,97 MB) y porque el decodificador sin VAE es 8,8x mas rapido que el SD-VAE en una L4 en modo eager (11,52 ms frente a 101,9 ms). El repo ocupa 2,0 GB e incluye calibracion, manifiesto de hooks, metricas y tableros de comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet2DConditionModel de SD1.5 (diffusion) + sidecar de control con ConvHint64, TAESD congelado y 4 AutoAdapter + cabeza decodificadora DWD sin VAE |
| Parametros totales | no disponible (no se declara el recuento; el UNet en FP16 pesa 1.719,13 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; no hay ventana de tokens) |
| Tipos de cuantizacion | MACaQ W4A4 sobre el UNet fusionado (calibracion incluida en `macaq_calib_pack.pt`); pesos base en FP16 y BF16 |
| Idiomas soportados | no disponibles (modelo texto-a-imagen; el prompt se procesa con el codificador de texto de SD1.5) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (UNet en `merged_unet_fp16/`), PyTorch `.pt` (sidecar, cabeza DWD y pack de calibracion), JSON (manifiesto y metricas) |

## Arquitectura y entrenamiento

El backbone es `Lykon/dreamshaper-8-lcm` en FP16, con un LoRA de FFN de rango `r=64` en FP32 como maestro que se fusiona de forma limpia en el UNet, mientras que las capas de atencion y los ResNets permanecen congelados. La paridad tras la fusion se mide con `max|diff| = 0,005981`. El sidecar de control tiene 13,36 MB en FP16 e integra `ConvHint64` para Canny, un TAESD congelado con factor `×0,18215` para Depth, Seg y Normal, y cuatro `AutoAdapter` enrutados por softmax. Los hooks se aplican en `conv_in.out`, `down_blocks.1.in`, `down_blocks.2.in` y `mid_block.in`, con `whiten_sig_min = 1e-4`, `rms_cap = 1.5` y `gate_bias_init = -2.5`; los adaptadores se omiten en la rama incondicional de CFG y los mapas de condicion se codifican una vez por frame fuera del bucle de 8 pasos.

El entrenamiento usa 2.500 imagenes de train y 4 de validacion no vistas de `jxie/flickr8k`, 3.000 pasos, batch size 4, learning rate `1,5e-4` con decaimiento coseno, `5×` de LR en el enrutador y ponderacion de los ultimos 8 pasos `[1, 1, 1, 1, 1.25, 1.25, 1.5, 1.5]`. Los profesores de destilacion son ControlNet v1.1 (canny, depth, seg, normalbae), un blend exacto por separacion de frecuencias `STAGE_ALPHA_13` y un UNet base congelado como ancla en las mascaras de CFG descartadas. La cabeza DWD se re-adapta sobre 256 pares reales del ultimo paso de 8 pasos en los 6 modos, durante 400 pasos, con perdida L1 mas gradiente de borde por diferencias finitas.

## Capacidades

- Generacion de imagenes texto-a-imagen con SD1.5 en modo LCM a 8 pasos y CFG 1,2.
- Control condicionado en cuatro modalidades: Canny (borde), Depth (profundidad), Seg (segmentacion ADE20K) y NormalBAE (normales).
- Modo combinado "All-4 FreqSplit" que mezcla las cuatro condiciones mediante separacion de frecuencias.
- Control incondicional desactivable (`cond_mask=0`) para generacion libre sin rama de control.
- Decodificacion de pixeles sin VAE mediante la cabeza DWD, con re-adaptacion especifica para los taps del UNet fusionado (`h_up2`, `h_up3`, `z0`, `emb`).
- Upscaling por mosaicos estilo LoopHR (9 tiles a 1024x1024) con la cabeza DWD.
- Compatibilidad con el ecosistema `diffusers` y con el pipeline de SD1.5.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio o video.

## Casos de uso

- Generacion controlada por boceto en produccion: con Canny F1 de 0,452 en 8 pasos, el sidecar permite convertir un contorno en imagen final sin cargar una rama ControlNet Union de 635 MB, lo que reduce el footprint de memoria en servidores con varias instancias concurrentes.
- Reconstruccion de profundidad para composicion de escenas: el modo Depth alcanza correlacion r de 0,973, adecuado para generar fondos o variaciones de una escena manteniendo la geometria de la imagen de referencia.
- Segmentacion semantica condicionada para edicion por regiones: con mIoU de 0,369 y pAcc de 0,545 en ADE20K, se puede fijar la distribucion de clases (cielo, edificio, vegetacion) y regenerar el interior de cada region.
- Transferencia de normales para acabado de superficies: el modo NormalBAE obtiene 20,1 grados de error medio, util para generar variantes de iluminacion o materiales sobre una misma geometria.
- Pipeline combinado multi-condicion: el modo All-4 FreqSplit logra Depth r de 0,983, Seg mIoU de 0,444 y pAcc de 0,716, pensado para flujos donde se dispone simultaneamente de mapa de profundidad, segmentacion, normales y bordes.
- Decodificacion de baja latencia en inferencia interactiva: la cabeza DWD tarda 11,52 ms frente a 101,9 ms del SD-VAE en una L4 eager (8,8x mas rapida), con 33,21 dB de PSNR tras la adaptacion, lo que la hace apta para previsualizacion en tiempo real.
- Upscaling por mosaicos a 1024x1024: el pipeline LoopHR-style con 9 tiles y decodificador DWD obtiene 30,66 dB, frente a 832,3 ms del SD-VAE por mosaicos en L4 eager, para ampliacion de imagenes en lotes.
- Despliegue en hardware con VRAM limitada: tras cuantizacion MACaQ W4A4 el runtime completo baja a ~492 MB, lo que permite ejecutar el stack controlable en GPUs de consumo donde un ControlNet Union completo no cabe junto al UNet.

## Benchmarks y rendimiento

Evaluacion sobre 4 imagenes de validacion no vistas de `jxie/flickr8k`, 8 pasos LCM, CFG 1,2:

| Run | Canny F1 ↑ | Depth r ↑ | Seg mIoU ↑ | Seg pAcc ↑ | Normal ° ↓ |
|---|---|---|---|---|---|
| Bare SD1.5 LCM (`A1_base_cfg1.2`) | 0,264 | 0,566 | 0,173 | 0,324 | 31,3 |
| OptBv2 — Canny | 0,452 | 0,926 | 0,307 | 0,555 | 22,6 |
| OptBv2 — Depth | 0,205 | 0,973 | 0,354 | 0,545 | 22,2 |
| OptBv2 — Seg (ADE20K) | 0,273 | 0,869 | 0,369 | 0,545 | 27,3 |
| OptBv2 — NormalBAE | 0,125 | 0,858 | 0,245 | 0,500 | 20,1 |
| OptBv2 — All-4 FreqSplit | 0,385 | 0,983 | 0,444 | 0,716 | 18,7 |
| OptBv2 — Canny Mirrored (anti-leak) | 0,424 | 0,776 | 0,252 | 0,499 | 21,3 |
| OptBv2 — Depth Mirrored (anti-leak) | 0,196 | 0,940 | 0,208 | 0,436 | 32,1 |
| OptBv2 — Uncond (`cond_mask=0`) | 0,274 | 0,589 | 0,198 | 0,382 | 32,6 |

Metricas adicionales declaradas:

| Metrica | Valor |
|---|---|
| Paridad post-fusion (`max|diff|`) | 0,005981 |
| DWD Head 512x512, L4 eager, zero-shot | 22,21 dB |
| DWD Head 512x512, L4 eager, tras 400 pasos | 33,21 dB (+11,00 dB) |
| Latencia DWD Head vs SD-VAE (L4 eager) | 11,52 ms vs 101,9 ms (8,8x) |
| LoopHR tiled 1024x1024 DWD (9 tiles) | 30,66 dB |
| LoopHR tiled 1024x1024 SD-VAE (L4 eager) | 832,3 ms |
| Tamano runtime post-MACaQ W4A4 | ~491,95 MB (2,26x menor que 1.113,97 MB) |
| Tamano sidecar vs Union FP8 | 47,5x menor (13,36 MB vs 635 MB) |
| L1 incondicional vs `A1_base` | 0,1412 |

## Requisitos de hardware

- VRAM estimada: el UNet FP16 ocupa 1.719,13 MB y el repo completo 2,0 GB; tras MACaQ W4A4 el UNet baja a ~467 MB y el runtime total a ~491,95 MB, por lo que la inferencia cuantizada cabe en GPUs de consumo de 8 GB junto con el codificador de texto y los buffers de activacion.
- GPUs de referencia medidas: NVIDIA L4 en modo eager para las latencias del decodificador DWD (11,52 ms) y del SD-VAE (101,9 ms).
- GPU recomendadas: no se especifican modelos concretos; por tamano, el bundle FP16 cabe en tarjetas de 8-12 GB y la version W4A4 en tarjetas de 6-8 GB.
- Cabe en GPU de consumo: si, en configuracion cuantizada W4A4; en FP16 el UNet de 1,7 GB mas el resto del stack requiere al menos 8 GB.
- Opciones de despliegue: `diffusers` (libreria declarada), pipeline de SD1.5 con hooks del sidecar segun `sidecar_manifest.json`; el manifiesto incluye tabla de enrutamiento softmax pensada para portar a C++/SM120. No se declaran soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: 11,52 ms por decodificacion DWD a 512x512 en L4 eager; 832,3 ms para el tiled SD-VAE a 1024x1024 en la misma GPU. No se publica throughput de generacion completa en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UnionFlashControl v2 | SD1.5 LCM + sidecar de control + DWD No-VAE | ~491,95 MB post-W4A4 (UNet FP16 1.719,13 MB) | 512x512 nativo, hasta 1024x1024 por tiles | Canny F1 0,452; Depth r 0,973; Seg mIoU 0,369; DWD 33,21 dB | creativeml-openrail-m | Hugging Face, 0 descargas, 0 likes |
| ControlNet Union (SD1.5) | Rama ControlNet paralela | 635 MB FP8 | SD1.5 estandar | no disponible en la informacion | no disponible | ecosistema diffusers |
| SD-VAE (SD1.5) | Decodificador VAE | 335 MB | SD1.5 estandar | 101,9 ms en L4 eager; 832,3 ms tiled 1024x1024 | no disponible | ecosistema diffusers |
| Bare SD1.5 LCM (`A1_base_cfg1.2`) | SD1.5 LCM sin control | no disponible | SD1.5 estandar | Canny F1 0,264; Depth r 0,566; Seg mIoU 0,173 | no disponible | referencia interna del autor |

## Limitaciones y advertencias

- El bundle es previo a la cuantizacion: los pesos estan en FP16 y la cuantizacion MACaQ W4A4 debe ejecutarse con `macaq_calib_pack.pt`; si el PSNR cae en los taps W4A4, hay que repetir una pasada breve de re-adaptacion de la cabeza DWD.
- El entrenamiento es corto (3.000 pasos sobre 2.500 imagenes) y la validacion se hace sobre solo 4 imagenes no vistas, por lo que las metricas tienen alta varianza y no garantizan generalizacion.
- La textura fina en modo Canny (F1 = 0,452) mejora con entrenamiento mas largo segun el autor (10k-15k pasos sobre datasets mayores); en el estado actual puede quedarse corta en detalles finos.
- El modo NormalBAE presenta el Canny F1 mas bajo de la tabla (0,125), lo que indica deriva hacia otras metricas cuando se condiciona por normales.
- El modo incondicional (`cond_mask=0`) se aleja del UNet base con L1 = 0,1412, por lo que la generacion libre no es identica a la del modelo original.
- Licencia `creativeml-openrail-m`: incluye restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos antes de desplegar en produccion.
- No se declaran idiomas soportados ni pipeline en la ficha de Hugging Face; el prompt depende del codificador de texto de SD1.5 y su cobertura linguistica no esta documentada aqui.
- El repo tiene 0 descargas y 0 likes, sin validacion externa de la comunidad; las cifras proceden unicamente del autor.
- Riesgo de alucinacion visual y sesgos propios de SD1.5 y de `DreamShaper-8-LCM` no evaluados en la model card.
- Los articulos citados (`arXiv:2610.22537`, `arXiv:2611.22287`) no se han verificado de forma independiente en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/ApacheOne/unionflashcontrolv2
- Modelo base: https://huggingface.co/Lykon/dreamshaper-8-lcm
- Dataset de entrenamiento: https://huggingface.co/datasets/jxie/flickr8k
- Articulo DeltaControl + AutoAdapter: https://arxiv.org/abs/2610.22537
- Articulo DWD No-VAE: https://arxiv.org/abs/2611.22287
