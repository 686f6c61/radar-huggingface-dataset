# FrugalSDCPP/Upscalers

## Resumen

`FrugalSDCPP/Upscalers` es un repositorio de modelos de superresolución de imagen y vídeo mantenido por FrugalSDCPP, no un modelo único. Reúne en un solo paquete los pesos necesarios que necesita la pestaña Upscale de la aplicación FrugalSDCPP para ampliar fotografías y vídeos en un PC convencional, incluso sin tarjeta gráfica. Agrupa tres familias: los upscalers clásicos basados en GAN (Real-ESRGAN y MoSR), SeedVR2-3B de ByteDance y RelayVSR x2 de lightx2v, estos últimos de tipo difusión y orientados a reconstruir detalle y a vídeo.

El repositorio tiene 9,4 GB, no ha recibido descargas y cuenta con un solo like en el momento de la consulta. Los modelos base declarados son ByteDance-Seed/SeedVR2-3B y lightx2v/RelayVSR_X2, ambos en relación de cuantización: los ficheros int8 del paquete son conversiones propias desde fp16/bf16. Los modelos de difusión aportan el detalle máximo pero son lentos, mientras que los GAN y MoSR son rápidos y ligeros (17-67 MB) y se limitan a enfocar y ampliar sin inventar contenido nuevo.

Su relevancia actual está en la ejecución local de superresolución de vídeo y fotografía con memoria moderada: SeedVR2 y RelayVSR consumen unos 8 GB de RAM en CPU, y el formato int8 (layout `comfy_quant` de ComfyUI, convrot) permite mover pesos de 3,46 GB y 5,22 GB frente a sus originales de mayor precisión. No hay datos de idiomas, benchmarks, parámetros activos ni cuantización int4 (descartada expresamente por el autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble heterogéneo: GAN/SR (Real-ESRGAN, MoSR) y modelos de difusión para superresolución (SeedVR2-3B, RelayVSR x2) |
| Parametros totales | SeedVR2-3B: 3B (según nombre de modelo base); RelayVSR x2: no disponible; ESRGAN/MoSR: no disponible (ficheros de 17-67 MB) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16/bf16 en los originales; int8 (layout `comfy_quant` de ComfyUI, convrot) en los ficheros SeedVR2 y RelayVSR del repo; VAE fp16 y fp32. No hay int4 por decisión del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (SeedVR2, RelayVSR), BSD 3-Clause (Real-ESRGAN), CC BY 4.0 (4xNomos2_hq_mosr); el conjunto se etiqueta como `license: other` con `apache-2.0-bsd-3-clause-cc-by-4.0` |
| Formato de pesos | `.safetensors` (SeedVR2 y RelayVSR int8, VAEs) y `.pth` (Real-ESRGAN, MoSR) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo propio: distribuye pesos de terceros en las carpetas esperadas por FrugalSDCPP (`models/upscale_models`, `models/diffusion_models`, `models/vae`). Los `.pth` de Real-ESRGAN y el `.pth` de MoSR (`4xNomos2_hq_mosr`) son copias exactas de los originales, y cumplen la función de ampliación geométrica y enfocado sobre imágenes. SeedVR2-3B y RelayVSR x2 son modelos de difusión que requieren su VAE correspondiente: `seedvr2_ema_vae_fp16.safetensors` (0,50 GB) para SeedVR2 y `relayvsr_flash_vae_x2_fp32.safetensors` (0,13 GB) para RelayVSR.

La única intervención técnica atribuida a FrugalSDCPP es la cuantización int8 de los pesos de difusión desde fp16/bf16 (3,46 GB para SeedVR2-3B y 5,22 GB para RelayVSR x2), usando el layout `comfy_quant` de ComfyUI con convrot. Se ha verificado únicamente en FrugalSDCPP. No se documentan en la información disponible tokens de entrenamiento, composición de datasets, técnicas de alineación como RLHF o DPO, ni innovaciones del proceso de entrenamiento.

## Capacidades

- Superresolución de imágenes: ampliación x2 o x4 según la familia (Real-ESRGAN x4 nativo; RelayVSR x2).
- Superresolución de vídeo: RelayVSR x2 es la opción indicada para vídeo, con ampliación x2; SeedVR2 no se describe como opción de vídeo en la model card.
- Enfocado y restauración de fotos (pobres o limpias): Real-ESRGAN_x4plus y 4xNomos2_hq_mosr.
- Anime y dibujos: Real-ESRGAN_x4plus_anime_6B.
- Reconstrucción de detalle fino: SeedVR2 3B, que según el autor redibuja pelo, ojos y piel.
- Ejecución sin GPU: los cuatro modelos funcionan en CPU por medio de FrugalSDCPP (Windows y Linux, versión 0.3.0 o superior).
- No soporta: tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje; el pipeline es `image-to-image`.

## Casos de uso

- Restauración por lotes de archivo fotográfico: con `RealESRGAN_x4plus.pth` (67 MB) se puede procesar colecciones de fotos degradadas con 108 s por imagen y 512x512 -> 2048x2048 en CPU de 6 hilos, adecuado para digitalizar fondos sin GPU.
- Ampliación de ilustraciones y material anime: `RealESRGAN_x4plus_anime_6B.pth` amplía a 2048x2048 en 35 s, capacidad útil para pipelines de impresión y merchandising de dibujo.
- Upscaling rápido de fotografía limpia: `4xNomos2_hq_mosr` tarda 26 s para 512x512 -> 1024x1024 en CPU, elegido cuando no se debe introducir contenido nuevo.
- Superresolución de vídeo 2x: RelayVSR x2 int8 amplía fotogramas de vídeo a doble resolución, siendo la opción rápida dentro del paquete (20 s por imagen 512x512 -> 1024x1024 en CPU) y la única recomendada claramente para vídeo.
- Reconstrucción de retrato o contenido de alta fidelidad: SeedVR2 3B, que redibuja pelo, ojos y piel, para acabados que exigen detalle generativo aunque cuesta 390 s por imagen 512x512 -> 1024x1024 en CPU.
- Integración en un flujo de trabajo de Stable Diffusion / ComfyUI: el formato int8 con layout `comfy_quant` está pensado para el ecosistema ComfyUI; el repo sirve como fuente de pesos para la pestaña Upscale de FrugalSDCPP.
- Despliegue en equipos de bajo recurso: con unos 8 GB de RAM para SeedVR2 y RelayVSR y ningún requisito de VRAM documentado, encaja en estaciones de oficina o servidores de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Sí se documentan tiempos de inferencia en CPU (Core i5-12400, 6 hilos, sin tarjeta gráfica):

| Modelo | Imagen | Tiempo | RAM |
|---|---|---|---|
| RelayVSR x2 int8 | 512x512 -> 1024x1024 | 20 s | ~8 GB |
| MoSR `4xNomos2_hq_mosr` | 512x512 -> 1024x1024 | 26 s | no disponible |
| `RealESRGAN_x4plus_anime_6B` | 512x512 -> 2048x2048 | 35 s | no disponible |
| `RealESRGAN_x4plus` | 512x512 -> 2048x2048 | 108 s | no disponible |
| SeedVR2 3B int8 | 512x512 -> 1024x1024 | 390 s | ~8 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor publica solo requisitos de CPU, con alrededor de 8 GB de RAM para SeedVR2 y RelayVSR.
- GPU recomendadas: no disponibles (no se documenta aceleración GPU en la información facilitada).
- Cabe en consumer GPU: no disponible; el paquete está validado en CPU con FrugalSDCPP, lo que permite inferencia en equipos sin GPU.
- Opciones de despliegue: FrugalSDCPP >= 0.3.0 (Windows y Linux) es el entorno validado; los `.pth` y los VAEs son copias exactas de los originales y pueden usarse en sus proyectos de origen (Real-ESRGAN, repositorios de Philip Hofmann y lightx2v). Los ficheros int8 usan el layout `comfy_quant` de ComfyUI, pero el autor solo los ha comprobado en FrugalSDCPP.
- Latencia y throughput estimados: 20 s (RelayVSR x2 int8), 26 s (MoSR), 35 s (RealESRGAN x4plus anime 6B), 108 s (RealESRGAN x4plus) y 390 s (SeedVR2 3B int8) por imagen sobre CPU Core i5-12400 de 6 hilos.

## Comparativa con modelos similares

| Modelo del paquete | Tamaño | Precisión | Mejor para | Velocidad (CPU, 512 -> 1024, salvo indicación) | Licencia |
|---|---|---|---|---|---|
| Real-ESRGAN x4plus | 67 MB | fp16/original | Fotos, incluidas deficientes | 108 s (512 -> 2048) | BSD 3-Clause |
| Real-ESRGAN x4plus anime 6B | 18 MB | fp16/original | Anime y dibujos | 35 s (512 -> 2048) | BSD 3-Clause |
| 4xNomos2_hq_mosr | 17 MB | fp16/original | Fotos limpias | 26 s | CC BY 4.0 |
| SeedVR2 3B | 3,46 GB (int8) + VAE 0,50 GB | fp16/bf16 original, int8 propio | Máximo detalle generativo | 390 s | Apache 2.0 |
| RelayVSR x2 | 5,22 GB (int8) + VAE 0,13 GB | fp32 VAE, int8 propio | Vídeo x2 y fotos | 20 s | Apache 2.0 |

Frente a los modelos alternativos de fuera del paquete no hay datos de rendimiento ni cuantitativos en la información disponible para establecer comparación; la selección documentada se limita a la tabla comparativa del propio autor ("qué usar") incluida arriba.

## Limitaciones y advertencias

- No es una versión oficial de los autores de los modelos (ByteDance-Seed, lightx2v, Xintao Wang, Philip Hofmann) y no cuenta con su respaldo.
- Los ficheros int8 están verificados solo en FrugalSDCPP; el uso en otros entornos con layout `comfy_quant` puede requerir validación.
- SeedVR2 y RelayVSR no funcionan sin su VAE específico; hay que descargar ambos ficheros de la misma carpeta del repo.
- No hay cuantización int4: el autor la descarta para no arriesgar el detalle fino.
- SeedVR2 es muy lento en CPU (390 s por imagen), poco adecuado para lotes grandes o vídeo.
- RelayVSR tiende a sobreenfocar ligeramente las imágenes fijas.
- Los modelos GAN (Real-ESRGAN, MoSR) no generan detalle nuevo: amplían y enfocan, por lo que no recuperan información ausente.
- Los `.pth` de Real-ESRGAN bajo licencia BSD 3-Clause exigen cumplir las condiciones de atribución; `4xNomos2_hq_mosr` exige atribución CC BY 4.0.
- Repositorio con 0 descargas y 1 like: no hay señales de uso comunitario, soporte ni revisiones independientes.
- No se documentan sesgos, límites por idioma ni riesgos de alucinación (modelos no generativos de texto).
- Riesgo de contenido inventado en SeedVR2 al redibujar pelo, ojos y piel; conviene aceptar que ciertos detalles son plausibles pero no fieles al original.
- Requiere FrugalSDCPP 0.3.0 o posterior; no se declaran alternativas de, por ejemplo, vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrugalSDCPP/Upscalers
- Aplicación FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Modelo base SeedVR2-3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base RelayVSR_X2: https://huggingface.co/lightx2v/RelayVSR_X2
- VAE seedvr2 (Comfy-Org/SeedVR2): https://huggingface.co/Comfy-Org/SeedVR2/tree/main/vae
- VAE flash_x2 (lightx2v/RelayVSR_X2): https://huggingface.co/lightx2v/RelayVSR_X2/tree/main
- Release 4xNomos2_hq_mosr (Philip Hofmann): https://github.com/Phhofm/models/releases/tag/4xNomos2_hq_mosr
- Release Real-ESRGAN v0.1.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.1.0
- Release Real-ESRGAN v0.2.2.4: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.2.4
