# AcademiaSD/TAE_Flux2_AcademiaSD

## Resumen

TAE_Flux2_AcademiaSD es un decodificador Tiny AutoEncoder (estilo TAESD) destilado del VAE de FLUX.2 y publicado por AcademiaSD. No es un modelo generativo: es un componente auxiliar que convierte los latentes que produce el sampler de FLUX.2 en una imagen RGB de previsualización en tiempo real dentro de ComfyUI, sustituyendo a Latent2RGB, la proyección lineal 32→3 que ComfyUI usa por defecto y que produce previsualizaciones borrosas y pixeladas.

El modelo resuelve un problema concreto de flujo de trabajo: durante el muestreo de difusión el usuario necesita ver cómo evoluciona la imagen sin pagar el coste de decodificar con el VAE completo en cada paso. Este decodificador, de solo 1,66 M de parámetros y 3,3 MB en fp16, ofrece una previsualización nítida con un PSNR de 24,4 dB frente a los 16,4 dB de Latent2RGB (medido sobre 62 fotos de stock a 512×512 contra la imagen original, incluyendo la pérdida propia del VAE).

Es relevante porque FLUX.2 [dev] y FLUX.2 [klein] (4B y 9B) comparten el mismo VAE, de modo que un único fichero sirve para toda la familia. La arquitectura es un decoder plano con ancho 64 y upscale 16×, entrenado sobre el espacio latente `Flux2` de ComfyUI (128 canales, ya en el espacio `x0` del sampler), por lo que no requiere escalado adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny AutoEncoder (TAESD), decoder plano: Clamp → conv → 4 × (3 bloques + upsample 2× + conv) → bloque → conv, ancho 64, upscale 16× |
| Parametros totales | 1,66 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16 (fichero publicado); no se documentan otras variantes |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`TAE_Flux2_AcademiaSD.safetensors`, 3,3 MB) |

## Arquitectura y entrenamiento

El decoder sigue la arquitectura TAESD plana: una capa de clamp seguida de una convolucion, cuatro etapas compuestas por tres bloques y un upsample 2× con convolucion, y una etapa final de bloque mas convolucion. El ancho de canal es 64 y el factor de upscale total es 16×, de modo que a partir de latentes de 128 canales a 1/16 de resolucion se obtiene RGB a resolucion completa en el rango [0, 1]. El espacio latente es el formato `Flux2` de ComfyUI, que ya corresponde al `x0` del sampler, evitando cualquier reescalado.

El entrenamiento usa como profesor el VAE real de FLUX.2 (`flux2-vae.safetensors`). Los datos son imagenes variadas en recortes de 512×512, codificadas una sola vez con el VAE real. Se realizaron 30.000 pasos con batch 8, AdamW con LR 5e-4 y decaimiento coseno, perdida L1 combinada con perdida FFT, EMA 0,999 y aumento de ruido sobre los latentes para estabilizar las previsualizaciones en los primeros pasos del muestreo, donde el `x0` es ruidoso.

## Capacidades

- Decodificacion rapida de latentes FLUX.2 a RGB para previsualizacion en vivo durante el muestreo.
- Compatibilidad con FLUX.2 [dev] y FLUX.2 [klein] en sus variantes 4B y 9B, al compartir el mismo VAE.
- Integracion en ComfyUI mediante el nodo Model Preview Override de ComfyUI-KJNodes.
- Sustitucion directa de Latent2RGB con una mejora de 8 dB de PSNR en la previsualizacion.
- No dispone de encoder: solo decodifica.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Previsualizacion en vivo en ComfyUI: colocado entre el modelo FLUX.2 o Klein y el sampler mediante el nodo Model Preview Override, permite ver la imagen formandose paso a paso sin decodificar con el VAE completo en cada iteracion.
- Ajuste iterativo de prompts y semillas: al obtener una previsualizacion nitida (24,4 dB de PSNR), el usuario puede descartar generaciones malas antes de gastar tiempo en el decode final con el VAE real.
- Depuracion de pipelines de difusion: inspeccionar la evolucion del latente `x0` paso a paso ayuda a detectar problemas de scheduler, CFG o ruido inicial.
- Prototipado de interfaces de generacion de imagen: util para construir UIs que muestren progreso visual de calidad razonable con un coste de computo minimo (1,66 M de parametros, 3,3 MB).
- Trabajo en hardware limitado: al no requerir cargar el VAE completo para la previsualizacion, reduce el pico de VRAM durante el muestreo en equipos con GPU de gama consumer.
- Formacion y demostraciones: permite mostrar en directo como funciona el muestreo de difusion con una imagen legible en pantalla, algo que Latent2RGB no consigue.

## Benchmarks y rendimiento

| Metrica | TAE_Flux2_AcademiaSD | Latent2RGB (por defecto en ComfyUI) |
|---|---|---|
| PSNR vs imagen original (62 fotos, 512×512) | 24,4 dB | 16,4 dB |

La medicion se realiza contra la foto original de Pixabay, por lo que incluye tambien la perdida introducida por el propio VAE. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el fichero ocupa 3,3 MB en fp16 y el modelo tiene 1,66 M de parametros, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquiera capaz de ejecutar FLUX.2 o FLUX.2 Klein; el decoder en si no es el cuello de botella.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060 en adelante, por ejemplo), ya que el requisito real lo marca el modelo de difusion, no el decoder.
- Opciones de despliegue: ComfyUI con ComfyUI-KJNodes (nodo Model Preview Override). El metodo TAESD integrado de ComfyUI no detecta este fichero porque busca `taef2_decoder` para el formato latente de FLUX.2.
- Latencia y throughput: no disponibles en la informacion proporcionada; por su tamano, el coste por paso es despreciable frente al del sampler.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | PSNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAE_Flux2_AcademiaSD | 1,66 M | Preview de latentes FLUX.2 | 24,4 dB | Apache 2.0 | Hugging Face |
| Latent2RGB (ComfyUI) | 0 (proyeccion lineal) | Preview de latentes FLUX.2 | 16,4 dB | Incluido en ComfyUI | Integrado en ComfyUI |
| TAESD (madebyollin) | no disponible | Preview para otros VAEs (SD, SDXL, Flux) | no disponible | no disponible | GitHub / Hugging Face |
| VAE completo de FLUX.2 | no disponible | Decode final de alta fidelidad | referencia | no disponible | Incluido con FLUX.2 |

## Limitaciones y advertencias

- Solo sirve para previsualizar: la imagen final debe decodificarse siempre con el VAE real de FLUX.2.
- Es unicamente decoder; no incluye encoder.
- Entrenado y probado exclusivamente con el VAE de FLUX.2; no se garantiza su funcionamiento con otros VAEs o formatos latentes.
- El metodo TAESD nativo de ComfyUI no lo carga: es obligatorio usar el nodo Model Preview Override de ComfyUI-KJNodes.
- No se documentan sesgos especificos, pero al ser un decoder destilado puede introducir artefactos o desviaciones de color respecto al decode final con el VAE.
- La licencia Apache 2.0 permite uso comercial del decoder; las condiciones de uso de FLUX.2 dependen de la licencia del modelo generativo subyacente de Black Forest Labs.

## Enlaces

- Hugging Face: https://huggingface.co/AcademiaSD/TAE_Flux2_AcademiaSD
- TAESD (arquitectura): https://github.com/madebyollin/taesd
- ComfyUI-KJNodes (nodo Model Preview Override): https://github.com/kijai/ComfyUI-KJNodes
- YouTube de AcademiaSD: https://www.youtube.com/@Academia_SD
- X / Twitter de AcademiaSD: https://twitter.com/Academia_S_D
- Discord de AcademiaSD: https://discord.gg/Syuaduy678
- Ko-fi de AcademiaSD: https://ko-fi.com/academiasd
