# KBlueLeaf/LatentDragon-F32C128

## Resumen

LatentDragon-F32C128 es un autoencoder de imágenes (VAE) desarrollado por KBlueLeaf, pensado para sustituir al VAE estándar en pipelines de difusión. Su rasgo distintivo es un factor de submuestreo de 32x combinado con un latente de 128 canales: una imagen de 1024x1024 se comprime a un tensor de 32x32x128, lo que reduce drásticamente el coste computacional de los modelos generativos que operan sobre ese espacio latente. El modelo tiene 82 millones de parámetros (10,2M en el encoder y 71,8M en el decoder) y se distribuye bajo licencia Apache 2.0.

La arquitectura abandona la atención y la normalización por grupos en favor de bloques LatentMaid, que combinan una convolución depthwise 3x3 para mezclar información espacial con un MLP SwiGLU para mezclar canales. La red es completamente convolucional y no depende de estadísticas globales de la imagen, por lo que funciona a cualquier resolución múltiplo de 32. La API es compatible con `AutoencoderKL` de diffusers, lo que facilita su integración como reemplazo directo.

El modelo resulta relevante para quienes entrenan o ejecutan modelos de difusión latente y buscan un compromiso agresivo entre compresión y calidad de reconstrucción. Con un rFID de 0,30 en ImageNet 256, se sitúa cerca de VA-VAE (0,28) y por delante de SD-VAE, DC-AE y Qwen-Image, aunque por detrás de los VAE de 8x de FLUX (0,11 a 0,18). El autor anuncia la publicación próxima de un artículo en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional con bloques LatentMaid (depthwise 3x3 + SwiGLU), layer norm por posición, sin atención |
| Parametros totales | 82.046.083 (encoder 10,2M; decoder 71,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; el autor recomienda fp16 bajo `torch.autocast` y proyección de salida en fp32 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers, requiere `trust_remote_code=True`) |

Otros datos técnicos: submuestreo 32x (256x256 a 8x8; 1024x1024 a 32x32), 128 canales latentes, entrada y salida RGB en [-1, 1] con alto y ancho múltiplos de 32. Cómputo a 256x256: 9,4 GMACs en el encoder y 29,0 GMACs en el decoder. Tamaño del repositorio: 0,4 GB.

## Arquitectura y entrenamiento

El encoder y el decoder son pilas de bloques LatentMaid. Cada etapa del encoder comienza plegando bloques de 2x2 píxeles en canales, y cada etapa del decoder termina desplegándolos de nuevo, de modo que la anchura de canal crece a medida que la imagen se reduce. La profundidad se concentra donde la resolución es baja: 63M de los 72M de parámetros del decoder residen en sus dos etapas de menor resolución, mientras que el cómputo se reparte entre las etapas (unos 6,5 GMACs en cada una de las tres intermedias). El encoder concentra solo 10M de parámetros.

El bloque LatentMaid sustituye las dos convoluciones 3x3 del bloque estándar por una convolución depthwise 3x3 para mezclar espacio y un MLP SwiGLU para mezclar canales, que juntas factorizan la convolución completa. La normalización actúa por posición, de forma que la red no usa group norm ni atención. El peso KL del entrenamiento fue de 1e-6, lo que produce una posterior estrecha y recomienda usar `posterior.mode()` en lugar de muestreo. El `config.json` incluye estadísticas latentes (`latents_mean`, `latents_std` por canal, y `latents_mean_all` = -0,0005 y `latents_std_all` = 0,932 globales) medidas sobre validación de ImageNet a 256 px, junto con `scaling_factor` = 1.0. El repositorio incluye además `latent_stats.json` con estadísticas para distintos conjuntos y resoluciones. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que se usaron imágenes de anime y LAION-COCO como conjuntos in-domain.

## Capacidades

- Reconstrucción y compresión de imágenes RGB en un espacio latente de 128 canales con submuestreo 32x.
- Codificación (`encode`) que devuelve una `DiagonalGaussianDistribution` y decodificación (`decode`) con API idéntica a `AutoencoderKL` de diffusers.
- Funcionamiento a resolución arbitraria siempre que alto y ancho sean múltiplos de 32, gracias a su naturaleza completamente convolucional.
- Sustituto directo de VAEs en pipelines de difusión latente (entrenamiento de modelos generativos sobre el latente normalizado).
- Normalización latente mediante estadísticas por canal incluidas en la configuración.
- Ejecución en fp16 bajo autocast, con proyección de salida en fp32.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un componente de visión, no un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de difusión latente a alta resolución: al comprimir 1024x1024 a 32x32x128, el modelo generativo opera sobre 131.072 elementos latentes en lugar de millones de píxeles, reduciendo el coste de atención y memoria en cada paso de difusión.
- Sustitución del VAE en pipelines existentes de diffusers: al compartir la API de `AutoencoderKL`, se puede integrar en un pipeline ya montado cambiando únicamente el identificador del modelo y activando `trust_remote_code`.
- Generación de imágenes de anime: los resultados in-domain a 512 px (PSNR 33,96, SSIM 0,960, LPIPS VGG 0,031) indican una reconstrucción muy fiel en este dominio, adecuada para entrenar generadores especializados.
- Compresión de imágenes para almacenamiento o transmisión: el latente de 128 canales con submuestreo 32x ofrece una representación compacta y reconstruible, útil en pipelines donde el ancho de banda o el almacenamiento son limitados.
- Investigación en VAEs de alta compresión: sirve como línea base reproducible para comparar factores de submuestreo, canales latentes y arquitecturas sin atención en tareas de reconstrucción.
- Preprocesado en sistemas de edición o restauración de imágenes: la codificación y decodificación rápidas (9,4 y 29,0 GMACs a 256x256) permiten usarlo como etapa intermedia en herramientas interactivas.
- Evaluación de calidad de reconstrucción: las estadísticas latentes y las métricas publicadas por conjunto y resolución facilitan la comparación con otros VAEs en experimentos controlados.

## Benchmarks y rendimiento

Reconstrucción sobre 50.000 imágenes por fila, latente como media posterior, fp16, rFID contra las mismas imágenes redimensionadas:

| Datos | Tamaño | PSNR | SSIM | LPIPS (VGG) | LPIPS (Alex) | rFID |
|---|---|---|---|---|---|---|
| ImageNet val (held out) | 256 | 28,38 | 0,808 | 0,103 | 0,038 | 0,30 |
| ImageNet val (held out) | 512 | 30,89 | 0,846 | 0,109 | 0,039 | 0,14 |
| Anime, 50k (in-domain) | 256 | 29,71 | 0,924 | 0,047 | 0,021 | 0,47 |
| Anime, 50k (in-domain) | 512 | 33,96 | 0,960 | 0,031 | 0,012 | 0,13 |
| LAION-COCO, 50k (in-domain) | 256 | 30,62 | 0,904 | 0,055 | 0,022 | 0,26 |
| LAION-COCO, 50k (in-domain) | 512 | 33,26 | 0,924 | 0,051 | 0,020 | 0,12 |

Comparación cualitativa de rFID en ImageNet 256 citada por el autor: LatentDragon 0,30; VA-VAE 0,28; VAEs de 8x de FLUX entre 0,11 y 0,18; SD-VAE, DC-AE y Qwen-Image por debajo en calidad según la model card. No se proporcionan resultados de benchmarks de generación (FID de pipelines completos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 82M de parámetros, los pesos ocupan aproximadamente 164 MB en fp16 y unos 328 MB en fp32, a lo que se suma la activación según resolución.
- GPU recomendadas: cualquier GPU con soporte CUDA capaz de ejecutar diffusers; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por el reducido tamaño del modelo, aunque la información disponible no detalla requisitos mínimos por resolución.
- Opciones de despliegue: diffusers con `AutoModel.from_pretrained(..., trust_remote_code=True)`; requiere solo `torch` y `diffusers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VAE).
- Latencia y throughput: no disponibles como cifras absolutas; el autor indica que tanto encoder como decoder corren más rápido que otros VAEs públicos, con 9,4 GMACs (encoder) y 29,0 GMACs (decoder) a 256x256.

## Comparativa con modelos similares

| Modelo | Tipo | Submuestreo | Canales latentes | rFID ImageNet 256 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LatentDragon-F32C128 | VAE convolucional sin atención | 32x | 128 | 0,30 | Apache 2.0 | Hugging Face (diffusers) |
| VA-VAE | VAE para difusión | no disponible | no disponible | 0,28 | no disponible | no disponible |
| FLUX VAE (8x) | VAE para difusión | 8x | no disponible | 0,11 a 0,18 | no disponible | no disponible |
| SD-VAE | VAE para difusión | 8x | 4 | superior a 0,30 según la model card | no disponible | no disponible |
| DC-AE | Autoencoder profundo compacto | no disponible | no disponible | superior a 0,30 según la model card | no disponible | no disponible |
| Qwen-Image VAE | VAE para difusión | no disponible | no disponible | superior a 0,30 según la model card | no disponible | no disponible |

Los datos de comparación proceden de la literatura citada por el autor; las diferencias de checkpoint y protocolo entre fuentes pueden afectar a los valores.

## Limitaciones y advertencias

- La posterior es muy estrecha (peso KL de 1e-6), por lo que debe usarse `posterior.mode()`; el muestreo estocástico no es representativo.
- El `scaling_factor` es 1.0 y las estadísticas latentes dependen del dominio de datos; usar las de ImageNet para otros dominios puede degradar el entrenamiento de modelos generativos. El repositorio ofrece `latent_stats.json` con estadísticas por conjunto.
- El factor de submuestreo 32x implica una pérdida de detalle mayor que los VAEs de 8x; el propio autor sitúa su rFID por detrás de los VAEs de FLUX.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_latentdragon.py` antes de usarlo en producción.
- En fp16 debe ejecutarse bajo `torch.autocast("cuda", torch.float16)`; la proyección de salida siempre corre en fp32.
- Solo acepta entradas RGB en [-1, 1] con alto y ancho múltiplos de 32; no procesa texto ni otros formatos.
- No se detallan sesgos conocidos ni riesgos de alucinación (no genera contenido semántico, solo reconstruye), pero la información sobre composición del dataset de entrenamiento es escasa.
- El modelo se publicó con fecha de creación 2026-12-02 y cero descargas en el momento de la consulta; el soporte de la comunidad es aún limitado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y no se ofrece garantía alguna.

## Enlaces

- Hugging Face: https://huggingface.co/KBlueLeaf/LatentDragon-F32C128
- Repositorio del framework de entrenamiento: https://github.com/KohakuBlueleaf/LatentDragon
- Artículo en arXiv: anunciado como "coming soon", no disponible
