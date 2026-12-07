# leafmoone/LatentDragon-F32C128-Anime

## Resumen

LatentDragon-F32C128-Anime es un VAE (autoencoder variacional) especializado en ilustración anime, publicado por el usuario leafmoone como fine-tune del modelo base KBlueLeaf/LatentDragon-F32C128. No es un modelo de texto a imagen: es el componente de codificación y decodificación latente que se usaría junto a un modelo de difusión latente. Su función es comprimir imágenes RGB a un espacio latente de 128 canales con factor de reducción espacial 32 y reconstruirlas con la mayor fidelidad posible.

El checkpoint liberado corresponde al paso 25.000 de una segunda etapa de "sharpening" (afinado), no a la ejecución experimental posterior basada en latent-JEPA. El modelo tiene 82.046.083 parámetros, es totalmente convolucional, carece de mecanismos de atención y emplea un cuello de botella KL. Mapea tensores `[B, 3, H, W]` a `[B, 128, H/32, W/32]`, lo que supone 24 veces menos valores escalares que la imagen original.

Su relevancia es práctica: ofrece una alternativa de VAE afinada para dominios de anime con latentes de 128 canales y compresión 24:1, pensada para integrarse en pipelines de difusión latente que necesiten reconstrucciones más fieles en ilustración que el modelo base, manteniendo la misma interfaz y el mismo factor de reducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional completo con cuello de botella KL, sin atención; bloques con convoluciones depthwise, normalización por posición y SwiGLU |
| Parametros totales | 82.046.083 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin prefijo), con módulo de inferencia standalone incluido en el repo |
| Canales latentes | 128 |
| Factor de reduccion espacial | 32 (dimensiones de entrada deben ser divisibles por 32) |
| Compresion de valores escalares | 24:1 |
| Tamano del repo | 0,3 GB |
| Modelo base | KBlueLeaf/LatentDragon-F32C128 (relación: finetune) |

## Arquitectura y entrenamiento

El modelo es un autoencoder variacional completamente convolucional. El codificador transforma RGB en `[-1, 1]` a un latente de 128 canales con reducción espacial 32, y el decodificador invierte el proceso. Los bloques usan convoluciones depthwise, normalización por posición y activaciones SwiGLU, sin atención en ninguna parte de la red. La posterior se consulta en modo determinista (media posterior) en los ejemplos de uso, y el repo incluye estadísticas de normalización (`latents_mean`, `latents_std`) para alimentar un modelo de difusión latente.

El entrenamiento se realizó en dos etapas sobre un flujo curado de aproximadamente 3 millones de ilustraciones anime de 18.917 artistas. La etapa 1 adaptó el modelo durante 45.000 pasos con pérdidas MSE, LPIPS, características DINOv3, Semantic JEPA y Self-VF. La etapa 2 congeló codificador y cuello de botella y refinó decodificador y cabeza con un crítico ModernPatchGAN. El checkpoint publicado es el de 25.000 pasos de la etapa 2, seleccionado por menor FID de reconstrucción frente al checkpoint pre-GAN, que conservaba más fidelidad de píxel. La evaluación pareada usó 50.000 ilustraciones del inventario de entrenamiento con semilla 20261204, borde corto original mínimo de 512 px, filtros de calidad y deduplicación; no es un holdout disjunto por artista.

## Capacidades

- Codificación de imágenes RGB a latentes de 128 canales con reducción 32x para pipelines de difusión latente.
- Decodificación de latentes a imagen RGB en `[-1, 1]` con clamp final a `[0, 1]`.
- Reconstrucción de ilustración anime con fidelidad medida en PSNR, SSIM, LPIPS, distancia de características DINOv3 y rFID.
- Integración directa con `diffusers` mediante `AutoModel.from_pretrained` y `trust_remote_code=True`.
- Normalización y desnormalización de latentes mediante estadísticas incluidas en la configuración y en `latent_stats.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no procesa texto.
- No es un modelo generativo de texto a imagen por sí mismo; requiere un modelo de difusión latente que opere sobre su espacio latente.

## Casos de uso

- Sustitución del VAE en un pipeline de difusión latente orientado a anime: se carga el modelo con `AutoModel.from_pretrained` y se usa `encode`/`decode` en lugar del VAE original, manteniendo el factor 32 y los 128 canales para no reentrenar el modelo de difusión.
- Reconstrucción y compresión de archivos de ilustración: codificar lotes de imágenes a latentes `[B, 128, H/32, W/32]` para almacenar representaciones compactas y decodificarlas cuando se necesiten, con la fidelidad documentada en las tablas de PSNR y SSIM.
- Preprocesado de datasets de anime para entrenamiento de difusión: generar latentes normalizados con `latents_mean` y `latents_std` para alimentar un modelo de difusión latente con estadísticas coherentes con las del VAE.
- Evaluación comparativa de VAEs: usar el protocolo documentado (50.000 imágenes, bf16, media posterior, PSNR/SSIM/LPIPS/rFID) para comparar este checkpoint con el modelo base u otros VAEs en el mismo dominio.
- Edición o restauración de ilustraciones en un flujo de img2img latente: codificar la imagen original, aplicar modificaciones en el espacio latente y decodificar con este VAE para preservar detalle en el dominio anime.
- Investigación sobre compresión latente: analizar el efecto de 128 canales y factor 32 frente a alternativas de 4 u 8 canales (FLUX.2, Qwen-Image, SDXL, SD-VAE) en términos de compresión y calidad de reconstrucción.

## Benchmarks y rendimiento

Evaluación pareada sobre 50.000 imágenes anime del inventario de entrenamiento, bf16, media posterior y cabeza de salida en fp32:

| Modelo | Tamano | PSNR (dB) ↑ | SSIM ↑ | LPIPS-VGG ↓ | LPIPS-Alex ↓ | rFID (50k) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| F32C128-Anime | 256 | 29,708 | 0,92091 | 0,04897 | 0,02108 | 0,7951 |
| F32C128 oficial | 256 | 29,159 | 0,91219 | 0,05426 | 0,02344 | 0,6740 |
| F32C128-Anime | 512 | 33,630 | 0,95672 | 0,02996 | 0,01155 | 0,1119 |
| F32C128 oficial | 512 | 32,860 | 0,95033 | 0,03647 | 0,01384 | 0,1209 |

Validación disjunta por artista, 5.000 imágenes a 256 px:

| Checkpoint | PSNR ↑ | SSIM ↑ | rFID (5k) ↓ |
|---|---:|---:|---:|
| Etapa 1, alineamiento semántico (45k) | 29,82 | 0,9329 | 2,6527 |
| Etapa 2 publicada, sharpening (25k) | 29,45 | 0,9297 | 2,3494 |

Comparación con arquitecturas emparejadas y otros VAEs sobre las mismas 1.000 imágenes retenidas a 256 px en bf16:

| Modelo | Latente | Compresion | Parametros | PSNR ↑ | SSIM ↑ | LPIPS ↓ | DINOv3 ↓ | rFID (1k) ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| F32C128-Anime (esta release) | f32c128 | 24:1 | 82,05M | 29,35 | 0,9279 | 0,0425 | 0,000125 | 7,70 |
| F32C128 oficial | f32c128 | 24:1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Estadísticas latentes (momentos poblacionales en fp64 sobre la media posterior):

| Modelo | Tamano | Media agrupada | Desv. tip. agrupada | Desv. tip. por canal (min–max) | Valor absoluto maximo |
|---|---:|---:|---:|---:|---:|
| F32C128-Anime | 256 | -0,001814 | 0,854503 | 0,7979–1,4688 | 13,438 |
| F32C128 oficial | 256 | +0,000778 | 1,074415 | 1,0125–1,4711 | 9,500 |
| F32C128-Anime | 512 | -0,003064 | 0,817778 | 0,7296–1,6108 | 24,250 |
| F32C128 oficial | 512 | +0,000052 | 0,978163 | 0,8906–1,5497 | 11,562 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (82 millones de parámetros, repo de 0,3 GB). En bf16 los pesos ocupan aproximadamente 164 MB; la VRAM adicional depende del tamaño de lote y la resolución de las imágenes.
- GPU recomendadas: cualquier GPU con soporte CUDA y bf16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos unos pocos GB de VRAM para lotes moderados; el cuello de botella será la resolución y el tamaño de lote, no los pesos.
- Opciones de despliegue: `diffusers` con `AutoModel` y `trust_remote_code=True`; también es posible cargar los safetensors directamente con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Latente / compresion | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LatentDragon-F32C128-Anime | 82,05M | 128 canales, 24:1 | no aplica | Apache 2.0 | Hugging Face (leafmoone) |
| LatentDragon-F32C128 (base) | no disponible | 128 canales, 24:1 | no aplica | no disponible | Hugging Face (KBlueLeaf) |
| FLUX.2 VAE | no disponible | 4 veces mas valores latentes que F32C128 | no aplica | no disponible | no disponible |
| Qwen-Image VAE | no disponible | 2 veces mas valores latentes que F32C128 | no aplica | no disponible | no disponible |
| SDXL VAE | no disponible | la mitad de valores latentes que F32C128 | no aplica | no disponible | no disponible |
| SD-VAE | no disponible | la mitad de valores latentes que F32C128 | no aplica | no disponible | no disponible |

Los datos de compresión relativa de FLUX.2, Qwen-Image, SDXL y SD-VAE provienen de la model card; no se dispone de sus recuentos de parámetros ni de sus resultados completos en la información proporcionada.

## Limitaciones y advertencias

- Es un VAE, no un modelo de texto a imagen ni un modelo de lenguaje: no genera imágenes por sí solo ni procesa instrucciones textuales.
- La evaluación principal usa imágenes del inventario de entrenamiento, no un holdout disjunto por artista; los resultados pueden sobreestimar el rendimiento en ilustraciones fuera de distribución.
- El checkpoint publicado es el de 25.000 pasos de la etapa 2, seleccionado por menor rFID; el checkpoint de la etapa 1 tenía mayor PSNR y SSIM, por lo que la elección implica un compromiso entre fidelidad de píxel y FID.
- Las dimensiones de entrada deben ser divisibles por 32; no se documenta el comportamiento con otras resoluciones.
- Las estadísticas latentes difieren de las del modelo base (desviación típica agrupada menor y valores absolutos máximos mayores), por lo que mezclar latentes entre ambos modelos sin renormar puede degradar la reconstrucción.
- `trust_remote_code=True` ejecuta código del repositorio; para producción conviene inspeccionar el módulo y fijar una revisión concreta.
- No se documentan sesgos, riesgos de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0; el uso comercial está permitido por la licencia, pero conviene verificar la procedencia y los derechos del dataset de entrenamiento (3 millones de ilustraciones de 18.917 artistas).
- No hay datos publicados sobre latencia, throughput ni comportamiento en cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafmoone/LatentDragon-F32C128-Anime
- Modelo base: https://huggingface.co/KBlueLeaf/LatentDragon-F32C128
- Módulo de inferencia standalone del modelo base: https://huggingface.co/KBlueLeaf/LatentDragon-F32C128/blob/ba8060c220dac9e4e234537a03cff6fa8b96cd05/modeling_latentdragon.py
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
