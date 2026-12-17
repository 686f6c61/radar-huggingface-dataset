# maxexcloo/seedvr2-3b-radiance

## Resumen

SeedVR2 3B Radiance es una conversión del modelo de superresolución de vídeo e imagen SeedVR2-3B, desarrollado originalmente por ByteDance-Seed, a un contenedor `.rad` propietario del motor de inferencia Radiance. El repositorio, publicado por el usuario maxexcloo, no entrena ni modifica los pesos: empaqueta el checkpoint original en dos variantes de precisión (BF16 y FP8) para su uso directo en los endpoints `/v1/videos` y `/v1/images/edits` expuestos por Radiance.

El modelo resuelve la tarea de upscaling de vídeo e imagen, es decir, reconstruir contenido de alta resolución a partir de entradas de baja resolución o degradadas. Con 3.000 millones de parámetros, se sitúa en un rango de tamaño que permite despliegue en GPU de gama alta de consumo con cuantización FP8, y su relevancia actual radica en la adopción creciente de pipelines de restauración y reescalado de vídeo para producción de contenido y archivado.

La ficha describe las características verificables del paquete publicado: formato de pesos, tamaños, hashes, procedencia del checkpoint y licencia. Los detalles de arquitectura interna, datos de entrenamiento y benchmarks del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base SeedVR2-3B de ByteDance-Seed; arquitectura no documentada en la información proporcionada) |
| Parametros totales | 3B (según el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP8 (variantes `seedvr2-3b-bf16.rad` y `seedvr2-3b-fp8.rad`) |
| Idiomas soportados | No disponible (modelo de visión/superresolución, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance); pesos fuente en safetensors (`seedvr2_ema_3b_fp8_e4m3fn.safetensors`, `ema_vae_fp16.safetensors`) más `pos_emb.pt` |

Tamaños y hashes de los ficheros publicados:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| `seedvr2-3b-bf16.rad` | 7.191.678.976 | `3cde5264ab04b4c8fd82d0d86fc9a2df02a88d3a92b0f1576d4819aeb2e41962` |
| `seedvr2-3b-fp8.rad` | 3.861.997.920 | `27d6069091ff8421ee2dd45fdec17e154788f040f8d790951f2ecf45a7b21e1e` |

## Arquitectura y entrenamiento

La información disponible no documenta la arquitectura interna del modelo base SeedVR2-3B ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo único verificable es que se trata de un modelo de 3.000 millones de parámetros orientado a superresolución de vídeo e imagen, con un VAE asociado (`ema_vae_fp16.safetensors`) y una representación de embedding posicional (`pos_emb.pt`).

La conversión a Radiance se realizó con la herramienta `rad-convert` y las recetas `data/recipes/seedvr2-3b-bf16.recipe` y `seedvr2-3b-fp8.recipe`, con los parámetros `--set seedvr2.tile_side=1024 --max-tok 4096`. La fuente es el checkpoint `seedvr2_ema_3b_fp8_e4m3fn.safetensors` de `numz/SeedVR2_comfyUI`, que ya estaba en FP8: la variante BF16 contiene los mismos valores reescalados a mayor precisión, no una cuantización inversa con recuperación de información. Dos conversiones adicionales con Radiance 2.10.0 produjeron ficheros idénticos byte a byte salvo la fecha de compilación en la cabecera, lo que indica reproducibilidad del proceso de empaquetado.

## Capacidades

- Superresolución de vídeo: reescalado y reconstrucción de secuencias de vídeo a mayor resolución.
- Superresolución de imagen: reescalado de imágenes individuales mediante el endpoint `/v1/images/edits`.
- Procesamiento por tiles: el parámetro `tile_side=1024` sugiere soporte de procesamiento en mosaicos para entradas de alta resolución.
- Límite de tokens de procesamiento: `max-tok 4096` en la conversión.
- Soporte de dos precisiones: BF16 (mayor fidelidad, ~7,2 GB) y FP8 (menor huella, ~3,9 GB).
- Integración con Radiance: compatible con los endpoints `/v1/videos` y `/v1/images/edits`.
- No dispone de capacidades lingüísticas, de generación de texto, razonamiento, código ni tool calling, al ser un modelo de visión orientado a superresolución.

## Casos de uso

- Restauración de archivo audiovisual: reescalar material histórico grabado en baja resolución (SD, VHS digitalizado) a HD o 4K, usando la variante BF16 para maximizar la fidelidad en material con grano y artefactos de compresión.
- Postproducción de vídeo: integración en pipelines de edición para reescalar planos rodados a menor resolución antes del montaje final, aprovechando el procesamiento por tiles de 1024 px para planos de alta resolución.
- Mejora de miniaturas y material gráfico: reescalado de imágenes de baja resolución para catálogos de producto, portadas o material promocional mediante `/v1/images/edits`.
- Preparación de datasets de visión por computador: aumentar la resolución de imágenes de entrenamiento o validación antes de alimentar modelos de detección o segmentación, con la variante FP8 para procesar lotes grandes con menor consumo de VRAM.
- Digitalización de contenido para plataformas: adaptar vídeo heredado a los requisitos mínimos de resolución de plataformas de streaming, usando FP8 cuando el throughput importa más que la fidelidad máxima.
- Servicio de upscaling como API: desplegar Radiance con el contenedor `.rad` para ofrecer un endpoint de superresolución a aplicaciones cliente, aprovechando la compatibilidad nativa con `/v1/videos` y `/v1/images/edits`.
- Prototipado en ComfyUI: el checkpoint fuente proviene de `numz/SeedVR2_comfyUI`, por lo que el flujo de trabajo original puede reproducirse y compararse con la conversión a Radiance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para la variante FP8 (`seedvr2-3b-fp8.rad`, 3,86 GB de pesos) y aproximadamente 7,2 GB para la variante BF16 (`seedvr2-3b-bf16.rad`, 7,19 GB de pesos), más el overhead del VAE, las activaciones y el procesamiento por tiles de 1024 px.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño de pesos, la variante FP8 es apta para GPU de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070); la variante BF16 requiere 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090). Para cargas de producción con vídeo de alta resolución se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en ambas variantes según la VRAM indicada, con margen más ajustado en BF16.
- Opciones de despliegue: Radiance (requisito del formato `.rad`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan este contenedor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2 3B Radiance (esta ficha) | 3B | No disponible | Apache 2.0 | `.rad` | Hugging Face (maxexcloo) |
| ByteDance-Seed/SeedVR2-3B | 3B | No disponible | Apache 2.0 | Safetensors | Hugging Face (oficial) |
| numz/SeedVR2_comfyUI | 3B | No disponible | No disponible en la información | Safetensors (FP8) | Hugging Face (comunidad) |

La comparativa se limita a las tres variantes del mismo modelo base, ya que la información disponible no incluye otros modelos de superresolución de vídeo con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- La variante BF16 no añade información respecto a la fuente: el checkpoint original ya era FP8 (`e4m3fn`), por lo que el BF16 es un reescalado de precisión, no una recuperación de calidad perdida.
- El formato `.rad` es propietario de Radiance; no es directamente cargable en otros motores de inferencia sin reconversión.
- No hay benchmarks publicados que permitan estimar la calidad objetiva del upscaling (PSNR, SSIM, LPIPS) ni compararla con alternativas.
- No se documentan sesgos, comportamiento en dominios concretos (animación, vídeo médico, contenido sintético) ni riesgos de artefactos o alucinación visual en la reconstrucción de detalle.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no otorga derechos adicionales sobre los pesos originales de ByteDance-Seed.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- El parámetro `max-tok 4096` fija un límite de procesamiento que puede requerir ajuste para entradas de resolución muy alta.
- No se dispone de información sobre idiomas ni sobre el tratamiento de contenido con texto en la imagen (OCR, subtítulos).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maxexcloo/seedvr2-3b-radiance
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Checkpoint fuente en ComfyUI: https://huggingface.co/numz/SeedVR2_comfyUI
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
