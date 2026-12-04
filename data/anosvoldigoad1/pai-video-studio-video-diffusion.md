# AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion

## Resumen

PAI-Video-Studio-Video-Diffusion es un repositorio agregado que empaqueta varios modelos de superresolucion de video basados en difusion, listos para autoalojamiento y sin necesidad de prompt. Lo publica el usuario AnosVoldigoad1 bajo el paraguas de un proyecto denominado P.AI AI Video Studio, y su funcion es reunir en un unico bundle pesos cuantizados de cuatro familias distintas de upscalers: SeedVR2 (3B, 7B y 7B-Sharp), FlashVSR 1.1, RelayVSR (2x y 4x) y STAR (I2VGen-XL).

El repositorio no contiene un modelo unico entrenado desde cero, sino una coleccion de artefactos en formato safetensors (y PyTorch en el caso de STAR) con distintas estrategias de cuantizacion: INT8-ConvRot, FP8 E4M3FN, NVFP4 y variantes W6A8/W4A8 segun las etiquetas. El tamano total del repo es de 89,5 GB, aunque cada componente individual pesa entre unos pocos MB (VAEs y proyectores) y 7,76 GiB (los backbones SeedVR2 de 7B).

Su relevancia actual radica en que permite desplegar pipelines de restauracion y escalado de video de un solo paso en GPUs de consumo, con requisitos declarados de 16 GB de VRAM para el modelo insignia SeedVR2 7B en INT8. La informacion publica no detalla arquitecturas internas mas alla de las referencias a transformers de difusion de video, ni ofrece datos de entrenamiento, benchmarks o idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers de difusion de video de un solo paso (SeedVR2, FlashVSR, RelayVSR) e I2VGen-XL (STAR); no se detalla la topologia interna |
| Parametros totales | 3B y 7B en SeedVR2; no disponible para FlashVSR, RelayVSR y STAR |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible (modelos de vision/video, no de texto) |
| Tipos de cuantizacion | INT8-ConvRot, FP8 E4M3FN, NVFP4, W6A8, W4A8 (segun etiquetas); FP16 en VAE |
| Idiomas soportados | no disponible (el modelo no procesa texto; el prompt de FlashVSR es una embedding precalculada) |
| Licencia | other (license_name: upstream-model-licenses) |
| Formato de pesos | safetensors (mayoria) y PyTorch .pt (STAR) |

## Arquitectura y entrenamiento

El repositorio agrupa varios backbones de difusion para superresolucion de video. SeedVR2 se distribuye en variantes de 3B y 7B parametros, con una version "Sharp" orientada a maxima nitidez de detalle fino, y se describe como un upscaler de difusion de un solo paso con escala 4x. FlashVSR 1.1 se presenta como un transformer de difusion de video de un solo paso de 5,29 GiB, acompanado de un proyector de entrada de baja calidad (LQ_proj_in), una embedding de prompt precalculada, un decoder rapido Tiny-Conditional y el VAE temporal de Wan2.1. RelayVSR ofrece variantes 2x y 4x con backbones cuantizados en INT8-ConvRot y VAEs "Flash VAE" en FP32. STAR emplea dos checkpoints I2VGen-XL de 7,60 GiB cada uno, uno para degradaciones severas y otro para degradaciones leves.

No se proporcionan datos sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en modelos de vision). Las innovaciones tecnicas destacables que si aparecen en la model card son las cuantizaciones INT8-ConvRot (orientada a GPUs RTX 40/50), FP8 E4M3FN para reducir huella de VRAM, y la inclusion de VAEs rapidos y decoders Tiny-Conditional para acelerar la inferencia. Tampoco se detalla el mecanismo de atencion ni si se emplea atencion lineal o decodificacion especulativa.

## Capacidades

- Superresolucion de video prompt-free: no requiere descripcion textual para el escalado en SeedVR2, RelayVSR y STAR; FlashVSR usa una embedding de prompt precalculada por defecto.
- Escalado 4x en SeedVR2, FlashVSR y STAR; escalado 2x y 4x en RelayVSR.
- Restauracion de video degradado: STAR incluye checkpoints especificos para degradacion severa (metraje de archivo) y leve (desenfoque suave, cine limpio).
- Procesamiento temporal: los VAEs incluidos (Wan2.1 VAE, EMA VAE FP16, Flash VAE) trabajan sobre secuencias de video, no solo fotogramas aislados.
- Inferencia de un solo paso en SeedVR2 y FlashVSR, lo que reduce el coste frente a pipelines de difusion multi-paso.
- Cuantizacion agresiva para GPUs de consumo: INT8-ConvRot, FP8 y NVFP4 permiten ejecutar el modelo 7B en 16 GB de VRAM.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking; es un modelo puramente de vision/video.
- No se declaran capacidades multilingues (no procesa lenguaje natural salvo la embedding de prompt de FlashVSR).

## Casos de uso

- Restauracion de archivo audiovisual: STAR con el checkpoint heavy_deg esta disenado para metraje severamente degradado, por lo que encaja en digitalizaciones de cine antiguo o cintas VHS donde se necesita reconstruir detalle perdido.
- Reescalado de contenido cinematografico a 4K: SeedVR2 7B Sharp, al estar ajustado para maxima nitidez de detalle fino, sirve para masterizar material de baja resolucion antes de su distribucion.
- Postproduccion en estaciones con GPU de consumo: RelayVSR 2x/4x en INT8-ConvRot esta pensado para GPUs RTX 40/50, de modo que un editor puede escalar clips en su propia maquina sin depender de la nube.
- Mejora de video generado por IA: FlashVSR 1.1, con su proyector de baja calidad y su decoder rapido, permite limpiar y escalar salidas de modelos de generacion de video que suelen presentar artefactos.
- Pipelines de streaming o video bajo demanda: la inferencia de un solo paso de SeedVR2 y FlashVSR reduce la latencia por clip, lo que facilita integrar el escalado en un proceso automatizado de transcodificacion.
- Investigacion en superresolucion de video: el repositorio ofrece varias familias y cuantizaciones en un mismo bundle, lo que simplifica la comparacion controlada de SeedVR2 frente a FlashVSR, RelayVSR y STAR sobre el mismo material.
- Autoalojamiento con requisitos de privacidad: al ser 100% self-hosted, permite procesar material sensible (videovigilancia, contenido medico, material bajo NDA) sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (PSNR, SSIM, LPIPS, VMAF) ni comparaciones cuantitativas entre las variantes incluidas.

## Requisitos de hardware

- VRAM estimada: la model card indica 16 GB de VRAM para SeedVR2 7B en INT8-ConvRot y para SeedVR2 3B en FP8 E4M3FN. No se especifica la VRAM de FlashVSR, RelayVSR ni STAR.
- GPUs recomendadas: las etiquetas INT8-ConvRot apuntan explicitamente a GPUs RTX 40/50 (Ada Lovelace y Blackwell); no se mencionan A100 ni H100.
- Cabe en GPU de consumo: si, al menos SeedVR2 7B INT8 y SeedVR2 3B FP8 en tarjetas de 16 GB (por ejemplo, RTX 4080, 4080 Super, 4090, 5070 Ti o superiores).
- Opciones de despliegue: no se detallan frameworks concretos (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible; el repositorio se distribuye como pesos safetensors y .pt que requieren un runtime propio de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Cuantizacion | VRAM declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SeedVR2 7B (INT8-ConvRot) | 7B | 4x | INT8-ConvRot | 16 GB | upstream-model-licenses | Incluido en este repo |
| SeedVR2 3B (FP8 E4M3FN) | 3B | 4x | FP8 E4M3FN | 16 GB | upstream-model-licenses | Incluido en este repo |
| FlashVSR 1.1 | no disponible | 4x | no disponible (backbone 5,29 GiB) | no disponible | upstream-model-licenses | Incluido en este repo |
| RelayVSR 2x/4x | no disponible | 2x / 4x | INT8-ConvRot | no disponible | upstream-model-licenses | Incluido en este repo |
| STAR (I2VGen-XL) | no disponible | 4x | no disponible (FP32/FP16) | no disponible | upstream-model-licenses | Incluido en este repo |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a alternativas externas, por lo que la comparativa se limita a parametros, escala, cuantizacion y disponibilidad declarados.

## Limitaciones y advertencias

- Licencia "other" con nombre "upstream-model-licenses": cada componente hereda la licencia de su modelo original, por lo que el uso comercial exige revisar por separado las condiciones de SeedVR2, FlashVSR, RelayVSR, STAR e I2VGen-XL.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- No hay benchmarks publicados, por lo que no se puede verificar la calidad del escalado frente a las versiones originales sin cuantizar.
- La cuantizacion INT8-ConvRot, FP8 y NVFP4 puede introducir perdida de calidad frente a los pesos originales en FP16/BF16; no se documenta el delta de calidad.
- No se detallan los idiomas ni capacidades de texto: no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- No se especifican los requisitos de VRAM de FlashVSR, RelayVSR ni STAR, lo que dificulta planificar el despliegue.
- Riesgo de artefactos y alucinacion visual en material muy degradado o con movimiento complejo, inherente a los modelos de difusion de video; no se documenta su comportamiento en esos casos.
- La fecha de creacion indicada (2026-11-27) es posterior a la fecha habitual de publicacion, lo que puede indicar un error en los metadatos del repositorio.
- No se proporciona informacion sobre sesgos, ya que el modelo no procesa texto ni datos personales de forma directa, pero el material de entrenamiento de los modelos originales podria introducir sesgos en la reconstruccion de rostros o escenas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion
- Bundle de recetas multiarchivo: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion/resolve/main/bundle.json
- Repositorio hermano de upscalers: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Upscalers
- FlashVSR 1.1 backbone: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion/resolve/main/flashvsr/FlashVSR1_1.safetensors
- SeedVR2 7B INT8-ConvRot: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion/resolve/main/seedvr2/seedvr2_7b_int8_convrot.safetensors
- RelayVSR 4x INT8-ConvRot: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion/resolve/main/relayvsr/relayvsr_x4_int8_convrot.safetensors
- STAR heavy degradation: https://huggingface.co/AnosVoldigoad1/PAI-Video-Studio-Video-Diffusion/resolve/main/star/heavy_deg.pt
