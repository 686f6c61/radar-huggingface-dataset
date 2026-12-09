# AcademiaSD/TAE_Ideogram

## Resumen

TAE_Ideogram es un autoencoder minúsculo (Tiny AutoEncoder, estilo TAESD) desarrollado por AcademiaSD que actúa como decodificador de previsualización para los modelos de generación de imagen Ideogram 4.x dentro de ComfyUI. No es un modelo generativo: es una pieza auxiliar que convierte los latentes que produce el sampler en una imagen RGB aproximada, mucho más nítida que la previsualización por defecto de ComfyUI (Latent2RGB), sin necesidad de cargar el VAE completo.

El problema que resuelve es concreto y operativo: mientras se ejecuta un muestreo de Ideogram 4.x, ComfyUI muestra una proyección lineal de 128 a 3 canales que resulta borrosa y con bloques, lo que dificulta evaluar si la generación va por buen camino. Este decodificador, destilado del VAE real de Ideogram 4.x, ofrece una previsualización con 20,1 dB de PSNR frente a los 16,6 dB de Latent2RGB en una muestra de 62 fotografías de 512×512.

Técnicamente es un decoder plano de 1,66 millones de parámetros y 3,3 MB en fp16, con una arquitectura de convoluciones y cuatro etapas de upsampling que amplía el latente 16× hasta RGB. Trabaja directamente en el espacio latente `Flux2` de ComfyUI (128 canales a 1/16 de resolución, ya en el espacio `x0` del sampler), por lo que no requiere escalado adicional. Su relevancia es práctica: acelera la iteración en flujos de trabajo de text-to-image con Ideogram 4.x en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny AutoEncoder (TAESD), decoder convolucional plano: Clamp → conv → 4 × (3 bloques + 2× upsample + conv) → bloque → conv, ancho 64, upscale 16× |
| Parametros totales | 1,66 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el archivo publicado es fp16 |
| Idiomas soportados | no disponible (no procesa texto; los tags de la model card no listan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`TAE_IDEOGRAM_AcademiaSD.safetensors`) |
| Entrada | latentes de Ideogram 4.x, 128 canales a 1/16 de resolución (formato `Flux2`, espacio `x0`) |
| Salida | RGB a 16× la resolución del latente, rango [0, 1] |
| Tamano del archivo | 3,3 MB (fp16) |
| Pasos de entrenamiento | 30.000 |
| PSNR | 20,1 dB (frente a 16,6 dB de Latent2RGB; 62 fotos de stock a 512×512) |
| Libreria / integracion | comfyui (nodo Model Preview Override de ComfyUI-KJNodes) |

## Arquitectura y entrenamiento

El modelo es un decodificador TAESD plano con ancho 64 y cuatro etapas de upsampling 2×, lo que da un factor total de 16× respecto a la resolución del latente. La secuencia es Clamp, convolución inicial, cuatro bloques de tres convoluciones cada uno intercalados con upsampling y convolución, un bloque final y una convolución de salida a 3 canales. No incluye encoder: es exclusivamente decoder.

Se entrenó por destilación tomando como profesor el VAE de Ideogram 4.x, que según la model card emplea la arquitectura del VAE de FLUX.2 con las estadísticas latentes propias de Ideogram 4.x. El entrenamiento se realizó en 30.000 pasos. El modelo opera directamente en el formato latente `Flux2` de ComfyUI (128 canales, ya en el espacio `x0` del sampler), de modo que no necesita ninguna transformación de escala entre la salida del sampler y la entrada del decodificador. No se documentan detalles sobre el dataset de destilación, el uso de RLHF/DPO (no aplica a este tipo de modelo) ni innovaciones como decodificación especulativa.

## Capacidades

- Decodificación de latentes de Ideogram 4.x a previsualizaciones RGB nítidas durante el muestreo.
- Previsualización en tiempo real en ComfyUI mediante el nodo Model Preview Override de ComfyUI-KJNodes.
- Mejora medible de fidelidad visual frente a Latent2RGB: 20,1 dB de PSNR frente a 16,6 dB en la muestra de evaluación.
- Compatibilidad con modelos de Ideogram 4.x cuyo VAE use las estadísticas latentes de Ideogram 4.x.
- Funcionamiento sin el VAE completo, lo que reduce el coste de memoria y de cómputo de la previsualización.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- No dispone de encoder: no puede invertir imágenes a latentes.

## Casos de uso

- Iteración rápida en ComfyUI con Ideogram 4.x: durante el muestreo, el nodo de previsualización muestra una imagen aproximada en lugar de la proyección borrosa de Latent2RGB, lo que permite abortar generaciones mal encaminadas sin esperar al decode completo del VAE.
- Ajuste de prompts y semillas: al ver una previsualización fiel, el usuario puede comparar variaciones de prompt y semilla con menos ciclos de decode completo, acelerando el refinado creativo.
- Depuración de pipelines de text-to-image: si la previsualización aparece coherente pero el resultado final no, el problema está en el VAE o en el decode; si la previsualización ya es incorrecta, el problema está antes del sampler.
- Flujos de trabajo con recursos limitados: al sustituir el VAE completo por un decoder de 3,3 MB para la previsualización, se libera VRAM para el modelo principal en GPUs de gama media.
- Monitorización de batches largos: en generación por lotes, la previsualización ligera permite supervisar el progreso sin cargar el VAE en cada paso.
- Integración en herramientas de terceros basadas en ComfyUI: cualquier front-end o automatización que use el grafo de ComfyUI puede insertar el nodo Model Preview Override y beneficiarse de la previsualización nítida.
- Formación y demostraciones: en talleres o tutoriales sobre Ideogram 4.x, la previsualización clara facilita explicar el proceso de muestreo paso a paso.

## Benchmarks y rendimiento

| Metrica | TAE_Ideogram | Latent2RGB (por defecto en ComfyUI) |
|---|---|---|
| PSNR frente a la foto original (62 fotos de stock, 512×512) | 20,1 dB | 16,6 dB |

La model card indica que el PSNR se mide contra la fotografía original, por lo que incluye también la pérdida inherente del propio VAE. No se han publicado resultados de otros benchmarks (FID, LPIPS, SSIM) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el archivo pesa 3,3 MB en fp16 y el grafo de decodificación es mínimo.
- GPU recomendadas: cualquier GPU compatible con ComfyUI, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el cuello de botella es el modelo generativo, no este decoder.
- Cabe holgadamente en cualquier GPU de consumo e incluso en iGPU con ComfyUI.
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-KJNodes (nodo Model Preview Override). El método TAESD integrado de ComfyUI no detecta este archivo porque para el formato latente `Flux2` busca `taef2_decoder`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un coste despreciable frente al paso de muestreo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAE_Ideogram (AcademiaSD) | Decoder TAESD para Ideogram 4.x | 1,66 M | Previsualizacion de latentes Ideogram 4.x | Apache 2.0 | Hugging Face (AcademiaSD) |
| TAE_Flux2 (AcademiaSD) | Decoder TAESD para FLUX.2 / Ideogram 4.0 | no disponible | Previsualizacion de latentes FLUX.2 e Ideogram 4.0 | no disponible | Hugging Face (AcademiaSD) |
| Latent2RGB (integrado en ComfyUI) | Proyeccion lineal 128→3 | no aplica | Previsualizacion generica | parte de ComfyUI | Incluido en ComfyUI |
| TAESD original (madebyollin) | Decoder TAESD para SD | no disponible | Previsualizacion de latentes SD | no disponible | GitHub / Hugging Face |

La diferencia clave frente a Latent2RGB es la fidelidad (20,1 dB frente a 16,6 dB) y frente a TAE_Flux2 es el espacio latente objetivo: este modelo está entrenado y probado solo con el VAE de Ideogram 4.x.

## Limitaciones y advertencias

- Solo sirve para previsualizar: la imagen final debe decodificarse con el VAE real de Ideogram 4.x.
- Es únicamente decoder; no existe encoder, por lo que no puede usarse para inversión de imágenes.
- Entrenado y probado exclusivamente con el VAE de Ideogram 4.x; no se garantiza su funcionamiento con otros VAEs.
- Para FLUX.2, FLUX.2 Klein e Ideogram 4.0 hay que usar TAE_Flux2_AcademiaSD en su lugar.
- El método TAESD integrado de ComfyUI no carga este archivo (busca `taef2_decoder` para el formato `Flux2`); es obligatorio usar el nodo Model Preview Override de ComfyUI-KJNodes.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no genera contenido semántico propio; hereda las características del modelo generativo que previsualiza.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de Ideogram 4.x y del VAE subyacente, que son independientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es de 0,0 GB; se trata de una publicación muy reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AcademiaSD/TAE_Ideogram
- TAE_Flux2_AcademiaSD: https://huggingface.co/AcademiaSD/TAE_Flux2_AcademiaSD
- Arquitectura TAESD original: https://github.com/madebyollin/taesd
- ComfyUI-KJNodes (nodo Model Preview Override): https://github.com/kijai/ComfyUI-KJNodes
- YouTube de AcademiaSD: https://www.youtube.com/@Academia_SD
- X / Twitter de AcademiaSD: https://twitter.com/Academia_S_D
- Discord de AcademiaSD: https://discord.gg/Syuaduy678
- Ko-fi de AcademiaSD: https://ko-fi.com/academiasd
