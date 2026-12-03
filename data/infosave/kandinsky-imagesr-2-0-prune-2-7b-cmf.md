# infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf

## Resumen

Kandinsky-ImageSR-2.0-Prune-2.7B-cmf es un modelo de superresolución de imagen (image-to-image) derivado de `lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B`, un upscaler de un solo paso basado en la familia Kandinsky. El modelo original ha sido podado y "sanado" por lvladikov, y aquí se distribuye cuantizado y empaquetado en formato CMF por el usuario infosave para el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de ML. El modelo amplía una imagen ×2 o ×4, o la mejora a su tamaño original (×1), con una única pasada de transformer por tile, sin prompt, sin ruido y sin semilla.

La relevancia de esta ficha reside en su empaquetado: un único archivo CMF que integra el transformer, el autoencoder de FLUX.1 (codificador y decodificador en Apache-2.0 a 16 bits) y las configuraciones, con las 300 proyecciones de los 50 bloques cuantizadas a 8 o 4 bits mientras embedding, normas, tablas por timestep y capa de salida conservan la precisión original. El resultado son archivos de 2,34 GB (8 bits) y 1,33 GB (4 bits) frente a los 4,26 GB del transformer original solo, con un consumo de VRAM constante de 6,2 GB independientemente del tamaño de salida.

El modelo está pensado para despliegue en GPU NVIDIA (CUDA o Vulkan), Apple Silicon (Metal) y CPU, y se distribuye bajo licencia MIT. Su caso de uso principal es la restauración y ampliación de imágenes en producción con requisitos de memoria acotados y tiempos de inferencia medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de un solo paso (one-step diffusion), 50 bloques, con autoencoder de FLUX.1 para codificacion/decodificacion latente |
| Parametros totales | 2,7B (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | 8 bits (`q8_2f`, por defecto) y 4 bits (`q4tp`) |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | CMF (archivo unico que incluye transformer, autoencoder FLUX.1 y configuraciones) |
| Tamano del repo | 3,7 GB |
| Tamano de archivo (q8_2f) | 2,34 GB |
| Tamano de archivo (q4tp) | 1,33 GB |
| Backends soportados | CUDA, Vulkan, Metal, CPU |
| Motor de inferencia | cortiq (Rust), version 0.9.25 o superior |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion de un solo paso: en lugar de iterar un proceso de denoising con ruido y semilla, realiza una única pasada de transformer por tile para transformar la imagen de entrada en la salida ampliada o mejorada. La arquitectura consta de 50 bloques con 300 proyecciones en total, que son las que se cuantizan en el empaquetado CMF; el embedding, las normas, las tablas por timestep y la capa de salida mantienen la precisión del modelo fuente. El autoencoder de FLUX.1 (codificador y decodificador, Apache-2.0) se incluye a los 16 bits originales y se encarga de comprimir la imagen a espacio latente y reconstruirla.

El modelo base fue podado y "sanado" por lvladikov a partir de la familia Kandinsky; no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. La innovación técnica destacable es el empaquetado en un único archivo CMF con cuantización selectiva (solo proyecciones) que, según las mediciones del autor, produce imágenes más cercanas a la referencia float32 que el propio modo bfloat16 del release original: 46,1 dB PSNR frente a 35,7 dB del bfloat16 en 16 escenas de test con ×4. El procesamiento es por tiles de 1024 px de salida con 25 % de solapamiento, lo que permite un consumo de memoria constante.

## Capacidades

- Superresolución de imagen ×2 y ×4: amplía una imagen de entrada a 2 o 4 veces su tamaño con una pasada de transformer por tile.
- Mejora a tamaño original (×1): restaura y mejora la imagen sin cambiar sus dimensiones.
- Restauración de imagen: recupera detalle y nitidez en fotografías, retratos, paisajes, ilustraciones y acuarelas.
- Control de creatividad: el parámetro `--creativity 0..8` (por defecto 4) regula cuánto redibuja el modelo.
- Procesamiento por lotes: varios `--input` se ejecutan con una sola carga del modelo.
- Inferencia sin prompt, sin ruido y sin semilla: no requiere entrada de texto ni configuración estocástica.
- Multiplataforma: CUDA y Vulkan en NVIDIA, Metal en Apple Silicon y CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- Capacidades multilingües: no disponible (no procesa texto).

## Casos de uso

- Restauración de fotografías históricas o de baja resolución: el modelo amplía ×4 y recupera detalle en retratos y escenas, con 6,2 GB de VRAM constantes, adecuado para digitalizar archivos fotográficos en lotes.
- Ampliación de imágenes para impresión: llevar una imagen de 512 px a 2048 px o 4096 px con un solo paso por tile, con tiempos de 11,5 s y 33,5 s respectivamente en una NVIDIA L4.
- Mejora de imágenes en pipelines de comercio electrónico: normalizar y mejorar fotos de producto a tamaño original (×1) o ampliarlas para fichas de catálogo, con procesamiento por lotes en una sola carga del modelo.
- Restauración de ilustraciones y arte digital: el modelo maneja acuarelas y dibujos (ver ejemplos de la model card) y puede ampliar arte para impresión o visualización de alta densidad.
- Procesamiento en dispositivos Apple Silicon: con Metal en un MacBook Air M4, una ampliación 512 → 2048 px tarda 152 s, lo que permite flujos de trabajo locales sin GPU dedicada.
- Despliegue en entornos sin Python: al usar el motor cortiq en Rust con binarios precompilados para Linux, macOS y Windows, se integra en servicios de producción sin dependencias de frameworks de ML.
- Superresolución de imágenes satelitales o de vigilancia: la ampliación ×4 por tiles con memoria constante permite procesar imágenes grandes (hasta 8192 × 8192 en 163 s en L4) sin desbordar la VRAM.

## Benchmarks y rendimiento

Calidad medida en 16 escenas de test del repositorio del modelo, reducidas ×4 y ampliadas de vuelta ×4, con la creatividad por defecto:

| Archivo | PSNR a f32 (dB) | SSIM a f32 | LPIPS a f32 | PSNR al original (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|---:|---:|
| `q8_2f` (por defecto) | 46,14 | 0,9939 | 0,0022 | 25,40 | 0,6825 | 0,2238 |
| `q4tp` | 36,80 | 0,9712 | 0,0132 | 25,32 | 0,6770 | 0,2273 |
| PyTorch, bfloat16 (modo del release) | 35,72 | 0,9477 | 0,0167 | 25,32 | 0,6784 | 0,2247 |
| PyTorch, float32 (referencia) | — | — | — | 25,40 | 0,6826 | 0,2238 |

Rendimiento en NVIDIA L4 (24 GB), backend CUDA, segunda pasada en el mismo proceso, `--scale 4`:

| Salida (×4) | Tiles | Tiempo (s) | PyTorch bf16 (s) | Memoria pico GPU (GB) | PyTorch (GB) |
|---:|---:|---:|---:|---:|---:|
| 1024 × 1024 | 1 | 1,24 | 1,67 | 6,2 | 7,4 |
| 2048 × 2048 | 9 | 11,5 | 15,4 | 6,2 | 7,4 |
| 4096 × 4096 | 25 | 33,5 | 42,1 | 6,2 | 7,4 |
| 8192 × 8192 | 121 | 163 | 203 | 6,2 | 7,4 |

En la misma L4 sobre Vulkan: 512 → 2048 px en 12,8 s. En MacBook Air M4 con Metal: 152 s para 512 → 2048 px.

## Requisitos de hardware

- VRAM estimada: 6,2 GB de pico en GPU NVIDIA L4 con CUDA, constante para cualquier tamaño de salida (frente a 7,4 GB de PyTorch bf16).
- GPU recomendadas: NVIDIA L4 (24 GB) es la plataforma medida; cualquier GPU NVIDIA con al menos 6,2 GB libres debería ser suficiente para el backend CUDA o Vulkan.
- Cabe en GPU de consumo: sí, con 6,2 GB de VRAM el modelo cabe en tarjetas consumer con 8 GB o más (por ejemplo, RTX 3060/4060 de 8 GB o superiores); no se han publicado mediciones específicas en esas tarjetas.
- Apple Silicon: soporte Metal; medido en MacBook Air M4 con 152 s para 512 → 2048 px.
- CPU: soportado por el motor cortiq, sin datos de rendimiento publicados.
- Opciones de despliegue: cortiq (CLI en Rust, `cortiq upscale`), con backends CUDA (`CMF_GPU=cuda`), Vulkan, Metal y CPU. Binarios precompilados para Linux, macOS y Windows en la página de releases del proyecto CMF.
- Latencia y throughput: 1,24 s para 1024 × 1024 (1 tile), 11,5 s para 2048 × 2048 (9 tiles) y 163 s para 8192 × 8192 (121 tiles) en L4 con CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Memoria GPU | Licencia | Formato |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-Prune-2.7B-cmf (este) | 2,7B | Difusion de un paso, cuantizado 8/4 bits | 6,2 GB | MIT | CMF |
| Kandinsky-ImageSR-2.0-Prune-2.7B (base) | 2,7B | Difusion de un paso, PyTorch bf16 | 7,4 GB | no disponible en la informacion | PyTorch (safetensors presumiblemente) |
| PyTorch float32 (referencia del autor) | 2,7B | Difusion de un paso, precision completa | no disponible | no disponible | PyTorch |

No se dispone de información sobre otros modelos de superresolución comparables en la documentación proporcionada; la comparativa se limita a las variantes del propio modelo base y su referencia float32.

## Limitaciones y advertencias

- El modelo es de imagen: no procesa texto, no soporta tool calling ni razonamiento, y no tiene capacidades multilingües.
- Riesgo de alucinación visual: al ser un modelo generativo de difusión, puede inventar detalle inexistente en la imagen original, especialmente con valores altos de `--creativity`.
- El modo ×1 (mejora) y los factores ×2/×4 están pensados para imágenes de entrada de tamaño moderado; no se documentan límites máximos de resolución de entrada.
- La cuantización a 4 bits (`q4tp`) degrada la calidad respecto a 8 bits: 36,80 dB frente a 46,14 dB de PSNR a f32.
- El modelo requiere el motor cortiq 0.9.25 o superior; no es compatible con diffusers, transformers ni llama.cpp de forma nativa.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el proceso de poda y "sanado" del modelo base.
- Licencia MIT: permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del autoencoder de FLUX.1 (Apache-2.0) en despliegues de producción.
- El rendimiento medido corresponde a una NVIDIA L4; en GPU consumer o CPU los tiempos pueden ser considerablemente mayores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf
- Modelo base: https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B
- Repositorio del formato CMF y motor cortiq: https://github.com/infosave2007/cmf
- Binarios precompilados: https://github.com/infosave2007/cmf/releases
- Ejemplos de imagen (assets de la model card): https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/example_portrait_freckles.jpg
- Ejemplo fox grass: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/example_fox_grass.jpg
- Ejemplo spiderweb dew: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/example_spiderweb_dew.jpg
- Ejemplo storefront sign: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/example_storefront_sign.jpg
- Ejemplo watercolor castle: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/example_watercolor_castle.jpg
- Ejemplo kingfisher: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/example_kingfisher.jpg
- Grafico de velocidad y memoria CUDA: https://huggingface.co/infosave/Kandinsky-ImageSR-2.0-Prune-2.7B-cmf/resolve/main/assets/speed_cuda_en.png
