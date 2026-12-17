# AliceTachikawa/sdxl-vae

## Resumen

SDXL-VAE es el autoencoder variacional (VAE) que acompaña a SDXL, el modelo de difusión latente de Stability AI para generación de imágenes. No es un modelo de lenguaje ni un generador de texto: su función es codificar imágenes a un espacio latente de 8 canales y decodificarlas de vuelta a píxeles, actuando como pieza fija del pipeline de difusión. La model card describe que la composición semántica la realiza el modelo de difusión, mientras que el VAE se encarga de los detalles locales de alta frecuencia.

Técnicamente es un `AutoencoderKL` con arquitectura de autoencoder convolucional (la misma del VAE original de Stable Diffusion, `kl-f8`), pero reentrenado con un tamaño de lote mucho mayor (256 frente a 9) y con seguimiento de pesos mediante media móvil exponencial (EMA). El resultado mejora las métricas de reconstrucción respecto al VAE original y al `ft-MSE`.

La ficha corresponde a la réplica publicada por el usuario AliceTachikawa (`AliceTachikawa/sdxl-vae`), con 83.653.863 parámetros, licencia MIT y formato safetensors. Su relevancia práctica es directa: cualquier pipeline de SDXL que necesite decodificación de latentes de mayor fidelidad puede sustituir el VAE por defecto por este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKL (autoencoder convolucional, espacio latente de 8 canales, factor de reduccion 8) |
| Parametros totales | 83.653.863 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKL` de la libreria `diffusers`, con la misma arquitectura que el VAE de Stable Diffusion original (`kl-f8`): un encoder convolucional que comprime la imagen a un latente de 8 canales con factor de reduccion espacial 8, y un decoder simetrico que reconstruye la imagen. Segun la model card, el entrenamiento se realizo con un batch size de 256 (frente a 9 del VAE original) y con EMA de los pesos, lo que produce reconstrucciones mas fieles.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste adicionales; la model card solo documenta la comparativa de metricas de reconstruccion frente a `kl-f8` original y `ft-MSE`. El modelo se usa como componente fijo del pipeline SDXL: el VAE no se entrena junto con el modelo de difusion durante la inferencia.

## Capacidades

- Codificacion y decodificacion de imagenes en el espacio latente de SDXL (8 canales, factor 8).
- Mejora de detalles locales de alta frecuencia en imagenes generadas por difusion latente.
- Integracion directa en pipelines `diffusers` mediante el argumento `vae` de `StableDiffusionPipeline`.
- Compatibilidad con el ecosistema de Stable Diffusion (safetensors, diffusers).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un componente de vision generativa.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Mejora de calidad en pipelines SDXL: sustituir el VAE por defecto por este autoencoder para obtener reconstrucciones con mayor PSNR y SSIM (24,7 frente a 23,4 en PSNR sobre COCO 2017), lo que se traduce en menos artefactos en detalles finos.
- Generacion de imagenes en produccion con diffusers: cargar el VAE con `AutoencoderKL.from_pretrained` y pasarlo como argumento `vae` a `StableDiffusionPipeline`, sin cambiar el resto del pipeline.
- Fine-tuning de modelos de difusion: usar este VAE como espacio latente fijo al entrenar adaptadores (LoRA, textual inversion) sobre SDXL, aprovechando su mejor fidelidad de reconstruccion.
- Investigacion en compresion de imagenes: emplear el encoder/decoder como referencia de reconstruccion en experimentos de compresion latente, comparando con `kl-f8` y `ft-MSE`.
- Evaluacion comparativa de VAEs: reproducir la tabla de la model card (rFID, PSNR, SSIM, PSIM sobre COCO 2017 a 256x256) para validar sustituciones en un pipeline propio.
- Despliegue en entornos con requisitos de licencia permisiva: al estar bajo MIT, puede integrarse en productos comerciales sin las restricciones de otros componentes de SDXL.

## Benchmarks y rendimiento

La model card incluye una evaluacion de reconstruccion sobre COCO 2017 (256x256, validacion, 5000 imagenes):

| Modelo | rFID | PSNR | SSIM | PSIM |
|---|---|---|---|---|
| SDXL-VAE | 4,42 | 24,7 +/- 3,9 | 0,73 +/- 0,13 | 0,88 +/- 0,27 |
| Original (kl-f8) | 4,99 | 23,4 +/- 3,8 | 0,69 +/- 0,14 | 1,01 +/- 0,28 |
| ft-MSE | 4,70 | 24,5 +/- 3,7 | 0,71 +/- 0,13 | 0,92 +/- 0,27 |

No se han publicado en la informacion disponible resultados de benchmarks de generacion de imagenes (FID, CLIP score, etc.) para este VAE, ya que su evaluacion se limita a metricas de reconstruccion.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 83,6 millones de parametros; en fp32 ocupa aproximadamente 335 MB de pesos, y en fp16 unos 167 MB. La VRAM real depende sobre todo de la resolucion de la imagen y del pipeline de difusion que lo acompaña.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el VAE aislado; en pipelines SDXL completos se recomienda 8-12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas para el VAE aislado.
- Opciones de despliegue: `diffusers` (libreria principal), integracion en pipelines de Stable Diffusion; no se documentan variantes GGUF ni soporte en llama.cpp/Ollama (no aplica a un VAE).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Reconstruccion (PSNR COCO 256) | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-VAE (esta ficha) | 83,6 M | AutoencoderKL, 8 canales | MIT | 24,7 | Hugging Face, diffusers |
| VAE original kl-f8 | no disponible | AutoencoderKL, 8 canales | no disponible | 23,4 | ommer-lab.com |
| VAE ft-MSE | no disponible | AutoencoderKL, 8 canales | no disponible | 24,5 | Hugging Face (stabilityai) |

Los tres comparten arquitectura y espacio latente de 8 canales; SDXL-VAE obtiene el mejor PSNR y SSIM de la comparativa, mientras que el VAE original presenta un PSIM mas alto (1,01 frente a 0,88). No se dispone de datos de parametros ni de licencia de los dos modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier uso en ese sentido es inadecuado.
- La evaluacion publicada se limita a metricas de reconstruccion sobre COCO 2017 a 256x256; no hay datos de rendimiento en resoluciones mayores ni en dominios distintos.
- El repositorio es una replica de un tercero (AliceTachikawa) con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al original de Stability AI antes de usarlo en produccion.
- La model card original usa la ruta `stabilityai/sdxl-vae`; la ficha corresponde a una copia con licencia MIT declarada, pero no se documenta si los pesos son identicos a los originales.
- Riesgo de artefactos en reconstruccion en imagenes con detalles muy finos o texto pequeno, inherente a la compresion con factor 8.
- No se documentan sesgos ni limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/AliceTachikawa/sdxl-vae
- Modelo original de referencia: https://huggingface.co/stabilityai/sdxl-vae
- SDXL base 0.9: https://huggingface.co/stabilityai/stable-diffusion-xl-base-0.9
- Paper de difusion latente: https://arxiv.org/abs/2112.10752
- Repositorio Stable Diffusion: https://github.com/CompVis/stable-diffusion
- VAE original kl-f8: https://ommer-lab.com/files/latent-diffusion/kl-f8.zip
- VAE ft-MSE: https://huggingface.co/stabilityai/sd-vae-ft-mse-original/resolve/main/vae-ft-mse-840000-ema-pruned.ckpt
