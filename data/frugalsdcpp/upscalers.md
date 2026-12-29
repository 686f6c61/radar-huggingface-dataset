# FrugalSDCPP/Upscalers

## Resumen

Upscalers es un repositorio de Hugging Face publicado por FrugalSDCPP que reúne los pesos necesarios para la pestaña de reescalado (Upscale) de [FrugalSDCPP](https://github.com/Rogala/FrugalSDCPP), una aplicación libre para Windows y Linux que permite ampliar imágenes y vídeos en un PC convencional, incluso sin tarjeta gráfica. No se trata de un modelo único, sino de un paquete de varios modelos de superresolución: las redes ESRGAN y MoSR (archivos `.pth` pequeños), SeedVR2 3B de ByteDance-Seed y RelayVSR X2 de lightx2v, estos dos últimos en cuantización int8 elaborada por el propio FrugalSDCPP.

El repositorio resuelve un problema práctico de despliegue: reunir en un único lugar los pesos y sus VAE asociados en formatos compatibles con `stable-diffusion.cpp`, con nombres y rutas listos para copiar en la aplicación. Es relevante porque demuestra que modelos de superresolución basados en difusión de 3B parámetros (SeedVR2) y de vídeo (RelayVSR) pueden ejecutarse en CPU con cuantización int8, aunque con tiempos muy dispares según la arquitectura elegida.

El tamaño total del repositorio es de 9,4 GB, con la etiqueta `image-to-image` y licencias combinadas (Apache 2.0, BSD 3-Clause y CC BY 4.0) según el componente. Es un empaquetado no oficial y no está respaldado por los autores originales de los modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete heterogéneo: ESRGAN (RRDBNet, `.pth`), MoSR (`4xNomos2_hq_mosr`), SeedVR2 3B (difusión, base ByteDance-Seed/SeedVR2-3B) y RelayVSR X2 (base lightx2v/RelayVSR_X2) |
| Parametros totales | SeedVR2: 3B (según nomenclatura del modelo base); RelayVSR: no disponible; ESRGAN/MoSR: no disponible (archivos de 17 a 67 MB) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelos de imagen/vídeo, no de texto) |
| Tipos de cuantizacion | int8 (`seedvr2_3b_fsdcpp_int8.safetensors`, `relayvsr_x2_lightx2v_fsdcpp_int8.safetensors`, layout `comfy_quant`/convrot de ComfyUI); VAE en fp16/fp32; `.pth` originales sin cuantizar. Sin int4 por decisión del autor |
| Idiomas soportados | No disponible (no aplica a modelos de reescalado) |
| Licencia | Apache 2.0 (SeedVR2, RelayVSR), BSD 3-Clause (Real-ESRGAN, Copyright 2021 Xintao Wang), CC BY 4.0 (`4xNomos2_hq_mosr`, Philip Hofmann); licencia agregada `apache-2.0-bsd-3-clause-cc-by-4.0` |
| Formato de pesos | `.safetensors` (modelos int8 y VAE) y `.pth` (ESRGAN y MoSR) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro enfoques distintos. Por un lado, ESRGAN y MoSR son redes de superresolución de tipo feed-forward y ligero (archivos de 17-67 MB): según la model card, "afilan y no añaden nada nuevo", es decir, no generan detalle inexistente, y son las más rápidas. Por otro, SeedVR2 3B es un modelo de difusión de 3B parámetros orientado a la reconstrucción de detalle (pelo, ojos, piel) que requiere su VAE específico `seedvr2_ema_vae_fp16.safetensors`. RelayVSR X2 es un modelo de superresolución de vídeo x2 de lightx2v, con su propio VAE `relayvsr_flash_vae_x2_fp32.safetensors`, y funciona también en imágenes aunque las sobre-enfoca ligeramente.

Los dos archivos int8 son conversiones propias de FrugalSDCPP a partir de los pesos fp16 y bf16 originales, utilizando el layout `comfy_quant` (convrot) de ComfyUI y verificados únicamente en FrugalSDCPP. No se proporcionan datos sobre conjuntos de entrenamiento, número de tokens de imagen, composición del dataset ni si hubo etapas de RLHF o ajuste fino; tampoco se documentan innovaciones técnicas internas más allá de la cuantización int8 y el uso de VAE flash en RelayVSR.

## Capacidades

- Superresolución de imágenes: ampliación x2 a x4 según el modelo elegido (ESRGAN x4, RelayVSR x2).
- Superresolución de vídeo: RelayVSR X2 está orientado a vídeo, con ampliación x2.
- Reconstrucción generativa de detalle: SeedVR2 3B redibuja texturas finas (pelo, ojos, piel) en lugar de solo interpolar.
- Mejora de fotos de baja calidad: `RealESRGAN_x4plus` está indicado para fotografías, incluidas las de mala calidad.
- Ilustración y anime: `RealESRGAN_x4plus_anime_6B` especializado en dibujos.
- Fotografía limpia: `4xNomos2_hq_mosr` para fotos de buena calidad con resultado nítido.
- Ejecución en CPU: todos los modelos funcionan sin GPU en FrugalSDCPP (versión 0.3.0 o superior).
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe relevante.

## Casos de uso

- Restauración de fotografías personales antiguas o de baja resolución: `RealESRGAN_x4plus` o SeedVR2 3B amplían de 512x512 a 2048x2048 o 1024x1024 en un PC sin GPU, con tiempos de 108 s y 390 s respectivamente en un Core i5-12400 con 6 hilos.
- Ampliación de material de vídeo para edición doméstica: RelayVSR X2 escala vídeos a x2 en poco tiempo para su tamaño (20 s por imagen de 512x512 a 1024x1024 en CPU), adecuado para archivos familiares o contenido de resolución moderada.
- Preparación de ilustraciones y fan-art para impresión: `RealESRGAN_x4plus_anime_6B` lleva 512x512 a 2048x2048 en 35 s en CPU, manteniendo trazos limpios sin alucinar detalle.
- Mejora de miniaturas y assets web de baja resolución: `4xNomos2_hq_mosr` (26 s por imagen en CPU) ofrece una nitidez rápida sin introducir artefactos generados, ideal para pipelines por lotes.
- Jerarquía de calidad en producción: seleccionar MoSR o ESRGAN para grandes volúmenes con presupuesto de tiempo bajo, y reservar SeedVR2 3B para las imágenes clave donde importa la reconstrucción de detalle facial o capilar.
- Despliegue en equipos sin GPU (portátiles modestos, entornos de oficina): los modelos int8 de SeedVR2 y RelayVSR requieren aproximadamente 8 GB de RAM, lo que permite reescalado local sin servicios en la nube.
- Pipeline de preprocesado previo a modelos generativos: ampliar la imagen de entrada a modelos de difusión antes de aplicar `img2img`, usando los checkpoints de `models/upscale_models` para mejorar la base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta tiempos de inferencia en CPU (Core i5-12400, 6 hilos, sin tarjeta gráfica):

| Modelo | Entrada a salida | Tiempo |
|---|---|---|
| RelayVSR x2 int8 | 512x512 a 1024x1024 | 20 s |
| MoSR `4xNomos2_hq_mosr` | 512x512 a 1024x1024 | 26 s |
| SeedVR2 3B int8 | 512x512 a 1024x1024 | 390 s |
| `RealESRGAN_x4plus_anime_6B` | 512x512 a 2048x2048 | 35 s |
| `RealESRGAN_x4plus` | 512x512 a 2048x2048 | 108 s |

## Requisitos de hardware

- VRAM: no disponible en la model card; los datos publicados son de ejecución en CPU. Tamaño de los pesos: SeedVR2 3B int8 3,46 GB más VAE fp16 de 0,50 GB; RelayVSR X2 int8 5,22 GB más VAE fp32 de 0,13 GB; ESRGAN y MoSR entre 17 y 67 MB.
- RAM: SeedVR2 y RelayVSR necesitaron unos 8 GB de RAM en CPU.
- GPU recomendadas: no disponibles en la documentación; el empaquetado está pensado para PC convencional sin tarjeta gráfica.
- Cabe en GPU de consumo: los `.pth` de ESRGAN/MoSR sí por su tamaño reducido; la disponibilidad de los checkpoints int8 en GPU de consumo no está documentada y solo se verificaron en FrugalSDCPP.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux, gratis). Los `.pth` ya están incluidos en la aplicación. Los archivos int8 usan el layout `comfy_quant` (convrot) de ComfyUI, aunque solo se probaron en FrugalSDCPP. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelos).
- Latencia y throughput: según la tabla de tiempos anterior, ejecutando en CPU con 6 hilos; no hay datos de GPU ni de throughput en vídeo medido.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de salida | Reconstrucción de detalle | Licencia | Notas |
|---|---|---|---|---|---|
| `4xNomos2_hq_mosr` (MoSR) | no disponible (17 MB) | Imagen x4 | Baja: afina, no añade detalle | CC BY 4.0 | El más rápido para fotos limpias |
| `RealESRGAN_x4plus` | no disponible (67 MB) | Imagen x4 | Baja-media | BSD 3-Clause | Robusto con fotos de baja calidad |
| SeedVR2 3B int8 (ByteDance-Seed) | 3B | Imagen/vídeo | Alta: redibuja pelo, ojos y piel | Apache 2.0 | El más lento (390 s en CPU) |
| RelayVSR X2 int8 (lightx2v) | no disponible (5,22 GB) | Vídeo e imagen x2 | Media; sobre-enfoca algo las imágenes | Apache 2.0 | Rápido para su tamaño en tareas de vídeo |

No se dispone de comparativas cuantitativas de calidad (PSNR, SSIM, LPIPS) frente a estas alternativas.

## Limitaciones y advertencias

- Empaquetado no oficial: no está respaldado por los autores originales de SeedVR2, RelayVSR, Real-ESRGAN ni MoSR.
- Verificación limitada: los archivos int8 solo se comprobaron en FrugalSDCPP; no hay garantía de funcionamiento en otros entornos aunque usen el layout `comfy_quant`.
- Sin cuantización int4 por decisión explícita del autor para no perder detalle fino, lo que implica tamaños de disco mayores (3,46 GB y 5,22 GB).
- SeedVR2 y RelayVSR solo funcionan junto con su VAE correspondiente; usar el VAE equivocado o no incluirlo impide la inferencia.
- Riesgo de artefactos y de detalle inventado en modelos generativos como SeedVR2: el resultado puede diferir del original en rasgos finos.
- RelayVSR X2 sobre-enfoca ligeramente las imágenes fijas, por lo que no es la mejor opción para fotografía (la propia model card lo advierte).
- Licencias dispares por componente: cualquier uso comercial debe respetar Apache 2.0, BSD 3-Clause y CC BY 4.0 según el archivo empleado, y mantener las atribuciones (CC BY 4.0 exige atribución a Philip Hofmann).
- No hay información sobre sesgos, idiomas ni dominios fuera de fotografía e ilustración; no se documentan límites de resolución máxima ni de memoria para vídeos largos.
- Descargas y likes a cero en el momento de la ficha: sin evidencia de comunidad ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FrugalSDCPP/Upscalers
- Aplicación FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Modelo base SeedVR2 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- VAE de SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2/tree/main/vae
- Modelo base RelayVSR X2: https://huggingface.co/lightx2v/RelayVSR_X2
- VAE de RelayVSR: https://huggingface.co/lightx2v/RelayVSR_X2/tree/main
- `4xNomos2_hq_mosr` (Philip Hofmann / Helaman): https://github.com/Phhofm/models/releases/tag/4xNomos2_hq_mosr
- Real-ESRGAN v0.1.0: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.1.0
- Real-ESRGAN v0.2.2.4: https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.2.4
