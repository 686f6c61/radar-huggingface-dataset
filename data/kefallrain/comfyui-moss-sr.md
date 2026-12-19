# kefallrain/comfyui-moss-sr

## Resumen

`kefallrain/comfyui-moss-sr` es un repositorio de pesos y material de demostración para el proyecto **comfyui-moss-sr**, un conjunto de nodos y workflows de ComfyUI que implementan superresolución rápida de 1K a 2K y de 1K a 4K sobre modelos de imagen latente de 32 canales compatibles con FLUX.2 y con MOSS-Image-Base Turbo v1. Lo publica el usuario kefallrain y se distribuye bajo licencia Apache 2.0.

El componente técnico principal es `MOSS-Flux2-LatentSR-32ch-v1.safetensors`, un upsampler latente 2x de 32 canales y 11,15 millones de parámetros (44,6 MB) que se coloca en `ComfyUI/models/latent_upscale_models/`. El repositorio no contiene un modelo generativo completo: es un complemento de inferencia que acelera la etapa de superresolución dentro de pipelines de difusión ya existentes.

Su relevancia radica en que permite alcanzar 4096x4096 en GPUs de consumo de 16 GB, con tiempos de etapa SR de 2,45 a 3,52 segundos en caliente y un extremo a extremo de 8,29 segundos de mediana en una RTX 5080, según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Upsampler latente 2x de 32 canales para modelos de difusion tipo FLUX.2 (MOSS-Image-Base) |
| Parametros totales | 11,15 M (solo el upsampler `MOSS-Flux2-LatentSR-32ch-v1.safetensors`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors de 44,6 MB |
| Idiomas soportados | No disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (updater latente); workflows en JSON de API de ComfyUI |
| Tamano del repositorio | 0,1 GB |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El repositorio se compone de un upsampler latente de 32 canales con 11,15 millones de parámetros que opera en el espacio latente de los modelos FLUX.2 y MOSS-Image-Base Turbo v1. El nodo realiza un aumento de resolución 2x sobre el latente antes de la decodificación con el VAE, de modo que el pipeline completo puede pasar de 1K a 2K o de 1K a 4K sin regenerar la imagen desde cero. Los workflows publicados combinan este upsampler con el modelo de superresolución externo `Phips/2xHFA2k_LUDVAE_SPAN` (4,5 MB, CC-BY-4.0) en la variante "pixel-seeded" de máxima calidad.

No se han publicado en la información disponible datos sobre el conjunto de entrenamiento, el número de tokens o imágenes, ni sobre si se empleó RLHF, DPO u otras técnicas de ajuste. Tampoco se detalla la arquitectura interna del upsampler más allá del número de canales y parámetros. El autor menciona una decodificación exacta con normalización de grupo ("Exact-GN") para el VAE de FLUX.2 a 4K, con 41,86-41,88 dB de PSNR en ida y vuelta y un pico de asignación de 5,99 GiB, lo que supone +16,43 dB respecto a la codificación por teselas de 512.

## Capacidades

- Superresolución latente 2x de imágenes de 1K a 2K y de 1K a 4K en pipelines de difusión FLUX.2 y MOSS-Image-Base.
- Integración nativa con ComfyUI mediante nodos y workflows de API en JSON.
- Preservación de LoRAs de estilo de terceros entrenados sobre MOSS-Image-Base al escalar a 4K (demostrado en `assets/02-4k-lora-preservation-1to1.png`).
- Decodificación exacta del VAE de FLUX.2 a 4K con normalización de grupo, sin teselado.
- Compatibilidad declarada con modelos latentes de 32 canales de la familia FLUX.2.
- No es un modelo de texto: no ofrece generación de lenguaje, razonamiento, código, tool calling ni capacidades de agentes.
- No se declaran capacidades multilingües ni de audio.

## Casos de uso

- **Ampliación de renders 1K a 4K en producción gráfica**: el workflow `moss_sr_4k_pixel_seeded_frontier` permite obtener imágenes de 4096x4096 en 8,29 segundos de mediana en una RTX 5080 de 16 GB, adecuado para pipelines de ilustración o material de marketing donde se parte de una generación 1K.
- **Superresolución rápida en tarjetas de consumo**: la variante `moss_sr_4k_fast_frontier` completa la etapa SR en 2,45 segundos en caliente, lo que permite iterar sobre variaciones de una misma escena sin salir de una GPU de 16 GB.
- **Mantenimiento de estilos personalizados a alta resolución**: el repositorio demuestra la preservación de LoRAs de estilo de terceros sobre MOSS-Image-Base al escalar a 4K, útil para estudios que entrenan estilos propios y necesitan entregables en alta resolución.
- **Prototipado de pipelines de imagen en ComfyUI**: los workflows de API en JSON permiten integrar la superresolución en flujos existentes de ComfyUI sin reescribir el grafo de generación.
- **Generación de fondos y texturas 4K**: la galería de 12 renders 4096x4096 publicada por el autor muestra escenas de alto detalle, aplicable a fondos de escritorio, texturas o material editorial.
- **Evaluación comparativa de upscalers**: el repositorio incluye comparativas 1:1 entre "1K Bicubic" y "4K Pixel-Seeded", lo que facilita validar la calidad frente a métodos clásicos antes de adoptar el nodo en un flujo de trabajo.

## Benchmarks y rendimiento

Datos publicados por el autor en RTX 5080 16 GB con ComfyUI v0.46.0:

| Workflow / metrica | Resultado |
|---|---|
| `moss_sr_4k_pixel_seeded_frontier`, etapa SR en caliente | 3,43-3,52 s |
| `moss_sr_4k_pixel_seeded_frontier`, 1K a 4K extremo a extremo (mediana, 30 escenas) | 8,29 s |
| PSNR de la escena 1K reducida (pixel-seeded 4K) | 30,98 dB |
| Sesgo medio de color RGB | 0,027 |
| Pendiente de contraste | 1,0011 |
| `moss_sr_4k_fast_frontier`, etapa SR en caliente | 2,45 s |
| Roundtrip VAE FLUX.2 a 4K con Exact-GN | 41,86-41,88 dB PSNR |
| Pico de asignación de memoria en el roundtrip VAE | 5,99 GiB |
| Mejora frente a codificación por teselas 512 | +16,43 dB |

No se han publicado resultados de benchmarks estándar de imagen (FID, CLIP score, LPIPS) en la información disponible.

## Requisitos de hardware

- **VRAM**: los workflows están diseñados para GPUs de consumo de 16 GB; el pico de asignación medido en la decodificación Exact-GN a 4K es de 5,99 GiB.
- **GPU recomendadas**: RTX 5080 16 GB es la plataforma de referencia de los benchmarks publicados. No se han publicado mediciones en A100, H100 ni RTX 4090.
- **Compatibilidad con GPU de consumo**: sí, según el autor, en tarjetas de 16 GB.
- **Despliegue**: ComfyUI v0.46.0 con los nodos del repositorio de GitHub; los pesos del upsampler se colocan en `ComfyUI/models/latent_upscale_models/` y el upscaler externo en `ComfyUI/models/upscale_models/`.
- **Latencia y throughput**: etapa SR en caliente de 2,45 a 3,52 segundos; extremo a extremo 1K a 4K de 8,29 segundos de mediana en RTX 5080 16 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kefallrain/comfyui-moss-sr` (este) | Upsampler latente 2x para FLUX.2 / MOSS-Image-Base | 11,15 M | 1K a 2K y 1K a 4K | Apache 2.0 | Hugging Face y GitHub |
| `Phips/2xHFA2k_LUDVAE_SPAN` | Upscaler de imagen en espacio de píxeles | No disponible | Factor 2x | CC-BY-4.0 | Hugging Face |
| `OpenMOSS-Team/MOSS-Image-Base` | Modelo generativo de imagen base | No disponible | No disponible | No disponible en la información | Hugging Face |
| `kefallrain/moss-turbo-z3` (MOSS-Image-Base Turbo v1) | Checkpoint turbo de MOSS-Image-Base | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numérico frente a otros upscalers latentes de la familia FLUX.2.

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo completo; requiere MOSS-Image-Base Turbo v1 o un modelo latente FLUX.2 de 32 canales compatible para funcionar.
- Los benchmarks publicados se han medido únicamente en una RTX 5080 de 16 GB con ComfyUI v0.46.0; el rendimiento en otras GPUs no está verificado.
- La variante "pixel-seeded" depende de un upscaler de terceros (`Phips/2xHFA2k_LUDVAE_SPAN`) con licencia CC-BY-4.0, distinta de la Apache 2.0 del repositorio; es necesario cumplir ambas licencias.
- No se han publicado métricas de calidad perceptual estándar (FID, LPIPS, CLIP score); las cifras disponibles son PSNR, sesgo de color y pendiente de contraste.
- No hay información sobre sesgos, alucinaciones ni comportamiento en dominios concretos, al tratarse de un componente de superresolución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria pública.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de modelos base y upscalers de terceros puede introducir restricciones adicionales que deben revisarse caso por caso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kefallrain/comfyui-moss-sr
- Repositorio en GitHub: https://github.com/lepetitprince716-prog/comfyui-moss-sr
- Colección MOSS Suite: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- MOSS-Image-Base Turbo v1: https://huggingface.co/kefallrain/moss-turbo-z3
- MOSS SFT Turbo v1 LoRA: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Upscaler externo: https://huggingface.co/Phips/2xHFA2k_LUDVAE_SPAN
