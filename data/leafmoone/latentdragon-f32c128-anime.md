# leafmoone/LatentDragon-F32C128-Anime

## Resumen

LatentDragon-F32C128-Anime es un VAE (autoencoder variacional) especializado en ilustracion anime, publicado por el usuario leafmoone como fine-tune de KBlueLeaf/LatentDragon-F32C128. No es un modelo texto-a-imagen: es el componente de compresion latente que se situaria por debajo de un modelo de difusion latente, encargado de convertir imagenes RGB en latentes de 128 canales y reconstruirlas. Su interes practico es que mejora la reconstruccion sobre ilustraciones anime manteniendo exactamente la misma geometria latente que el modelo original, por lo que es intercambiable sin reentrenar el UNet o DiT que lo acompanie.

La arquitectura es un autoencoder totalmente convolucional de 82.046.083 parametros, con cuello de botella KL y sin atencion. Comprime RGB `[B, 3, H, W]` a `[B, 128, H/32, W/32]`, una reduccion de 24:1 en numero de valores escalares. El checkpoint publicado corresponde al paso 25.000 de la etapa 2 (sharpening con critico ModernPatchGAN), no a la ejecucion experimental posterior con JEPA latente.

Es relevante porque los VAE de anime suelen reutilizar el de SDXL (8 canales, factor 8) con perdida de detalle fino en lineas y patrones de tramado. Este modelo ofrece un latente mas ancho (128 canales) y una compresion espacial mayor (factor 32), con mejores metricas de reconstruccion que el F32C128 oficial y que SDXL-VAE en el mismo protocolo, a costa de un latente mas caro de procesar en difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional completo con cuello de botella KL, sin atencion; convoluciones depthwise, normalizacion por posicion y SwiGLU |
| Parametros totales | 82.046.083 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF ni int8) |
| Idiomas soportados | no aplica (procesa imagenes; la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors sin prefijos, cargable con `diffusers.AutoModel` y `trust_remote_code=True` |
| Latente | 128 canales, factor de downsampling 32 (f32c128), compresion 24:1 |
| Resolucion de entrada | dimensiones divisibles por 32 (evaluado a 256 px y 512 px) |
| Modelo base | KBlueLeaf/LatentDragon-F32C128 (relacion: finetune) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El autoencoder mapea RGB en rango [-1, 1] a un latente de 128 canales con reduccion espacial de 32x. El codificador produce una distribucion posterior KL; en inferencia se usa la media posterior determinista (`latent_dist.mode()`). Los latentes se normalizan con `latents_mean` y `latents_std` de la configuracion antes de alimentar un modelo de difusion, y se desnormalizan antes de decodificar. El bloque de cuello de botella no usa atencion, lo que reduce coste y mantiene el modelo enteramente convolucional.

El entrenamiento se hizo en dos etapas sobre un flujo curado de aproximadamente 3 millones de ilustraciones anime de 18.917 artistas. La etapa 1 adapto el modelo durante 45.000 pasos con MSE, LPIPS, perdida de caracteristicas DINOv3, Semantic JEPA y Self-VF. La etapa 2 congelo codificador y cuello de botella y refino decodificador y cabeza con un critico ModernPatchGAN. El autor selecciono el paso 25.000 de la etapa 2 por su menor FID de reconstruccion, aunque el checkpoint pre-GAN retenia mas fidelidad de pixel (PSNR 29,82 frente a 29,45). Las estadisticas latentes publicadas son media -0,001406 y desviacion 0,869923 a 256 px, y media -0,002092 y desviacion 0,844927 a 512 px.

## Capacidades

- Codificacion de imagenes RGB a latentes de 128 canales con factor 32 y decodificacion de vuelta a RGB.
- Reconstruccion de ilustraciones anime con preservacion de detalle fino (lineas, tramados, degradados).
- Interoperabilidad directa con el ecosistema diffusers mediante `AutoModel.from_pretrained` y `trust_remote_code=True`.
- Normalizacion y desnormalizacion de latentes integrada en la configuracion, lista para encadenar con un modelo de difusion latente.
- Extraccion de representacion semantica: una sonda lineal sobre el latente predice caracteristicas DINOv3 ViT-B con R² 0,0993 frente a 0,0515 del modelo oficial.
- No soporta generacion de texto, tool calling, agentes, vision-lenguaje ni audio; es exclusivamente un componente de compresion de imagen.
- No incluye capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Sustitucion directa del VAE en un pipeline de difusion latente para anime: al mantener la misma geometria f32c128 que el modelo base, se puede intercambiar el checkpoint sin reentrenar el UNet o DiT y obtener mejor reconstruccion final de la imagen generada.
- Entrenamiento de modelos de difusion latente especializados en anime: el VAE define el espacio latente donde se entrena el generador; un latente con mejor fidelidad y mejor alineacion semantica (sonda DINOv3) reduce el trabajo que debe hacer el modelo generativo.
- Compresion de datasets de ilustracion para almacenamiento o transporte: 24:1 menos valores escalares permite guardar latentes en lugar de pixeles cuando el objetivo es reconstruir despues, aunque el ahorro real de fichero depende del codificador de entropia aplicado.
- Preprocesado de pipelines de edicion o inpainting sobre anime: codificar la imagen a latente, aplicar la modificacion en espacio latente y decodificar con un VAE afinado al dominio evita artefactos tipicos de VAEs entrenados en fotografia.
- Investigacion sobre representaciones latentes: el modelo sirve como banco de pruebas para medir que informacion retiene un cuello de botella de 128 canales, con sondas lineales y grafos de vecinos espaciales documentados por el autor.
- Superresolucion o restauracion en dos fases: usar el VAE como codificador y decodificador de una red de mejora que opere en latente, aprovechando la evaluacion a 512 px (PSNR 32,3754, SSIM 0,95760) como referencia de calidad de reconstruccion.
- Evaluacion comparativa de VAEs para anime: el repositorio incluye protocolos y metricas reproducibles (PSNR, SSIM, LPIPS, DINOv3, rFID) que permiten comparar candidatos en el mismo conjunto de validacion separado por artista.

## Benchmarks y rendimiento

Validacion separada por artista, 5.000 imagenes a 256 px, mismo split completo en ambas filas. rFID es FID de reconstruccion, no de generacion incondicional.

| Checkpoint | PSNR ↑ | SSIM ↑ | rFID (5k) ↓ |
|---|---:|---:|---:|
| Etapa 1, alineamiento semantico (45k) | 29,82 | 0,9329 | 2,6527 |
| Etapa 2 publicada, sharpening (25k) | 29,45 | 0,9297 | 2,3494 |

Mismas 1.000 imagenes reservadas, 256 px, bf16. Las dos primeras filas son la comparacion de arquitectura equivalente.

| Modelo | Latente | Compresion | Parametros | PSNR ↑ | SSIM ↑ | LPIPS ↓ | DINOv3 ↓ | rFID (1k) ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| F32C128-Anime (esta publicacion) | f32c128 | 24:1 | 82,05M | 29,35 | 0,9279 | 0,0425 | 0,000125 | 7,70 |
| F32C128 oficial | f32c128 | 24:1 | 82,05M | 28,81 | 0,9206 | 0,0468 | 0,000134 | 8,10 |
| SDXL-VAE (fix fp16 de madebyollin) | f8c4 | 48:1 | 83,65M | 26,38 | 0,8789 | 0,0760 | 0,000261 | 12,31 |
| SD-VAE-ft-mse | f8c4 | 48:1 | 83,65M | 25,81 | 0,8570 | 0,0878 | 0,000322 | 14,05 |
| Qwen-Image VAE | f8c16 | 12:1 | 126,9M | 33,30 | 0,9660 | 0,0216 | 0,000106 | 7,35 |
| FLUX.2 VAE | f8c32 | 6:1 | 83,82M | 35,53 | 0,9808 | 0,0112 | 0,000076 | 3,31 |

Evaluacion a 512 px sobre 289 ilustraciones de 27 shards separados por artista, recorte central cuadrado, media posterior determinista y autocast bf16 en RTX 4060.

| Modelo | PSNR (dB) ↑ | SSIM ↑ |
|---|---:|---:|
| F32C128 oficial | 31,6315 | 0,95128 |
| F32C128-Anime | 32,3754 | 0,95760 |

Sonda de representacion sobre 512 imagenes reservadas (mapa lineal del latente de 128 canales a DINOv3 ViT-B de 768 canales).

| Sonda | F32C128 oficial | F32C128-Anime |
|---|---:|---:|
| R² de sonda lineal ↑ | 0,0515 | 0,0993 |
| Coseno de sonda lineal ↑ | 0,5919 | 0,6119 |
| Pearson del grafo de coseno de parches ↑ | 0,2962 | 0,3843 |
| Distorsion de geometria del cuello de botella ↓ | 0,1537 | 0,0493 |
| R² de contexto de vecinos espaciales enmascarados ↑ | 0,0876 | 0,1764 |

## Requisitos de hardware

- El modelo tiene 82 millones de parametros, aproximadamente 164 MB en fp32 y 82 MB en bf16; el repositorio completo ocupa 0,3 GB.
- VRAM para inferencia: el autor ejecuto la evaluacion a 512 px en una NVIDIA RTX 4060 con autocast bf16. Para lotes de una imagen a 512 px, la VRAM necesaria es de pocos cientos de MB, dominada por activaciones, no por pesos.
- Cabe en cualquier GPU consumer con al menos 4 GB de VRAM, e incluso en CPU para imagenes pequenas; no requiere A100 ni H100.
- El coste real depende de la resolucion: el latente a 512 px es `[1, 128, 16, 16]`, y a 1024 px `[1, 128, 32, 32]`; resoluciones mayores multiplican las activaciones del decodificador.
- Despliegue: `diffusers.AutoModel` con `trust_remote_code=True` es la via documentada. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje; para servir el VAE habria que envolverlo en un servicio propio (por ejemplo FastAPI o TorchServe).
- Latencia y throughput: no disponibles. El autor solo documenta la GPU usada en la evaluacion, sin cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Latente | Compresion | PSNR 256 px ↑ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| LatentDragon-F32C128-Anime | 82,05M | f32c128 | 24:1 | 29,35 | Apache 2.0 | Hugging Face, diffusers con custom code |
| LatentDragon-F32C128 (oficial) | 82,05M | f32c128 | 24:1 | 28,81 | no disponible en la informacion | Hugging Face |
| SDXL-VAE (fix fp16) | 83,65M | f8c4 | 48:1 | 26,38 | no disponible en la informacion | Ampliamente integrado en diffusers y Automatic1111 |
| SD-VAE-ft-mse | 83,65M | f8c4 | 48:1 | 25,81 | no disponible en la informacion | Estandar en Stable Diffusion 1.x/2.x |
| Qwen-Image VAE | 126,9M | f8c16 | 12:1 | 33,30 | no disponible en la informacion | Hugging Face |
| FLUX.2 VAE | 83,82M | f8c32 | 6:1 | 35,53 | no disponible en la informacion | Hugging Face |

La comparacion directa solo es valida con F32C128 oficial, que comparte arquitectura y factor de compresion. Frente a SDXL-VAE y SD-VAE, el modelo gana en PSNR y SSIM pero no es intercambiable sin adaptar el generador, porque el numero de canales y el factor espacial difieren. Qwen-Image y FLUX.2 logran mejor reconstruccion a costa de latentes mas grandes (menor compresion) y, en el caso de FLUX.2, de un VAE de otra familia.

## Limitaciones y advertencias

- Es un VAE, no un generador: no produce imagenes desde texto ni desde ruido por si mismo; necesita un modelo de difusion latente entrenado sobre su misma geometria f32c128.
- El checkpoint publicado es el paso 25.000 de la etapa 2, elegido por menor rFID; el checkpoint pre-GAN tenia mayor PSNR (29,82 frente a 29,45) y puede ser preferible si prima la fidelidad de pixel sobre la nitidez perceptual.
- El dominio es exclusivamente ilustracion anime; el comportamiento en fotografia, documentos, capturas de pantalla o arte no anime no esta documentado y probablemente degrade.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo del repositorio; el autor recomienda inspeccionarlo y fijar una revision concreta en produccion.
- Las dimensiones de entrada deben ser divisibles por 32; no se documenta manejo de resoluciones arbitrarias ni de relaciones de aspecto extremas.
- Riesgo de artefactos en texto dentro de la imagen, patrones repetitivos finos y estructuras simetricas, habitual en VAEs con compresion espacial alta (factor 32).
- La licencia Apache 2.0 permite uso comercial, pero el entrenamiento uso un dataset de aproximadamente 3 millones de ilustraciones de 18.917 artistas cuya procedencia y derechos no se detallan en la model card; conviene evaluar el riesgo legal del dataset de origen.
- Sesgos de estilo: al estar afinado sobre un flujo curado de anime, puede favorecer ciertos estilos, paletas y epocas presentes en el dataset y reconstruir peor estilos minoritarios.
- No hay datos publicados de latencia, throughput ni consumo de VRAM por resolucion; las estimaciones de hardware deben validarse en el entorno de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leafmoone/LatentDragon-F32C128-Anime
- Modelo base: https://huggingface.co/KBlueLeaf/LatentDragon-F32C128
- Modulo de inferencia upstream: https://huggingface.co/KBlueLeaf/LatentDragon-F32C128/blob/ba8060c220dac9e4e234537a03cff6fa8b96cd05/modeling_latentdragon.py
- Estadisticas latentes del repositorio: latent_stats.json (incluido en el repositorio del modelo)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
