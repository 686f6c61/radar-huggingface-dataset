# infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf

## Resumen

Kandinsky-ImageSR-2.0-Prune-2.7B-cmf es un modelo de superresolución de imagen en un solo paso, empaquetado por el usuario infosave como un único fichero CMF para el motor de inferencia cortiq (Rust, sin Python ni framework de ML). El modelo base es lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B, un upscaler de un paso de kandinskylab podado y "curado" por lvladikov, que amplía una imagen ×2 o ×4 o la mejora a su tamaño original (×1) mediante una pasada de transformer por tile, sin prompt, sin ruido y sin semilla.

La relevancia de este empaquetado radica en la eficiencia: el fichero CMF integra el transformer cuantizado junto con el autoencoder de FLUX.1 (encoder y decoder en 16 bits) y las configuraciones, ocupando 2,34 GB en 8 bits (frente a 4,26 GB solo del transformer original). El modelo corre en CUDA, Vulkan, Metal y CPU, con mediciones publicadas en NVIDIA L4 (512→2048 px en 11,5 s, 6,2 GB de VRAM) y en MacBook Air M4 (152 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de un paso por tile (one-step diffusion), con autoencoder de FLUX.1 |
| Parametros totales | 2,7B (transformer base, segun nombre del modelo); 300 proyecciones de 50 bloques cuantizadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | 8-bit (q8_2f, por defecto, 2,34 GB) y 4-bit (q4tp, 1,33 GB) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT (autoencoder FLUX.1 bajo Apache-2.0) |
| Formato de pesos | CMF (fichero unico para cortiq) |

## Arquitectura y entrenamiento

El modelo es un upscaler de difusion de un solo paso: cada tile de salida (1024 px con 25 % de solapamiento) se procesa con una unica pasada del transformer, sin necesidad de prompt, ruido inicial ni semilla. El transformer base (2,7B parametros, podado) se combina con el encoder y decoder de FLUX.1 en precision de 16 bits. En el empaquetado CMF, las 300 proyecciones de los 50 bloques del transformer estan cuantizadas, mientras que el embedding, las normas, las tablas por timestep y la capa de salida mantienen la precision original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo tecnicas de alineacion (RLHF/DPO), dado que el modelo card se centra en el empaquetado y las mediciones de rendimiento del formato CMF. La innovacion destacable es el propio formato CMF y el motor cortiq: inferencia nativa en Rust sin Python ni framework de ML, con soporte para CUDA, Vulkan, Metal y CPU, y un unico fichero que incluye todos los componentes.

## Capacidades

- Superresolucion de imagen ×2 y ×4, y mejora a tamano original (×1) sin cambio de escala.
- Restauracion de imagen (image restoration) en una sola pasada por tile.
- Control de "creatividad" mediante el parametro `--creativity 0..8` (4 por defecto), que regula cuanto redibuja el modelo.
- Procesamiento por tiles con solapamiento del 25 %, lo que permite escalar a resoluciones muy altas (hasta 8192 px medidos) con memoria constante.
- Procesamiento por lotes: varias imagenes de entrada con una sola carga del modelo.
- Ejecucion en CUDA, Vulkan, Metal y CPU.
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo de imagen, no de texto).

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo amplia ×4 y reconstruye detalle en una sola pasada por tile, siendo adecuado para digitalizacion de archivos fotograficos donde se requiere fidelidad (25,40 dB PSNR frente al original en el test de 16 escenas).
- Escalado de imagenes para impresion: permite llevar una imagen de 512 px a 2048 px en 11,5 s en una NVIDIA L4, lo que encaja en flujos de preimpresion o preparacion de assets de alta resolucion.
- Mejora de imagenes en pipelines de e-commerce: el modo ×1 (enhance) mejora imagenes sin cambiar su tamano, util para catalogo de producto donde se necesita limpieza sin reescalado.
- Procesamiento en equipos sin GPU dedicada: al soportar CPU y Metal (MacBook Air M4 en 152 s para 512→2048 px), permite integrar superresolucion en portatiles o entornos sin CUDA.
- Integracion en aplicaciones Rust: al ser un fichero CMF para el motor cortiq, se puede incrustar en binarios Rust sin dependencias de Python ni de frameworks de ML, reduciendo la huella de despliegue.
- Escalado de imagenes satelitales o medicas de gran tamano: el procesamiento por tiles con memoria constante (6,2 GB en L4 independientemente del tamano de salida) permite escalar a 8192 px (121 tiles en 163 s) sin agotar VRAM.
- Generacion de assets para videojuegos o contenido digital: la ampliacion ×2/×4 con control de creatividad permite generar texturas de alta resolucion a partir de bocetos o referencias de baja resolucion.

## Benchmarks y rendimiento

Calidad (16 escenas de test del repositorio del modelo, reducidas ×4 y ampliadas ×4, creatividad por defecto):

| Fichero | PSNR a f32 (dB) | SSIM a f32 | LPIPS a f32 | PSNR al original (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|---:|---:|
| q8_2f (por defecto) | 46,14 | 0,9939 | 0,0022 | 25,40 | 0,6825 | 0,2238 |
| q4tp | 36,80 | 0,9712 | 0,0132 | 25,32 | 0,6770 | 0,2273 |
| PyTorch bfloat16 (modo del release) | 35,72 | 0,9477 | 0,0167 | 25,32 | 0,6784 | 0,2247 |
| PyTorch float32 (referencia) | — | — | — | 25,40 | 0,6826 | 0,2238 |

Rendimiento en NVIDIA L4 (24 GB), CUDA, `--scale 4`:

| Salida (×4) | Tiles | Tiempo (s) | PyTorch bf16 (s) | Memoria pico GPU (GB) | PyTorch (GB) |
|---|---:|---:|---:|---:|---:|
| 1024 × 1024 | no disponible | no disponible | no disponible | no disponible | no disponible |
| 2048 × 2048 | 9 | 11,5 | 15,4 | 6,2 | 7,4 |
| 8192 × 8192 | 121 | 163 | 203 | 6,2 | no disponible |

Otras mediciones: 512→2048 px en 12,8 s sobre Vulkan en la misma L4; 152 s en MacBook Air M4 con Metal.

## Requisitos de hardware

- VRAM estimada: 6,2 GB de pico en NVIDIA L4 para cualquier tamano de salida (frente a 7,4 GB en PyTorch).
- GPU recomendadas: NVIDIA L4 (medido), cualquier GPU NVIDIA con CUDA o Vulkan y al menos ~7 GB de VRAM; Apple silicon con Metal (medido en M4).
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM (el pico medido es 6,2 GB).
- Opciones de despliegue: motor cortiq (CLI `cortiq upscale`, libreria `cortiq-core` en Rust), con backends CUDA (`--features cuda`, `CMF_GPU=cuda`), Vulkan, Metal y CPU. No hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de texto).
- Latencia y throughput: 512→2048 px en 11,5 s (CUDA) o 12,8 s (Vulkan) en L4; 2048→8192 px en 163 s en L4; 152 s en MacBook Air M4 (Metal). Varias imagenes se procesan con una sola carga del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Prune-2.7B-cmf (este) | 2,7B (transformer) | no disponible | 46,14 dB PSNR a f32 (q8_2f); 11,5 s 512→2048 en L4 | MIT | Hugging Face, cortiq |
| Kandinsky-ImageSR-2.0-Prune-2.7B (base, lvladikov) | 2,7B | no disponible | 35,72 dB PSNR a f32 en bf16; 15,4 s 512→2048 en L4 | no disponible | Hugging Face |
| PyTorch float32 (referencia del release) | 2,7B | no disponible | 25,40 dB PSNR al original | no disponible | codigo del repositorio |

No se dispone de datos de otros modelos de superresolucion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un upscaler de imagen: no procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de alucinacion visual: el parametro `--creativity` controla cuanto redibuja el modelo; valores altos pueden introducir detalle inventado no presente en la imagen original.
- La calidad frente al original es limitada (25,40 dB PSNR, SSIM 0,6825 en el test de 16 escenas), por lo que la reconstruccion no es perfecta en escenas complejas.
- El fichero q4tp reduce notablemente la fidelidad respecto a float32 (36,80 dB frente a 46,14 dB de q8_2f); se recomienda q8_2f para produccion.
- Requiere el motor cortiq 0.9.25 o superior; no es compatible con pipelines estandar de diffusers/PyTorch sin conversion.
- La licencia MIT del empaquetado aplica al fichero CMF; el autoencoder de FLUX.1 esta bajo Apache-2.0 y el modelo base tiene licencia no disponible en la informacion proporcionada, por lo que conviene verificar los terminos del modelo base antes de uso comercial.
- El modelo card no documenta sesgos conocidos ni limitaciones de idioma (no aplica al ser un modelo de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf
- Modelo base: https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de binarios: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
