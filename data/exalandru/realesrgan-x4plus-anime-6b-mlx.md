# exalandru/RealESRGAN-x4plus-anime-6B-MLX

## Resumen

RealESRGAN-x4plus-anime-6B-MLX es una conversion no oficial del checkpoint `RealESRGAN_x4plus_anime_6B.pth` de Real-ESRGAN al formato MLX (Apple Silicon), publicada por el usuario exalandru bajo el paraguas de su herramienta Quantum Suite. El modelo original, desarrollado por Xintao Wang et al. y publicado en ICCVW 2021, es un superresolutor ciego (blind super-resolution) especializado en ilustracion y anime que escala imagenes por un factor de 4. Esta version concreta no introduce cambios de arquitectura ni reentrenamiento: es una conversion determinista de pesos float32 a float16 y reordenacion de tensores al layout de MLX.

La relevancia de este repositorio es practica: permite ejecutar el upscaler de anime mas extendido de la comunidad dentro del ecosistema MLX sobre Apple Silicon, con un consumo de memoria muy bajo (pico medido de aproximadamente 1,4 GB para una salida de 1024x1024). No es un modelo de lenguaje ni un transformer generativo: es una red convolucional RRDBNet de 4,5 millones de parametros, por lo que las secciones de esta ficha relativas a contexto, tokens, tool calling o benchmarks de LLM no aplican y se marcan como no disponibles.

El repositorio tiene un tamano de 0,0 GB declarado en el Hub (el unico fichero de pesos pesa 8.953.054 bytes) y cero descargas en el momento de la consulta. La licencia es BSD 3-Clause, heredada del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RRDBNet (6 bloques residuales en residual densos, 64 features, 32 canales de crecimiento) |
| Parametros totales | 4,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; el unico variante publicado es float16 sin cuantizar |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | BSD 3-Clause (Copyright (c) 2021 Xintao Wang) |
| Formato de pesos | safetensors (float16, layout MLX, 192 tensores, 8.953.054 bytes) |
| Factor de escala | x4 |
| Entrada / salida | imagen a imagen (pipeline image-to-image) |
| Libreria | MLX |
| Memoria unificada recomendada | 4 GB (pico medido ~1,4 GB para salida 1024x1024) |

## Arquitectura y entrenamiento

La arquitectura es RRDBNet, la red del paper Real-ESRGAN: una pila de bloques residuales en residual densos (RRDB) con 6 bloques, 64 canales de features y 32 canales de crecimiento por capa densa, seguida de modulos de upsampling para el factor x4. El modelo original se entreno con datos sinteticos puros para superresolucion ciega de imagenes del mundo real, segun la metodologia descrita en el paper de Wang et al. (ICCVW 2021); la variante `anime_6B` esta ajustada especificamente para ilustracion y anime.

Esta publicacion concreta no incluye entrenamiento, fine-tuning ni merging. La conversion, realizada con el script `models/realesrgan/convert.py` del tooling QuantumPublish, consistio en: ordenar tensores por nombre sin renombrarlos, convertir todos los tensores de float32 a float16 y transponer los pesos de convolucion 4-D del layout PyTorch `[out, in, kH, kW]` al layout MLX `[out, kH, kW, in]` sin alterar valores. El proceso es determinista y produce 192 tensores. El checkpoint de origen es `RealESRGAN_x4plus_anime_6B.pth` del release v0.2.2.4 del repositorio GitHub de xinntao, con SHA-256 `f872d837d3c90ed2e05227bed711af5671a6fd1c9f7d7e91c911a61f155e99da` y 17.938.799 bytes.

## Capacidades

- Superresolucion de imagenes con factor de escala x4 sobre ilustracion, anime y dibujo.
- Restauracion ciega de artefactos propios de imagen comprimida o de baja calidad, segun el diseno del modelo original.
- Procesamiento de imagen a imagen en el pipeline `image-to-image`.
- Ejecucion nativa en Apple Silicon mediante MLX (CPU/GPU unificada).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision general, audio ni modo thinking.

## Casos de uso

- Escalado de ilustraciones para impresion: ampliar un boceto o render de 512x512 a 2048x2048 antes de enviarlo a imprenta, aprovechando el factor x4 nativo y el ajuste especifico a anime.
- Limpieza de arte de fan y webcomics: recuperar lineas y tramados en imagenes JPEG comprimidas de publicaciones web, donde el modelo esta entrenado para degradaciones de mundo real.
- Preparacion de assets para juegos indie: generar versiones de alta resolucion de sprites y arte 2D para pantallas de alta densidad sin redibujar manualmente.
- Previsualizacion rapida en Mac: integrar el modelo en un flujo de trabajo local sobre Apple Silicon con 4 GB de memoria unificada, sin GPU dedicada ni servicios en la nube.
- Restauracion de scans de manga o doujinshi: aumentar la resolucion de paginas escaneadas a baja calidad antes de OCR o archivo.
- Prototipado de pipelines de upscaling: usar el modelo como primer paso barato (4,5 M de parametros) antes de un refinador generativo mayor en un pipeline de dos etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es funcional: un recorte de foto de 256x256 se escalo a 1024x1024 a traves del motor de la app Quantum, verificando que la salida era finita y distinta de un redimensionado bicubico. No hay evaluacion de calidad (PSNR, SSIM, LPIPS) publicada en esta ficha.

## Requisitos de hardware

- Memoria unificada recomendada: 4 GB; pico medido de aproximadamente 1,4 GB para una salida de 1024x1024.
- Plataforma objetivo: Apple Silicon (MLX). Los pesos estan en layout MLX y no se cargan directamente en PyTorch; para PyTorch deben usarse los pesos originales del release de Real-ESRGAN.
- GPU dedicadas (A100, H100, RTX 4090): no aplica a esta conversion, pensada para MLX; en CUDA se usaria el checkpoint original `.pth`.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Despliegue: cargado por las apps de Quantum Suite a traves de su almacen de modelos compartido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de vision convolucional).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RealESRGAN-x4plus-anime-6B-MLX (esta ficha) | 4,5 M | x4 | safetensors float16, MLX | BSD 3-Clause | Hugging Face (repo de terceros) |
| RealESRGAN_x4plus_anime_6B original | 4,5 M | x4 | PyTorch `.pth` float32 | BSD 3-Clause | Release de GitHub de xinntao |
| RealESRGAN_x4plus (general) | ~16,7 M | x4 | PyTorch `.pth` | BSD 3-Clause | Release de GitHub de xinntao |
| Real-ESRGAN x2plus | ~16,7 M | x2 | PyTorch `.pth` | BSD 3-Clause | Release de GitHub de xinntao |

Las cifras de parametros de las variantes generales y x2plus no estan confirmadas en la informacion proporcionada y deben verificarse en el repositorio original. No se dispone de comparativas de calidad (PSNR/SSIM) en esta ficha.

## Limitaciones y advertencias

- No es un release oficial de los autores de Real-ESRGAN; es una conversion de terceros. Para produccion conviene evaluar los pesos originales.
- Pesos en float16: puede haber una perdida de precision marginal frente al checkpoint float32 original, no cuantificada en la model card.
- Especifico para anime e ilustracion; su uso sobre fotografia real puede dar resultados inferiores al modelo general `RealESRGAN_x4plus`.
- Solo factor x4; no hay variantes x2 ni x8 en este repositorio.
- Dependencia de MLX: no es portable a CUDA ni a PyTorch sin reconvertir los pesos.
- Riesgo de artefactos y alucinacion de detalle en texturas finas o caras pequenas, inherente a los superresolutores ciegos; no hay evaluacion publicada que lo cuantifique.
- Sin datos sobre sesgos: no se documenta analisis de sesgo demografico ni de estilo.
- Licencia BSD 3-Clause: permite uso comercial con atribucion y sin endoso; conservar el aviso de copyright de Xintao Wang y el fichero NOTICE.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/RealESRGAN-x4plus-anime-6B-MLX
- Repositorio original de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Release del checkpoint de origen (v0.2.2.4): https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.2.4
- Descarga directa del checkpoint original: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth
- Paper (ICCVW 2021): https://arxiv.org/abs/2107.10833
