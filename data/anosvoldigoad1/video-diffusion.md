# AnosVoldigoad1/Video-Diffusion

## Resumen

Video Diffusion es un repositorio de modelos de superresolucion de video basados en difusion, publicados por el usuario AnosVoldigoad1 bajo el paraguas PAI Video Studio v1.4. Reune en un unico paquete pesos de varios upscalers de video "prompt-free" (sin prompt textual obligatorio): SeedVR2 en variantes 3B y 7B, FlashVSR 1.1, RelayVSR en escalas 2x y 4x, y STAR. El objetivo es permitir el reescalado de video de alta calidad en infraestructura propia, con cuantizaciones agresivas orientadas a GPUs de consumo.

La relevancia del paquete reside en la combinacion de formatos de cuantizacion: INT8-ConvRot, FP8 E4M3FN, W6A8 y W4A8, ademas de NVFP4 segun las etiquetas del repositorio. Los modelos SeedVR2 son transformers de difusion de un paso ("one-step") y FlashVSR 1.1 es tambien un transformer de difusion de video de un paso. El repositorio ocupa 89,5 GB y contiene todos los ficheros de pesos, VAE y proyectores necesarios.

No se dispone de datos sobre longitud de contexto, idiomas ni parametros exactos de la mayoria de los componentes; donde no hay informacion se indica explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de video (uno o varios pasos segun modelo); incluye VAE temporales y proyectores de entrada |
| Parametros totales | SeedVR2 3B (3.000 M) y SeedVR2 7B (7.000 M); FlashVSR 1.1, RelayVSR y STAR: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de video, no de texto) |
| Tipos de cuantizacion | FP16, FP8 E4M3FN, INT8-ConvRot, W6A8 (6 bits pesos / INT8 activaciones), W4A8 (4 bits pesos / INT8 activaciones), NVFP4 (mencionado en etiquetas) |
| Idiomas soportados | No disponible |
| Licencia | other (upstream-model-licenses) |
| Formato de pesos | Safetensors (mayoria) y PyTorch `.pt` (modelos STAR) |

## Arquitectura y entrenamiento

El repositorio agrupa varias familias de upscalers de video. SeedVR2 se ofrece como transformer de difusion de un paso con variantes de 3B y 7B parametros, y una variante "Sharp" del 7B orientada a maxima nitidez. FlashVSR 1.1 es un transformer de difusion de video de un paso de 5,29 GiB que requiere un proyector de entrada de baja calidad (`LQ_proj_in.safetensors`) y una incrustacion de prompt precalculada (`Prompt.safetensors`), junto con dos decodificadores VAE (TCDecoder y Wan2.1 VAE). RelayVSR ofrece escalas 2x y 4x con backbone de difusion cuantizado en INT8-ConvRot y VAEs "flash" emparejados. STAR emplea dos checkpoints de I2VGen-XL en formato PyTorch (`heavy_deg.pt` y `light_deg.pt`), de 7,60 GiB cada uno, para degradaciones severas o leves.

La cuantizacion es el elemento tecnico diferencial. INT8-ConvRot se usa para los modelos SeedVR2 y RelayVSR; FP8 E4M3FN aparece en el SeedVR2 3B para GPUs de 16 GB de VRAM; W6A8 y W4A8 (cuantizacion agrupada, "Comfy-Kitchen grouped") reducen el RelayVSR 4x a 3,95 GiB y 2,81 GiB respectivamente. La model card cita aproximadamente 47 dB de fidelidad para el W6A8. No se especifican datos sobre el numero de tokens, composicion del dataset ni entrenamiento con RLHF/DPO.

## Capacidades

- Superresolucion de video prompt-free (sin prompt textual), en escalas 2x y 4x segun el modelo.
- One-step diffusion para SeedVR2 y FlashVSR 1.1, orientado a baja latencia.
- Variantes para severa y leve degradacion en el caso de STAR (I2VGen-XL), pensadas para material de archivo y cine limpio respectivamente.
- Cuantizaciones especificas por GPU: INT8-ConvRot para RTX 40/50, FP8 para 16 GB, W6A8 y W4A8 para 12-16 GB.
- Ejecucion totalmente self-hosted segun la documentacion del repositorio (requiere descarga manual de ficheros).
- No se han documentado capacidades de tool calling, agentes ni multilingues; son modelos de vision/video, no de texto.

## Casos de uso

- Restauracion de archivos audiovisuales: usar STAR `heavy_deg.pt` para material severamente degradado y `light_deg.pt` para material con leve desenfoque, aprovechando que I2VGen-XL esta ajustado para cada tipo de degradacion.
- Upscaling de video en pipelines de postproduccion: SeedVR2 7B con INT8-ConvRot ejecuta one-step de difusion, lo que reduce el coste por frame respecto a metodos iterativos.
- Mejora de video generado a baja resolucion: FlashVSR 1.1 con su proyector LQ, VAE Wan2.1 y prompt precalculado, pensado para contenido generado (flash content) con baja latencia.
- Despliegue en estaciones de trabajo con RTX 40/50: RelayVSR 2x/4x INT8-ConvRot o W6A8, dimensionados para 12-16 GB de VRAM.
- Procesado batch de archivos historicos en servidores con GPU de 16 GB: SeedVR2 3B FP8 E4M3FN o W4A8 de RelayVSR reducen el peso a 3,16 GiB y 2,81 GiB respectivamente, permitiendo tandas largas por GPU.
- Escalado de video corto a 2x en tarjetas economicas: RelayVSR 2x con `relayvsr_flash_vae_x2_fp32.safetensors` emparejado, adecuado para 12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita un dato de fidelidad del RelayVSR 4x W6A8 de aproximadamente 47 dB, sin especificar la metrica exacta (PSNR u otra) ni el conjunto de evaluacion.

## Requisitos de hardware

- VRAM segun modelo (segun tamanos de pesos): SeedVR2 7B INT8-ConvRot = 7,76 GiB, descrita como 16 GB VRAM; SeedVR2 3B INT8-ConvRot = 3,22 GiB; SeedVR2 3B FP8 = 3,16 GiB; FlashVSR 1.1 = 5,29 GiB (mas proyectores y VAE); RelayVSR INT8 = 4,81 GiB; RelayVSR W6A8 = 3,95 GiB; RelayVSR W4A8 = 2,81 GiB; STAR 7,60 GiB por checkpoint.
- GPUs objetivo explicitas en la documentacion: RTX 40/50 (para INT8-ConvRot), tarjetas de 16 GB (para SeedVR2 7B y 3B FP8), 12-16 GB (para W6A8).
- Cabe en GPU de consumo: si, en RTX 40/50 y gamas de 12-16 GB segun cuantizacion.
- Opciones de despliegue: no se especifican nombres de servidores (vLLM, TGI, Ollama no aplican a difusion de video); la model card alude a recetas en `bundle.json` y a un entorno "self-hosted". La cuantizacion W6A8/W4A8 se etiqueta como "Comfy-Kitchen grouped", lo que apunta a un flujo tipo ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizaciones | Formato | Licencia |
|---|---|---|---|---|
| Video Diffusion (este repo) | 3B y 7B (SeedVR2); otros no disponibles | FP16, FP8, INT8-ConvRot, W6A8, W4A8 | Safetensors, PyTorch `.pt` | other (upstream-model-licenses) |
| SeedVR2 original | 3B y 7B | FP16 | Safetensors | Licencia upstream (anidada en este repo) |
| FlashVSR 1.1 | No disponible | FP16 | Safetensors | Licencia upstream |
| RelayVSR | No disponible | FP16, INT8-ConvRot, W6A8, W4A8 | Safetensors | Licencia upstream |

No se dispone de datos numericos de rendimiento ni de comparativas publicadas en la informacion proporcionada; la comparativa se limita a dimensiones de parametros y formatos.

## Limitaciones y advertencias

- El paquete es una recopilacion de modelos upstream con licencias de terceros: la licencia "other" implica que el uso comercial depende de cada componente (SeedVR2, FlashVSR, RelayVSR, STAR/I2VGen-XL); debe revisarse cada licencia upstream antes de desplegar en produccion.
- No hay benchmarks publicados ni verificacion externa de fidelidad, salvo la cifra de ~47 dB citada por el autor para el RelayVSR 4x W6A8, que no especifica metrica ni dataset.
- El repositorio (89,5 GB) tiene 0 descargas y 0 likes, por lo que no existe validacion de la comunidad.
- No se documentan sesgos, idiomas, contexto ni comportamiento en produccion; estos modelos son de vision, no de lenguaje.
- Las cuantizaciones agresivas (W4A8, INT8-ConvRot) pueden introducir artefactos y perdida de detalle fino en escenas con movimiento rapido, aunque no se aportan datos cuantitativos de esta degradacion.
- Requiere descarga y ensamblado manual de los ficheros y seguir las recetas de `bundle.json`; no hay live demo ni pipeline integrado en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnosVoldigoad1/Video-Diffusion
- Recetas de bundle: https://huggingface.co/AnosVoldigoad1/Video-Diffusion/resolve/main/bundle.json
- Ficheros individuales (FlashVSR, RelayVSR, SeedVR2, STAR): enlaces directos listados en la model card del mismo repositorio.
