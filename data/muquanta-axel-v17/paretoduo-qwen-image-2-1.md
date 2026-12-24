# muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1

## Resumen

ParetoDuo-Qwen-Image-2.1 es un proyecto de cuantizacion comunitaria desarrollado por el usuario muquanta-axel-v17 que permite ejecutar el modelo de generacion de imagenes Qwen-Image-2.1 (de Alibaba Qwen) en tarjetas graficas de consumo con entre 6 y 10 GiB de VRAM, frente a los 16.4 GiB que requiere la version original en BF16. El autor publica dos checkpoints cuantizados ("Profile A", en 8 bits, y "Profile B", hibrido 4/8 bits) junto a un runtime propio en Triton que sustituye a bitsandbytes.

El proyecto no es un checkpoint `from_pretrained` convencional: requiere el codigo de inferencia incluido en el repositorio (`inference_pareto.py`). El repo ocupa 12.5 GB y la primera ejecucion descarga ademas el codigo de texto original en BF16 (16.5 GiB), por lo que se recomienda disponer de unos 25 GiB de disco libre.

Su relevancia actual reside en que demuestra que es posible reducir el DiT (Diffusion Transformer) a 6.85 GiB (perfil A) o 4.75 GiB (perfil B) manteniendo metricas de fidelidad (LPIPS 0.025 y DINOv2 0.996 en perfil A frente al BF16 original) con tiempos de inferencia en A100 muy proximos al modelo completo (15.4 s frente a 14.8 s). El codigo del runtime es MIT, pero los pesos heredan la licencia Qwen Research, solo para investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) cuantizado, con codificador de texto sin cuantizar |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Profile A W8 (pesos 8 bits, activaciones 16 bits); Profile B hibrido W4/W8; codificador de texto 8 bits o 4 bits segun VRAM |
| Idiomas soportados | no disponible |
| Licencia | Pesos: Qwen Research License (no comercial). Codigo runtime: MIT |
| Formato de pesos | Checkpoints propios del runtime Triton incluido (no safetensors estandar; no es `from_pretrained`) |
| Resolucion de inferencia | 1024x1024 (benchmarks principales); 2048x2048 documentada en BENCHMARKS.md |
| Tamano en disco | Profile A: 6.85 GiB (DiT); Profile B: 4.75 GiB (DiT); repo total 12.5 GB |
| Requisitos de plataforma | Linux con GPU NVIDIA Turing o posterior; sin soporte para Windows nativo, AMD ni Apple |
| Dependencias | Runtime propio en Triton; no usa bitsandbytes |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo texto-a-imagen cuyo componente principal es un Diffusion Transformer (DiT) acompañado de un codificador de texto de gran tamano (16.5 GiB en BF16). ParetoDuo actua solo sobre el DiT: cuantiza sus pesos con dos configuraciones (perfil A en 8 bits y perfil B hibrida combinando 4 y 8 bits) mientras mantiene el codificador de texto en precision completa en la mayoria de configuraciones, bajandolo a 4 bits cuando el presupuesto de VRAM es inferior a 11.5 GiB.

La innovacion tecnica reside en el runtime en Triton que implementa las operaciones de atencion y capas lineales cuantizadas sin depender de bitsandbytes, y en la seleccion de perfiles que trazan una frontera de Pareto entre VRAM, tamano y calidad perceptiva. La generacion usa 40 pasos de denoising; con `--compile` en GPUs RTX 30 o superiores el tiempo mejora al precio de subir el pico de VRAM de 9.8 a 10.3 GiB. No se describe en la model card un proceso de reentrenamiento ni de ajuste fino: el autor solo aplica cuantizacion post-entrenamiento sobre los pesos publicados de Qwen-Image-2.1.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 y 2048x2048 (esta ultima documentada en BENCHMARKS.md).
- Salida con canal alfa/RGBA para transparencias, segun la etiqueta `rgba`.
- Fidelidad estructural y perceptiva diferencial segun perfil: LPIPS 0.025 y DINOv2 0.996 para perfil A; LPIPS 0.200 y DINOv2 0.920 para perfil B, ambos medidos sobre 50 prompts.
- Ejecucion sobre GPUs de consumo de 8 GB mediante el perfil B.
- Ejecucion en Google Colab con GPU T4 (notebook incluido; ~9 minutos para la primera imagen).
- Opcion de compilacion del runtime (`--compile`) para acelerar la inferencia en RTX 30 o superiores.
- No se documentan capacidades de edicion de imagen, LoRA ni batches mayores que 1 (explicitamente sin probar).

## Casos de uso

- Prototipado de generacion de imagenes en equipos con GPU de consumo: un desarrollador con una RTX 3060 de 12 GB puede desplegar el perfil A y obtener imagenes cercanas al modelo original sin alquilar instancias en la nube.
- Investigacion academica sobre cuantizacion de modelos de difusion: el repositorio publica LPIPS y DINOv2 frente a BF16, torchao INT8 y bitsandbytes NF4, sirviendo como base reproducible para estudios de compresion.
- Experimentacion en entornos educativos con Google Colab: el notebook para T4 permite a estudiantes generar imagenes con Qwen-Image-2.1 sin infraestructura propia, con un coste de ~9 minutos por la primera generacion.
- Generacion de imagenes con transparencia (RGBA) para prototipos de UI y assets graficos ligeros, aprovechando el soporte de canal alfa documentado en las etiquetas.
- Benchmarking de calidad de cuantizacion: los datos publicados permiten comparar el impacto de cuantizar solo el DiT frente a cuantizar tambien el codificador de texto (que provoca la mayor parte de la perdida de calidad al bajar de 11.5 GiB).
- Integracion en pipelines de investigacion existentes que ya usen Qwen-Image-2.1 y necesiten reduccir el coste de VRAM sin cambiar de modelo base.

## Benchmarks y rendimiento

Resultados de pipeline completo a 1024x1024 sobre 50 prompts, medidos en A100, pico de VRAM de `nvidia-smi` sin `--compile`:

| Perfil | VRAM pico | LPIPS (↓) | DINOv2 (↑) |
|---|---:|---:|---:|
| Profile A (w8), GPU >= 12 GB | 9.8 GiB | 0.050 | 0.986 |
| Profile A (w8), GPU 10-11 GB | 8.2 GiB | 0.247 | 0.908 |
| Profile B (hybrid), GPU 8 GB | 6.0 GiB | 0.288 | 0.886 |

Comparativa de cuantizacion solo del DiT (mismos 50 prompts, codificador de texto a precision completa, 40 pasos, sin compilar):

| DiT | Tamano | LPIPS (↓) | DINOv2 (↑) | Tiempo A100 |
|---|---:|---:|---:|---:|
| Original (BF16) | 13.25 GiB | 0 | 1 | 14.8 s |
| Profile A | 6.85 GiB | 0.025 | 0.996 | 15.4 s |
| torchao INT8 | 6.65 GiB | 0.049 | 0.990 | 17.0 s |
| Profile B | 4.75 GiB | 0.200 | 0.920 | 15.3 s |
| bitsandbytes NF4 | 3.42 GiB | 0.244 | 0.916 | 15.4 s |

## Requisitos de hardware

- VRAM estimada en inferencia: 6.0 GiB (Profile B en GPU de 8 GB), 8.2 GiB (Profile A en GPU de 10-11 GB), 9.8 GiB (Profile A en GPU de 12 GB o superior). Con `--compile` en 12 GB+ el pico sube a 10.3 GiB.
- Capa de codificador de texto: por encima de 11.5 GiB de VRAM se mantiene en 8 bits; por debajo cambia a 4 bits y esto explica la mayor parte de la diferencia de calidad entre la primera y la segunda fila de la tabla de perfiles.
- GPUs probadas: A100, L4 y T4. Compatible con NVIDIA Turing o posterior (RTX 20 series y mas recientes).
- GPU de consumo: si, cabe en tarjetas de 8 GB (perfil B), 12 GB (perfil A) y superiores.
- Entorno: Linux con CUDA y Triton; sin soporte en Windows nativo, AMD ni Apple.
- Espacio en disco: 12.5 GB del repo mas 16.5 GiB del codificador de texto original que se descarga en la primera ejecucion (unos 25 GiB en total).
- Latencia medida: 14.8 s (BF16), 15.4 s (Profile A), 15.3 s (Profile B), 15.4 s (bitsandbytes NF4) y 17.0 s (torchao INT8) en A100, 40 pasos de denoising sin compilar.
- Opciones de despliegue: solo el runtime incluido (`inference_pareto.py`) o el notebook de Colab; no es compatible con `from_pretrained` de Hugging Face ni, por tanto, con pipelines estándar como diffusers, ComfyUI o vLLM.

## Comparativa con modelos similares

| Alternativa | Tamano DiT | LPIPS (↓) | DINOv2 (↑) | Tiempo A100 | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen-Image-2.1 original (BF16) | 13.25 GiB | 0 | 1 | 14.8 s | Qwen Research |
| ParetoDuo Profile A | 6.85 GiB | 0.025 | 0.996 | 15.4 s | Qwen Research (no comercial) |
| ParetoDuo Profile B | 4.75 GiB | 0.200 | 0.920 | 15.3 s | Qwen Research (no comercial) |
| torchao INT8 | 6.65 GiB | 0.049 | 0.990 | 17.0 s | Segun codigo base |
| bitsandbytes NF4 | 3.42 GiB | 0.244 | 0.916 | 15.4 s | Segun codigo base |

No se han publicado comparaciones con otros modelos texto-a-imagen de la misma categoria en la informacion disponible; todas las alternativas mostradas son cuantizaciones del mismo modelo base Qwen-Image-2.1.

## Limitaciones y advertencias

- Licencia de pesos Qwen Research License: uso exclusivamente no comercial; cualquier despliegue en produccion comercial requiere permisos adicionales.
- Solo probado en A100, L4 y T4. No hay soporte para Windows nativo, AMD ni Apple.
- La calidad de imagen se puntuo en A100; la ruta T4 solo se verifico para salida correcta, no se evaluo metricamente.
- Perfil B provoca composiciones visiblemente distintas al original (LPIPS 0.200, DINOv2 0.920), adecuado solo cuando el presupuesto de VRAM es estricto.
- Edicion de imagen, uso con LoRA y batches mayores que 1 no han sido probados.
- No es un checkpoint estandar: no funciona con `from_pretrained` ni con pipelines estandar de diffusers; requiere el runtime Triton incluido en el repositorio.
- Sesgos del modelo heredados de Qwen-Image-2.1: no disponibles en la informacion proporcionada.
- Republica con 0 descargas y 0 likes en el momento de escribir esta ficha; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1/blob/main/LICENSE
- Licencia del runtime (MIT): https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1/blob/main/LICENSE_RUNTIME_MIT
- Notice: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1/blob/main/NOTICE
- Benchmarks detallados: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1/blob/main/BENCHMARKS.md
- Notebook Colab para T4: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1/blob/main/Qwen_Image_2_1_Pareto_Duo_Colab_T4.ipynb
- Imagen comparativa de perfiles: https://huggingface.co/muquanta-axel-v17/ParetoDuo-Qwen-Image-2.1/resolve/main/assets/comparison_preview.png
